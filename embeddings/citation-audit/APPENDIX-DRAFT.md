# Draft appendix: coding of works that cite Zhou et al. (2019)

Drafted 2026-12-26 by Claude (Claude Code) at Cyrus's request, and revised the same day after the follow-up round (majority ruling on the disputed works, straight-through reads of the long theses, and the image and supplement checks), for `draft/Zhou-replication.md`. This is the "Appendix X" that the draft paragraph in `related-work-suggestion.md` points to. The draft itself was not edited.

## Notes for Cyrus (not part of the appendix)

- **Letter.** The draft's appendices run A to H, so this is written as Appendix I. Change the letter, and the "Appendix X" in the suggested §1.2 paragraph, if you place it elsewhere.
- **Counts are after both of your rulings** (bibliography-only, and majority of three reads for the disputed works), and now match `SUMMARY.md`: 99 of 132 works (75%) carry nothing beyond `mention` and `finding`; two works compute MWEAT (W056 dropped out under the majority ruling).
- **Three places need your input,** marked `[CYRUS: …]`: what you checked yourself, where the materials will be released, and the model names for the AI disclosure.
- **Citation keys.** I used the draft's keys where it already cites a work. The other works are given as author and year with the audit's work id; their records are in `sources.bib`. The record for Dumitrescu et al. (W044) is one of the 14 not checked against a publisher.
- **Works are named only for what they take from the paper,** which is in their text. I left out the `depends` flags (whether a work's conclusions rest on something the draft questions), because each is a claim about another paper that you would need to verify first.
- **Scope.** The appendix covers the citation coding only. The search for earlier work (`novelty.md`) and the Project Implicit word-list evidence (`WORD-LIST-PROVENANCE.md`) are not in it; the second is slated for §3.3.
- **Generative AI disclosure.** The coding was done by AI agents, which the draft's disclosure section does not yet cover. A sentence is suggested at the end of this file.

---

### Appendix I: Coding of works that cite @zhou.etal-examining-2019

Section 1.2 describes how later work has used @zhou.etal-examining-2019. This appendix gives the procedure behind those statements and its limits.

#### I.1 Collection

On 2026-12-21 we retrieved the lists of works citing the paper from OpenAlex (111 records) and Semantic Scholar (120 records). Google Scholar was not searched, because it offers no interface for retrieving a full citing list. Records were merged on DOI, arXiv identifier and normalised title, and preprint and published versions of one work were treated as one work. This gave 145 works: 79 in both indexes, 37 only in Semantic Scholar and 29 only in OpenAlex.

Three were excluded: a proceedings volume listed separately from the paper inside it, a second revision of a document already listed, and this project's own software record. That left 142 works in scope.

#### I.2 Full text

A work was coded only from its full text, never from an abstract or from another work's description of it. We used open-access copies and copies the author already held. Full text was obtained for 132 of the 142 works; the other 10 are recorded as not accessible and were not coded.

Where a work had several versions, we coded the published version if we could read it and the latest preprint otherwise. Of the 132, 86 were coded from the published version, 34 from a preprint, 8 from a thesis, and 4 from another kind of document (a repository copy, an author's manuscript, an unpublished survey and a research statement). Theses, surveys, books and works not in English were in scope: 127 works are in English, 3 in Spanish, 1 in Serbian and 1 in Uzbek. By indexed year, 1 is dated 2018 (a preprint whose later revision cites the paper), 2 are from 2019, 21 from 2020, 26 from 2021, 24 from 2022, 17 from 2023, 12 from 2024, 12 from 2025 and 16 from 2026; 1 has no indexed year.

#### I.3 Codes

Each work received every code that applied.

| Code | Meaning |
| --- | --- |
| `mention` | Cites the paper as background only |
| `finding` | Repeats one of its results as established |
| `metric` | Uses or adapts MWEAT |
| `lists` | Uses its word lists or data |
| `mitigation` | Uses or compares against Shift, Hybrid or De-Align |
| `method` | Borrows its approach (separating a grammatical from a semantic gender direction, or its bilingual evaluation design) without MWEAT, its lists or its mitigations |
| `critique` | Questions its methods, results, motivation or framing |
| `false_hit` | Does not cite it |

Every code had to be supported by a passage copied word for word, with its page and section. A code without a passage was not recorded. Passages in other languages were quoted in the original with an English translation.

Seven rulings were applied:

1. A one-sentence restatement of a result counts as `finding`.
2. A one-clause remark on a limitation counts as `critique`.
3. Use of MWEAT, the lists or a mitigation without a citation at that place is still coded, and marked as an uncited match.
4. A procedure equivalent to one of the mitigations under another name is coded `mitigation`, and marked as not named.
5. Each background citation is recorded separately.
6. A work that lists the paper in its references and never cites it in the text is coded `mention`, and marked as bibliography only. The author made this ruling after the coding, for two works.
7. Where the two coders' code sets for a work differed, a third read was obtained and the majority of the three decided. The author made this ruling after the coding, for five works.

The first five rulings were fixed after the pilot and before the main coding.

#### I.4 Procedure

The coding was done by AI agents (Claude Opus 5.6 and Claude Fable 5.2), not by human readers.

- **Pilot.** Ten works, chosen to vary in kind, were coded by one agent each. The author reviewed the codes and passages, and the rulings above were agreed before coding continued.
- **Two coders.** Every work was then coded twice. The two coders did not see each other's output, the pilot codes or any of our other notes on the citing works. Each coder was a series of agents with no shared memory: every batch of two to eight works went to a newly started agent, working from one written brief.
- **Models.** Of the 264 codings by the two coders, 23 (the longest works) were done by Claude Fable 5.2 and 241 by Claude Opus 5.6; the third reads and the page-by-page reads were done by Claude Opus 5.6. The change was made for reasons of usage limits. The released run log records the model for each coding.
- **Long works.** In the main run, five works of more than about 300 kB of text (four theses and a proceedings volume) were searched in full for the citation, for MWEAT, for the mitigations and for distinctive list items, and only the sections with matches were read through. Afterwards the four theses were read page by page, in 11 parts, each by a newly started agent that had both coders' records. No further citation or use was found. Bibliography pages were searched and not read. In the proceedings volume, the one citing paper was read in full and the rest was not.
- **Images and supplements.** The coders worked from text extracted from the PDFs, so content printed as an image was not seen. Two works were affected (word lists given as figures in one, in a supplement in the other); both were checked afterwards on the rendered page and in the downloaded supplement, and neither contains the paper's lists.
- **Disagreements.** Both coders' codes are reported side by side. The six works on which their code sets differed were settled under rulings 6 (one work) and 7 (five works). For four of the five, the third read was a blind third coding by a newly started agent under the same brief; for the fifth, it was the page-by-page read of that thesis, by an agent that had seen both coders' codes.

[CYRUS: say here what you checked yourself beyond the pilot, for example the works in Table I.3.]

#### I.5 Agreement

Agreement was computed per work and per code, on whether the coder assigned the code at least once.

**Table I.1.** Agreement between the two coders over 132 works, after ruling 6.

| Code | Coder A | Coder B | Both | Raw agreement | Cohen's κ |
| --- | --- | --- | --- | --- | --- |
| `mention` | 90 | 88 | 88 | 98.5% | 0.97 |
| `finding` | 46 | 48 | 46 | 98.5% | 0.97 |
| `metric` | 2 | 3 | 2 | 99.2% | 0.80 |
| `lists` | 2 | 2 | 2 | 100% | 1.00 |
| `mitigation` | 1 | 1 | 1 | 100% | 1.00 |
| `method` | 8 | 8 | 8 | 100% | 1.00 |
| `critique` | 23 | 24 | 23 | 99.2% | 0.97 |
| `false_hit` | 4 | 4 | 4 | 100% | 1.00 |

The two coders assigned the same set of codes to 127 of the 132 works. Before ruling 6 the figures were 126 of 132, with κ = 0.95 for `mention` and 0.91 for `false_hit`. Table I.1 shows the two coders as they coded; the results in Section I.7 apply ruling 7 to the five remaining works.

These figures overstate how reliable the coding is, for three reasons.

- **The coders are not independent readers.** Both are language models of one family, working from the same brief and the same extracted text, so they share blind spots. The one passage found to be miscopied (Section I.6) was miscopied identically by both.
- **Each coder is many agents.** A coder is therefore not one consistent reader. One coder gave `metric` to an uncited comparison in one version of a work and left the same comparison uncoded in another version.
- **Rare codes rest on few works.** The values of κ for `metric`, `lists` and `mitigation` come from one to three works each.

#### I.6 Passage check

A script compared all 527 recorded passages with the extracted text of the stated page; 489 matched after normalising whitespace, line-break hyphenation and ligatures. A newly started agent then compared the 38 unmatched passages, and a random sample of 15 others, with the rendered PDF pages. All 15 in the random sample matched. Of the 38, 36 matched: they lie in two-column layouts or tables, or run across a page break. The other two are one passage, recorded by both coders, in which two Arabic words had been lost in text extraction. We restored them from the PDF.

#### I.7 Results

**Table I.2.** The 132 works by their strongest code after rulings 6 and 7, ranked `metric`, `lists`, `mitigation`, `method`, `critique`, `finding`, `mention`.

| Strongest code | Works | Share |
| --- | --- | --- |
| `mention` only | 60 | 45% |
| `finding` | 39 | 30% |
| `critique` | 19 | 14% |
| `method` | 6 | 5% |
| `mitigation` | 1 | 1% |
| `lists` | 1 | 1% |
| `metric` | 2 | 2% |
| `false_hit` | 4 | 3% |

For 99 of the 132 works (75%), the codes are `mention`, `finding` or both, and nothing else. Counting every code and not only the strongest, 23 works carry a `critique` and 8 carry `method`. Every critique recorded concerns the paper's scope or framing: static embeddings only, binary gender, no downstream evaluation, an unclear motivation, or technical difficulty for non-specialists. No coder recorded a passage that questions the permutation test, the zero point of MWEAT, the Shift result, the word lists or the translation evaluation.

The four `false_hit` works cite the paper in an earlier arXiv version and not in the latest one, which is the version our rule coded. Both coders coded the four earlier versions separately; each is `mention` only.

**Table I.3.** Works coded `metric`, `lists`, `mitigation` or `method`. Ids are those of the released coding table.

| Work | Code | What it takes from the paper |
| --- | --- | --- |
| Dumitrescu et al. (2021), W044 | `metric` | Uses MWEAT as a leaderboard metric for Romanian and compares its value with the paper's Table 1 |
| Mourad et al. (2025), W119 | `metric`, `lists`, `method` | Translates about 6,000 of the paper's French nouns into Arabic, separates the two gender directions, and uses a score of MWEAT's form without citing the paper at that point |
| @omranisabbaghi.caliskan-disentangling-2022, W071 | `lists`, `method` | Spanish attribute list identical to the paper's, attributed to the Project Implicit website (Section 3.3); builds on the grammatical-direction method |
| Zhao et al. (2020), W015 | `mitigation` | Aligns other languages to a debiased English space, which is the paper's De-Align, without that name |
| Basta et al. (2020), W014 | `method` | Adopts the semantic and grammatical gender directions for Spanish |
| Malik et al. (2022), W051 | `method` | Debiases with a semantic direction made orthogonal to the grammatical one, for Hindi, and extends the idea to religion |
| Beattie et al. (2023), W089 | `method` | Takes a classifier-based direction to recommender systems, describing the paper's estimator as a support vector classifier |
| @xiao.li-estimating-2026, W134 | `method` | Implements linear discriminant analysis "following Zhou et al." as one of three estimators of the grammatical direction, for contextual embeddings |
| Dacon & Liu (2021), W037 | `method` (borderline) | Credits the paper as inspiration for an occupation word list |
| Rivas Ginel & Theroine (2022), W045 | `method` (borderline) | Cites the paper once, in the abstract, for visualising semantic and grammatical directions |

Two of these works describe the paper's estimator of the grammatical direction differently: Beattie et al. as a support vector classifier, which is what the released code uses, and Xiao & Li as linear discriminant analysis, which is what the paper's text says (issue B9).

No coder recorded any work that uses Shift or Hybrid.

One work fell out of Table I.3 under ruling 7. Alemany et al. (2023, W056) compare how far *enfermera* and *enfermero* each lie toward their own end of a gender axis, crediting @bolukbasi.etal-man-2016. One coder read this as an uncited use of MWEAT's paired comparison; the other coder and the third did not.

Among works coded `mention` or `finding`, at least a dozen cite the paper for something it does not contain, most often results on machine-translation output or on contextual and large language models.

#### I.8 Limits

- **Coverage.** Works indexed only by Google Scholar are missing, as are the 10 works without accessible full text. One of the 10 is a study of post-processing debiasing for Spanish embeddings, which may engage with the paper more closely than most.
- **Versions.** For 34 works we read a preprint; the published version may differ.
- **Uncited use.** Coders looked for MWEAT, the lists and the mitigations where no citation appeared, and compared printed word lists with those in Appendix E. The two works whose lists were images or in a supplement were checked separately (Section I.4). The bibliographies of the four long theses, and the proceedings volume outside its one citing paper, were searched and not read.
- **Reliability.** The agreement figures have the limits given in Section I.5. The third reads are by the same family of model as the two coders, and one of them was not blind. A human reader has not coded the full set.
- **Interpretation.** The codes record what a citing work says and uses. They are not judgements of the quality of that work.

#### I.9 Materials

[CYRUS: repository and path.] The release contains the coding table (one row per work, with both coders' codes, passages and page numbers), the dated index responses, the merge and access records, the coding brief, each coder's full output, the agreement and disagreement tables, the run log and the passage-check report. The full texts of the citing works are not redistributed.

---

## Suggested sentence for the Generative AI disclosure

> The coding of citing works in Appendix I was carried out by AI agents (Claude Opus 5.6 and Claude Fable 5.2) under a written brief, with a pilot reviewed by the author; the agents also retrieved the citing lists and full texts and checked the recorded passages against the source PDFs. [CYRUS: add what you verified yourself.]

## Where each number comes from

| Statement | Source in this folder |
| --- | --- |
| 111, 120, 145, 142, 132, 10; index overlap 79 / 37 / 29 | `SUMMARY.md` counts table; `found_in` column of `citing-works.csv` |
| Versions, languages, years | `version_coded`, `language`, `year` columns of `citing-works.csv` (years are index metadata and were not checked work by work) |
| Table I.1; 127 and 126 of 132 | `coding/agreement.md`; before-ruling figures in `SUMMARY.md` |
| 23 and 241 codings by model | `coding/run-log.csv` |
| 527, 489, 38, 15 | `coding/recheck-report.md`; `coding/script-unmatched.txt` |
| Table I.2; 99 of 132; 23 `critique`, 8 `method` | `codes_majority` column of `citing-works.csv` (built by `scripts/build_csv.py`), recomputed 2026-12-26 after the third reads |
| Third reads; long-work reads; image and supplement checks | `coding/coderC/`, `coding/longread/`, `SUMMARY.md` ("What could not be checked") |
| Table I.3 | The coded passages for each work in `coding/coderA/`, `coding/coderB/` |
| "At least a dozen" misdescriptions | `SUMMARY.md`, "Other things the coding turned up" |
