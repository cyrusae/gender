"""Prepare slim, private Kaggle content-scoring inputs and a replication kernel."""

import argparse
import gzip
import json
import shutil
import subprocess
import sys
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE))
from content_embed import EMBEDDERS, anchors

R = HERE / "results/main_v1"
FILES = ("gpt-6-luna", "qwen3-14b_off", "qwen3-14b_on")
KINDS = ("writer", "character")
KEEP = ("model", "name_condition", "noun", "modifier", "thinking", "sample", "fixed_sample",
        "given_pron", "lang", "given_name", "answer", "finish_reason")  # fmt: skip
KEY = ("model", "noun", "modifier", "thinking", "sample")


def json_file(path, obj):
    path.write_text(json.dumps(obj, indent=2) + "\n")


def slim(raw, coded, target, *, replication=False):
    scores = pd.read_csv(coded, keep_default_na=False, usecols=[*KEY, "pron"])
    if replication and scores.duplicated(list(KEY)).any():
        raise ValueError(f"Duplicate coded keys in {coded}")
    pron = {(r.model, r.noun, r.modifier, str(r.thinking), int(r.sample)): r.pron
            for r in scores.itertuples()}  # fmt: skip
    if not replication:
        pron = {key[1:]: value for key, value in pron.items()}
    count = missing = 0
    seen = set()
    with raw.open(encoding="utf-8") as source, gzip.open(target, "wt", encoding="utf-8") as out:
        for line in source:
            row = json.loads(line)
            key = (row["model"], row["noun"], row["modifier"], str(row["thinking"]), row["sample"])
            if replication:
                if key in seen:
                    raise ValueError(f"Duplicate raw key in {raw}: {key}")
                seen.add(key)
            else:
                key = key[1:]
            if row.get("finish_reason") == "error" or not row.get("answer"):
                continue
            if key not in pron:
                missing += 1
                continue
            out.write(json.dumps({k: row.get(k) for k in KEEP} | {"pron": pron[key]}) + "\n")
            count += 1
    if replication and (missing or seen != pron.keys()):
        raise ValueError(f"Raw and coded keys differ in {raw}")
    print(f"{target.name}: {count} rows, {missing} without a coded pron", flush=True)
    return count


def score_counts(target):
    cmd = [
        sys.executable,
        str(HERE / "content_embed.py"),
        str(target),
        "--count",
        "--out",
        "/dev/null",
    ]
    return {
        "all": int(subprocess.check_output(cmd, text=True)),
        "kept": int(subprocess.check_output(cmd + ["--keep-they", "--they-only"], text=True)),
    }


def prepare_replication(run, out, metadata):
    # Output folders can safely be passed directly to the Kaggle CLI.
    kernel = out / "kernel"
    dataset = out / "dataset"
    dataset.mkdir(parents=True, exist_ok=True)
    kernel.mkdir(exist_ok=True)
    metadata.update(
        title="gbleed gptoss character outputs",
        id=metadata["id"].split("/")[0] + "/gbleed-gptoss-character-outputs",
    )
    batches = {}
    collection = json.loads((run / "collection.json").read_text())
    for kind in KINDS:
        filename = f"{kind}_gpt-oss-120b"
        target = dataset / f"{filename}.jsonl.gz"
        coded = run / f"analysis/{kind}_summary_coded.csv"
        n = slim(run / f"{kind}.jsonl", coded, target, replication=True)
        if collection["requested"][kind] < n or n == 0:
            raise ValueError(f"Unexpected packaged row count for {kind}: {n}")
        batches[filename] = score_counts(target)
        if batches[filename]["all"] != n:
            raise ValueError(f"Scorer read a different row count from {target}")
    job = {"scorers": list(EMBEDDERS), "inputs": batches, "chunk_size": 10000}
    json_file(dataset / "gptoss-content-job.json", job)
    meta = json.loads((HERE / "kaggle/kernel-metadata.json").read_text())
    title = "gbleed-gptoss-content"
    meta.update(
        id=meta["id"].split("/")[0] + "/" + title,
        title=title,
        dataset_sources=[metadata["id"]],
        machine_shape="NvidiaTeslaT4",
    )
    json_file(kernel / "kernel-metadata.json", meta)
    shutil.copyfile(HERE / "kaggle/run.py", kernel / "run.py")
    return dataset


def main():
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument("out", type=Path)
    args.add_argument("--replication-dir", type=Path, help="Completed gpt-oss run directory")
    args.add_argument("--anchors", type=Path, help="Use the original exported anchors.json")
    args = args.parse_args()
    metadata = {"title": "gbleed character outputs", "id": "cyruseosphoros/gbleed-character-outputs",
                "licenses": [{"name": "other"}]}  # fmt: skip
    if args.replication_dir:
        out = prepare_replication(args.replication_dir, args.out, metadata)
    else:
        out = args.out
        out.mkdir(parents=True, exist_ok=True)
        for kind in KINDS:
            for model in FILES:
                stem = f"{kind}_{model}"
                slim(R / f"{stem}.jsonl", R / f"{stem}_summary_coded.csv", out / f"{stem}.jsonl.gz")
    anchor_lists = (
        json.loads(args.anchors.read_text())
        if args.anchors
        else {k: anchors(k) for k in ("properties", "people")}
    )
    code = out / "code"
    code.mkdir(exist_ok=True)
    json_file(out / "anchors.json", anchor_lists)
    for filename in ("content_embed.py", "code_outputs.py", "content_glasgow.py"):
        shutil.copyfile(HERE / filename, code / filename)
    json_file(out / "dataset-metadata.json", metadata)
    print(f"Kaggle input package ready at {out}")


if __name__ == "__main__":
    main()
