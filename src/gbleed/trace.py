"""Check the numbers printed in a write-up against the result files they came from.

`docs/writeups/trace/numbers.toml` lists sentences (or table rows) with a blank for each number:

    [[row]]
    doc = "supplement"
    quote = "| Qwen3-8B | pod | {}/{}/{} | {}/{} |"
    file = "results/phase3/Qwen__Qwen3-8B-Base/summary.json"
    values = ["n::strat3::m", ...]          # one lookup per blank

`{}` is a number and `{w}` a word or short phrase. The blank is filled from the document as it
stands, so editing the prose changes what is checked, not the list. A quote must occur once.

Lookups (`path > ` in front overrides the row's `file`):
    a::b::c                       JSON key path; ` else 0` gives a value for a missing key
    col | k=v, a>b, |c|<=1        CSV: the value shared by every matching row
    count | ..., min col | ..., max col | ...    CSV: over the matching rows
    <lookup> ? yes : no           words for true/false; `= x` or `~ x` (contains) before the ? tests

It checks numbers, not whether the sentence around them is fair, and it can't tell that a lookup
points at the wrong file.
"""

from __future__ import annotations

import csv
import json
import re
import tomllib
from dataclasses import dataclass
from functools import cache
from pathlib import Path

LIST = Path("docs/writeups/trace/numbers.toml")
REPORT = Path("docs/writeups/trace/report.csv")
NUM = r"[+\-−]?\d[\d,]*(?:\.\d+)?"
WORD = r"[A-Za-z][A-Za-z0-9 \-]*?"
OPS = {
    "<=": lambda a, b: a <= b,
    ">=": lambda a, b: a >= b,
    "<": lambda a, b: a < b,
    ">": lambda a, b: a > b,
}


@dataclass
class Check:
    doc: str
    line: int
    printed: str
    found: str
    status: str  # match, MISMATCH, QUOTE NOT FOUND, QUOTE REPEATED, NOT CHECKED, UNTRACED
    source: str


class LookupFailed(Exception):
    pass


@cache
def _json(path: str) -> dict:
    return json.loads(Path(path).read_text())


@cache
def _csv(path: str) -> list[dict]:
    with open(path, newline="") as f:
        return list(csv.DictReader(f))


def _cell(row: dict, name: str) -> str:
    if name not in row:
        raise LookupFailed(f"no column {name!r}")
    return row[name]


def _keeps(row: dict, cond: str) -> bool:
    """One filter condition: k=v (text), or a numeric comparison with a number or a column."""
    m = re.fullmatch(r"(\|?)([^|<>=]+)(\|?)\s*(<=|>=|<|>|=)\s*(.+)", cond.strip())
    if not m:
        raise LookupFailed(f"can't read condition {cond!r}")
    bar, left, _, op, right = (g.strip() for g in m.groups())
    if op == "=":
        return _cell(row, left) == right
    if _cell(row, left) == "":
        return False
    a = float(row[left])
    b = float(right) if re.fullmatch(r"[-\d.]+", right) else float(_cell(row, right))
    return OPS[op](abs(a) if bar else a, b)


def _from_csv(path: str, expr: str):
    what, _, where = expr.partition(" | ")
    rows = [r for r in _csv(path) if all(_keeps(r, c) for c in where.split(", ") if c)]
    if what == "count":
        if not _csv(path):
            raise LookupFailed("empty file")
        return len(rows)
    if not rows:
        raise LookupFailed("no matching rows")
    if m := re.fullmatch(r"(min|max) (.+)", what):
        return (min if m[1] == "min" else max)(float(_cell(r, m[2])) for r in rows)
    values = {_cell(r, what) for r in rows}
    if len(values) > 1:
        raise LookupFailed(f"{len(rows)} rows disagree on {what}")
    return values.pop()


def _from_json(path: str, expr: str):
    expr, _, default = expr.partition(" else ")
    here = _json(path)
    for key in expr.split("::"):
        if isinstance(here, list) and key.isdigit() and int(key) < len(here):
            here = here[int(key)]
        elif isinstance(here, dict) and key in here:
            here = here[key]
        elif default:
            return default
        else:
            raise LookupFailed(f"no key {key!r}")
    return here


def lookup(spec: str, file: str | None = None):
    """The value a lookup points at (see the module docstring)."""
    spec, _, words = spec.partition(" ? ")
    head = re.match(r"(\S+\.(?:json|csv)) > ", spec)
    if head:
        file, spec = head[1], spec[head.end() :]
    if not file:
        raise LookupFailed("no file given")
    test = None
    if words and (m := re.fullmatch(r"(.+?) ([=~]) (.+)", spec)):
        spec, *test = m.groups()
    if not Path(file).exists():
        raise LookupFailed(f"missing file {file}")
    value = (_from_json if file.endswith(".json") else _from_csv)(file, spec)
    if not words:
        return value
    if test:
        yes = str(value) == test[1] if test[0] == "=" else test[1] in str(value)
    elif str(value) in ("True", "False"):
        yes = str(value) == "True"
    else:
        raise LookupFailed(f"{value!r} is not true/false")
    return words.split(" : ")[0 if yes else 1].strip()


