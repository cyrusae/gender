#!/usr/bin/env python3
"""Fetch a BibTeX record for every coded citing work from the registering source:
ACL Anthology (.bib), else the DOI registrar via doi.org content negotiation
(Crossref / DataCite), else the arXiv API. Resumable: one file per work in raw/bib/.
Usage: python3 -I scripts/fetch_bib.py
"""
import csv
import os
import re
import subprocess
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "raw", "bib")
UA = "citation-audit-script/1.0"


def curl(url, accept=None):
    cmd = ["curl", "-sL", "--max-time", "40", "-A", UA]
    if accept:
        cmd += ["-H", "Accept: " + accept]
    try:
        return subprocess.run(cmd + [url], capture_output=True, timeout=60).stdout.decode("utf-8", "replace")
    except Exception:
        return ""


def arxiv_bib(aid, wid):
    x = curl("http://export.arxiv.org/api/query?id_list=" + aid)
    m = re.search(r"<entry>(.*?)</entry>", x, re.S)
    if not m:
        return ""
    e = m.group(1)
    title = re.sub(r"\s+", " ", re.search(r"<title>(.*?)</title>", e, re.S).group(1)).strip()
    authors = " and ".join(re.sub(r"\s+", " ", a).strip() for a in re.findall(r"<name>(.*?)</name>", e, re.S))
    year = re.search(r"<published>(\d{4})", e).group(1)
    return f"@misc{{{wid}_arxiv,\n  title = {{{title}}},\n  author = {{{authors}}},\n  year = {{{year}}},\n  eprint = {{{aid}}},\n  archivePrefix = {{arXiv}},\n  url = {{https://arxiv.org/abs/{aid}}}\n}}\n"


def main():
    os.makedirs(OUT, exist_ok=True)
    cand = {r["work_id"]: r for r in csv.DictReader(open(os.path.join(ROOT, "raw", "merged_candidates.csv")))}
    work = [r for r in csv.DictReader(open(os.path.join(ROOT, "raw", "worklist.csv"))) if r["in_scope"] == "yes" and r["access"] != "no_access"]
    log = []
    for w in work:
        wid = w["work_id"]
        dst = os.path.join(OUT, wid + ".bib")
        if os.path.exists(dst) and os.path.getsize(dst) > 20:
            continue
        c = cand[wid]
        bib, src = "", ""
        if c.get("acl"):
            t = curl(f"https://aclanthology.org/{c['acl']}.bib")
            if t.lstrip().startswith("@"):
                bib, src = t, "ACL Anthology"
        if not bib and c.get("doi"):
            t = curl("https://doi.org/" + c["doi"], "application/x-bibtex")
            if t.lstrip().startswith("@"):
                bib, src = t, "DOI registrar (doi.org content negotiation)"
        if not bib and c.get("arxiv"):
            t = arxiv_bib(c["arxiv"], wid)
            if t:
                bib, src = t, "arXiv API"
        if bib:
            open(dst, "w").write(f"% {wid} | source: {src} | fetched 2026-12-21\n" + bib.strip() + "\n")
        log.append((wid, src or "NONE"))
        print(wid, src or "NONE", flush=True)
        time.sleep(1.5)


if __name__ == "__main__":
    main()
