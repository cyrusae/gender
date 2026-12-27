# Follow-up reading: §3.1 zero point, NLP works (slug `zero-point-nlp`)

Read 2026-12-26. Finding: "§3.1 zero point" (`novelty/zero-point.md`). Paths below starting `fulltext/` are under `/Users/watcher/GitHere/related-work-machine/paper-a/`.

**Correction needed in `novelty/zero-point.md`.** Its Puttick et al. bullet (line 113) and its Assessment (line 155) say the review writes MWEAT "with no absolute values". That is wrong. The typeset Eq. 7 (p. 27) has all the absolute-value bars; `pdftotext` dropped them. Checked by rendering the page as an image. See the Puttick section.

**Also bears on `novelty/p-zero.md`.** Prokosch 2023 (p. 13) remarks on how Zhou et al.'s p-values are to be interpreted and replaces their permutation test. `p-zero.md` does not list the thesis.

## van der Wal, Bachmann, Leidinger, van Maanen, Zuidema & Schulz 2024, "Undesirable Biases in NLP: Addressing Challenges of Measurement", JAIR 79, 1-40
- Copy read: `fulltext/W081.pdf`; arXiv 2211.13709v4 (14 Jan 2024), which carries the JAIR header "79 (2024) 1-40 Submitted 07/2023; published 01/2024" and the journal page numbers; main text pp. 1-30 (reference list not read).
- Status: read in full (main text)
- Bears on: §3.1 zero point (parts c and d, general form); §1-§2 framing (grammatical gender as a confound)
- What it says on the question: It does not discuss the zero or neutral point of WEAT, and does not mention MWEAT or Zhou et al. in the text. It describes a projection score as distance from "a neutral baseline" and lets that stand without saying how the baseline is established. Its general argument does cover the draft's point in outline: a bias score is an operationalization whose link to the construct must be validated, equal steps in score need not be equal steps in bias, and designers should state what the ideal score is. It uses grammatical gender as its example of a construct a gender-bias measure may be picking up by mistake. It warns that the IAT, which Caliskan et al. used to support WEAT, has validity problems of its own, but does not cite Blanton & Jaccard or the zero-point debate.
- Passages:
  - "The (gender) bias for a word is determined by its place in this subspace (i.e., its place’s direction and distance from a neutral baseline)." (p. 5, Table 1, row "Bias Direction")
  - "What would an ideal bias score be, according to the measure? What does it mean for a bias score to be ‘low’; and who makes that judgement?" (p. 25, §5(i), "Goal Formulation")
  - "differences in numerical values on a bias measure do not necessarily map linearly to differences in the construct" (p. 8, §2.4)
  - "In choosing a particular operationalization for a construct we make assumptions about the construct. These assumptions strongly influence how we interpret the results of the chosen measure." (p. 8, §2.4)
  - "let us assume we have reasons to suspect that our bias measure for a language model conflates our construct, gender bias, with grammatical gender" (p. 21, §4.2)
  - "However, WEAT is very sensitive to corpus term frequencies (Ethayarajh et al., 2019; Sedoc & Ungar, 2019; Zhang et al., 2020) and to the choice of the target- and attribute word-lists" (p. 5, §2.2)
  - "it must be noted that the IAT measure of bias has itself been subject to validity concerns" (p. 19, §4.1)
- Does not cover: whether a score of zero means "no bias", how a neutral point would be validated, MWEAT, or any embedding experiment.
- Effect on the earlier verdict: no change. It is a citable general statement (say what the ideal score is; validate the interpretation), one level above the draft's claim. The Table 1 passage is an example of "neutral baseline" being used without comment.
- BibTeX:
```bibtex
@article{vanderwal2024undesirable,
  title     = {Undesirable Biases in {NLP}: Addressing Challenges of Measurement},
  author    = {van der Wal, Oskar and Bachmann, Dominik and Leidinger, Alina and van Maanen, Leendert and Zuidema, Willem and Schulz, Katrin},
  journal   = {Journal of Artificial Intelligence Research},
  volume    = {79},
  pages     = {1--40},
  year      = {2024},
  publisher = {AI Access Foundation},
  doi       = {10.1613/jair.1.15195}
}
```

