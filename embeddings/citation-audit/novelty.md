# Closest earlier work for each finding

This file gives, for each finding in the replication draft, the closest earlier work located and what that work does and does not cover. Entries were assembled from the per-finding files in `novelty/` and were not independently re-verified.

All searches are dated 2026-12-21. "Citing works" means the saved texts of papers that cite Zhou et al. 2019; not all 145 had been downloaded when they were searched.

## 1. MWEAT's zero point (§3.1 zero point)

- **Finding:** MWEAT measures absolute distance from a zero that Zhou et al. neither define nor validate as gender-neutral; ordinary WEAT is a difference between two target sets and needs no such zero.
- **Verdict:** Needs narrowing. The application to MWEAT was not found in earlier work, but the general argument was published about the Implicit Association Test (IAT) in 2006 and should be credited.
- **Nearest earlier work:** Blanton & Jaccard 2006, "Arbitrary Metrics in Psychology", American Psychologist 61(1), 27-41.
  - p. 33: "No empirical evidence has been presented to support this assertion but, rather, it is assumed to be true by fiat. This might be due to a belief that a correct zero point will be identified by taking the difference of two separate metrics (i.e., the compatible and incompatible metrics)."
  - Covers: a difference score whose zero is assumed neutral, depends on the stimuli, and should be located empirically (as MWEAT-0 does).
  - Does not cover: embeddings, WEAT, grammatical gender or anchor words.
- **Other close work:**
  - Blanton & Jaccard 2006, "Arbitrary Metrics Redux", same issue, 62-71: stimulus choice can give a score of 0 despite a true preference (p. 71).
  - Ethayarajh et al. 2019, ACL: the zero of the single-word WEAT score is unbiased only if the attribute words are equally frequent (p. 1699).
  - Dobrzeniecka & Urbaniak 2024, Computational Linguistics 50(2): replaces a theoretical reference value with control word lists (p. 570).
  - Greenwald et al. 2006, same issue as Blanton & Jaccard, 56-61: tests the IAT's zero against an outside criterion (pp. 58-59).
- **Evidence against the finding:**
  - Zhou et al. do offer some support: ten inanimate nouns near the origin in Figure 1 (p. 5278), though on the semantic gender direction, not MWEAT's attribute axis.
  - Ethayarajh et al. (p. 1698) argue that a zero dot product is unbiased for one attribute pair under exact reconstruction. The draft should say why this does not settle the matter.
  - The draft's own anchors put neutral close to the origin (−0.003 to +0.020).
- **Searches run:** Web searches on MWEAT and WEAT with "zero point", "neutral point" and "arbitrary metrics"; keyword search of 111 citing works. None found that criticises or defends MWEAT's zero.
- **Check before relying on this:** Papers that describe MWEAT were checked by keyword only. Blanton et al. 2015, Cvencek et al. 2020 and van der Wal et al. 2024 were not read.

## 2. p = 0 is guaranteed by the test's construction (B1)

- **Finding:** When the masculine and feminine totals have opposite signs, the observed MWEAT is the largest value any permutation can give, so p = 0 before mitigation; after Shift, most permutations tie it and rounding decides p.
- **Verdict:** Holds, with narrowing. The draft's one citation supports only the part saying a p of 0 is invalid; ties and rounding need their own.
- **Nearest earlier work:** Ethayarajh, Duvenaud & Hirst 2019, "Understanding Undesirable Word Embedding Associations", ACL, pp. 1696–1705.
  - p. 1699, Proposition 2: "Regardless of what the target words are, the effect size of their association with X and Y is maximal in one direction, according to WEAT."
  - Covers: a WEAT quantity at its maximum by construction, for single-word sets.
  - Does not cover: the permutation distribution, ties, strict counting, or Zhou et al.'s statistic.
- **Other close work:**
  - Phipson & Smyth 2010, Statistical Applications in Genetics and Molecular Biology 9(1) (already cited): a permutation p of 0 is invalid (p. 3). Their zeros come from sampling, a different cause.
  - Hemerik & Goeman 2018, TEST 27(4): ties, and the usual ≥ counting rule (pp. 5, 7).
  - SciPy `permutation_test` documentation (from v1.9.0, 2022): rounding among tied values can cause a large error in p.
  - Dobrzeniecka & Urbaniak 2024, Computational Linguistics 50(2): criticises WEAT significance testing on other grounds.
