# Reading list: suggested Zotero additions

Checked against your Zotero library on 2026-12-21 by author or title search (read-only; nothing was added or changed). "Not in Zotero" means the search found no matching item, so an item filed under an unusual title could have been missed. Full references are in `sources.bib`; work ids (W…) refer to rows in `citing-works.csv`.

## Suggested additions (the first two tables were added to Zotero on 2026-12-26, tagged `role:zhou2019-prior-work` and `review:zhou2019-usage`)

### Earlier work that bears on the draft's own claims (from the novelty check)

| Work | Why add it | Entry in `novelty.md` |
| --- | --- | --- |
| Blanton & Jaccard 2006, "Arbitrary Metrics in Psychology", *American Psychologist* 61(1) | Makes the zero-point argument for the IAT, the measure WEAT is modelled on; the closest earlier statement of §3.1 | Zero point |
| Blanton & Jaccard 2006, "Arbitrary Metrics Redux", *American Psychologist* 61(1), 62–71 | Their rejoinder; says there is "no convincing evidence for a rational zero in the IAT measure to date" (p. 70) and also that a scale without a true zero is not thereby faulty (p. 64) | Zero point |
| Greenwald, Nosek & Sriram 2006, "Consequential Validity of the Implicit Association Test" | The reply defending the zero; the strongest counter-position to cite | Zero point |
| Greenwald et al. 2022, "Best research practices for using the Implicit Association Test" | Current recommended IAT practice, for how the zero is treated today | Zero point |
| Dobrzeniecka & Urbaniak 2024, "A Bayesian Approach to Uncertainty in Word Embedding Bias Estimation", *Computational Linguistics* 50(2) | Questions reading WEAT-style scores against a fixed neutral point in embeddings | Zero point |
| Hemerik & Goeman 2018, "Exact testing with random permutations" | Formal basis for why a random-permutation p-value cannot be zero | p = 0 (B1) |
| Artetxe, Labaka & Agirre 2016, "Learning principled bilingual mappings of word embeddings while preserving monolingual invariance" | States that an orthogonal map leaves monolingual geometry unchanged; the credit owed for B3 | Orthogonal alignment (B3) |
| Czarnowska et al. 2019, "Don't Forget the Long Tail!" | Shows bilingual lexicon induction scores depend on the evaluation vocabulary; better support for B15 than Kementchedjhieva et al. | Candidate set (B15) |
| Kementchedjhieva, Hartmann & Søgaard 2019, "Lost in Evaluation" | The lead you named; note it does not discuss candidate vocabulary size, so cite it only for benchmark problems in general | Candidate set (B15) |
| Ruder et al. 2018, "A Discriminative Latent-Variable Model for Bilingual Lexicon Induction" | Candidate-set and hubness effects in lexicon induction | Candidate set (B15) |

### Citing works worth your own reading (from the coding)

| Work | Why read it |
| --- | --- |
| W119: Mourad et al. 2025, "Detecting gender bias in Arabic text through word embeddings", *PLoS ONE* | The heaviest user found: translates about 6,000 of the paper's French nouns into Arabic, borrows the two-direction approach, and uses a metric with MWEAT's difference-of-absolute-values form without citing MWEAT at that point. Both coders marked its conclusions as depending on the symmetry standard (§3.1 zero point). |
| W044: Dumitrescu et al. 2021, "LiRo: Benchmark and leaderboard for Romanian language tasks", NeurIPS 2021 | Uses MWEAT as a leaderboard metric (baseline 2.57) and compares it with the paper's 3.69 and 2.34. Both coders noted the printed formula differs from the paper's, so the numbers may not be the same statistic. |
| W014: Basta, Costa-jussà & Casas 2020, "Extensive study on the underlying gender bias in contextualized word embeddings", *Neural Computing and Applications* | Adopts the LDA grammar direction and the projection that gives the semantic direction for Spanish; both coders marked its Spanish results as depending on them (B9, B13). |
| W046: Pestova 2021, "Measuring Gender Bias in Word Embeddings for Russian Language" | Says the paper showed WEAT "is suitable for the analysis of WE for languages with grammatical gender" and uses that to justify standard WEAT on Russian. |
| W051: Malik et al. 2022, "Socially Aware Bias Measurements for Hindi Language Representations", NAACL | Uses the orthogonalised semantic gender direction for debiasing and extends it to religion (Appendix E of that paper). |
| W109: Friðriksdóttir & Einarsson 2024, "Gendered Grammar or Ingrained Bias? Exploring Gender Bias in Icelandic Language Models", LREC-COLING | Repeats as a result that inanimate nouns were measured and found semantically neutral, the score B5 says was never reported. |
| W089: Beattie et al. 2023, "Evaluation Framework for Understanding Sensitive Attribute Association Bias in Latent Factor Recommendation Algorithms" | Describes the paper as having "trained SVC models", which matches the released code and not the paper's LDA description (B9). Shows the method travelling outside NLP. |
| W056 and W057: Alemany et al. 2022 (two papers from one project) | Three critiques each, all about technical complexity as a barrier for domain experts; also an uncited *enfermera/enfermero* comparison that one coder read as MWEAT-like. |
| W028: Garrido-Muñoz et al. 2021, "A Survey on Bias in Deep NLP", *Applied Sciences* | Widely read survey; cites the two-direction claim as the reason for a wording choice in its own definition of bias, and cites the paper under an alternative title (see `SUMMARY.md`). |
| W091: Kyjánek 2023, PhD thesis proposal | Reports that English "nurse" is closer to the feminine Spanish form; check against the original paper's Figure 2 and your §2.1 wording. |

