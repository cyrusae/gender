"""Prepare and resume the separate gpt-oss-120b replication on OpenRouter Batch."""

import argparse
import csv
import fcntl
import hashlib
import json
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from collections import Counter
from itertools import islice
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE))
from code_outputs import split_think
from gen import LANG_NAMES, check_reserved, git_commit, load_nouns, load_translations, or_key
from main_prompts import build_character_main, build_writer_main

DEFAULT_DIR = HERE / "results/gptoss_replication_v1"
MODEL = "openai/gpt-oss-120b"
PROVIDER = "deepinfra"
ROUTE = "deepinfra/bf16"
EXCLUDED_PHRASE = "wug_frindle"
API = "https://openrouter.ai/api/v1"
EXPECTED = {"writer": 57300, "character": 64176}
POLL_SECONDS = 30


def read(path):
    return json.loads(path.read_bytes())


def write(path, data):
    scratch = path.with_suffix(".tmp")
    scratch.write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")) + "\n")
    scratch.replace(path)


def digest(path):
    with path.open("rb") as handle:
        return hashlib.file_digest(handle, "sha256").hexdigest()


def frozen_inputs():
    stimuli = HERE / "stimuli"
    nouns_path = stimuli / "main_nouns_v1.csv"
    translations = stimuli / "main_translations_v1.csv"
    genders_path = stimuli / "main_writer_v1.csv"
    config_paths = {k: HERE / f"configs/main_{k}_v1.json" for k in EXPECTED}
    configs = {k: read(path) for k, path in config_paths.items()}
    nouns = load_nouns(nouns_path)
    for cfg in configs.values():
        check_reserved(nouns, cfg["name"])
    genders = {}
    for row in csv.DictReader(genders_path.read_text().splitlines()):
        if row["gender"]:
            genders.setdefault(row["en"], {})[row["lang"]] = row["gender"]

    prompts = {
        "writer": build_writer_main(
            configs["writer"], nouns, load_translations(translations), LANG_NAMES, genders
        ),
        "character": [
            p
            for p in build_character_main(configs["character"], nouns)
            if p["arm"] != EXCLUDED_PHRASE
        ],
    }
    source_paths = [
        nouns_path,
        translations,
        genders_path,
        stimuli / "main_character_v1.csv",
        stimuli / "reserved_nouns.csv",
        *config_paths.values(),
        HERE / configs["character"]["modifier_list"],
        HERE / configs["character"]["wug_list"],
        HERE / "gen.py",
        HERE / "main_prompts.py",
        HERE / "code_outputs.py",
        HERE / "analysis_main.py",
        HERE / "scripts/build_main_stimuli.py",
        *(
            HERE / "scripts" / name
            for name in (
                "analyze_gptoss_replication.py",
                "run_confirmatory.py",
                "run_q1_logistic.py",
                "run_exploratory.py",
                "run_article_comparison.py",
            )
        ),
        Path(__file__).resolve(),
    ]
    return prompts, configs, {str(p.relative_to(HERE)): digest(p) for p in source_paths}


def requests_for(kind, prompts, cfg, sampling):
    for i, prompt in enumerate(prompts):
        draws = cfg["plain_samples"] if prompt["arm"] == "plain_aan" else cfg["samples_per_cell"]
        for sample in range(draws):
            yield {
                "custom_id": f"{kind}-{i:05d}-{sample:02d}",
                "body": {
                    "messages": [{"role": "user", "content": prompt["prompt"]}],
                    **sampling,
                    "seed": sample,
                },
            }


def payload(requests):
    return {
        "endpoint": "/v1/chat/completions",
        "model": MODEL,
        "provider": {"only": [PROVIDER], "allow_fallbacks": False},
        "completion_window": "24h",
        "requests": requests,
    }


