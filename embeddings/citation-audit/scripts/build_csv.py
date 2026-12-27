#!/usr/bin/env python3
"""Build citing-works.csv: one row per work, both coders side by side.
Usage: python3 -I scripts/build_csv.py
"""
import csv
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CODES = ["mention", "finding", "metric", "lists", "mitigation", "method", "critique", "false_hit"]
TARGET_AUTHORS = ["pei zhou", "weijia shi", "jieyu zhao", "kuan-hao huang", "muhao chen", "ryan cotterell", "kai-wei chang"]
# self-citations the coders identified from the file itself (candidate author lists are truncated)
SELF_EXTRA = {"W074": "research statement by Muhao Chen", "W043": "Pei Zhou is an author"}


def rd(name):
    return list(csv.DictReader(open(os.path.join(ROOT, name))))


def load(sub, wid):
    p = os.path.join(ROOT, "coding", sub, wid + ".json")
    return json.load(open(p)) if os.path.exists(p) else None


def summary(j):
    if not j:
        return ""
    out = []
    for c in CODES:
        n = sum(1 for e in j["codes"] if e.get("code") == c)
        if n:
            out.append(c if n == 1 else f"{c} x{n}")
    return "; ".join(out)


def detail(j):
    """Every non-mention entry in full; mentions as first passage plus a count (ruling 5)."""
    if not j:
        return ""
    lines, mentions = [], [e for e in j["codes"] if e.get("code") == "mention"]
    for e in j["codes"]:
        if e.get("code") == "mention":
            continue
        s = f"[{e.get('code')}] p.{e.get('page', '')}, {e.get('section', '')}: \"{e.get('passage', '')}\""
        if e.get("passage_translation"):
            s += f" [EN: {e['passage_translation']}]"
        if e.get("appendix_a_claim"):
            s += f" | App. A claim: {e['appendix_a_claim']}"
        if e.get("appendix_b_issue"):
            s += f" | App. B issue: {e['appendix_b_issue']}"
        if e.get("depends") and e.get("depends") != "n/a":
            s += f" | depends: {e['depends']} ({e.get('depends_reason', '')})"
        lines.append(s)
    if mentions:
        e = mentions[0]
        s = f"[mention] p.{e.get('page', '')}, {e.get('section', '')}: \"{e.get('passage', '')}\""
        if e.get("passage_translation"):
            s += f" [EN: {e['passage_translation']}]"
        if len(mentions) > 1:
            s += f" (+{len(mentions) - 1} more mention passages, pp. {', '.join(str(m.get('page', '')) for m in mentions[1:])}; all in the JSON)"
        lines.append(s)
    return "\n".join(lines)


def flags(j, key):
    if not j:
        return ""
    vals = []
    for e in j["codes"]:
        if e.get("code") in ("finding", "metric", "lists", "mitigation", "method") and e.get(key):
            vals.append(f"{e['code']}: {e[key]}")
    return "; ".join(dict.fromkeys(vals))


ORDER = ["mention", "finding", "metric", "lists", "mitigation", "method", "critique", "false_hit"]
THIRD_NONBLIND = {"W052": ["mention", "critique"]}


def main():
    cand = {r["work_id"]: r for r in rd("raw/merged_candidates.csv")}
    access = {r["work_id"]: r for r in rd("raw/access.csv")}
    work = rd("raw/worklist.csv")
    runlog = {(r["work_id"], r["coder"]): r["model"] for r in rd("coding/run-log.csv")}
    rows = []
    ids = [w["work_id"] for w in work]
    extra = sorted(f[:-5] for f in os.listdir(os.path.join(ROOT, "coding", "coderA")) if f.endswith("e.json"))
    wl = {w["work_id"]: w for w in work}
    for wid in sorted(ids + extra):
        base = wid.rstrip("e")
        c, w, a = cand.get(base, {}), wl.get(base, {}), access.get(base, {})
        A, B, P = load("coderA", wid), load("coderB", wid), load("pilot", wid)
        sa = {e["code"] for e in A["codes"]} if A else set()
        sb = {e["code"] for e in B["codes"]} if B else set()
        # Third read (Cyrus's ruling of 2026-12-26: majority of three where the two coders differ).
        # coderC = blind third coding; THIRD_NONBLIND = a later reader who had seen both coders' codes.
        C = load("coderC", wid) if os.path.exists(os.path.join(ROOT, "coding", "coderC", wid + ".json")) else None
        sc = {e["code"] for e in C["codes"]} if C else (set(THIRD_NONBLIND[wid]) if wid in THIRD_NONBLIND else None)
        third = (summary(C) if C else ("; ".join(sorted(sc)) + " (non-blind linear read, coding/longread/)" if sc else ""))
        if A and B:
            maj = sa if sa == sb else ({c for c in sa | sb | sc if (c in sa) + (c in sb) + (c in sc) >= 2} if sc is not None else None)
            majority = "; ".join(c for c in ORDER if c in maj) if maj is not None else "unresolved (no third read)"
        else:
            majority = ""
        authors = c.get("authors", "")
        selfc = "; ".join(n for n in TARGET_AUTHORS if n in authors.lower())
        if base in SELF_EXTRA:
            selfc = (selfc + "; " if selfc else "") + SELF_EXTRA[base]
        if wid != base:
            status = "earlier version coded as a supplement (latest version does not cite the paper)"
        elif w.get("in_scope") != "yes":
            status = "excluded: " + w.get("disposition", "")
        elif w.get("access") == "no_access":
            status = "no_access"
        else:
            status = "coded"
        rows.append({
            "work_id": wid, "title": c.get("title", ""), "authors": authors, "year": c.get("year", ""),
            "venue": c.get("venue", ""), "type": c.get("type", ""), "language": (A or {}).get("language", c.get("lang", "")),
            "doi": c.get("doi", ""), "arxiv": c.get("arxiv", ""), "found_in": c.get("sources", ""),
            "status": status, "access": w.get("access", ""), "access_source": a.get("source_url", ""),
            "version_coded": (A or {}).get("version_coded", ""),
            "shares_author_with_target": selfc,
            "pilot_work": w.get("pilot", "") if wid == base else "",
            "coderA_model": runlog.get((wid, "A"), ""), "coderB_model": runlog.get((wid, "B"), ""),
            "codes_coderA": summary(A), "codes_coderB": summary(B),
            "coders_same_code_set": ("yes" if sa == sb else "NO") if A and B else "",
            "codes_third_read": third, "codes_majority": majority,
            "codes_pilot": summary(P),
            "appendix_b_issues_coderA": flags(A, "appendix_b_issue"), "appendix_b_issues_coderB": flags(B, "appendix_b_issue"),
            "depends_coderA": flags(A, "depends"), "depends_coderB": flags(B, "depends"),
            "reference_entry": (A or B or {}).get("reference_entry", ""),
            "passages_coderA": detail(A), "passages_coderB": detail(B),
            "notes_coderA": (A or {}).get("notes", ""), "notes_coderB": (B or {}).get("notes", ""),
            "file_problem": "; ".join(x for x in [(A or {}).get("file_problem", ""), (B or {}).get("file_problem", "")] if x),
        })
    with open(os.path.join(ROOT, "citing-works.csv"), "w", newline="") as f:
        wr = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        wr.writeheader()
        wr.writerows(rows)
    from collections import Counter
    print(len(rows), "rows;", Counter(r["status"].split(":")[0] for r in rows))


if __name__ == "__main__":
    main()
