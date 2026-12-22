# Citation audit of Zhou et al. 2019: summary

Collected and coded on 2026-12-21. The rules are in `CITATION-AUDIT.md` as amended by `AMENDMENTS.md`.

**Open item for you:** see `TODO.md` (stress-test Omrani Sabbaghi & Caliskan 2022 on the Spanish attribute list in the replication).

## What the audit found

- **The paper is cited mostly as background.** Of 132 citing works read in full, 96 (73%) cite it only as background or restate one result in a sentence.
- **Its instruments are rarely reused.** Two or three works compute MWEAT, two reuse its word lists, one compares against a mitigation, and none was found using Shift or Hybrid.
- **The two-direction idea is what spread.** Eight works borrow the separation of a grammatical from a semantic gender direction.
- **No citing work questions the things the draft questions.** The 24 works with a critique address scope and framing (static embeddings, binary gender, no downstream test, vague motivation, technical complexity). None was found that questions the permutation test, the zero point, the Shift result, the word lists or the translation evaluation.
- **Seven works were flagged by both coders as resting a conclusion on the paper** (list below). These are flags for you to check, not verdicts.
- **Most of the draft's novelty claims have close earlier work.** Five of eight need narrowing, two hold with a caveat, one holds (`novelty.md`).

## Job 1: how the paper has been used

### Counts

| Step | Works |
| --- | --- |
| OpenAlex citing list (its citation count field says 119; the list returns 111) | 111 |
| Semantic Scholar citing list | 120 |
| After merging duplicates and preprint/published pairs | 145 |
| Excluded: two merged into another row (W073 into W083, W075 into W074) and your own Zenodo software record (W144) | 3 |
| In scope | 142 |
| Full text obtained and coded by both coders | 132 |
| `no_access` | 10 |

Three of the 132 PDFs are ones you supplied (W014, W037, W061). Google Scholar was not searched.

### Codes

Per work, counted when the coder assigned the code at least once. A work can have several codes.

| Code | Coder A | Coder B | Both | Raw agreement | Cohen's kappa |
| --- | --- | --- | --- | --- | --- |
| `mention` | 89 | 86 | 86 | 97.7% | 0.95 |
| `finding` | 46 | 48 | 46 | 98.5% | 0.97 |
| `metric` | 2 | 3 | 2 | 99.2% | 0.80 |
| `lists` | 2 | 2 | 2 | 100% | 1.00 |
| `mitigation` | 1 | 1 | 1 | 100% | 1.00 |
| `method` | 8 | 8 | 8 | 100% | 1.00 |
| `critique` | 23 | 24 | 23 | 99.2% | 0.97 |
| `false_hit` | 5 | 6 | 5 | 99.2% | 0.91 |

These are the figures as the coders coded, before your ruling on bibliography-only works. After the ruling (W053 and W114 recoded `mention` for both coders), `mention` is 90 / 88 / 88 (98.5%, kappa 0.97) and `false_hit` is 4 / 4 / 4 (100%, kappa 1.00); `coding/agreement.md` holds the after-ruling table.

Both coders assigned exactly the same set of codes to 126 of 132 works (127 after the ruling). Taking the strongest code either coder gave each work: 58 `mention` only, 40 `finding`, 19 `critique`, 6 `method`, 3 `metric`, 1 `lists`, 1 `mitigation`, 4 `false_hit` (after the ruling).

### How far to trust the agreement figures

They overstate reliability, for four reasons.

- **The coders are not independent readers.** Both are the same family of model working from the same brief and the same text extraction, so they share blind spots. The one passage that failed the word-for-word check was copied wrongly, identically, by both.
- **Each "coder" is many agents.** Every batch of two to eight works went to a fresh agent, so a coder is not one consistent reader. Coder B coded an uncited *enfermera/enfermero* comparison as `metric` in W056 and left the same comparison uncoded in W057.
- **Two models were used.** The first 23 codings (the 12 largest works for coder A, 11 for coder B) were done by Fable 5.2 and the remaining 241 by Opus 5.6, after the usage limit was reached. `coding/run-log.csv` records which model coded each work.
- **Rare codes have few cases.** Kappa for `metric`, `lists` and `mitigation` rests on one to three works each.

Agreement on the `depends` flag was lower: the same value in 54 of 59 cases where both coders gave a work the same code.

### Disagreements, not settled

Six works where the coders' code sets differed (five after the ruling) (rows in `coding/disagreements.csv`):

| Work | Coder A | Coder B | What it turns on |
| --- | --- | --- | --- |
| W053 | `mention` | `false_hit` | The paper is in the reference list but never cited in the text. **Settled by your ruling: `mention`, flagged bibliography only.** |
| W056 | no `metric` | `metric` (uncited match, depends yes) | Whether an uncited comparison of *enfermera* and *enfermero* against their gender extremes counts as using MWEAT. The work attributes the projection to Bolukbasi et al. |
| W061 | no `critique` | `critique` | A limitation remark about "these approaches" as a group. |
| W096 | `mention` | `finding` | One passing remark in a robotics paper. |
| W052 | no `finding` | `finding` | Whether "occupation words in such languages therefore automatically carry gender information" restates a result or a premise. |
| W015 | adds `mention` | no `mention` | Whether one background sentence is separate from the findings. |