- **Evidence against the finding:** No source contradicts the algebra. By that same algebra, every split whose totals have opposite signs reaches the maximum, so the zero also depends on the released code's strict comparison; under ≥ counting, p would not be 0.
- **Searches run:** Web searches on WEAT permutation tests, sum invariants, ties, rounding and reruns of Table 1; the release's GitHub issues and forks; keyword search of 111 citing works. None found: this bound, an outside rerun of the p-values, or a report of the ties.
- **Check before relying on this:**
  - Caliskan et al. 2017 was not opened; check any sentence about WEAT's original p-value definition against it.
  - Statistics textbooks were not opened and may state the general point about invariants.
  - A search hit titled "Permuting Labels, Changing the Statistic: Floating-point counterexamples for exact enumeration" could not be opened or verified.

## 3. Shift's effect on MWEAT is an algebraic identity (B2)

- **Finding:** When the two totals have opposite signs, MWEAT after Shift equals the original statistic with the attribute vector's component along the semantic gender direction removed, so the fall is fixed before any vector moves.
- **Verdict:** Needs narrowing. The identity for MWEAT was not found elsewhere, but Bolukbasi et al. already prove a result of the same kind using the same pair-centring step.
- **Nearest earlier work:** Bolukbasi et al. 2016, "Man is to Computer Programmer as Woman is to Homemaker? Debiasing Word Embeddings", NeurIPS (read as arXiv 1607.06520v1).
  - Section 6, proof of Observation 1, pp. 12 to 13: "Hence, their inner product is 0 [...] and PairBias being 0 follows trivially from the definition of PairBias."
  - Covers: a proof that a debiasing step sets a pair-based bias measure to zero by construction.
  - Does not cover: WEAT, MWEAT, or a measuring direction that differs from the debiasing direction, which is what leaves the draft's residual.
- **Other close work:**
  - Gonen & Goldberg 2019, NAACL-HLT: reducing bias under one definition does not remove it (pp. 609 to 610). Zhou et al. cite it.
  - Schröder et al., arXiv 2111.07864: writes the WEAT per-word score as a projection, where the draft's proof starts (p. 24).
  - Rathore et al. 2021, arXiv 2104.02797: warns against training the debiasing subspace on WEAT's evaluation words.
  - Gonen, Kementchedjhieva & Goldberg 2019, CoNLL: in gender-marking languages, projection debiasing zeroes the projection but hardly changes noun similarities (p. 466).
- **Evidence against the finding:**
  - Readers may regard the identity as a corollary of Bolukbasi et al.'s Observation 1.
  - It does not extend to projection debiasing in general: WEAT stays well above zero in Dev & Phillips 2019 and Lauscher et al. 2020. The size of the fall depends on Zhou et al.'s word lists.
- **Searches run:** Web searches on debiasing evaluated with its own word lists ("by construction", "trivially", "circular") and on critiques of Shift; keyword search of the citing works for the same terms. None found that applies such an argument to Table 1.
- **Check before relying on this:** Karve et al. 2019, Ravfogel et al. 2020, Wang et al. 2020, Hall Maudslay et al. 2019 and arXiv 2606.07964 were not read. Read them before saying they lack such a derivation.

## 4. An orthogonal alignment cannot change MWEAT (B3)

- **Finding:** An orthogonal map preserves Spanish-internal dot products, so in Table 1 De-Align must equal Original and Hybrid Ori must equal Shift Ori; the printed Spanish De-Align (3.5748 against 3.6918) does not fit.
- **Verdict:** Needs narrowing in how it is credited. The mathematical step is established; its application to Table 1 was not found elsewhere.
- **Nearest earlier work:** Lauscher et al. 2020, "A General Framework for Implicit and Explicit Debiasing of Distributional Word Vector Spaces", AAAI 34(05), pp. 8131 to 8138.
  - arXiv version, p. 3: "Since W_X is orthogonal, the projection X′ = XW_X is isomorphic to the original space X, and thus equally biased."
  - Covers: a direct statement that an orthogonally mapped space is equally biased.
  - Does not cover: a monolingual bias score after cross-lingual alignment, or Zhou et al. (not cited).
- **Other close work:**
  - Artetxe et al. 2016, EMNLP: prints a monolingual analogy score unchanged (76.66%) by an orthogonal map (p. 2292).
  - Conneau et al. 2018, ICLR: states the property for MUSE, the aligner Zhou et al. name (p. 5).
  - Zhao et al. 2020, ACL: reports within-language bias changing after alignment, with an aligner that is not orthogonal.
  - Lauscher & Glavaš 2019, *SEM: tests bias in aligned spaces cross-lingually, the design the draft recommends.