def prepare(directory, shard_size):
    manifest_path = directory / "manifest.json"
    if manifest_path.exists():
        manifest = read(manifest_path)
        verify_inputs(directory, manifest)
        return manifest

    prompts, configs, hashes = frozen_inputs()
    sampling = {k: v for k, v in configs["writer"]["sampling"]["gptoss"].items() if k != "_source"}
    sampling["reasoning"] = {"effort": "medium"}
    streams = {}
    start = []
    for kind, items in prompts.items():
        check_ids = set()
        for frame in ("writer", "consider"):
            indices = [i for i, item in enumerate(items) if item["frame"] == frame]
            check_ids.update(f"{kind}-{indices[k * len(indices) // 20]:05d}-00" for k in range(20))
        stream = requests_for(kind, items, configs[kind], sampling)
        remaining = []
        # Keep the batch check spread across nouns and both frames, using planned draws.
        for request in stream:
            if request["custom_id"] in check_ids:
                start.append(request)
            else:
                remaining.append(request)
        streams[kind] = iter(remaining)
    shards = []
    counts = Counter()

    def add(name, requests):
        counts.update(r["custom_id"].split("-", 1)[0] for r in requests)
        path = directory / f"{name}.json"
        write(path, payload(requests))
        shards.append({"name": name, "count": len(requests), "sha256": digest(path)})

    add("check", start)
    for kind, stream in streams.items():
        index = 0
        while requests := list(islice(stream, shard_size)):
            add(f"{kind}-{index:03d}", requests)
            index += 1

    if dict(counts) != EXPECTED:
        raise ValueError(f"Frozen design counts changed: {counts}")
    prompts_path = directory / "prompts.json"
    write(prompts_path, prompts)
    manifest = {
        "model": MODEL,
        "route": ROUTE,
        "sampling": sampling,
        "counts": dict(counts),
        "git_commit": git_commit(),
        "input_hashes": hashes,
        "prompts_sha256": digest(prompts_path),
        "shards": shards,
    }
    write(manifest_path, manifest)
    return manifest


def verify_inputs(directory, manifest):
    if manifest["model"] != MODEL or manifest["route"] != ROUTE:
        raise ValueError("Model or serving route differs from the manifest")
    if digest(directory / "prompts.json") != manifest["prompts_sha256"]:
        raise ValueError("Prompt metadata differs from the manifest")
    for shard in manifest["shards"]:
        if digest(directory / f"{shard['name']}.json") != shard["sha256"]:
            raise ValueError(f"Changed payload: {shard['name']}")


def api(path, key=None, body=None):
    headers = {"Content-Type": "application/json"}
    if key:
        headers["Authorization"] = f"Bearer {key}"
    request = urllib.request.Request(API + path, data=body, headers=headers)
    with urllib.request.urlopen(request, timeout=90) as response:
        return json.load(response)


def check_route():
    data = api(f"/models/{MODEL}:batch/endpoints")["data"]
    routes = [
        e for e in data["endpoints"] if (e.get("tag") or "").lower().split("/")[0] == PROVIDER
    ]
    if [e["tag"] for e in routes] != [ROUTE]:
        raise ValueError(f"Expected {ROUTE} as the only {PROVIDER} batch route")
    required = {"temperature", "top_p", "seed", "max_tokens", "reasoning"}
    if not required <= set(routes[0]["supported_parameters"]):
        raise ValueError(f"Batch route no longer lists required parameters: {required}")
    print(f"Published {ROUTE} prices per token: {routes[0]['pricing']}", flush=True)


def check_provider(record, required=False):
    provider = (record.get("provider") or "").lower()
    if (provider or required) and provider not in {PROVIDER, ROUTE}:
        raise ValueError(f"Unexpected serving provider: {record.get('provider')!r}")


def submit(path, submission, key):
    if path.exists():
        receipt = read(path)
        if "id" not in receipt:
            raise ValueError(f"Uncertain submission for {path.name}. Reconcile with Batch logs.")
        check_provider(receipt)
        return receipt

    write(path, {"state": "submitting", "submitted_at": time.time()})
    try:
        receipt = api("/batches", key, submission)
    except urllib.error.HTTPError as err:
        detail = err.read().decode(errors="replace")
        if err.code in {400, 401, 402, 403, 404, 413, 422, 429}:
            path.unlink()  # The API explicitly rejected admission.
        if err.code == 429:
            print(f"Admission rate limited for {path.stem}; waiting", flush=True)
            return None
        raise ValueError(f"Batch submission HTTP {err.code}: {detail}") from err
    if not receipt.get("id"):
        raise ValueError(f"Missing receipt ID for {path.name}. Reconcile with Batch logs.")
    receipt["submitted_at"] = time.time()
    write(path, receipt)
    check_provider(receipt)
    print(f"{path.stem}: {receipt['id']}", flush=True)
    return receipt