Five works where they agree on the code but not on `depends`: W015 `finding`, W044 `finding`, W051 `method`, W071 `lists`, W119 `method`.

**Ruling applied.** W114 and W053 list the paper in their bibliography and never cite it in the text. Both coders had called W114 `false_hit` and they split on W053. You ruled `mention`; both works are now coded `mention` with the reference entry as the passage and a BIBLIOGRAPHY ONLY note, and each JSON records the coder's original code.

### Pilot works recoded blind

Six of the nine pilot works got the same code set from both blind coders as in the pilot. Three differ, each by an added `critique` under ruling 2, which was agreed after the pilot: W013 (pilot `mention`, both coders `critique`), W134 (both coders add `critique`) and W015 (both coders add `critique`; coder B also drops `mention`). The tenth pilot file, W073, is the proceedings volume containing W083 and was merged into it; W083 matches the pilot.

### Word-for-word check

- A script compared all 527 coded passages with the text of the stated PDF page; 489 matched.
- A fresh agent then compared the 38 unmatched passages, plus a random sample of 15, with the rendered PDF pages (`coding/recheck-report.md`).
- **Random sample: 0 of 15 failed**, so the "recheck every row if more than one fails" rule was not triggered.
- **Unmatched rows: 1 passage failed, recorded by both coders.** In W119 two Arabic words were lost in text extraction. I restored them from the PDF and noted the correction in both JSON files. The other 36 are two-column pages, table rows or passages that run across a page break (11 of these), all exact.
- One page number is arguable: coder A gives p. 4 for a W086 passage whose first two words are on p. 3.

### The 10 works most worth your own reading

Ordered by how much they bear on the draft. Passages and page numbers are in `citing-works.csv`.

1. **W119, Mourad et al. 2025, *PLoS ONE* (Arabic).** The heaviest user found. It translates about 6,000 of the paper's French nouns into Arabic, borrows the two-direction approach, and uses a metric with MWEAT's form without citing it there. Both coders marked its conclusions as depending on the symmetry standard, which is your §3.1 zero-point issue.
2. **W044, Dumitrescu et al. 2021, LiRo benchmark (Romanian).** Uses MWEAT as a leaderboard metric, reports 2.57, and places it between the paper's 3.69 and 2.34. Both coders noticed the printed formula differs from the paper's. This is the only work found that reports new MWEAT numbers and compares them with the original.
3. **W015, Zhao et al. 2020 (ACL).** Shares two authors with the target paper. Cites its WEAT results as "demonstrating the validity of our metric", and aligns to debiased English, which is De-Align under another name (B3).
4. **W071, Omrani Sabbaghi & Caliskan 2022 (AIES).** Its 16-item Spanish attribute list is identical to the paper's, in the same order, including *tio* and *femenina*, and is attributed to the Project Implicit website. Checked afterwards: Project Implicit's legacy Spanish Gender-Science IAT has the same 16 words in the same order, including *Tio*, but *Femenino* where both papers have *femenina* (`raw/project-implicit/README.md`). So *tio* (B8) originates upstream, B21 can name the source, and *femenina* (B20) is not in any of the 20 Project Implicit Spanish files found (four country versions, all last modified 2008–2012, all *Femenino*). *Tio* is in 19 of the 20; the Colombia instructions page has *Tío*. Project Implicit's own OSF release of the Spain materials, uploaded 2018-07-25, is byte-identical to the live files, so this was the list before the paper appeared. Project Implicit's current Mexico version (2026) also has *Femenino*, with *Tío* corrected. It also says one LDA pass "does not fully capture grammatical gender signals".
5. **W014, Basta et al. 2020.** Builds Spanish results on the borrowed LDA grammar direction and projection (B9, B13); both coders marked `depends` yes.
6. **W046, Pestova 2021 (Russian).** States that the paper showed WEAT "is suitable for the analysis of WE for languages with grammatical gender" and uses this to justify standard WEAT. The paper's claim is narrower.
7. **W134, Xiao & Li 2026.** Implements LDA "following Zhou et al." as one of three estimators and finds it the weakest; the released code uses an SVM (B9).
8. **W109, Friðriksdóttir & Einarsson 2024 (Icelandic).** Repeats as a result that inanimate nouns were measured and found semantically neutral, which B5 says the paper never reported.
9. **W051, Malik et al. 2022 (Hindi).** Uses the orthogonalised semantic direction for debiasing and extends it to religion.
10. **W018, Blodgett et al. 2020,** which your draft already cites. It quotes the paper's motivation sentence as an example of an unclear motivation. W052 (a thesis) makes the same point at more length.

Runners-up: W089 (takes the method to recommender systems and describes it as SVC), W091 (says English "nurse" is closer to the feminine Spanish form; check against your §2.1), W028 and W102 (surveys with `depends` yes from both coders).

### Other things the coding turned up