- **Evidence against the finding:**
  - "Must equal" requires an exactly orthogonal map and no other processing. Conneau et al. describe their trained map as close to orthogonal, and Artetxe et al. show mean centring moves a monolingual score slightly.
  - The inconsistency rests on one printed number; French De-Align and both Hybrid Ori values fit the argument.
  - Readers may take Zhao et al. as a counterexample, so the draft should limit the claim to orthogonal maps.
- **Searches run:** Web searches on orthogonal alignment with monolingual bias, WEAT, MUSE and Procrustes, and on critiques of De-Align; keyword search of the citing works. None found that says a monolingual bias score is unchanged by cross-lingual alignment, or that critiques De-Align.
- **Check before relying on this:** The source of 3.5748 is unknown, because the MUSE settings are not reported and the alignment code is not released. Smith et al. 2017 and Xing et al. 2015, cited in this literature for the orthogonal constraint, were not read.

## 5. The `a + b/2` centring line (B7)

- **Finding:** The released `doPCA` centres each definitional pair at `a + b/2` instead of `(a + b)/2`; correcting it changes Shift Ori from 0.3087 to 0.0369 (Spanish) and from 0.0650 to 0.2935 (French).
- **Verdict:** Holds, with one caveat on scope. The paper can say the line was not found reported in the places searched, and no more.
- **Nearest earlier work:** Bolukbasi et al., `tolga-b/debiaswe` (GitHub, 2016), the code the released `doPCA` derives from.
  - `debiaswe/we.py`, L235 to L245: `center = (embedding.v(a) + embedding.v(b))/2`
  - Covers: the upstream function uses the midpoint, so the line was not inherited.
  - Does not cover: the Zhou et al. release.
- **Other close work:**
  - Bolukbasi et al. 2016, NeurIPS: defines the procedure with each set centred at its mean (arXiv version, p. 12).
  - Vargas & Cotterell 2020, EMNLP: proves that this centring makes the procedure a PCA.
  - Dev & Phillips 2019, AISTATS: notes that centring changes the subspace (supplement, p. 13).
  - Schröder et al. 2024, ICPRAM: a few outlier pairs can change a PCA gender direction and the bias score (preprint, p. 8).
- **Evidence against the finding:** Nothing read argues the line is correct or intended. The size of the effect is the draft's own computation, with no outside check. The notebook also contains correctly centred cells, so linking the paper's numbers to this line rests on the draft reproducing the cosine of 0.389.
- **Searches run:** The release's notebook, issues and forks; eight GitHub code searches for `doPCA` variants (60 pair-centring lines in 42 repositories, none with `a + b/2`); web searches for reported bugs; keyword search of the citing works. No report of the line was found.
- **Check before relying on this:**
  - GitHub code search under-covers notebooks, and six files failed to download.
  - arXiv 2606.07964, on the geometry of PCA-based gender debiasing, was only keyword-searched. Read it before saying no one has studied centring choices.
  - The notebook was read at commit 6392702.

## 6. Results move with errors in the attribute word lists (B8, B4, B20, B21)

- **Finding:** The released lists contain defects (*tio* for *tío*, repeated French words, a pair of names, mismatched *masculino* / *femenina*) and differ from the paper's description; with the corrected list, Spanish Shift Ori's reduction goes from −92% to −19%.
- **Verdict:** Holds. The general warning is documented and no report of these defects was found; only the draft's citations need adjusting.
- **Nearest earlier work:** Zhang, Sneyd & Stevenson 2020, AACL-IJCNLP, pp. 759–769.
  - p. 763: "With regards to score magnitudes, on average over the professions, 66% of base pair changes saw a relevant change in magnitude (more than one standard deviation) for RIPA, 69% for DB/WA and 71% for NBM."
  - Covers: how far bias scores move when the gender word pair changes.
  - Does not cover: list errors, multi-word attribute sets, languages other than English, or Zhou et al. (not cited).