### Added by the follow-up reading round (2026-12-26)

Added to Zotero on 2026-12-26 (Ravfogel et al. 2020 was already there and was only tagged). Notes and passages are in `novelty/followup/`; references in `novelty/followup/followup.bib`.

| Work | Why add it | Finding |
| --- | --- | --- |
| Blanton, Jaccard, Strauts, Mitchell & Tetlock 2015, "Toward a Meaningful Metric of Implicit Prejudice", *Journal of Applied Psychology* (you supplied the PDF) | Locates behavioural neutrality on the IAT scale and re-centres the score; closest earlier work to MWEAT-0 | Zero point |
| Blanton, Jaccard & Burrows 2015, *Assessment* | Asks for an empirically based zero point that may differ from the observed zero (p. 438) | Zero point |
| Cvencek et al. 2020, *Personality and Social Psychology Bulletin* | The counter-position: reports the IAT zero as valid and disputes the 2015 method | Zero point |
| Hall Maudslay et al. 2019, "It's All in the Name", EMNLP | The definition of bias sets "the yardstick by which success is determined"; same proceedings as Zhou et al. | Shift identity (B2) |
| Ravfogel et al. 2020, "Null It Out", ACL | States the by-construction property for its own projection | Shift identity (B2) |
| Doval et al. 2018, "Improving Cross-Lingual Word Embeddings by Meeting in the Middle", EMNLP | Says VecMap and MUSE do not transform the monolingual spaces | Orthogonal alignment (B3) |
| Ruder, Vulić & Søgaard 2019, "A Survey of Cross-lingual Word Embedding Models", *JAIR* | Filtering evaluated words "introduces bias in the evaluation"; also the invariance statement | B15, B3 |
| Glavaš et al. 2019, "How to (Properly) Evaluate Cross-Lingual Word Embeddings", ACL | Word-translation setups "are not directly comparable" | Candidate set (B15) |
| Husse & Spitz 2022, "Mind Your Bias", Findings of EMNLP | A code error moved bias scores sharply; repairing word sets changed little | Word lists |
| Rodrigues et al. 2020, "Reproduction and Revival of the Argument Reasoning Comprehension Task", LREC | Scores reproduced, then fell on corrected data | Replication framing |
| Prokosch 2023, bachelor thesis, LMU Munich | Applies Zhou et al.'s measures and Shift to German; not in the citation indexes | Downstream reuse |
| Morote Martínez et al. 2025, *Procesamiento del Lenguaje Natural* 75 | Adapts the paper's notebook code and word sets for Spanish; not in the citation indexes | Downstream reuse, B7 |

Not available, so not suggested: Goodman et al. 2016; the statistics textbooks (Lehmann & Romano; Pesarin & Salmaso; Good).

## Already in Zotero (no action)

Ethayarajh, Duvenaud & Hirst 2019; Phipson & Smyth 2010; Bolukbasi et al. 2016; Gonen & Goldberg 2019; Gonen, Kementchedjhieva & Goldberg 2019; Conneau et al. 2018; Lauscher et al. 2020; Lauscher & Glavaš 2019; Antoniak & Mimno 2021; Zhang, Sneyd & Stevenson 2020; Du, Fang & Nguyen 2021; Belz et al. 2021; Cohen et al. 2018; Schröder et al. 2021; Zhao et al. 2020 (W015); Xiao & Li 2026 (W134); Blodgett et al. 2020 (W018).

## Check your own entry

- (Done 2026-12-26: the entry now has the published title and type; the citation key is unchanged.) Omrani Sabbaghi & Caliskan 2022 (W071) was in Zotero as "Disentangling Grammatical Gender Signals in Embeddings", filed as a generic document. The published AIES 2022 title is "Measuring Gender Bias in Word Embeddings of Gendered Languages Requires Disentangling Grammatical Gender Signals". The draft's citation key (`omranisabbaghi.caliskan-disentangling-2022`) follows the short title.
- (Done 2026-12-26: added to Zotero.) Schröder et al. 2024, "Semantic Properties of Cosine Based Bias Scores for Word Embeddings" (arXiv 2401.15499) was read for the novelty check; I found only the 2021 paper in Zotero.
