# Zhou et al.'s reported results swing with errors in the attribute word lists (B8, B4, B20, B21; draft §3.3)

Agent: `perm-lists`. Run date: 2026-12-21. Line numbers in passages refer to `fulltext/leads/<name>.txt`; page numbers are those printed in the copy named. Full passage log: `novelty/perm-lists-notes.md`.

## What the draft claims

- §3.3 opening: "Antoniak & Mimno 2021 critique seed lexicons used in bias research in NLP, highlighting the need for critical examination "even for embedding-based measurements"". This is the only citation in the subsection.
- B8: "The Spanish male list has *tio*, a rare misspelling, for *tío*; the French list has *femme* and *fille* twice and a pair of first names (*louise/gabriel*)." With the corrected Spanish list Shift Ori's reduction is 2.25 → 1.82 (−19%), not 3.69 → 0.31 (−92%); de-duplicating French and dropping the names moves Original 2.40 → 1.67 and Shift Ori's reduction from −97% to −73%.
- B4: "The released French attribute list has 10 pairs; Table 1's French values match a list with the two duplicate-feminine pairs removed (Original 2.3437, Shift Ori 0.2446), while the notebook's saved run uses all 10 (Shift Ori 0.0649, p 0.019)."
- B20: the Spanish markers *masculino* / *femenina* "don't match in form"; with *femenino*, Original ES moves 2.25 → 1.92 (1.75 without the pair).
- B21: "The paper says the attribute words are Caliskan et al.'s WEAT lists translated; the Spanish lists mix WEAT 7 and WEAT 8 and add *esposo/esposa*, with no pronouns, and the French attributes are the definitional pairs."

Two things are being claimed: a general one (WEAT-type results move when the attribute list changes) and a specific one (these named defects exist in the released lists and move Table 1 by these amounts).

## Nearest earlier work

Closest first. No work found reports a defect in Zhou et al.'s released lists.

