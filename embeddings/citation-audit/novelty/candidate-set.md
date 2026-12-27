# The word-translation gain after mitigation is a candidate-set artifact (B15)

Agent: `cues-candidates`. Date: 2026-12-21. All works listed under "Nearest earlier work" were opened and read in full (PDF and text in `fulltext/leads/`).

## What the draft claims

§3.7: "Table 2's word-translation accuracy rises from 79.2 to 80.7 after mitigation ... the original vectors were scored against 200,000 candidates and the mitigated vectors against a reduced set of 50,000. When scored on a common candidate set both are equivalent". Table 10: the unmitigated space scored at 50k gives 80.7 / 90.3 (EN→ES), equal to the paper's Shift Ori figure. Appendix B, row B15. Kickoff belief: "General warning known".

## Nearest earlier work

Closest first. The warning exists in the literature only as scattered remarks and as a fixed convention; no work read states and tests it as an evaluation pitfall.

### 1. Czarnowska, Ruder, Grave, Cotterell & Copestake 2019, "Don't Forget the Long Tail! A Comprehensive Analysis of Morphological Generalization in Bilingual Lexicon Induction", EMNLP-IJCNLP, pp. 974–983 (`fulltext/leads/czarnowska2019.pdf`)

- §3 "Experimental Setup", p. 977: "Following the existing work, for training we only used the most frequent 200k words in both source and target vocabularies. To allow for evaluation on less frequent words, in all our experiments the models search through the whole target embedding matrix at evaluation (not just the top 200k words, as is common in the literature). This makes the task more challenging, but also gives a more accurate picture of performance."
- §2.1, p. 975: "Many available resources are restricted to the top 200k most frequent words".
- Covers: the most direct statement found. The size of the target search space at evaluation is a set-up choice, and a larger one makes the task harder.
- Does not cover: no numbers comparing the same embeddings at two candidate-set sizes; no warning about comparing scores across sizes; the paper's subject is morphology and word frequency.

### 2. Zhang, Liu, Luan & Sun 2017, "Adversarial Training for Unsupervised Bilingual Lexicon Induction", ACL, pp. 1959–1970 (`fulltext/leads/zhang2017.pdf`)

- §4.3, p. 1966: "Finally, but probably most importantly, the vocabularies expand dramatically compared to previous settings (see Table 1). This means a word translation has to be retrieved from a much larger pool of candidates."
- §4.4, p. 1966: "This lenient evaluation protocol should explain MonoGiza’s higher numbers in Table 6 than what we report in the other experiments."
- Covers: a larger candidate pool is named as the main reason for lower accuracy; a lenient protocol is named as the reason for higher numbers.
- Does not cover: the vocabulary change is confounded with a change of corpus and preprocessing; not the same embeddings at two sizes; not presented as a caution for readers of other papers.

### 3. Ruder, Cotterell, Kementchedjhieva & Søgaard 2018, "A Discriminative Latent-Variable Model for Bilingual Lexicon Induction", EMNLP, pp. 458–468 (`fulltext/leads/ruder2018.pdf`)

- §7 "Vocabulary sizes", p. 464: "We show results for our approach in comparison to the baselines in Figure 2 for English–Italian using a 5,000 word seed lexicon across vocabularies consisting of different numbers n of the most frequent words". Figure 2 caption: "Bilingual dictionary induction results of our method and baselines for English–Italian with a 5,000 word seed lexicon across different vocabulary sizes."
- Figure 2 (read from the rendered page): P@1 for all six methods falls steadily as vocabulary size grows from 5,000 to 200,000, from roughly 73–80 to roughly 37–41.
- §6.1, p. 463: "Unless stated otherwise, we induce a dictionary of 200,000 source and 200,000 target words as in previous work".
- Covers: an explicit, plotted demonstration that BLI P@1 depends strongly on vocabulary size, for several standard methods.
- Does not cover: source and target vocabulary, and the test queries, all change together with n (footnote 14: "We only use the words in the 5,000 word seed lexicon that are contained in the n most frequent words."), so candidate-set size is not isolated; framed as frequent words being easier, not as a comparability warning.

