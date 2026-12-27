# Amendments to CITATION-AUDIT.md (agreed with Cyrus, 2026-12-21)

- Draft repo is `../../zhou-replication` (read-only). Draft: `draft/Zhou-replication.md`.
- Google Scholar is skipped (no usable API). Sources: OpenAlex + Semantic Scholar only.
- Legitimate access = open-access copies, plus PDFs already in Cyrus's Zotero library. Anything else is `no_access`; flag it if it looks important enough for Cyrus to find a copy.
- The zero-point finding has no Appendix B row: label it `§3.1 zero point`.
- Job 2 covers eight findings: the six in the table plus B3 (an orthogonal alignment cannot change MWEAT, so De-Align = Original and Hybrid = Shift on Table 1's statistic) and B7 (the `a + b/2` centring bug in `doPCA` sets the size of Shift's reported effect).
- Extra code `method`: borrows the paper's approach (grammatical vs semantic gender direction, bilingual-embedding evaluation design) without using MWEAT, its lists, or its mitigations. Step 5 applies to `method` too.
- For `finding`, also record which Appendix A claim is repeated.
- Theses, surveys, books and non-English works are in scope. Non-English passages: quote the original, add an English translation in brackets.
- Where a work has several versions, code the published version if accessible, else the latest preprint; record which.
- Double coding: both coders' codes side by side, no adjudicated column; raw agreement and Cohen's kappa per code; pilot works recoded blind and flagged.
- Word-for-word check: exact match after normalising whitespace, line-break hyphenation and ligatures.
- Zotero is read-only for this run.
- `sources.bib` covers every work opened in either job.
- Order: collection, retrieval and Job 2 run while the pilot waits for Cyrus; only coding stops.

## 2026-12-21, during the blind coding run
- The first 23 codings (coder A: 12 works, coder B: 11 works; the largest files) were done by Fable 5.2 agents before the usage limit was reached. At Cyrus's request the remaining codings are done by Opus 5.6 agents, at most two at a time (coder A and coder B), spread over several usage windows. `coding/run-log.csv` records which model coded each work for each coder.
- Works whose text is over about 300 kB (theses, books, proceedings volumes) are searched in full and read in part, not read linearly; each such work's `notes` field names the sections read.
- Ruling from Cyrus after the run (2026-12-21): a work that lists the paper in its bibliography but never cites it in the text (W053, W114) is coded `mention` and flagged "BIBLIOGRAPHY ONLY" in its notes. Before the ruling, both coders had coded W114 `false_hit`, and W053 was `mention` (coder A) and `false_hit` (coder B); each JSON's notes record the coder's original code. Agreement figures in `SUMMARY.md` are reported both before and after the ruling.

## 2026-12-26, follow-up round (at Cyrus's request)
- Every work the novelty check had listed as not read, not opened or keyword-searched only is read by a fresh agent, at most two agents at a time, on Opus 5.6. Brief: `novelty/followup/BRIEF.md`. A work with no legal open copy is recorded as "not available" with what was tried, so it is not mistaken for a to-do item.
- The four long theses (W052, W100, W103, W140) are read page by page in 11 parts (`coding/longread/`, brief there). W097 is a proceedings volume; its one citing paper had already been read in full by both coders, so the volume was not reread.
- Ruling from Cyrus (2026-12-26): where the two coders' code sets differ and a third read exists, the majority of the three decides. Applied to W015, W052, W056, W061 and W096. Four third reads are blind codings by a fresh agent under `coding/BRIEF.md` (`coding/coderC/`, plus W057 as the other version of W056); W052's is the non-blind page-by-page read. Coder A's and coder B's files are unchanged; outcomes are in the `codes_third_read` and `codes_majority` columns of `citing-works.csv`. Differences in the `depends` flag were not put to a third read.
- Content printed as images or held in supplements (W064, W038) is checked on the rendered page and in the downloaded supplement.
- The canonical copy of the audit is this folder in the `gender` repository. PDFs and text extractions stay in `related-work-machine/paper-a/fulltext/`.