- **Other close work:**
  - Ethayarajh et al. 2019, ACL: attribute sets can be chosen to produce a desired WEAT outcome (p. 1700).
  - Antoniak & Mimno 2021, ACL-IJCNLP (already cited): seed lists are brittle, and sources for one project can contradict each other (pp. 1890, 1897).
  - Du et al. 2021, EMNLP: infrequent words in lists need a reliability check (arXiv version, p. 6).
  - Schröder et al. 2024, ICPRAM: a few outlier pairs can redirect a gender direction (preprint, p. 8).
- **Evidence against the finding:** Du et al. find scores mostly consistent across valid gender pairs. This does not contradict a finding about defective pairs, but it argues against saying that any list change breaks WEAT-type scores. Zhang et al.'s figures suggest a shift of this size is ordinary for such measures.
- **Searches run:** The release's issues and forks; web searches for the misspelling, duplicates and replications; keyword search of 111 citing works for the defective items. None prints Zhou et al.'s attribute lists or reports the defects.
- **Check before relying on this:**
  - Husse & Spitz 2022, described second-hand as showing that implementation errors change bias scores, was not opened. Read it before the draft is final.
  - Spliethöver & Wachsmuth 2021 and Lauscher & Glavaš 2019 were not opened for this finding.
  - Antoniak & Mimno's supplementary seed sets were not checked for Zhou et al.'s lists.

## 7. The word-pair test used no feminine cues (B6)

- **Finding:** All seven cue adjectives per language are masculine (3 in Spanish, 5 in French) or invariant, so the gap between masculine and feminine occupation scores partly measures grammatical agreement.
- **Verdict:** Needs narrowing. "Only findable by checking the code" is too strong: the paper gives the number of adjectives, and a data file named in the README lists them. Suggested wording: "not reported in the paper; visible only in the released cue file".
- **Nearest earlier work:** Nissim, van Noord & van der Goot 2020, "Fair Is Better than Sensational: Man Is to Doctor as Woman Is to Doctor", Computational Linguistics 46(2), pp. 487–497 (already cited).
  - §2.2, pp. 489–490: "Some of the returned terms might be biased, but in order to claim bias, one should also conceive the expected unbiased term."
  - Covers: an analogy query used as a bias test can have a grammatical reading with one correct answer.
  - Does not cover: gender-marking languages, adjective cues, bilingual embeddings, or Zhou et al. (not cited).
- **Other close work:**
  - Gonen, Kementchedjhieva & Goldberg 2019, CoNLL (already cited): agreement draws nouns of the same gender together (p. 465).
  - Omrani Sabbaghi & Caliskan 2022, AIES (already cited): the grammatical gender of listed words can affect a bias score.
  - McCurdy & Serbetçi 2020, arXiv 2005.08864 (already cited): grammatical gender causes large artefacts in embeddings.
  - Stanovsky et al. 2019, ACL: an adjective cue shifts the gender of a translated occupation (p. 1682).
- **Evidence against the finding:** None found in published work. However, the agreement principle is Zhou et al.'s own (§4.3); the draft adds the observation about the cue list and its consequence.
- **Searches run:** Web searches on "word pair translation", F-MRR, agreement and masculine adjectives; alphaXiv; the release's issues and forks; keyword search of 114 citing works. None found that reuses, reruns or questions the test.
- **Check before relying on this:** 31 of the 145 citing works were not yet downloaded and are unchecked. Savoldi et al. 2021 and Zhao et al. 2020 were only keyword-searched for this finding.

## 8. The word-translation gain is a candidate-set artifact (B15)

- **Finding:** Table 2's rise from 79.2 to 80.7 compares original vectors scored against 200,000 candidates with mitigated vectors scored against 50,000; on a common set the two are equivalent.
- **Verdict:** Needs narrowing. The general warning is known only in a weak form: no work read says that scores from different candidate-set sizes must not be compared.
- **Nearest earlier work:** Czarnowska et al. 2019, "Don't Forget the Long Tail! A Comprehensive Analysis of Morphological Generalization in Bilingual Lexicon Induction", EMNLP-IJCNLP, pp. 974–983.
  - p. 977: "To allow for evaluation on less frequent words, in all our experiments the models search through the whole target embedding matrix at evaluation (not just the top 200k words, as is common in the literature). This makes the task more challenging, but also gives a more accurate picture of performance."
  - Covers: the target search space is a set-up choice, and a larger one is harder.
  - Does not cover: the same embeddings at two sizes, or a warning about comparing across sizes.