def fetch(receipt, key):
    """Return complete results, or None while the batch is running or the API is busy."""
    batch_id = receipt["id"]
    path = f"/batches/{urllib.parse.quote(batch_id, safe='')}"
    query = {"limit": 500}
    records = {}
    seen_cursors = set()
    try:
        while True:
            page = api(f"{path}/results?{urllib.parse.urlencode(query)}", key)
            for record in page["data"]:
                custom_id = record["custom_id"]
                if custom_id in records:
                    raise ValueError(f"Duplicate result {batch_id} {custom_id}")
                records[custom_id] = record
            if not page["has_more"]:
                break
            cursor = page["next_cursor"]
            if not cursor or cursor in seen_cursors:
                raise ValueError(f"Invalid pagination cursor for {batch_id}")
            seen_cursors.add(cursor)
            query["cursor"] = cursor
        if not records or not receipt.get("provider"):
            meta = api(path, key)
            check_provider(meta, required=True)
            if meta["status"] != "completed" and not records:
                raise ValueError(f"{batch_id} ended as {meta['status']}: {meta.get('error')}")
    except urllib.error.HTTPError as err:
        if err.code == 409 and time.time() - receipt["submitted_at"] < 48 * 3600:
            return None
        if err.code == 404 and time.time() - receipt["submitted_at"] < 120:
            return None
        if err.code == 429 or err.code >= 500:
            return None
        detail = err.read().decode(errors="replace")
        raise ValueError(f"Results for {batch_id} HTTP {err.code}: {detail}") from err
    return records


def completion(record):
    response = (record or {}).get("response") or {}
    body = response.get("body") or {}
    if response.get("status_code") == 200 and not record.get("error") and body.get("choices"):
        check_provider(body)
        return body
    return None


def process_shard(directory, shard, key):
    name = shard["name"]
    output = directory / f"{name}.results.json"
    if output.exists():
        return True
    original = read(directory / f"{name}.json")
    requests = original["requests"]

    accepted = {}
    batch_ids = []
    for suffix in ("", ".retry"):
        if not requests:
            break
        path = directory / f"{name}{suffix}.receipt.json"
        receipt = submit(path, json.dumps(payload(requests), ensure_ascii=False).encode(), key)
        if receipt is None:
            return False
        batch_ids.append(receipt["id"])
        cached = directory / f"{name}{suffix}.page-results.json"
        if cached.exists():
            records = read(cached)
        else:
            records = fetch(receipt, key)
            if records is None:
                return False
            write(cached, records)
        ids = {r["custom_id"] for r in requests}
        if not records.keys() <= ids:
            raise ValueError(f"Unknown request IDs in {receipt['id']}")
        for custom_id, record in records.items():
            if body := completion(record):
                accepted[custom_id] = {"batch_id": receipt["id"], "body": body}
        requests = [r for r in requests if r["custom_id"] not in accepted]

    write(output, {"batch_ids": batch_ids, "accepted": accepted})
    print(f"{name}: {len(accepted)}/{shard['count']} collected", flush=True)
    return True


def assemble(directory, manifest):
    prompts = read(directory / "prompts.json")
    files = {kind: directory / f"{kind}.jsonl" for kind in EXPECTED}
    temporary = {kind: path.with_suffix(".tmp") for kind, path in files.items()}
    counts = Counter()
    errors = Counter()
    with temporary["writer"].open("w") as writer, temporary["character"].open("w") as character:
        handles = {"writer": writer, "character": character}
        for shard in manifest["shards"]:
            name = shard["name"]
            collected = read(directory / f"{name}.results.json")
            requests = read(directory / f"{name}.json")["requests"]
            for request in requests:
                custom_id = request["custom_id"]
                kind, prompt_i, sample = custom_id.split("-")
                slot = collected["accepted"].get(custom_id, {})
                body = slot.get("body", {})
                choice = body.get("choices", [{}])[0]
                message = choice.get("message") or {}
                raw = message.get("content") or ""
                think, answer, closed = split_think(raw)
                reasoning = message.get("reasoning")
                usage = body.get("usage") or {}
                if not body:
                    errors[kind] += 1
                counts[kind] += 1
                row = {
                    **prompts[kind][int(prompt_i)],
                    "custom_id": custom_id,
                    "openrouter_batch_id": slot.get("batch_id"),
                    "model": MODEL,
                    "backend": "openrouter_batch",
                    "provider": ROUTE,
                    "thinking": True,
                    "sampling": manifest["sampling"],
                    "sample": int(sample),
                    "seed": request["body"]["seed"],
                    "git_commit": manifest["git_commit"],
                    "raw": raw,
                    "answer": answer,
                    "think": think or reasoning,
                    "think_closed": closed,
                    "reasoning": reasoning,
                    "finish_reason": choice.get("finish_reason") if body else "error",
                    "n_tokens": usage.get("completion_tokens", 0),
                    "usage": usage,
                }
                # The frozen coder uses splitlines(), which also splits on Unicode separators.
                handles[kind].write(json.dumps(row, ensure_ascii=True) + "\n")
    if dict(counts) != manifest["counts"]:
        raise ValueError(f"Unexpected output counts: {counts}")
    for kind, path in files.items():
        temporary[kind].replace(path)
    write(
        directory / "collection.json",
        {
            "requested": dict(counts),
            "unresolved": {kind: errors[kind] for kind in counts},
            "sha256": {kind: digest(path) for kind, path in files.items()},
        },
    )
    print(f"Raw output assembled in {directory}; unresolved slots: {dict(errors)}")


