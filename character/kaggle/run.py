"""Kaggle runner for the content embedders (character study, exploratory). One GPU, fp32.
MODE (edit before each push): "check" = environment only (GPU, dataset, HF secret);
"test" = time 2,000 writer rows on bge-m3 + embeddinggemma; "full" = SCORERS below, every output,
chunked (10,000 rows), stops starting new chunks after BUDGET_H hours. Outputs: /kaggle/working/full/.
"""

import glob
import json
import math
import os
import subprocess
import sys
import time
import zipfile
from pathlib import Path

MODE = "full"
SCORERS = ["bge-m3", "e5-instruct", "labse", "qwen3-emb-0.6b", "embeddinggemma"]
BUDGET_H = 11.25
CH = 10000

T0 = time.time()
W = Path("/kaggle/working")
jobs = list(Path("/kaggle/input").rglob("gptoss-content-job.json"))
if len(jobs) > 1:
    raise ValueError("Attach exactly one gpt-oss content dataset")
job = json.loads(jobs[0].read_text()) if jobs else None
anchors = glob.glob("/kaggle/input/**/anchors.json", recursive=True)
assert anchors, "dataset not attached"
D = jobs[0].parent if job else Path(anchors[0]).parent
if job:
    SCORERS = job["scorers"]
    CH = job["chunk_size"]
code = D / "code"
if not (code / "content_embed.py").exists():
    with zipfile.ZipFile(D / "code.zip") as z:
        z.extractall(W / "code")
    code = W / "code" if (W / "code/content_embed.py").exists() else W / "code/code"
print("dataset", D, "| code", code, "| files", sorted(p.name for p in D.iterdir()), flush=True)

try:
    from kaggle_secrets import UserSecretsClient

    os.environ["HF_TOKEN"] = UserSecretsClient().get_secret("HF_TOKEN")
    print("HF_TOKEN secret: attached", flush=True)
except Exception as e:  # noqa: BLE001
    print("HF_TOKEN secret: MISSING", type(e).__name__, flush=True)

import torch

print("torch", torch.__version__, "| cuda", torch.cuda.is_available(),
      "| gpu", torch.cuda.get_device_name(0) if torch.cuda.is_available() else None, flush=True)  # fmt: skip
try:
    import sentence_transformers

    print("sentence-transformers", sentence_transformers.__version__, flush=True)
except ImportError:
    subprocess.run(
        [sys.executable, "-m", "pip", "install", "-q", "sentence-transformers"], check=True
    )
if MODE == "check":
    print("=== CHECK DONE")
    sys.exit(0)

eg = glob.glob("/kaggle/input/**/embeddinggemma-300m/**/modules.json", recursive=True)
if job and len(eg) != 1:
    raise ValueError("Attach the original EmbeddingGemma model version")
src = (code / "content_embed.py").read_text()
assert "EMB_MAXLEN" in src, "stale code dataset version mounted"
print("embeddinggemma local copy:", eg[0] if eg else "MISSING", flush=True)
# session 3: one block hit CUDA OOM at batch 16 (qwen3-emb, long paragraphs); batch 4 for the rerun.
# Batch size changes only float rounding (attention masks), not the embedding.
# block 004 holds one runaway invalid output (128,813 chars, finish=length, never analysed) that
# needs ~30k tokens; cap at 2048 tokens (valid paragraphs <= ~300 tokens; scores identical, checked)
env = os.environ | {"EMB_BATCH": "16" if job else "4", "EMB_MAXLEN": "2048", "ANCHORS_JSON": str(D / "anchors.json"), "CONTENT_DEVICE": "cuda",
                    "CUDA_VISIBLE_DEVICES": "0", "PYTHONPATH": str(code),
                    "EMB_LOCAL": f"embeddinggemma={Path(eg[0]).parent}" if eg else ""}  # fmt: skip


def inp(stem: str) -> Path:
    """Kaggle unpacks uploaded .gz files, so accept either name."""
    return next(p for p in (D / f"{stem}.jsonl", D / f"{stem}.jsonl.gz") if p.exists())


OUT = W / ("gptoss-content" if job else "full")
OUT.mkdir(exist_ok=True)
# resume: blocks finished in earlier sessions (private dataset gbleed-content-prior); copied, not
# recomputed, so each block is scored exactly once
import shutil

# Kaggle may flatten or keep the uploaded folder: match by dataset name + block-file pattern
prior = [Path(p) for p in glob.glob("/kaggle/input/**/*_[0-9][0-9][0-9].csv", recursive=True)
         if ("gbleed-gptoss-content-prior" if job else "gbleed-content-prior") in p]  # fmt: skip
for p in prior:
    if not (OUT / p.name).exists():
        shutil.copy(p, OUT / p.name)