### 4. Conneau, Lample, Ranzato, Denoyer & Jégou 2018, "Word Translation Without Parallel Data", ICLR (arXiv 1710.04087v3; `fulltext/leads/conneau2018.pdf`); and the MUSE repository

- §4.1, p. 7: "For each language pair, we consider 1,500 query source and 200k target words. Following standard practice, we measure how many times one of the correct translations of a source word is retrieved, and report precision@k for k = 1, 5, 10." §3.1, p. 5: "As a post-processing step, we only select the first 200k most frequent words in our experiments." Table 1 caption, p. 6: "We consider 1,500 source test queries, and 200k target words for each language pair."
- MUSE repository (github.com/facebookresearch/MUSE, read 2026-12-21): `evaluate.py` and `supervised.py` declare `--max_vocab` with `default=200000, help="Maximum vocabulary size (-1 to disable)"`. `src/evaluation/word_translation.py`, `load_dictionary`, keeps a test pair only `if word1 in word2id1 and word2 in word2id2` and logs the rest as "other pairs contained at least one unknown word".
- Covers: 200k target words is the documented benchmark set-up, and the candidate set is a user-settable parameter. The evaluator also drops gold pairs whose words fall outside the loaded vocabulary, so a smaller vocabulary changes the gold set as well as the distractors.
- Does not cover: no statement about what happens to P@k when the vocabulary is changed.

### 5. Nissim, van Noord & van der Goot 2020, Computational Linguistics 46(2), pp. 487–497 (`fulltext/leads/nissim2020.pdf`; already cited in draft §1.2)

- §4.3, p. 494: "Another common constraint that can have a substantial impact on the results is limiting the embedding set to the top-N most frequent words. Both Bolukbasi et al. (2016) and Manzini et al. (2019a) filter the embeddings to only the 50,000 most frequent words, though no motivation for this need or this specific value is provided. Setting such an arbitrary value might result in the exclusion of valid alternatives." Table 3 shows the analogy answer changing across vocabulary sizes 10,000 to full.
- Covers: in the gender-bias literature itself, an explicit warning with a table that a top-N vocabulary cut-off (50,000 is the named value) changes retrieval results.
- Does not cover: bilingual lexicon induction; P@k; comparing two systems at different cut-offs.

### 6. Kementchedjhieva, Hartmann & Søgaard 2019, "Lost in Evaluation: Misleading Benchmarks for Bilingual Dictionary Induction", EMNLP-IJCNLP, pp. 3336–3341 (`fulltext/leads/kementchedjhieva2019.pdf`) — the kickoff lead

- Abstract: "(1) a quarter of the data consists of proper nouns, which can be hardly indicative of BDI performance, and (2) there are pervasive gaps in the gold-standard targets." §1, p. 3337: "we urge researchers to be cautious when reporting quantitative results on MUSE". §5, p. 3340: "When BDI performance is used for evaluation purposes, it should be accompanied by manual verification, of the type presented here."
- Covers: MUSE scores are sensitive to test-set composition, and small differences between systems can be artifacts of the benchmark (EN–BG gap narrows from 6.67% to 0.1% after manual verification, §4).
- Does not cover: **candidate or target vocabulary size is not mentioned anywhere in the paper.** It is a source for "BLI benchmark numbers are fragile", not for the candidate-set warning.

### 7. Gonen, Kementchedjhieva & Goldberg 2019, CoNLL, pp. 463–471 (`fulltext/leads/gonen2019.pdf`)

- Table 7 reports word-translation precision rising after a gender-related change to the embeddings (It→En 58.73→59.68, En→It 60.03→60.96, De→En 47.58→50.48, En→De 47.89→51.76).
- Covers: a published case where a gender intervention is reported to raise BLI precision by one to four points. A reader would therefore not find Zhou et al.'s +1.5 implausible on its face.
- Does not cover: candidate sets.

## Evidence against the finding