- **Other close work:**
  - Ruder et al. 2018, EMNLP: plots precision falling as vocabulary grows, but the test queries change too (p. 464).
  - Zhang et al. 2017, ACL: links lower accuracy to a larger candidate pool (p. 1966).
  - Conneau et al. 2018, ICLR: documents the 200,000-word set-up (p. 7).
  - Nissim et al. 2020, Computational Linguistics 46(2): warns that a 50,000-word cut-off can change analogy results (p. 494).
- **Evidence against the finding:** The paper's text claims no gain, only that mitigation does "not harm the utility" of the embeddings (p. 5282), and that conclusion survives. The paper never mentions 50,000, so the mismatch shows only in the released vector files or code.
- **Searches run:** Web and alphaXiv searches on lexicon-induction precision and target vocabulary size; the MUSE code; keyword search of 114 citing works. None reports this mismatch or states the warning outright.
- **Check before relying on this:**
  - The MUSE evaluator drops test pairs with out-of-vocabulary words. Confirm that both runs scored the same 1,500 queries, or report the pair counts.
  - Kementchedjhieva et al. 2019, the audit's starting lead, never mentions candidate vocabulary. Cite it only for the fragility of MUSE scores.
  - Ruder et al. 2019 (survey) and Irvine & Callison-Burch 2017 were only keyword-searched and merit a full read.

## Replication framing

This entry concerns wording, so it has no verdict.

- **Question:** How to describe a reanalysis whose numbers reproduce but whose interpretation changes.
- **Most useful source:** Cohen et al. 2018, "Three Dimensions of Reproducibility in Natural Language Processing", LREC, pp. 156–165, which separates reproducing a value, a finding and a conclusion.
  - p. 157: "Reproducibility is a property of the outcomes of an experiment: arriving—or not—at the same conclusions, findings, or values."
  - Covers: vocabulary that fits the draft's Appendix A. Most rows are "value reproduced"; B15, B6, B22 and the Shift identity are "value reproduced, finding not supported".
  - Does not cover: an example in which a value reproduces while the finding built on it fails.
- **Other sources:**
  - Belz et al. 2021, EACL, pp. 381–393: 77 of 513 comparable score pairs (14.03%) were exactly the same, so the draft's rate of exact matches is high. It also separates reproduction under same conditions from reproduction under varied conditions; the draft does both.
  - Mieskes et al. 2019, RANLP, pp. 768–775: survey answers that separate "same general conclusions" from "same figures".
- **Searches run:** No keyword search was run; Cohen et al. and Mieskes et al. were followed from Belz et al.'s citations.
- **Check before relying on this:** Rodrigues et al. 2020, the closest precedent Belz et al. describe (scores reproduced, then fell on corrected data), was not opened. Goodman et al. 2016, which may hold the best-known term for "same results, different interpretation", was not opened either.

## Points about the draft itself

- §3.1 says MWEAT's zero is assumed neutral "without ever actually establishing it". Zhou et al. offer informal support in Figure 1, on a different axis. §3.1 also calls the zero the attribute midpoint while §4.2 calls it the embedding origin; these are not the same, so choose one (`zero-point.md`).
- §3.1 says the observed MWEAT is "the largest value any permutation could produce". This is correct, but other splits can share the maximum, and §3.1 does not say that p = 0 also needs the code's strict comparison (`p-zero.md`).
- The draft should not say Zhou et al. were silent on the limits of Shift, since they cite Gonen & Goldberg on this. The label "circular evaluation" is the draft's own; no source read uses it (`shift-identity.md`).
- "Must equal" in §3.4 holds only for an exactly orthogonal map with no other processing. Keep the wording that the source of 3.5748 is undetermined (`orthogonal-alignment.md`).
- §3.3 cites only Antoniak & Mimno, whose WEAT experiment held the attribute terms fixed. Ethayarajh et al. and Zhang et al. are closer support; Antoniak & Mimno's §9 fits B4 and B21 (`word-lists.md`).
- §3.5 says "The paper does not list a number of cues applied". This is inaccurate: §4.1 of the paper says "we use 7 common adjectives". What it omits is which ones and their gender (`feminine-cues.md`).
- §3.7 and the summary table should say the translation gain appears in Table 2, not that the paper's text claims it (`candidate-set.md`).
- "Replication", "reproduction", "reconstruction" and "reanalysis" are used without definitions. Avoid an unqualified "replication" in the title or abstract (`replication-framing.md`).

The full write-ups, with every passage and search, are in `novelty/`.
