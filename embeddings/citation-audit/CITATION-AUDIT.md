# Kickoff: Zhou et al. (2019) citation audit and novelty check

Two jobs that feed the related work section of the Zhou replication paper. Agents gather and verify evidence. 

Target paper: Zhou et al. 2019, "Examining Gender Bias in Languages with Grammatical Gender" (https://aclanthology.org/D19-1531/). Read `draft/Zhou-replication.md` in `../zhou-replication` first, especially Section 3 and Appendix B. Treat that repo as read-only and put all output in a new folder outside it (here).

## Job 1: how has the paper been used?

1. Collect citing works from OpenAlex, Semantic Scholar, and Google Scholar. Merge duplicates, including preprint and published versions of the same work. Save the raw responses and the date.
2. Get the full text of each work through legal open-access routes. If there is none, record `no_access`. Never code a paper from its abstract or from another paper's description of it.
3. Code each work. More than one code can apply:

| Code | Meaning |
| --- | --- |
| `mention` | Cites it as background only |
| `finding` | Repeats one of its results as established |
| `metric` | Uses or adapts MWEAT |
| `lists` | Uses its word lists or data |
| `mitigation` | Uses or compares against Shift, Hybrid or De-Align |
| `critique` | Questions its methods or results |
| `false_hit` | Does not actually cite it |

4. Every code needs a page or section number and the exact supporting passage. No passage, no code.
5. For `finding`, `metric`, `lists` and `mitigation`, also record which issue in Appendix B could matter, and whether that work's own conclusions depend on it: `yes`, `no` or `can't tell`. This is a flag for Cyrus to check, not a verdict on the work.

**Pilot first.** Code 10 works, chosen to look varied, and stop for Cyrus to check them. Continue only after he agrees with the codes. Then have two agents code every work without seeing each other's answers. Report agreement for each code, and list the disagreements instead of quietly settling them.

## Job 2: try to prove the novelty claims wrong

For each finding below, search for the closest earlier work that made the same point, about this paper, about WEAT-style measures, or in another field.

| Finding | Current belief |
| --- | --- |
| MWEAT reads distance from a zero point that is never justified | New for MWEAT; related debate exists elsewhere |
| p = 0 is guaranteed by how the test is built | General warning known; this case new |
| Shift's effect on MWEAT is an algebraic identity | General warning known (circular evaluation); this proof new |
| Results swing with errors in the attribute word lists | General warning known |
| The published word-pair results used no feminine cues | Only findable by checking the code |
| The translation gain comes from a smaller candidate set | General warning known |

Start with these leads, and read them in full:

- Blanton & Jaccard 2006, "Arbitrary Metrics in Psychology", and the published replies, for the zero-point debate about the Implicit Association Test
- Greenwald et al. 2021, Behavior Research Methods (10.3758/s13428-021-01624-3), section on interpreting the IAT's zero point
- Schröder et al., "Evaluating Metrics for Bias in Word Embeddings" (arXiv 2111.07864) and "Semantic Properties of Cosine Based Bias Scores" (arXiv 2401.15499)
- "A Bayesian Approach to Uncertainty in Word Embedding Bias Estimation", Computational Linguistics 50(2)
- Ethayarajh et al. 2019 (P19-1166), Zhang et al. 2020 (2020.aacl-main.76), Du et al. 2021 (arXiv 2109.04732), Kementchedjhieva et al. 2019 (D19-1328)
- Gonen & Goldberg 2019, "Lipstick on a Pig" (NAACL 2019), for judging a debiasing method by the same definition of bias it removes. Check its date against Zhou et al.'s, and whether Zhou et al. cite it
- Belz et al. 2021 (2021.eacl-main.29), for replication work in NLP

For each finding, report the nearest earlier work, the passage, what it covers, and what it doesn't. Include anything that argues against the finding. If nothing turns up, write "none found" and list the searches that were run. Never write "first" or "novel".

## Output

- `citing-works.csv`: one row per work, with codes, passages, locations and access status
- `novelty.md`: one short entry per finding
- `sources.bib`: only works that were opened and read, with metadata checked against the publisher or the ACL Anthology
- `SUMMARY.md`: Counts, agreement, the 10 works most worth Cyrus's own reading and why, and what couldn't be checked
- `related-work-suggestion.md`: outline or draft related work revisions based on findings, advisory only.
- `reading-list.md`: suggested reading list to add to Zotero; use the Zotero mcp connector to check whether a paper is already owned

## Rules

- Save results after every work so the run can stop and resume.
- Do not contact any author, publish anything or push to any repository.
- Do not speculate about anyone's competence or motives. Describe the work, not the people.
- After every work is coded, a fresh agent reopens 15 random rows and confirms that each passage exists word for word at the stated location. If more than one fails, recheck every row.

Stop when both jobs meet these rules, or when what remains is blocked and listed.
