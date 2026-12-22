#!/usr/bin/env python3
"""Per-code agreement between coderA and coderB, and the disagreement list.

Usage: python3 -I scripts/agreement.py
Writes coding/agreement.md and coding/disagreements.csv.
Unit of agreement: for each work and each code, did the coder assign that code
at least once (yes/no)? Raw agreement and Cohen's kappa are computed per code
over works coded by both coders.
"""
import csv
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CODES = ["mention", "finding", "metric", "lists", "mitigation", "method", "critique", "false_hit"]


def load(sub):
    out = {}
    d = os.path.join(ROOT, "coding", sub)
    for f in sorted(os.listdir(d)):
        if f.endswith(".json"):
            try:
                j = json.load(open(os.path.join(d, f)))
            except Exception as e:  # unreadable output is reported, not hidden
                out[f[:-5]] = {"_error": str(e), "codes": []}
                continue
            out[f[:-5]] = j
    return out


def codeset(j):
    return {c.get("code", "").strip() for c in j.get("codes", [])}


def kappa(a, b):
    n = len(a)
    if n == 0:
        return None
    po = sum(x == y for x, y in zip(a, b)) / n
    pa, pb = sum(a) / n, sum(b) / n
    pe = pa * pb + (1 - pa) * (1 - pb)
    if pe == 1:
        return None  # undefined: no variation
    return (po - pe) / (1 - pe)


def main():
    A, B = load("coderA"), load("coderB")
    supp = sorted(w for w in set(A) & set(B) if w.endswith('e'))
    both = sorted(w for w in set(A) & set(B) if not w.endswith('e'))
    pilot = {r["work_id"] for r in csv.DictReader(open(os.path.join(ROOT, "raw", "worklist.csv"))) if r["pilot"] == "yes"}
    lines = ["# Agreement between coder A and coder B", "",
             f"Works coded by both: {len(both)}. Only A: {sorted(set(A) - set(B))}. Only B: {sorted(set(B) - set(A))}.", "",
             "Unit: per work, per code, assigned at least once (yes/no).", "",
             "| Code | A yes | B yes | Both yes | Raw agreement | Cohen's kappa |", "| --- | --- | --- | --- | --- | --- |"]
    dis = []
    for c in CODES:
        a = [c in codeset(A[w]) for w in both]
        b = [c in codeset(B[w]) for w in both]
        k = kappa(a, b)
        raw = sum(x == y for x, y in zip(a, b)) / len(both) if both else 0
        lines.append(f"| `{c}` | {sum(a)} | {sum(b)} | {sum(x and y for x, y in zip(a, b))} | {raw:.1%} | {'undefined' if k is None else f'{k:.2f}'} |")
        for w, x, y in zip(both, a, b):
            if x != y:
                who = "A" if x else "B"
                j = A[w] if x else B[w]
                for e in j["codes"]:
                    if e.get("code") == c:
                        dis.append({"work_id": w, "pilot": "yes" if w in pilot else "", "code": c, "assigned_by": who,
                                    "page": e.get("page", ""), "section": e.get("section", ""),
                                    "passage": e.get("passage", ""), "depends": e.get("depends", "")})
    exact = sum(codeset(A[w]) == codeset(B[w]) for w in both)
    lines += ["", f"Works where both coders assigned exactly the same set of codes: {exact} of {len(both)}.", ""]
    # depends agreement on codes both assigned
    dd = []
    for w in both:
        for c in ("finding", "metric", "lists", "mitigation", "method"):
            da = sorted({e.get("depends", "") for e in A[w]["codes"] if e.get("code") == c})
            db = sorted({e.get("depends", "") for e in B[w]["codes"] if e.get("code") == c})
            if da and db:
                dd.append((w, c, da, db))
    same = sum(x[2] == x[3] for x in dd)
    lines += [f"`depends` flag, where both coders gave the same code to a work: same value(s) in {same} of {len(dd)} work-code pairs.", ""]
    lines += [f"Supplementary earlier-version codings (not in the table above): {len(supp)}; same code set from both coders in {sum(codeset(A[w]) == codeset(B[w]) for w in supp)}.", ""]
    lines += ["Work-code pairs with different `depends` values:", ""]
    for w, c, da, db in dd:
        if da != db:
            lines.append(f"- {w} `{c}`: A {'/'.join(da)}; B {'/'.join(db)}")
    open(os.path.join(ROOT, "coding", "agreement.md"), "w").write("\n".join(lines) + "\n")
    with open(os.path.join(ROOT, "coding", "disagreements.csv"), "w", newline="") as f:
        wr = csv.DictWriter(f, fieldnames=["work_id", "pilot", "code", "assigned_by", "page", "section", "passage", "depends"])
        wr.writeheader()
        wr.writerows(dis)
    print("\n".join(lines[:16]))
    print(len(dis), "disagreement rows")


if __name__ == "__main__":
    main()