- **The paper's text does not claim a gain.** Zhou et al. §4.3, p. 5282: "Results on word translation shows that the mitigation approaches do not harm the utility of bilingual word embedding". The rise 79.2→80.7 is in Table 2 only. The draft's "Reported translation performance is a candidate-set artifact" and the summary-table phrase "gains after mitigation" should say the gain is in the table, not asserted in the prose. The paper's "do not harm" conclusion survives, as the draft's Table 10 caption already says.
- **The paper states 200k for the test.** §4.3, p. 5281: "We use the test set provided by Conneau et al. (2018), which contains 200,000 randomly selected candidate words for 1,500 query words." Nothing in the paper mentions 50,000. So the mismatch is not findable from the paper; it needs the released vector files (row counts) or the code.
- **Mechanism to state precisely.** Because the MUSE evaluator drops gold pairs with out-of-vocabulary words (item 4), a 50k run can differ from a 200k run in the number of scored pairs as well as in the number of distractors. The draft should say whether the 1,500 queries are identical in both runs or report the pair counts.
- Nothing found that reports this specific mismatch in Zhou et al.

## Not accessible

None. Every work used was open access.

**Read in the follow-up round (2026-12-26)**, `novelty/followup/candidate-set.md` and `novelty/followup/orthogonal-alignment.md`: Dinu, Lazaridou & Baroni 2015 (in full; "the entire (200,000) target space", p. 5); Irvine & Callison-Burch 2017 (main text in full; §3.6 and Table 8 report candidate counts only, and fn. 7, p. 294, says pruning candidates to top-1,000 lists "does not impact our performance"); Ruder, Vulić & Søgaard 2019 survey (evaluation and mapping sections; §10.2, p. 611 of the arXiv v4 copy: filtering words "simplifies the task and introduces bias in the evaluation"); Glavaš et al. 2019 (in full; BLI setups "are not directly comparable", p. 718); Vulić et al. 2019 (in full); Artetxe et al. 2018 and Joulin et al. 2018 (in full; their vocabulary cut-offs are training settings and should not be cited for this finding). None compares the same embeddings at two candidate-set sizes. The verdict is sharpened in `novelty.md`, entry 8.

## Searches run (query, where, date)

All 2026-12-21.

- `bilingual lexicon induction evaluation precision@1 depends on target vocabulary size candidate set "200k" restricting vocabulary inflates accuracy`, WebSearch: 200k convention only.
- `bilingual lexicon induction "target vocabulary" size affects P@1 "search space" smaller vocabulary higher accuracy not comparable MUSE vecmap evaluation "200k" "50k" retrieval`, WebSearch: pointer to Ruder et al. 2018.
- `"bilingual lexicon induction" OR "bilingual dictionary induction" "size of the target vocabulary" OR "size of the search space" OR "number of candidates" evaluation results "not directly comparable"`, WebSearch: pointer to Zhang et al. 2017.
- `bilingual lexicon induction evaluation "vocabulary size" "not comparable" OR "inflated" OR "easier" restricting target vocabulary "most frequent" words precision@1 reproducibility cross-lingual embeddings evaluation pitfalls`, WebSearch: pointer to Czarnowska et al. 2019; the search summary itself reports no source stating the point outright.
- alphaXiv `discover_papers` (BLI evaluation pitfalls, vocabulary size, MUSE), twice: nothing relevant.
- `grep -n -i` over `fulltext/leads/*.txt` for "200k|200,000|50k|50,000|vocabular|candidate|search space|most frequent".
- `gh api` on facebookresearch/MUSE (README, `evaluate.py`, `supervised.py`, `src/evaluation/word_translation.py`).
- `grep` over `fulltext/W*.txt` (114 of 145 present) for "word translation": no citing work discusses Zhou et al.'s translation scores beyond restating them (W033).

## Assessment of the current belief (needs narrowing)

"General warning known" holds only in a weak form. That retrieval from a larger pool is harder is said in passing (Zhang et al. 2017; Czarnowska et al. 2019) and shown in one figure where vocabulary size varies (Ruder et al. 2018), and 200k target words is the documented MUSE set-up (Conneau et al. 2018); but no work read states that P@k from different candidate-set sizes must not be compared, and the kickoff lead (Kementchedjhieva et al. 2019) does not mention candidate vocabulary at all, so it cannot be cited for this. The draft should cite Czarnowska et al. 2019 and Ruder et al. 2018 for the dependence, Conneau et al. 2018 for the 200k set-up, and Kementchedjhieva et al. 2019 only for the fragility of MUSE scores in general; the specific mismatch in Zhou et al. was not found reported anywhere.
