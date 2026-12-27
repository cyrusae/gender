# Closest earlier work for each finding

This file gives, for each finding in the replication draft, the closest earlier work located and what that work does and does not cover. Entries were assembled from the per-finding files in `novelty/` and were not independently re-verified.

**Follow-up reading, 2026-12-26.** The works this file had listed as not read, not opened or keyword-searched only were read in a second round; the notes, with passages and page numbers, are in `novelty/followup/`. Each entry below now ends with a "Follow-up reading" item. No verdict changed category; several were sharpened, and a few statements in the first round were corrected. Works that could not be obtained legally are marked **not available** and are not to-do items.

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
- **Follow-up reading (2026-12-26):** verdict unchanged. Details in `novelty/followup/zero-point-psych.md`, `zero-point-nlp.md` and (for the 2015 JAP paper) `replication-framing.md`.
  - Blanton, Jaccard, Strauts, Mitchell & Tetlock 2015, *Journal of Applied Psychology* (copy supplied by Cyrus; read in full): locates behavioural neutrality on the IAT scale empirically, at about D = 0.61, 0.32 and 0.03 in different studies (meta-analytic mean 0.23), and re-centres the score by subtracting that value. This is the closest earlier work to the draft's MWEAT-0 in form. Its Table 6 correction was not read.
  - Blanton, Jaccard & Burrows 2015, *Assessment* (read in full): asks for "an empirical-based zero point of the metric (which may or may not be the observed zero point on the IAT)" (p. 438). Worth citing.
  - Cvencek et al. 2020, *PSPB* (main text and the supplement's zero-point section read): the main counter-evidence. It reports that the IAT zero is valid (p. 194), disputes the 2015 JAP paper's method (supplement pp. 16–20), and also says a valid zero is required for "meaningful interpretation" (p. 195). Cite it with the two 2015 papers, and say MWEAT's zero is "not validated", not "invalid".
  - Blanton et al. 2006, *JESP* (read in full): nothing on whether zero is neutral.
  - van der Wal et al. 2024, Prokosch 2023 (thesis, read in full), Klein et al. 2026, Senthil Kumar et al. 2021 and Puttick et al. 2025 (read in part): none defends, tests or questions MWEAT's zero. Prokosch requires a "justified center" (p. 18) and does not test the origin; it also cautions against assuming inanimate nouns are gender-free (p. 39), which bears on the draft's inanimate check.
  - **Correction:** the first round said Puttick et al. write MWEAT "with no absolute values". That was a text-extraction artefact; the printed equation (Eq. 7, p. 27) has the bars.
  - Schröder et al. 2024, published version: the quoted passages are unchanged apart from capitalisation (pp. 162, 163, 165).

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
  - Statistics textbooks (Lehmann & Romano 2005; Pesarin & Salmaso 2010; Good 2004) are **not available**: no legal open copies. They may state the general point about invariants. Not a to-do item unless a textbook citation is wanted.
- **Follow-up reading (2026-12-26):** verdict unchanged; one attribution sharpened. Details in `novelty/followup/centring-pzero.md` and `zero-point-nlp.md`.
  - Caliskan et al. 2017 (arXiv v4 read in full): the WEAT p-value is one-sided with a strict `>` over all partitions (arXiv p. 9), although the prose says "(or greater)". The strict comparison therefore comes from the WEAT definition, not from Zhou et al.'s code alone; the draft should say so.
  - Aekula et al. 2021 (reproduction of Double-Hard Debias, read in full) prints a WEAT p of 0.0 (Table 1, p. 3); its code also counts strictly.
  - Prokosch 2023 (p. 13) says Zhou et al.'s approach "leads to another interpretation of the p-values" because of gender imbalance in the partitions, and uses bootstrapping instead. It reports Shift Ori results for German with p = 0.0000 throughout (Table 4.3, p. 36). It does not say p = 0 is guaranteed.
  - An open review article by Pesarin & Salmaso (read in part) supports the ≥ convention (p. 488), not the bound.
  - "Permuting Labels, Changing the Statistic" was found and read: AI-generated, not peer reviewed, and about a different mechanism. Do not cite.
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
- **Follow-up reading (2026-12-26):** verdict unchanged; one more work to credit. All five were read in full (`novelty/followup/shift-identity.md`, `centring-pzero.md`). None derives a post-debiasing value for WEAT or MWEAT, and none discusses Shift.
  - Hall Maudslay et al. 2019, EMNLP (the paper immediately before Zhou et al. in the same proceedings; not cited by them): the definition of bias sets "the yardstick by which success is determined", and it is "possible to perfectly remove the bias under this operationalisation" (§2–2.1, p. 5268). Cite beside Bolukbasi et al. and Gonen & Goldberg.
  - Ravfogel et al. 2020: the removed direction's own score is zero by construction after projection (§4, p. 7239, fn. 1); WEAT is an empirical check there.
  - Karve et al. 2019: builds the debiasing matrix from the test's own target sets (§3.1, p. 43) without deriving that WEAT must fall.
  - Wang et al. 2020 and Kresin et al. 2026 (arXiv 2606.07964): nothing on the question.
  - **Against generalising:** Karve, Wang and Hall Maudslay all report WEAT staying significant after some debiasing. Keep the claim specific to Shift and this statistic.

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
- **Check before relying on this:** The source of 3.5748 is unknown, because the MUSE settings are not reported and the alignment code is not released. 
- **Follow-up reading (2026-12-26):** verdict unchanged, with more support for the credit. Twelve works read (`novelty/followup/orthogonal-alignment.md`, `candidate-set.md`). None connects the invariance to a bias statistic.
  - Doval et al. 2018: "While VecMap and MUSE do not transform the initial monolingual spaces" (§4.2.2, p. 299).
  - Ruder et al. 2019 survey: "distances in all monolingual spaces remain preserved" (p. 605 of the arXiv v4 copy; check against the JAIR pages).
  - Jawanpuria et al. 2019: analogy accuracy 76.66 before and after Procrustes (Table 5, p. 115); the values match Artetxe et al. 2016, so it may not be independent.
  - Artetxe et al. 2018 (ACL, VecMap) describes the non-orthogonal steps: normalisation and centring (§3.1, p. 791), re-weighting (§3.4, p. 793).
  - Smith et al. 2017, Xing et al. 2015, Søgaard et al. 2018: further statements that the map is orthogonal; nothing more.
  - **Bearing on 3.5748:** Joulin et al. 2018's non-orthogonal map shifts Spanish within-language scores slightly (analogies 56.8 to 57.9; Tables 4 and 6). Small changes are ordinary when a map is not exactly orthogonal, which supports leaving the source of 3.5748 as undetermined.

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
  - **Follow-up reading (2026-12-26):** verdict unchanged, and no change needed in the draft (`novelty/followup/centring-pzero.md`).
    - Kresin et al. 2026 (arXiv 2606.07964, read in full) assumes centring across pairs and does not test it (§3.2, p. 3).
    - Ellis et al. 2022, a Carleton College replication of Bolukbasi et al. (read in full), comments in its `PCA.py`: "Did a centering of the dataset not found in the paper but on their github". "No report of the `a + b/2` form was found" stands. It concerns Bolukbasi et al.'s code, not Zhou et al.'s, and a correct centring step, not the bug. It changes nothing in the draft, which claims only the `a + b/2` line in Zhou et al.'s notebook; it would matter only if a sentence were added saying no one had remarked on centring in this family of code. (An earlier version of this note called it a wording change for the draft; Cyrus pointed out on 2026-12-26 that it is not.)
    - Morote Martínez et al. 2025 (paper read in full): its repository's `doPCA` is headed "Original code (adapted)" from Zhou et al.'s notebook and uses `(a + b)/2`, without comment on the change. The paper adopts Zhou et al.'s word sets and semantic direction (§3.2, p. 214); Shift is future work only (p. 220); no MWEAT or Hybrid.
    - Aekula et al. 2021 reports no centring issue. Repository code was read, not run.
    - Rathore et al., journal version: only the accepted manuscript was open; the centring remark quoted in `novelty/centring-bug.md` is reworded there, and journal page numbers were not checked.
  - The notebook was read at commit 6392702.

## 6. Results move with errors in the attribute word lists (B8, B4, B20, B21)

- **Finding:** The released lists contain defects (*tio* for *tío*, repeated French words, a pair of names, mismatched *masculino* / *femenina*) and differ from the paper's description; with the corrected list, Spanish Shift Ori's reduction goes from −92% to −19% (*tío* only; with *tío* + *femenino*, the corrected list since 2026-12-21, there is no reduction: 1.92 → 2.11 with the released centring, 1.92 → 1.80 with the described one; `results/attrfix_femenino/README.md`; note added by the main gender agent 2026-12-26).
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
  - **Follow-up reading (2026-12-26):** verdict unchanged. All four were read or checked (`novelty/followup/word-lists-cues.md`). No work reports defects in Zhou et al.'s lists, and none tests misspellings, form mismatches or repeats specifically.
    - Husse & Spitz 2022 is in Findings of EMNLP, not ACL. A code error, not a list error, moved ELMo gender scores from −0.38 to 1.38 (§5, p. 4219). Quote its own abstract ("decisions (or errors)"), not Dobrzeniecka & Urbaniak's paraphrase. Against the draft: repairing two word sets changed little (p. 4225).
    - Spliethöver & Wachsmuth 2021: very short lists vary most (§4.2, p. 556). Against the draft: WEAT's gender words score 0.95 of 1 for robustness on GloVe (Table 1, p. 557).
    - Lauscher & Glavaš 2019 (XWEAT) and its repository: machine-translated lists corrected by native speakers (§2.2, p. 86); no French. 12 of Zhou et al.'s 16 Spanish words appear, in another order; *tio*, *femenina*, *esposo* and *esposa* do not. XWEAT has *tío* and neither *femenino* nor *femenina*; it pairs *masculino* with *hembra*, so it is not a clean reference list, and a form mismatch in this pair is not unique to Zhou et al.
    - Antoniak & Mimno's 178 seed sets: nothing from Zhou et al., no Spanish or French gender list. Eighteen sets contain repeated words, so repeats alone are not unusual.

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
- **Check before relying on this:** 31 of the 145 citing works were not yet downloaded and are unchecked. 
- **Follow-up reading (2026-12-26):** verdict unchanged. Savoldi et al. 2021 and Zhao et al. 2020 were read in full (`novelty/followup/word-lists-cues.md`); neither says anything about cue words or how the word-pair test was run. Savoldi et al. cite Zhou et al. twice (§1, p. 845; §5.1, p. 855), for English methods not transferring. Zhao et al. cite the paper at six places, not five as the first round said.

## 8. The word-translation gain is a candidate-set artifact (B15)

- **Finding:** Table 2's rise from 79.2 to 80.7 compares original vectors scored against 200,000 candidates with mitigated vectors scored against 50,000; on a common set the two are equivalent.
- **Verdict:** Needs narrowing. The general warning is known in a stronger form than the first round found (see the follow-up item): Ruder et al. 2019 call filtering the evaluated words a source of bias in the evaluation. No work read names candidate-set size, or says that scores from different candidate-set sizes must not be compared.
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
  - The MUSE evaluator drops test pairs with out-of-vocabulary words. Confirm that both runs scored the same 1,500 queries, or report the pair counts. **Checked 2026-12-26 (main gender agent, `results/zhou_sec43_44/b15_decomposition.csv`):** they did not. At 50k, 13 EN→ES queries (12 EN→FR) have no gold translation among the candidates and drop out. On the unmitigated space EN→ES P@1 is 79.20 (200k, 1,500 queries), 79.62 (200k, the 1,487 queries kept at 50k) and 80.70 (50k): about a third of the apparent gain is the dropped queries, two thirds the smaller candidate set.
  - Kementchedjhieva et al. 2019, the audit's starting lead, never mentions candidate vocabulary. Cite it only for the fragility of MUSE scores.
  - **Follow-up reading (2026-12-26):** verdict sharpened, same category (`novelty/followup/candidate-set.md`). None of the five works compares the same embeddings at two candidate-set sizes.
    - Ruder et al. 2019 survey (evaluation and mapping sections read): filtering source and target words by part of speech "simplifies the task and introduces bias in the evaluation" (§10.2, p. 611 of the arXiv v4 copy). So "no work states it as a pitfall" was too strong.
    - Glavaš et al. 2019 (read in full): BLI setups "are not directly comparable" (p. 718; it names dictionaries and language pairs, not candidate size); pp. 714–715 criticise treating 1% gains as relevant without significance tests.
    - Dinu et al. 2015 (read in full): queries "the entire (200,000) target space" (p. 5) and argues against filtering out low-frequency targets.
    - Vulić et al. 2019 (read in full): rare words as spurious neighbours (p. 4409, fn. 3), for training, not scoring.
    - Irvine & Callison-Burch 2017 (main text read): candidate counts only (§3.6, Table 8). **Against the draft's wording:** pruning candidates to per-signal top-1,000 lists "does not impact our performance" (fn. 7, p. 294). Say "restricting to the most frequent words", not "any smaller candidate set".
    - Do not cite Artetxe et al. 2018's 20k/100k cut-off or Joulin et al. 2018's 200k vocabulary for this: they are training settings.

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
- **Follow-up reading (2026-12-26):** details in `novelty/followup/replication-framing.md`.
  - Rodrigues et al. 2020, LREC (read in full): the closest precedent for the draft's shape. Scores reproduced (within 0.036), then fell to near or below baseline on corrected data (Table 3, p. 5062). It gives the pattern no name. The flaw was in the shared data, not the systems. **Correction:** `novelty/replication-framing.md` quotes Belz et al. that the SemEval ranking was "exactly the same"; Rodrigues et al. report one change (p. 5061).
  - Goodman et al. 2016: **not available** (no legal open copy; not a to-do item). The term "inferential reproducibility" is known here only second-hand. A caution if it is used: it would understate coding errors and unequal comparisons.
  - Fokkens et al. 2013 (read in full): "same overall conclusions rather than producing the exact same numbers" (p. 1692). Wieling et al. 2018 (read in full): definition at p. 642, fn. 1; 1 of 10 papers reproduced exactly.
  - A point for the draft from this reading: corrected word lists need a justification independent of their effect on the results.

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