print("prior blocks copied:", len(prior), flush=True)
# ONLY: score just these blocks (names without .csv); empty = everything not yet done.
# Session 3: Kaggle mounted a stale version of the prior dataset, so the one missing block is
# named explicitly instead of relying on it.
ONLY = set() if job else {"qwen3-emb-0.6b_character_qwen3-14b_on_all_004"}
PRIOR_MIN = 0 if job or ONLY else 373
assert len(prior) >= PRIOR_MIN, f"prior dataset not mounted ({len(prior)} < {PRIOR_MIN} blocks)"


def emb(args: list[str], gpu: int = 0, batch: int | None = None) -> subprocess.CompletedProcess:
    settings = env | {"CUDA_VISIBLE_DEVICES": str(gpu)}
    if batch is not None:
        settings["EMB_BATCH"] = str(batch)
    return subprocess.run([sys.executable, str(code / "content_embed.py"), *args],
                          env=settings, capture_output=True, text=True, check=False)  # fmt: skip


if MODE == "test":
    f = inp("writer_gpt-6-luna")
    for e in ("embeddinggemma",):
        t = time.time()
        p = emb([str(f), "--only", e, "--take", "2000", "--out", str(OUT / f"test_{e}.csv")])
        print(
            e,
            "rc",
            p.returncode,
            f"{time.time() - t:.0f} s for 2000 rows",
            p.stdout[-300:],
            p.stderr[-800:] if p.returncode else "",
            flush=True,
        )
    print("=== TEST DONE")
    sys.exit(0)

import threading

ngpu = torch.cuda.device_count()
print("GPUs:", ngpu, flush=True)
if job and ngpu != 2:
    raise RuntimeError("The replication expects two Kaggle T4 GPUs")
log, lock = [], threading.Lock()
stop = threading.Event()
stems = (
    list(job["inputs"])
    if job
    else [
        f"{kind}_{fn}"
        for kind in ("writer", "character")
        for fn in ("gpt-6-luna", "qwen3-14b_off", "qwen3-14b_on")
    ]
)


def worker(gpu: int, scorers: list[str]) -> None:
    for e in scorers:
        for stem in stems:
            f = str(inp(stem))
            for ps, flags in (("all", []), ("kept", ["--keep-they", "--they-only"])):
                n = (
                    job["inputs"][stem][ps]
                    if job
                    else int(
                        emb(
                            [f, "--only", e, *flags, "--count", "--out", "/dev/null"], gpu
                        ).stdout.split()[-1]
                    )
                )
                for k in range((n + CH - 1) // CH):
                    out = OUT / f"{e}_{stem}_{ps}_{k:03d}.csv"
                    if out.exists() or (ONLY and out.stem not in ONLY):
                        continue
                    if time.time() - T0 > BUDGET_H * 3600 or stop.is_set():
                        stop.set()
                        return
                    tmp = out.with_suffix(".tmp")
                    args = [f, "--only", e, *flags, "--skip", str(k * CH), "--take",
                            str(CH), "--out", str(tmp)]  # fmt: skip
                    p = emb(args, gpu)
                    if job and p.returncode and "out of memory" in p.stderr.lower():
                        print(f"gpu{gpu} {out.name} retrying with batch size 4", flush=True)
                        p = emb(args, gpu, batch=4)
                    if p.returncode == 0:
                        tmp.rename(out)
                    msg = f"{time.strftime('%H:%M:%S')} gpu{gpu} {out.name} rc={p.returncode}"
                    with lock:
                        print(msg, p.stderr[-500:] if p.returncode else "", flush=True)
                        log.append(msg)


groups = [SCORERS[i::ngpu] for i in range(max(ngpu, 1))]
ts = [threading.Thread(target=worker, args=(g, sc)) for g, sc in enumerate(groups) if sc]
for t in ts:
    t.start()
for t in ts:
    t.join()
(W / "chunks.json").write_text(json.dumps(log))
if job:
    expected = {
        f"{e}_{stem}_{mode}_{k:03d}.csv"
        for e in SCORERS
        for stem in stems
        for mode, n in job["inputs"][stem].items()
        for k in range(math.ceil(n / CH))
    }
    missing = sorted(expected - {p.name for p in OUT.glob("*.csv")})
    (OUT / "scoring_outcome.json").write_text(
        json.dumps(
            {
                "expected_chunks": len(expected),
                "missing_chunks": missing,
                "budget_reached": stop.is_set(),
            }
        )
    )
    print(f"=== REPLICATION: {len(expected) - len(missing)}/{len(expected)} chunks saved")
else:
    print("=== BUDGET REACHED (resume in a new version)" if stop.is_set() else "=== FULL DONE")