- **Zhang, Sneyd & Stevenson, 2020, AACL-IJCNLP (2020.aacl-main.76), pp. 759–769.** Closest to the general claim, because it varies the gender word pair itself and reports sizes.
  - §1, p. 760: "demonstrate the output of gender bias measures is heavily dependant on a chosen gendered base pair (e.g. (she, he)) and on the form of a word considered (e.g. singular versus plural)".
  - §6, pp. 762–763: "The level of agreement of bias direction between base pairs was fair (0.29) for NBM and moderate (0.42 and 0.45) for RIPA and DB/WA. This means that changing the base pair frequently caused a profession's bias direction to change. [...] With regards to score magnitudes, on average over the professions, 66% of base pair changes saw a relevant change in magnitude (more than one standard deviation) for RIPA, 69% for DB/WA and 71% for NBM."
  - p. 763: "an agreement level of only 0.03 (very slight) is found for the base pair (gal, guy) compared with (Gal, Guy) for DB/WA." (a change in surface form only.)
  - p. 766: swapping (man, woman) for (king, queen) "causes 28% (91) of the Professions words to alter their RIPA bias direction."
  - Covers: who (this paper), which measures (Direct Bias / Word Association, i.e. WEAT's s(w, X, Y) with one-word attribute sets; RIPA; Neighbourhood Bias Metric), how large (kappa 0.29–0.45; 66–71% of swaps move a score by more than one standard deviation; kappa 0.03 for a capitalisation change). Does not cover: errors in a list (all ten pairs are valid Bolukbasi pairs); multi-word attribute sets; languages other than English (word2vec Google News, 320 professions); does not cite Zhou et al.

- **Ethayarajh, Duvenaud & Hirst, 2019, ACL (P19-1166), pp. 1696–1705.** Closest statement that the WEAT result follows from the attribute sets chosen.
  - p. 1700: "we can contrive the attribute word sets to achieve a desired outcome"; Table 1 caption: "By contriving the male and female attribute words, we can easily manipulate WEAT to claim that a given target word is more female-biased or male-biased than another."
  - §5.1, p. 1701: "the lack of robustness of WEAT to the choice of attribute sets is one reason it is so unreliable".
  - Covers: WEAT, attribute sets specifically, direction reversal on demand. Does not cover: accidental list defects; realistic multi-word lists (the demonstration uses single-word sets); a size for a published result; Spanish or French.

- **Antoniak & Mimno, 2021, ACL-IJCNLP (2021.acl-long.148), pp. 1889–1904** (already cited by the draft). Closest on list hygiene and on released lists differing from described lists.
  - §1, p. 1890: "Seeds are a brittle but unavoidable element of current bias measurement algorithms, with weaknesses that need probing even for embedding-based measurements." (The draft's quoted phrase is accurate.)
  - §9, p. 1897: "Documentation is often scattered across locations, and in more than one case, we found contradictions between different sources for a single project. In one case, we were unable to find the full list of seeds used in the paper, and in several cases, it was unclear which seed sets were used for which experiments." This is the nearest general statement to B4 and B21. The projects are not named.
  - §8, p. 1896: "The specific alignment between paired words matters; altering the pairing can result in dramatically different results, even for cases like gender, which is marked in English." §9, p. 1897: "POS, frequency, semantic similarity, and pairing order can significantly affect the results of bias measurements."
  - §8, p. 1896: "Similar seed sets and sets with duplicates (e.g., the pairing in the table in which both generated sets contain food terms) have low coherence scores." Here "duplicates" means the same word in both sets, not a word repeated within one list. Table 4 and the appendix (p. 1902) print a gathered set with repeats, "Seeds 1: [asian, asian, asian, asia, china, asia]", without remarking on it.
  - §4, p. 1892: re-used seeds "should not be trusted without validation; there can be mismatches in frequency and contextual meaning between datasets."
  - Limits that matter for how the draft uses it: §6, p. 1893: "For WEAT, we hold the attribute terms constant, where A = ["good"] and B = ["bad"], while our generated seed sets take the place of the target terms X and Y. Holding the attribute terms constant is a simplifying assumption". The WEAT experiment therefore varies target sets, not gender attribute lists. The study is English only ("in case studies of three English-language corpora", abstract). It does not cite Zhou et al.; none of the seed sets printed in the paper is Zhou et al.'s. Whether Zhou et al.'s lists are among the 178 sets in the JSON supplement was not checked.
  - Does not cover: misspellings; a repeated word within one list changing a headline number; mismatched grammatical forms; a size for any named paper.

- **Du, Fang & Nguyen, 2021, EMNLP (2021.emnlp-main.785), pp. 10012–10034** (read as arXiv 2109.04732v1). Reliability framing, with a counterweight (see next section).
  - §1, p. 2: "Clearly, the choice of target words, gender base pairs and scoring rules may influence the resulting bias scores."
  - §5.2, p. 6: "we should be careful when making word lists that consist of infrequent words (e.g. when studying less common concepts). If we do need to use infrequent words, we should check their test-retest reliability before deriving further conclusions." This bears on B8: a rare misspelling is an infrequent word.
  - §5.5, p. 7: "gender base pairs in singular form are usually of higher test-retest reliability (e.g. boy∼girl versus boys∼girls), which is consistent with findings by Zhang et al. (2020)."
  - Cites Zhou et al. once, §1, p. 1, as one of several measures ("Various measures have been proposed to quantify such biases in word embeddings (Ethayarajh et al., 2019; Zhou et al., 2019; Manzini et al., 2019)"); MWEAT is not among the three scoring rules tested. English only; 23 base pairs; 32 seeds.

- **Schröder, Schulz, Hinder & Hammer, 2024, ICPRAM, pp. 160–168** (read as arXiv 2401.15499v2). A single odd pair changing a gender direction, for a different measure.
  - §5.3, p. 8 (25 gender attribute pairs, PCA direction of Direct Bias): "This shows that only one or few "outlier" pairs are sufficient to make the Direct Bias measure "bias" in a completely different way."
  - Covers: sensitivity of a pair-derived gender direction to one or two pairs (analogous to B8 and B20, where one pair moves the result). Does not cover WEAT attribute means, list errors, or non-English lists; does not cite Zhou et al.
  - The longer preprint (Schröder et al., arXiv 2111.07864v2) reports sensitivity to subsets of target words, §5.3.1, p. 20: "WEAT is far less robust to subset selection than the other metrics" (Table 3: 0.0397 against 0.0010–0.0022). That is target words, not attribute lists.

- **Dobrzeniecka & Urbaniak, 2024, Computational Linguistics 50(2), 563–617.**
  - §1, p. 564: "Ethayarajh, Duvenaud, and Hirst (2019) draw attention to potential problems with the Word Embedding Association Test (WEAT) in degenerate cases, emphasizing its sensitivity to word frequency and list selection."
  - §6, p. 593: "The word list sizes and sample sizes used in the studies are usually small. Posterior density intervals are fairly wide."
  - §5.3, pp. 589–590, reporting Husse & Spitz 2022 (read in the follow-up round, 2026-12-26; see below): "minor design and implementation choices or errors have a substantial and often significant impact on the derived bias scores."
  - Covers: short lists give wide uncertainty. Does not cover list errors or Zhou et al.

- **Citing works of Zhou et al. (from `fulltext/W*.txt`; read only around the passages found by grep, so no claim is made about the rest of each).**
  - W115, Puttick et al. 2025, Artificial Intelligence Review, §4 (txt lines 1038–1039): "Strategies for taking grammatical gender into account involve including all gender forms of translated words in wordlists (Lauscher and Glavaš 2019; Zhou et al. 2019; Zhao et al. 2020)". This repeats the paper's description of translated lists, the description B21 says the released lists do not follow.
  - W016, Goldfarb-Tarrant et al., Appendix B.3: "Recall that we created these ourselves, the gender test with reference to both the original gender focused WEAT 6,7,8 of Caliskan et al. (2017) and the translation of Lauscher and Glavas (2019)". A citing work that needed Spanish gender lists built its own rather than reusing Zhou et al.'s. Its printed list has *masculino* / *femenino* and *tío* / *tía*, and repeats *hermano* / *hermana*.

## Evidence against the finding

- **Du, Fang & Nguyen 2021** found gender base pairs largely interchangeable when they are valid pairs used as a set. §5.4, p. 6: "the internal consistency of most queries and the ensemble of gender base pairs are acceptable (Cronbach's alpha values ≥ 0.7). [...] Bias scores of a target word are also generally consistent across gender base pairs." §6, p. 9: "bias scores are mostly consistent across different random seeds (i.e. high test-retest reliability), as well as across gender base pairs and target words within a query (i.e. high internal consistency)." This does not contradict B8/B20, which concern defective pairs in short lists, but it argues against stating the general warning as "WEAT-type scores are fragile to any change of gender list". The draft's own result that "the direction of the asymmetry is unchanged" is in line with Du et al.
- The headline swing in B8 (−92% becomes −19%) is a change in a ratio whose denominator moves from 3.69 to 2.25. Zhang et al.'s sizes (more than one standard deviation in 66–71% of pair swaps) show that a shift of this order from one pair is ordinary for these measures, so the size is expected under the known warning rather than surprising.
- No source was found saying Zhou et al.'s lists are correct as released, or reproducing Table 1 from the released lists.

## Not accessible

- Husse & Spitz 2022, "Mind Your Bias: A Critical Review of Bias Detection Methods for Contextual Language Models", Findings of EMNLP 2022 (not Findings of ACL, as this note said before): **read in full in the follow-up round (2026-12-26)**, `novelty/followup/word-lists-cues.md`. A code error, not a list error, moved ELMo gender scores from −0.38 to 1.38 (§5, p. 4219); repairing two word sets changed little (p. 4225). Quote its abstract ("decisions (or errors)"), not Dobrzeniecka & Urbaniak's paraphrase.
- Spliethöver & Wachsmuth 2021 (Bias Silhouette Analysis, IJCAI): **read in full in the follow-up round (2026-12-26)**. Very short lists vary most (§4.2, p. 556); WEAT's gender words score 0.95 of 1 for robustness on GloVe (Table 1, p. 557), which is evidence against large swings from list choice in that setting.
- Lauscher & Glavaš 2019 (translated WEAT lists, XWEAT): **paper read in full and repository lists compared in the follow-up round (2026-12-26)**. No French. 12 of Zhou et al.'s 16 Spanish words appear, in another order; *tio*, *femenina*, *esposo*, *esposa* do not; XWEAT has *tío*, and *masculino*/*hembra* for male/female. Relevant to B21 (a translated Spanish version of the WEAT lists was public by April 2019) and a caution for B20 (its own pair mismatches in form).
- Antoniak & Mimno's supplementary JSON of 178 seed sets: **checked by script in the follow-up round (2026-12-26)**. Nothing from Zhou et al., no Spanish or French gender list; 18 seed sets contain repeated words.
- All four were open access and are now read or checked; nothing here needs obtaining.

## Searches run (query, where, date)

All on 2026-12-21.

- GitHub API, `shaoxia57/Bias_in_Gendered_Languages`: issues with state=all returned 0; pull requests with state=all returned 0; `open_issues_count` 0; 4 forks (dsolanno, jordiluque, Noixas, ChristineBasta), each with `pushed_at` equal to the upstream's last push (2019-09-06), so no fork changed the lists. Read-only; nothing posted.
- `Spanish gender word list "tio" misspelling OR typo word embedding bias attribute list error replication gender bias embeddings Spanish French lists duplicates` — web search. No report of the misspelling, the duplicates or the names.
- `Zhou "Examining Gender Bias in Languages with Grammatical Gender" replication OR reproduction MWEAT p-value word list error` — web search. Only rerun found is the public repository of the project under audit (`cyrusae/zhou-embeddings-replication`); not earlier work.
- `grep` over `fulltext/W*.txt` (111 text files present) for `tio`, `esposo`, `masculino`, `femenina`, `louise`, `gabriel`, `hermano`, `frère`, `MWEAT`. No citing work prints Zhou et al.'s attribute lists or their defective items. Spanish or French gender words appear in W016, W069, W071 and W108; none of these is Zhou et al.'s list (W016 states its lists are its own; W071, Omrani Sabbaghi & Caliskan, prints "men: garçon, père, masculin, mari, fils, oncle / women: demoiselle, féminin, tante, fille, femme, mère", with no repeats or first names; W069 and W108 print word-pair tables). The provenance of the lists in W069, W071 and W108 was not traced further.
- `grep -i "zhou"` in each lead: cited by Du et al. 2021 and Schröder et al. 2021 (mention only); not cited by Ethayarajh et al. 2019, Zhang et al. 2020, Antoniak & Mimno 2021, Schröder et al. 2024, Dobrzeniecka & Urbaniak 2024.

## Assessment of the current belief (holds / needs narrowing / wrong)

**Holds.** The general warning is documented for WEAT and its single-pair form by Ethayarajh et al. 2019 (attribute sets can be chosen to produce an outcome), Zhang et al. 2020 (kappa 0.29–0.45 across base pairs; 66–71% of pair swaps move a score by more than one standard deviation; kappa 0.03 for a capitalisation change) and Antoniak & Mimno 2021 (seed brittleness, and released lists that contradict their papers), with Du et al. 2021 as a counterweight for valid pairs used together. Nothing found reports the specific defects in Zhou et al.'s released lists, and the repository has no issues or pull requests. Two adjustments to the draft follow: its single citation (Antoniak & Mimno) held attribute terms fixed in its WEAT experiment and is English only, so Ethayarajh et al. and Zhang et al. are the closer support for attribute-list sensitivity, and Antoniak & Mimno's §9 passage on contradictory sources is the one to cite for B4 and B21.
