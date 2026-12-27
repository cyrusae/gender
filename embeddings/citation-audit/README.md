# Citation audit of Zhou et al. 2019

A citation audit and novelty check of Zhou et al. (2019), "Examining Gender Bias in Languages with Grammatical Gender", run by Claude Code on 2026-12-21 and 22 for the related-work section of the replication paper, with a follow-up reading round on 2026-12-26. It was done in `related-work-machine/paper-a` and copied here on 2026-12-22; this copy is the live and canonical one. Nothing here has been entered into `docs/upstream-issues.md` or `docs/zhou-downstream-reuse.md` yet.

## Start here

| If you want | Read |
| --- | --- |
| What the audit found, the agreement figures and what could not be checked | `SUMMARY.md` |
| Where the Spanish attribute word list came from (Project Implicit, Zhou et al., Omrani Sabbaghi & Caliskan) | `WORD-LIST-PROVENANCE.md`, then `raw/project-implicit/README.md` for sources and dates |
| The open stress test of Omrani Sabbaghi & Caliskan (2022) | `TODO.md` |
| Each citing work's codes, passages and flags | `citing-works.csv` (one row per work); full detail in `coding/coderA/` and `coding/coderB/` |
| Earlier work bearing on each of the draft's findings | `novelty.md`; long write-ups in `novelty/` |
| Suggested changes to the draft's related-work section | `related-work-suggestion.md` (advisory) |
| A draft appendix on the citation coding, for the paper | `APPENDIX-DRAFT.md` |
| What the follow-up round of 2026-12-26 read and changed | `SUMMARY.md`, "Follow-up round"; notes in `novelty/followup/`, `coding/longread/`, `coding/coderC/` |

## For updating the upstream-issues and downstream-reuse lists

The findings most likely to need an entry:

1. **Spanish attribute list provenance** (`WORD-LIST-PROVENANCE.md`). *Tio* is in Project Implicit's own files; *femenina* is in Zhou et al.'s list and Omrani Sabbaghi & Caliskan's but in no Project Implicit file found; the latter's other five language lists follow Project Implicit. Bears on B8, B20, B21 and on the 2022 paper.
2. **Works that reuse the paper's instruments** (`SUMMARY.md`, "The 10 works most worth your own reading"; rows W119, W044, W014, W015, W071, W046, W134, W109, W051 in `citing-works.csv`). W119 reuses about 6,000 of the French nouns and an MWEAT-form metric; W044 reports MWEAT numbers with a formula that differs from the paper's. Two further reuses that are not in the citation indexes turned up in the follow-up round: Prokosch 2023 (a German bachelor thesis applying the paper's measures and Shift) and Morote Martínez et al. 2025 (Spanish; adapts the notebook code and word sets, with the centring line corrected).
3. **Estimator described two ways** (B9): W089 and W071 describe an SVC/SVM, W014 and W134 follow the paper's LDA description.
4. **Results repeated that the paper did not report or did not show** : W109 (inanimate nouns measured as neutral, B5), W046 (WEAT "suitable" for gendered languages), and the misdescriptions listed in `SUMMARY.md` under "Other things the coding turned up".
5. **Points about the draft's own wording** (`novelty.md`, last section): the cue count in section 3.5, the two definitions of the zero point, "never justified", and the strict comparison needed for p = 0.

Flags in `citing-works.csv` (`depends_*`, `appendix_b_issues_*`) are prompts for checking, not verdicts on the citing works. The two coders were agents working from the same brief; `SUMMARY.md` explains why the agreement figures overstate reliability.

## What is and is not in git

- **Tracked:** everything except the two items below (about 4 MB).
- **`fulltext/`, git-ignored:** the citing works' PDFs and text extractions (324 MB), kept on disk so `scripts/verify_passages.py` can be re-run. The follow-up round's downloads went to `related-work-machine/paper-a/fulltext/` (the original folder), not here. `raw/access.csv` records where each came from.
- **`raw/project-implicit/snapshots/`, git-ignored except the manifest and Wayback log:** Project Implicit's pages and OSF files as fetched.
- **Not copied:** Zhou et al.'s and Omrani Sabbaghi & Caliskan's code files (they are in `embeddings/external/` at the same commits; `raw/code-releases/*/SOURCE.txt` has the hashes), and an unused OpenAlex API key.

## Re-running the checks

From this folder: `python3 -I scripts/agreement.py`, `python3 -I scripts/build_csv.py`, `python3 -I scripts/verify_passages.py coding/coderA` (the 17 or 18 passages it cannot match are the two-column and page-break cases checked by hand in `coding/recheck-report.md`).

## Rules the audit ran under

`CITATION-AUDIT.md` (the kickoff) and `AMENDMENTS.md` (what was agreed afterwards). `commentary.md` is Cyrus's own file.