def agrees(printed: str, value) -> bool:
    """Is `value` the printed number, to the precision printed? Words must be the same words."""
    if not re.fullmatch(NUM, printed):
        return printed.strip().casefold() == str(value).strip().casefold()
    text = printed.replace("−", "-").replace(",", "")
    decimals = len(text.partition(".")[2])
    try:
        value = float(value)
    except (TypeError, ValueError):
        return False
    return abs(float(text) - value) <= 0.5 * 10**-decimals + 1e-9


def _pattern(quote: str) -> re.Pattern:
    out = []
    for part in re.split(r"(\{w?\}|\s+)", quote.strip()):
        if part in ("{}", "{w}"):
            out.append(f"({NUM if part == '{}' else WORD})")
        else:
            out.append(r"\s+" if part.isspace() else re.escape(part))
    return re.compile("".join(out))


def _shown(value) -> str:
    try:
        return f"{float(value):.6g}"
    except (TypeError, ValueError):
        return str(value)


def check_row(row: dict, text: str) -> tuple[list[Check], list[tuple[int, int]]]:
    """Checks for one listed quote, and the character spans of the numbers it accounts for."""
    doc, quote, values = row["doc"], row["quote"], row["values"]
    if len(re.findall(r"\{w?\}", quote)) != len(values):
        raise ValueError(f"blanks and values differ in number: {quote}")
    hits = list(_pattern(quote).finditer(text))
    if len(hits) != 1:
        status = "QUOTE REPEATED" if hits else "QUOTE NOT FOUND"
        return [Check(doc, 0, quote, f"{len(hits)} places", status, row.get("file", ""))], []
    hit, checks = hits[0], []
    for i, spec in enumerate(values, 1):
        printed, line = hit[i], text.count("\n", 0, hit.start(i)) + 1
        source = spec if " > " in spec.partition(" | ")[0] else f"{row.get('file')} > {spec}"
        try:
            value = lookup(spec, row.get("file"))
            status = "match" if agrees(printed, value) else "MISMATCH"
            checks.append(Check(doc, line, printed, _shown(value), status, source))
        except LookupFailed as e:
            checks.append(Check(doc, line, printed, str(e), "NOT CHECKED", source))
    return checks, [hit.span(i) for i in range(1, len(values) + 1)]


def uncovered(text: str, spans: list, skip: list[str]) -> tuple[list[tuple[int, str]], list[str]]:
    """(line, number) for each number no row accounts for, and the strings the rules skipped."""
    skipped = []
    taken = list(spans)
    for rule in skip:
        for m in re.finditer(rule, text):
            taken.append(m.span())
            if re.search(r"\d", m[0]):
                skipped.append(m[0])
    left = [
        (text.count("\n", 0, m.start()) + 1, m[0])
        for m in re.finditer(NUM, text)
        if not any(a < m.end() and m.start() < b for a, b in taken)
    ]
    return left, skipped


def run(only: str | None = None, list_path: Path = LIST) -> tuple[list[Check], dict]:
    spec = tomllib.loads(Path(list_path).read_text())
    checks, info = [], {}
    names = {d["name"] for d in spec["doc"]}
    if unknown := {r["doc"] for r in spec["row"]} - names:
        raise ValueError(f"rows for undeclared documents: {sorted(unknown)}")
    if only and only not in names:
        raise ValueError(f"no document {only!r}; have {sorted(names)}")
    for doc in spec["doc"]:
        if only and doc["name"] != only:
            continue
        text, spans = Path(doc["path"]).read_text(), []
        for row in (r for r in spec["row"] if r["doc"] == doc["name"]):
            got, used = check_row(row, text)
            checks += got
            spans += used
        left, skipped = uncovered(text, spans, spec["skip"] + doc.get("skip", []))
        if doc["complete"]:  # every number must be listed or skipped by a rule
            checks += [Check(doc["name"], ln, n, "", "UNTRACED", "") for ln, n in left]
        info[doc["name"]] = {
            "complete": doc["complete"], "untraced": len(left), "skipped": sorted(set(skipped)),
        }  # fmt: skip
    return checks, info


def main(only: str | None = None) -> int:
    """Print a summary, write the full table, and return 1 if anything needs attention."""
    checks, info = run(only)
    with REPORT.open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["doc", "line", "printed", "found", "status", "source"])
        w.writerows([c.doc, c.line, c.printed, c.found, c.status, c.source] for c in checks)
    bad = [c for c in checks if c.status != "match"]
    for name, d in info.items():
        mine = [c for c in checks if c.doc == name]
        ok = sum(c.status == "match" for c in mine)
        rest = "all numbers covered" if not d["untraced"] else f"{d['untraced']} numbers not listed"
        print(f"{name}: {ok} match, {len(mine) - ok} to look at; {rest}")
        print(f"  skipped by rule: {', '.join(d['skipped'][:12])}{' …' * (len(d['skipped']) > 12)}")
    for c in bad[:25]:
        print(
            f"  {c.status}  {c.doc}:{c.line}  paper {c.printed!r}, file {c.found!r}  [{c.source}]"
        )
    if len(bad) > 25:
        print(f"  … and {len(bad) - 25} more")
    print(f"full table: {REPORT}")
    return int(bool(bad))