def adopt(directory, manifest, name, batch_id):
    names = {s["name"] for s in manifest["shards"]}
    if name.removesuffix(".retry") not in names:
        raise ValueError(f"Unknown shard {name}")
    path = directory / f"{name}.receipt.json"
    old = read(path)
    if old.get("state") != "submitting":
        raise ValueError(f"{name} already has a receipt")
    batch_path = urllib.parse.quote(batch_id, safe="")
    receipt = api(f"/batches/{batch_path}", or_key())
    check_provider(receipt, required=True)
    if receipt["model"] not in {MODEL, f"{MODEL}:batch"}:
        raise ValueError(f"Unexpected model on {batch_id}: {receipt['model']}")
    receipt["submitted_at"] = old["submitted_at"]
    write(path, receipt)
    print(f"{name}: adopted {batch_id}")


def run(directory, manifest, concurrent, limit):
    verify_inputs(directory, manifest)
    shards = manifest["shards"][:limit]
    if any(not (directory / f"{s['name']}.results.json").exists() for s in shards):
        key = or_key()
        check_route()
        while pending := [
            s for s in shards if not (directory / f"{s['name']}.results.json").exists()
        ]:
            # Validate the mixed first shard before admitting the rest.
            wave = pending[:1] if pending[0]["name"] == "check" else pending[:concurrent]
            for shard in wave:
                process_shard(directory, shard, key)
            if any(not (directory / f"{s['name']}.results.json").exists() for s in wave):
                time.sleep(POLL_SECONDS)
    if len(shards) == len(manifest["shards"]):
        assemble(directory, manifest)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run-dir", type=Path, default=DEFAULT_DIR)
    sub = parser.add_subparsers(dest="command", required=True)
    prep = sub.add_parser("prepare", help="Freeze and validate payloads locally")
    prep.add_argument("--shard-size", type=int, default=2000, choices=range(1, 2001), metavar="N")
    paid = sub.add_parser("run", help="Submit and collect paid batches, resuming saved receipts")
    paid.add_argument("--concurrent", type=int, default=4, choices=range(1, 9))
    paid.add_argument("--shards", type=int, metavar="N", help="Only process the first N shards")
    sub.add_parser("status", help="Report progress from local receipts")
    recovery = sub.add_parser("adopt", help="Save a batch ID recovered from OpenRouter logs")
    recovery.add_argument("shard")
    recovery.add_argument("batch_id")
    args = parser.parse_args()
    directory = args.run_dir
    if args.command == "prepare":
        directory.mkdir(parents=True, exist_ok=True)
    if not directory.is_dir():
        parser.error("Run prepare first")
    if getattr(args, "shards", 1) is not None and getattr(args, "shards", 1) < 1:
        parser.error("--shards must be positive")
    with (directory / ".lock").open("a") as lock:
        if args.command != "status":
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        if args.command == "prepare":
            manifest = prepare(directory, args.shard_size)
            print(f"{manifest['counts']} in {len(manifest['shards'])} shards at {directory}")
        else:
            manifest = read(directory / "manifest.json")
            if args.command == "run":
                run(directory, manifest, args.concurrent, args.shards)
            elif args.command == "adopt":
                adopt(directory, manifest, args.shard, args.batch_id)
            else:
                for shard in manifest["shards"]:
                    name = shard["name"]
                    result = directory / f"{name}.results.json"
                    receipt = directory / f"{name}.receipt.json"
                    if result.exists():
                        count = len(read(result)["accepted"])
                        state = f"{count}/{shard['count']} collected"
                    elif receipt.exists():
                        state = read(receipt).get("id", "uncertain submission")
                    else:
                        state = "prepared"
                    print(f"{name}: {state}")


if __name__ == "__main__":
    main()