- **Misdescriptions.** At least a dozen works cite the paper for something it did not do: machine-translation output (W098, W145, W033), contextual or large language models (W108, W112, W113, W034), prompts (W079), tag-based translation control (W023), a fairness loss (W061), or claims about English, Italian or name-based tools (W007, W140, W132).
- **Citations dropped in later versions.** Four works cite the paper in an early arXiv version and not in the latest one (W024, W077, W081, W116). Under the agreed rule the latest version is coded, so they are `false_hit`. I also had both coders code the earlier citing versions as supplementary rows (`W024e`, `W077e`, `W081e`, `W116e`); all four are `mention` only.
- **An alternative title.** W028 and W102 list the paper as "Analyzing and Mitigating Gender Bias in Languages with Grammatical Gender and Bilingual Word Embeddings", ACL, Montréal, without Cotterell. One web search did not trace this title.
- **Page range.** Four works print the paper's pages as 5279–5287 where the Anthology gives 5276–5284.
- **Self-citations.** W015, W043 and W074 share an author with the target paper; marked in the CSV where the author data allowed.

## Job 2: novelty check

One entry per finding is in `novelty.md`; the long write-ups are in `novelty/`.

| Finding | Verdict | Nearest earlier work |
| --- | --- | --- |
| §3.1 zero point | Needs narrowing | Blanton & Jaccard 2006 make the same argument for the IAT; Ethayarajh et al. 2019 and Dobrzeniecka & Urbaniak 2024 for embeddings |
| B1, p = 0 | Holds with narrowing | Phipson & Smyth 2010; Hemerik & Goeman 2018 |
| B2, Shift identity | Needs narrowing | Bolukbasi et al. 2016; Gonen & Goldberg 2019, which predates the paper and is cited by it |
| B3, orthogonal alignment | Needs narrowing in credit | Artetxe et al. 2016; Conneau et al. 2018 |
| B7, centring bug | Holds, with a scope caveat | None found |
| Word lists | Holds | Antoniak & Mimno 2021; Zhang et al. 2020 |
| B6, feminine cues | Needs narrowing | The cues are in a data file the repository's README points to |
| B15, candidate set | Needs narrowing | Czarnowska et al. 2019; Ruder et al. 2018 |

The Blanton & Jaccard rejoinder you supplied has been read in full and added to the zero-point entry; the verdict did not change.

Points about the draft itself that came out of this (unchanged from what you saved in `commentary.md`): §3.5 says the paper does not give the number of cues, but its §4.1 says "we use 7 common adjectives"; the zero point is defined differently in §3.1 and §4.2; "never justified" is too strong; the p = 0 result needs the strict comparison stated.

## What could not be checked

- **Ten works with no legal full text** (`no_access`): W001, W004, W047, W049, W062, W082, W092, W104, W124, W125. W125 (Benítez et al. 2025, post-processing debiasing of Spanish embeddings) is the one most likely to engage with the paper in substance. W001 and W004 appear only in Semantic Scholar with no source and may be unpublished reports.
- **Google Scholar** was skipped, so works indexed only there are missing.
- **Five long works were searched, not read linearly** (W052, W097, W100, W103, W140: theses and a proceedings volume over 300 kB of text). Each was searched for the citation and for MWEAT, the lists and the mitigations, and the sections with hits were read; uncited use elsewhere in them could have been missed.
- **Uncited use in general.** Coders compared lists against the draft's Appendix E where a work printed its lists. Lists given only as images or in supplements (W038, W064) could not be compared.
- **Published versus preprint.** Where only a preprint was accessible it was coded; the `version_coded` column says which. Published versions may differ.
- **The novelty entries** were written by separate agents and assembled by me; I did not re-verify each quotation against its source. The arXiv paper 2606.07964 relevant to B7 was only searched, not read.
- **The draft-accuracy points** above come from the agents' reading of the Zhou PDF; I did not check them against it myself.
- **`sources.bib` metadata.** Of the 132 coded works, 113 have a record fetched from the registering source (36 ACL Anthology, 63 the DOI registrar, 14 the arXiv API) and 5 are already among the novelty-check entries. The remaining 14 have no usable identifier and carry index metadata only, marked NOT CHECKED in the file (W002, W012, W044, W053, W061, W066, W074, W076, W091, W111, W112, W129, W131, W140). Fetched records were not compared by eye with each title page, and two registrar records (W094, W097) have no title.

## Files

| File | What it is |
| --- | --- |
| `citing-works.csv` | One row per work (149 rows: 132 coded, 10 `no_access`, 3 excluded, 4 supplementary earlier versions), both coders side by side |
| `novelty.md` | One entry per finding |
| `sources.bib` | Works opened in either job |
| `related-work-suggestion.md` | Suggested revisions to §1.2, advisory |
| `reading-list.md` | Suggested Zotero additions, checked against your library |
| `coding/coderA/`, `coding/coderB/` | Full JSON per work, with every passage |
| `coding/agreement.md`, `coding/disagreements.csv` | Agreement tables and the disagreement rows |
| `coding/recheck-report.md` | The word-for-word check |
| `raw/` | Dated API responses, merge and access records |