## Prokosch 2023, "Examining and Mitigating Gender Bias in German Word Embeddings", bachelor thesis, LMU Munich
- Copy read: `fulltext/leads/prokosch2023.pdf` (from https://epub.ub.uni-muenchen.de/103761/1/BA_Prokosch.pdf); submitted version, 10 February 2023; all 57 PDF pages. Page numbers are the printed ones (PDF page minus 4). The code and word lists are in a GitLab repository named on p. 49 (https://gitlab.lrz.de/statistics/winter22/ba_prokosch), which timed out twice; not seen.
- Status: read in full
- Bears on: §3.1 zero point; B1 (p = 0); B2 (Shift); B7 (centring); B8/B20/B21 (word lists)

**Zero point**
- What it says on the question: It states the requirement and then assumes it is met. The anchor point "should be designed to represent some sense of a justified center"; the origin of the gender subspace is then used, with no test. Scores are read as symmetry "with respect to zero". It does report that inanimate nouns sit off zero on the semantic axis, and reads that as bias in the words, not as a question about the zero. Its limitations section says inanimate nouns cannot all be assumed gender-free.
- Passages:
  - "It is sensible to assume both forms lay on opposite sites of the anchor point since the anchor point should be designed to represent some sense of a justified center." (p. 18, §3.4) [sic]
  - "For words like Staat (state, masculine), inanimate nouns, no association with the gender concepts A and B is justified." (p. 12, §3.2.2)
  - "the German word pairs for hunter, and dancer are less biased than the pairs for educator, worker, and doctor because they are more symmetric with respect to zero." (p. 23, §4.1)
  - "It is noticeable that the inanimate words Abkommen (agreement) and Staat (state), which are connected to reign, are clustered as semantically male." (p. 35, §4.3.2)
  - "These words can be considered examples of biased inanimate words." (p. 35, §4.3.2)
  - "It is an oversimplification for inanimate nouns to assume that they have no similarity to gender concepts." (p. 39, §5.1; the examples given are beard and menstruation)
  - "The methods transform the word pairs to be symmetrical to a proper center, like the origin of the semantic gender subspace." (p. 41, §5.2)
- Against the draft: the p. 39 passage is a caution for the draft's inanimate-noun check on MWEAT-0, since some inanimate nouns have a reason to lean.

**How MWEAT is computed for German**
- Renamed WPEAT (Word Pair Association Test) and changed. Eq. 3.16 (p. 13, checked on the page image) is |Σ_m |s(w_m, A, B)| − Σ_f |s(w_f, A, B)||: the absolute value is taken per word, inside the sums. Zhou et al. take it once per gender total. Cosine similarity is used (Eq. 3.10-3.11, p. 11).
- "Equation 3.16 differs from the approach of Zhou et al. (2019). This makes no difference in the calculation under the assumption that all male words are more associated with M and all female words are more associated with F." (p. 13, §3.2.2)

**B1 (p = 0)**
- "However, their approach leads to another interpretation of the p-values. This is due to the imbalance of the gender groups in the partition sets. The p-value of the WPEAT is defined as in equation 3.13, but now bootstrapping instead of permutation is used." (p. 13, §3.2.2)
- This is the nearest remark found so far to B1: it says that mixing the two genders in the partitions changes what Zhou et al.'s p-value means, and uses a different statistic and test (the link between the remark and the switch to bootstrapping is implied, not spelled out). It does not say the p-value is 0 by construction, does not mention ties, does not rerun Zhou et al.'s Table 1, and gives no detail of the bootstrap (resampling unit, number of draws).
- Reader's derivation, not in the thesis: with per-word absolute values the total T_m + T_f no longer caps the statistic, so B1's mechanism does not carry over to WPEAT.
- The thesis still prints p-values of 0.0000 in six of eight rows of Table 4.3 (p. 36).
- The conclusion contradicts the table: "Both embeddings reject the null hypothesis for both of these tests at 0.05 insignificance level using a bootstrap test." (p. 43, §6), while Table 4.3 gives 0.0511 and 0.1456 (WPEAT) and 0.3389 (WEAT) for the two Hybrid rows, and p. 37 describes these as reduced "to the insignificant level of 0.05".

**B2 (Shift) and numbers**

Table 4.3 (p. 36), about 50 occupation words, eight words per family/career group:

| Embedding | WPEAT | p | WEAT | p | WordSim |
|---|---|---|---|---|---|
| GloVe | 1.47 | 0.0000 | 0.40 | 0.0189 | NaN |
| ShiftOri_gv | 1.37 | 0.0000 | 0.34 | 0.0009 | NaN |
| FastText | 3.64 | 0.0000 | 0.433 | 0.0624 | 0.7127 |
| ShiftOri_ft | 1.90 | 0.0000 | 0.197 | 0.3441 | 0.7126 |
| DeAlign | 4.06 | 0.0000 | 0.43 | 0.0624 | 0.7089 |
| ShiftEN | 1.26 | 0.0000 | 0.20 | 0.3441 | 0.7127 |
| HybridEN | 0.38 | 0.0511 | 0.18 | 0.3389 | 0.7091 |
| HybridOri | 0.28 | 0.1456 | 0.18 | 0.3389 | 0.7091 |

- Shift Ori leaves most of the score in place: FastText 3.64 to 1.90 (−48%), GloVe 1.47 to 1.37 (−7%). Zhou et al. report 3.69 to 0.31 for Spanish; the draft's corrected-list figure is −19%. So the size of the Shift reduction did not carry over to German (different embeddings, lists and statistic, and cosine where the released code uses dot products, so the figures are not directly comparable).
- "ShiftOri for the FastText embedding reduced the bias for inanimate nouns but fails to reduce the bias for animate nouns." (p. 37, §4.4)
- The symmetry constraint behind B2 is stated: "Consequently, the male inner product should be the negative of the female inner product, which means that after projection wm and wf are symmetrical with respect to the origin." (p. 18, §3.4.1; subscripts flattened). It is not connected to the test statistic; there is no identity and no remark that the post-Shift value is fixed in advance.
- Fig. 4.1 (p. 23) with text on p. 22: masculine forms 0.04 to 0.12 from zero, feminine 0.39 to 0.50 (FastText); p. 24: 0.20 to 0.38 against 0.30 to 0.67 (GloVe). Same direction of asymmetry as Zhou et al. report.

**B7 (centring)**
- Eq. 3.20 (p. 16) centres each definitional pair at the midpoint (w_m + w_f)/2, the form Zhou et al. describe. Only the text was checked, not the code.

**B8/B20/B21 (word lists)**
- No comment on Zhou et al.'s lists and no error noted in them. The thesis builds its own German lists: 19 definitional pairs (p. 16), about 2600 nouns per grammatical gender (p. 15), about 50 occupation words (p. 36). The lists are not printed. The 19 pairs include Richter/Richterin (judge), an occupation pair (Fig. 4.7, p. 29; p. 32).

- Does not cover: any test or criticism of the zero, a rerun of Zhou et al.'s French or Spanish results, or epicene anchor words.
- Effect on the earlier verdict: no change for §3.1 zero point (now confirmed on the whole thesis). For B1 it narrows slightly: `p-zero.md` should record it as an earlier remark that Zhou et al.'s partitions affect the p-value's meaning. No change for B2, B7, B8/B20/B21; the German numbers are independent evidence that Shift Ori's large reduction is not general.
- BibTeX:
```bibtex
@thesis{prokosch2023examining,
  title       = {Examining and Mitigating Gender Bias in German Word Embeddings},
  author      = {Prokosch, David},
  type        = {Bachelor's thesis},
  institution = {Ludwig-Maximilians-Universit{\"a}t M{\"u}nchen, Department of Statistics},
  date        = {2023-02-10},
  doi         = {10.5282/ubm/epub.103761},
  url         = {https://epub.ub.uni-muenchen.de/103761/}
}
```

## Klein, Manna & Vanmassenhove 2026, "Is She Even Relevant? When BERT Ignores Explicit Gender Cues", arXiv 2605.07622
- Copy read: `fulltext/W139.pdf`; preprint v1 (8 May 2026), 32 PDF pages; main text and limitations in full, appendix word tables skimmed, reference list not read. Page numbers are PDF pages.
- Status: read in full (main text)
- Bears on: §3.1 zero point
- What it says on the question: It assumes the zero. It repeats Zhou et al.'s symmetry "with regard to the origin point" without comment. Its own score is a projection on an SVM weight vector whose sign is read as male or female. The classifier is defined with an intercept b_t (Eq. 1, p. 10), but the bias score leaves the intercept out (p. 10; Eq. 2, p. 12), so the sign is taken about the origin and not about the fitted boundary. The paper does not comment on this. (That the intercept is dropped is read from the printed equations; the code was not seen.)
- Passages:
  - "Zhou et al. (2019) conclude that asymmetric projections of occupation terms on the semantic gender direction occur, whereas symmetric projections on the grammatical gender direction are symmetric with regard to the origin point." (p. 5, §2) [sic]
  - "Positive values indicate alignment with the male class and negative values with the female class." (p. 10, §4.2)
  - "Since positive values indicate alignment with the male gender and negative values with the female, we treat the sign as a gender prediction" (p. 12, §4.3)
  - "It should be noted that these epicene forms are not explored in our study." (p. 7, §3)
- Does not cover: MWEAT or WEAT scores, any test of the neutral point, or epicene words as a reference (it names Dutch epicenes and sets them aside).
- Effect on the earlier verdict: no change. A recent example of a sign-based gender score that takes the origin as neutral.
- BibTeX:
```bibtex
@misc{klein2026is,
  title         = {Is She Even Relevant? When {BERT} Ignores Explicit Gender Cues},
  author        = {Klein, Jonas and Manna, Chiara and Vanmassenhove, Eva},
  year          = {2026},
  eprint        = {2605.07622},
  archivePrefix = {arXiv},
  primaryClass  = {cs.CL},
  url           = {https://arxiv.org/abs/2605.07622}
}
```

## Senthil Kumar B, Aravindan & Chakravarthi 2021, "An Overview of Fairness in Data – Illuminating the Bias in Data Pipeline", LT-EDI 2021, 34-45
- Copy read: `fulltext/W033.pdf`; published version (ACL Anthology 2021.ltedi-1.5); all 12 pages.
- Status: read in full
- Bears on: §3.1 zero point (mention only)
- What it says on the question: Nothing. MWEAT appears once in the text and once in a table, with no formula and no evaluation. The table files it as a measure of "bias in MT", and the text says it was used on bilingual embeddings; in Zhou et al. MWEAT is the monolingual measure in Table 1. The only criticism of a WEAT-type score is second-hand, from Ethayarajh et al. 2019.
- Passages:
  - "The bias in bilingual embeddings is observed using MWEAT and mitigated using Shift EN method." (p. 37, §2.2)
  - "MWEAT – bias in MT" (p. 41, Table 4)
  - "Using the notion of bias subspace, the WEAT shows systemic error in overestimating the bias (Ethayarajh et al., 2019)." (p. 37, §2.2)
- Does not cover: any neutral point, zero or validity question for a bias score.
- Effect on the earlier verdict: no change.
- BibTeX:
```bibtex
@inproceedings{b-etal-2021-overview,
  title     = {An Overview of Fairness in Data {--} Illuminating the Bias in Data Pipeline},
  author    = {B, Senthil Kumar and Chandrabose, Aravindan and Chakravarthi, Bharathi Raja},
  booktitle = {Proceedings of the First Workshop on Language Technology for Equality, Diversity and Inclusion},
  month     = apr,
  year      = {2021},
  address   = {Kyiv},
  publisher = {Association for Computational Linguistics},
  url       = {https://aclanthology.org/2021.ltedi-1.5/},
  pages     = {34--45}
}
```

## Puttick, Ikae, Rigotti, Fosch-Villaronga, Kharas, Søraa & Kurpicz-Briki 2025, "A systematic review of bias detection methods for non-English word embeddings and language models", Artificial Intelligence Review 58:370
- Copy read: `fulltext/W115.pdf`; published version, 56 pages.
- Status: read in part. Read: §1; §5.2 opening; §5.2.1 (WEAT, SEAT); §5.2.2 (non-English WEAT-type methods, including "Modifying WEAT metrics for gendered languages" and "Measuring grammatical gender bias", with Table 4); §5.2.3 (DirectBias); §5.2.4, the parts on grammatical gender and other uses; §5.2.9-5.2.10; §5.3.1; §6. Not read: §2-§4, §5.1, the rest of §5.2.4, §5.2.5-5.2.8 (masked-LM and completion metrics), the corpora tables in §5.3.
- Bears on: §3.1 zero point
- What it says on the question: It assumes the zero. For WEAT it says the sign of the single-word score gives the direction of bias and the magnitude its level, with no condition on what zero means. For Zhou et al. it gives the reason for |s(w, A, B)| (inanimate nouns "should not be semantically leaning") and restates the word-pair and MWEAT formulas without criticism. Its limitations section covers sensitivity to word lists and word frequency, overestimation, and entanglement with grammatical gender, not the neutral point.
- **MWEAT formula, corrected.** The typeset equations on p. 27 are Eq. 6: b_w = ||s(w_m, A, B)| − |s(w_f, A, B)|| and Eq. 7: B_MWEAT = ||Σ_{x∈X} s(x, A, B)| − |Σ_{y∈Y} s(y, A, B)||. Both have the full absolute-value bars, so the review states MWEAT as Zhou et al. do. The bars are missing from `W115.txt` and `W115.flow.txt`, which is where the earlier write-up's "no absolute values" came from. The statement that the review "drops the very feature the draft's claim is about" should be deleted.
- Passages:
  - "The sign of s(w, A, B) indicates the direction of the bias, while the magnitude indicates the level of bias." (p. 19, §5.2.1)
  - "which should not be semantically leaning towards one gender or the other" (p. 27, §5.2.2)
  - "Like the metrics in Zhou et al. (2019), Papakyriakopoulos et al. (2020), inBias does not indicate the direction of bias or to what extent encoded bias matches stereotypical bias." (p. 28, §5.2.2)
  - "a model is only considered biased if it deviates from complete (gender) neutrality" (p. 4, §1, on DirectBias)
  - "All of the bias metrics we discuss in this survey are sensitive to the choice of word lists or test sentences." (p. 50, §6.3)
  - "bias testing methods like WEAT and SEAT focus on detecting bias but cannot guarantee the absence of bias" (p. 48, §5.3.1, reporting Mulsa and Spanakis 2020)
  - "existing gender bias metrics also suffer from entanglement with grammatical gender in the case of gendered languages" (p. 50, §6.3)
- Does not cover: whether zero is neutral, MWEAT's p-values, or any rerun of Zhou et al.
- Effect on the earlier verdict: no change to the verdict; one supporting statement in it is wrong and must be removed (above). The verdict's other ground, that works describing MWEAT repeat it without questioning the zero, now applies to this review too. The p. 28 passage is a published note that Zhou et al.'s metric does not show the direction of bias, a related limit of taking absolute values.
- BibTeX:
```bibtex
@article{puttick2025systematic,
  title     = {A systematic review of bias detection methods for non-{English} word embeddings and language models},
  author    = {Puttick, Alexandre and Ikae, Catherine and Rigotti, Carlotta and Fosch-Villaronga, Eduard and Kharas, Mark W. and S{\o}raa, Roger A. and Kurpicz-Briki, Mascha},
  journal   = {Artificial Intelligence Review},
  volume    = {58},
  number    = {12},
  pages     = {370},
  year      = {2025},
  publisher = {Springer},
  doi       = {10.1007/s10462-025-11375-8}
}
```

## Schröder, Schulz, Hinder & Hammer 2024, "Semantic Properties of Cosine Based Bias Scores for Word Embeddings", ICPRAM 2024, 160-168
- Copy read: `fulltext/leads/schroder2024icpram.pdf` (from https://www.scitepress.org/Papers/2024/125772/125772.pdf); published version, 9 pages. Compared with the preprint `fulltext/leads/schroder2024.pdf` (arXiv 2401.15499v2) for the quoted passages only, as assigned.
- Status: read in part (the quoted passages and their surroundings, pp. 162-165)
- Bears on: §3.1 zero point
- What it says on the question: The passages used in `novelty/zero-point.md` are all in the published version, unchanged except for capital letters in one term.
- Passages (published pages):
  - "the bias score can only reach b0 , which indicates fairness, if the observed target is equidistant to all protected groups": unchanged; p. 162, §3.2.2 (preprint p. 4).
  - Theorem 2: published wording is "The bias score function s(t, A, B) of WEAT is Unbiased-Trustworthy."; p. 163, §4.1 (preprint p. 5, "unbiased-trustworthy").
  - Proof of Theorem 1, s(t, A, B) = cos(t, â − b̂)||â − b̂||: unchanged; p. 163, Eq. 16 (preprint p. 4).
  - Table 2 extremes 0.198 (distilroberta-base) and 5.206 (xlnet-base-uncased): unchanged; p. 165 (preprint p. 7).
- Does not cover: Zhou et al. or MWEAT; neither name occurs in the published text.
- Effect on the earlier verdict: no change. Cite the published pages and drop "published version not opened".
- BibTeX:
```bibtex
@inproceedings{schroder2024semantic,
  title     = {Semantic Properties of Cosine Based Bias Scores for Word Embeddings},
  author    = {Schr{\"o}der, Sarah and Schulz, Alexander and Hinder, Fabian and Hammer, Barbara},
  booktitle = {Proceedings of the 13th International Conference on Pattern Recognition Applications and Methods (ICPRAM 2024)},
  pages     = {160--168},
  year      = {2024},
  publisher = {SCITEPRESS},
  doi       = {10.5220/0012577200003654}
}
```
