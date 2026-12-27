# Follow-up: candidate-set size in word-translation scoring (B15), with a second question on orthogonal maps (B3)

Agent slug: `candidate-set`. Date: 2026-12-26. Earlier write-ups: `novelty/candidate-set.md` (B15), `novelty/orthogonal-alignment.md` (B3). Page numbers are the printed ones unless marked "PDF p.".

## Dinu, Lazaridou & Baroni 2015, "Improving zero-shot learning by mitigating the hubness problem", ICLR 2015 workshop track
- Copy read: `fulltext/leads/dinu2015.pdf`; arXiv 1412.6568v3, 15 Apr 2015 (headed "Accepted as a workshop contribution at ICLR 2015"); all 10 pages. Figures 1, 2 (right panel), 3 (right panel) and 4 are plots and were read from captions and text only.
- Status: read in full
- Bears on: B15; B3 (nothing)
- What it says on the question: (a) It states its candidate set (the whole 200,000-word Italian vocabulary), gives a reason for searching all of it, and argues against filtering low-frequency targets out. It shows that many wrong top-1 answers are low-frequency "garbage" hubs, which is a mechanism by which dropping the low-frequency part of a vocabulary could raise accuracy; the paper does not draw that consequence or test it. Its only comparability remark, about Mikolov et al. (2013b), is about the frequency of the test words, not candidate-set size. It has no warning that an accuracy gain may reflect the evaluation setup. (b) None: the map is an unconstrained (ridge or least-squares) regression, and monolingual quality after mapping is not discussed.
- Passages:
  - "considering all 200, 000 items in the target space as potential neighbours (as any of them could be the right translation of a test word)" (p. 3, §2)
  - "For each test element we query the entire (200,000) target space and report translation accuracies." (p. 5, §3.1)
  - "The elements with the largest hub score are shown in Figure 3 (left). As can be seen, they tend to be “garbage” low-frequency words. However, in any realistic setting such low-frequency terms should not be filtered out, as good translations might also have low frequency." (p. 5, §3.1)
  - "Although not directly comparable, the absolute numbers we obtain are in the range of those reported by Mikolov et al. (2013b), whose test data correspond, in terms of frequency, to those in our first 2 bins." (p. 5, §3.1)
  - "The bilingual lexicon acquisition literature generally tests on very frequent words only. Translating medium or low frequency words is however both more challenging and useful." (p. 5, §3.1)
- Does not cover: any comparison of the same embeddings at two candidate-set sizes; any bias question; orthogonal maps.
- Effect on the earlier verdict: B15 strengthens slightly: an earlier (2015) statement of the 200,000-target set-up, plus an explicit objection to filtering low-frequency targets. The verdict (no work states that scores at different sizes must not be compared) stands. B3 no change.
- BibTeX: see end of file (`dinu2015improving`).

## Glavaš, Litschko, Ruder & Vulić 2019, "How to (Properly) Evaluate Cross-Lingual Word Embeddings: On Strong Baselines, Comparative Analyses, and Some Misconceptions", ACL 2019, pp. 710–721
- Copy read: `fulltext/leads/glavas2019.pdf`; published version (ACL Anthology P19-1070); all 12 pages. The paper points to an appendix with per-pair results; it is not in this PDF and was not read.
- Status: read in full (main paper)
- Bears on: B15; B3
- What it says on the question: (a) It states outright that word-translation evaluation setups are "not directly comparable" and that this hinders interpretation of results. The differences it names are language pairs and training and evaluation dictionaries, plus the metric and missing significance tests; it does not name candidate-vocabulary size. It fixes 200K words per language for every model. It also criticises treating small gains (its example is 1% P@1) as relevant without a significance test, which bears on a +1.5 difference. It warns that word-translation accuracy may not track downstream quality, which is a different point from a setup artifact. (b) It does not state that an orthogonal map preserves monolingual similarities. It states the contrapositive side: relaxing orthogonality (RCSLS) "allows for distortions of the source embedding space". It lists VecMap's pre- and post-processing steps but does not say that they change monolingual scores.
- Passages:
  - "CLE models are commonaly evaluated only in bilingual lexicon induction (BLI), and even the BLI task includes a variety of evaluation setups which are not directly comparable, hindering our ability to correctly interpret the key results." (p. 718, §5; "commonaly" is in the original)
  - "At the moment, it is virtually impossible to directly compare all recent projection-based CLE models on BLI due to the lack of a common evaluation protocol: different papers consider different language pairs and employ different training and evaluation dictionaries." (p. 711, §1)
  - "We trim all vocabularies to the 200K most frequent words." (p. 714, §3)
  - "Yet, most current work" [...] "provides no significance testing, declaring limited numeric gains (e.g., 1% P @1) to be relevant." (pp. 714–715, §3; the sentence runs across the page break)
  - B3: "All other models induce an orthogonal projection (using given or induced dictionaries), minimizing the post-projection Euclidean distances between aligned words. In contrast, by maximizing CSLS, RCSLS relaxes the orthogonality condition imposed on the projection. This allows for distortions of the source embedding space after projection." (p. 718, §4.4)
  - B3, steps in VecMap: "It adopts both multi-step pre-processing: unit length normalization, mean centering, and ZCA whitening (Bell and Sejnowski, 1997); and multiple post-processing steps: cross-correlational reweighting, de-whitening, and dimensionality reduction (Artetxe et al., 2018a)." (p. 713, §2.2)
- Does not cover: the effect of candidate-set size on P@k or MAP; the same embeddings scored at two sizes; bias.
- Effect on the earlier verdict: B15 strengthens the general belief: this is a citable published warning that word-translation scores from different setups are not directly comparable. The candidate-set case remains unnamed. B3 no change (one more source for the converse, alongside Joulin et al. 2018).
- BibTeX: see end of file (`glavas2019properly`).

## Vulić, Glavaš, Reichart & Korhonen 2019, "Do We Really Need Fully Unsupervised Cross-Lingual Embeddings?", EMNLP-IJCNLP 2019, pp. 4407–4418
- Copy read: `fulltext/leads/vulic2019.pdf`; published version (ACL Anthology D19-1449), identity confirmed from the title page; all 12 pages. The supplemental per-pair results are not in this PDF and were not read.
- Status: read in full (main paper)
- Bears on: B15; B3
- What it says on the question: (a) It uses the 200K convention and says nothing about scores depending on candidate-set size. The closest passage is about training: during self-learning the vocabularies are cut to the most frequent words to avoid spurious infrequent neighbours. That is the mechanism the draft relies on, stated for dictionary induction and not for scoring. It gives a parallel case of a reported advantage being attributed to unequal comparison conditions (pre- and post-processing left out of the baselines), not to the method. (b) It does not say that orthogonal maps preserve monolingual similarities. It lists the steps that accompany the orthogonal map (length normalisation, mean centring, whitening, de-whitening, symmetric re-weighting) and says they can matter greatly for performance, meaning word translation, not monolingual scores.
- Passages:
  - "First, the vocabularies of X and Z are cut to the top k most frequent words." with footnote 3: "This is done to prevent spurious nearest neighbours consisting of infrequent words with unreliable vectors." (p. 4409, §2.2)
  - "We trim all vocabularies to the 200K most frequent words." (pp. 4410–4411, §3)
  - "This also suggests that the main reason why UNSUPERVISED approaches were considered on-par with supervised approaches in prior work (Conneau et al., 2018a; Artetxe et al., 2018b) is because they were not compared under fair circumstances" (p. 4411, §4)
  - B3: "While such techniques are often overlooked in model comparisons, they may have a great impact on the model’s final performance, as we validate in §4." (pp. 4409–4410, §2.2); S1 to S4 are defined on p. 4410.
- Argues against the draft's framing (weakly): footnote 5, p. 4410, treats word translation as "a strong indicator of CLWE quality also for downstream tasks". This assumes a common setup, so it does not contradict B15.
- Does not cover: candidate-set size at scoring time; bias.
- Effect on the earlier verdict: B15 no change (footnote 3 is usable as a source for the mechanism only). B3 no change. Reader's inference, not the paper's statement: the re-weighted maps in footnote 4 are not orthogonal, so the full pipeline would change monolingual dot products.
- BibTeX: see end of file (`vulic2019unsupervised`).

## Ruder, Vulić & Søgaard 2019, "A Survey of Cross-lingual Word Embedding Models", JAIR 65, pp. 569–631
- Copy read: `fulltext/leads/ruder2019.pdf`; arXiv 1706.04902v4 (6 Oct 2019) in JAIR layout with JAIR page numbers (62 PDF pages, ending at p. 630; the journal range is 569–631, so quote page numbers should be checked against the JAIR PDF before print).
- Status: read in part. Read in full: §1, §6.1 to §6.2 (word-level models: mapping methods, orthogonality, seed lexicon, refinement, retrieval), §9 (multilingual), §10 (evaluation), §11 (applications and benchmarks), §12 (challenges), §13. Not read: §2 to §5 beyond their opening pages, §7 (sentence-level) and §8 (document-level).
- Bears on: B15; B3
- What it says on the question: (a) It contains an explicit warning, missed by the earlier keyword search, that filtering the source and target words makes the task easier and biases the evaluation. The filter it names is part of speech, not frequency or vocabulary size, and it does not say whether the filtered target words are the search candidates or the test pairs. In the sections read, it does not state a conventional candidate-set size, say that scores depend on that size, or say that scores from different sizes are not comparable. It adds that P@k says nothing about monolingual distances. (b) Yes: it states that monolingual distances are preserved when the map is orthogonal, and credits Artetxe et al. (2016) with "monolingual invariance". It mentions optional whitening and de-whitening steps without saying that they change monolingual scores.
- Passages:
  - "Most previous work (Vulić & Moens, 2013a; Gouws et al., 2015; Mikolov et al., 2013b) filters source and target words based on part-of-speech, though this simplifies the task and introduces bias in the evaluation." (p. 611, §10.2)
  - "Note that these metrics only evaluate cross-lingual neighbors, not whether monolingual distances between words reflect synonymy relations. In other words, a random pairing of translation equivalents in vector space would score perfect precision in bilingual dictionary induction tasks." (p. 614, §11, "Multi-modal and cognitive approaches to evaluation")
  - B3: "The distances in all monolingual spaces remain preserved by constraining the transformation to be orthogonal." (p. 605, §9.1, on Smith et al. 2017)
  - B3: "This constraint is motivated by Xing et al. (2015) to preserve length normalization. Artetxe et al. (2016) motivate orthogonality as a means to ensure monolingual invariance." (p. 584, §6.1.1)
- Does not cover: any numeric comparison across candidate sets; bias.
- Effect on the earlier verdict: B15 changes in part. The earlier statement that no work read states the warning "as an evaluation pitfall" should be narrowed: this survey does so for part-of-speech filtering of source and target words. Vocabulary size as such, and non-comparability across sizes, remain unstated. The survey is now worth citing beside Czarnowska et al. 2019. B3 strengthens the view that the premise is textbook knowledge; nothing on bias scores.
- BibTeX: see end of file (`ruder2019survey`).

## Irvine & Callison-Burch 2017, "A Comprehensive Analysis of Bilingual Lexicon Induction", Computational Linguistics 43(2), pp. 273–310
- Copy read: `fulltext/leads/irvine2017.pdf`; published version (J17-2001). Main text pp. 273–307, including §3 (setup, with §3.6), §4 and §5 (evaluation), §6 (comparison with MCCA), §7 and §8.
- Status: read in full (main text). The plots in Figures 6 to 9 were read from captions and discussion only.
- Bears on: B15; B3 (nothing)
- What it says on the question: (a) §3.6 is two sentences and a table: it reports how many English candidates were ranked for each source language, and the numbers differ widely (34,289 for Gujarati to 286,774 for Swedish), set by a frequency threshold of ten. The paper compares accuracy across languages (Table 12) without relating it to these counts or cautioning about them. Its warning about easier setups concerns the frequency of the source (query) words. In §6 it gives both systems the same data and the same 1,000-pair test lexicons, and scores source words only against the target words of that lexicon; it does not remark on how small that candidate set is.
- Passages:
  - "Table 8 shows the number of English words that we consider as candidate translations of the foreign source words for each foreign language. All of these English words are ranked by the 18 monolingual signals for each of the 24 languages." (p. 288, §3.6)
  - "Number of candidate English words, by source language. English candidates appear at least ten times in the monolingual corpora." (p. 290, Table 8 caption)
  - "Previous work in bilingual lexicon induction only reports results on inducing translations for the most frequent source language words, completely avoiding any scalability or data sparsity issues. Because those word counts are not sparse, that task is much easier than inducing translations for a randomly drawn set of words." (p. 275, §1)
  - "We then use the learned model to score all words in the source test lexicon paired with all words in the target test lexicon." (p. 303, §6)
- Argues against a blanket version of the draft's point: footnote 7, p. 294, reports that one kind of candidate restriction had no effect: "In practice, we further limit the set to those that occur in the top-1,000 ranked list according to at least one of our signals. Because words outside of these top-1,000 lists are extremely unlikely to end up with a relatively high prediction score, doing so does not impact our performance but speeds up the prediction step." This prunes per query by score, so the strong competitors stay in; a frequency cut-off can remove them. The draft should say "restricting to the most frequent words", not that any smaller candidate set raises accuracy.
- Does not cover: embeddings or alignment maps (the vectors are count-based); accuracy as a function of candidate-set size; orthogonal maps ("orthogonal" in this paper means uncorrelated signals).
- Effect on the earlier verdict: B15 no change. It is a precedent for reporting candidate counts per condition, not a source for the warning. B3 no change.
- BibTeX: see end of file (`irvine2017comprehensive`).

## Overall
- B15: the five works do not contain the specific point (same embeddings, two candidate-set sizes, different P@k; scores not comparable across sizes). They do supply two citable general warnings that the earlier write-up lacked: Ruder et al. 2019, p. 611 (filtering source and target words simplifies the task and biases evaluation) and Glavaš et al. 2019, p. 718 (setups not directly comparable). "General warning known" is therefore better supported than the earlier assessment said; the application to Zhou et al.'s Table 2 was not found in these works.
- The 200,000-word target vocabulary is stated in Dinu et al. 2015, Glavaš et al. 2019 and Vulić et al. 2019, in addition to Conneau et al. 2018.
- B3: Ruder et al. 2019, p. 605, states the premise in one sentence; none of the five applies it to a bias score.

## BibTeX
Checked 2026-12-26 against the ACL Anthology (three entries), Crossref (JAIR) and arXiv (Dinu et al.).

```bibtex
@inproceedings{dinu2015improving,
  title         = {Improving zero-shot learning by mitigating the hubness problem},
  author        = {Dinu, Georgiana and Lazaridou, Angeliki and Baroni, Marco},
  booktitle     = {Proceedings of the International Conference on Learning Representations ({ICLR}), Workshop Track},
  year          = {2015},
  eprint        = {1412.6568},
  archivePrefix = {arXiv},
  primaryClass  = {cs.CL},
  url           = {https://arxiv.org/abs/1412.6568}
}

@inproceedings{glavas2019properly,
  title     = {How to (Properly) Evaluate Cross-Lingual Word Embeddings: On Strong Baselines, Comparative Analyses, and Some Misconceptions},
  author    = {Glava{\v{s}}, Goran and Litschko, Robert and Ruder, Sebastian and Vuli{\'c}, Ivan},
  booktitle = {Proceedings of the 57th Annual Meeting of the Association for Computational Linguistics},
  year      = {2019},
  address   = {Florence, Italy},
  publisher = {Association for Computational Linguistics},
  pages     = {710--721},
  doi       = {10.18653/v1/P19-1070},
  url       = {https://aclanthology.org/P19-1070/}
}

@inproceedings{vulic2019unsupervised,
  title     = {Do We Really Need Fully Unsupervised Cross-Lingual Embeddings?},
  author    = {Vuli{\'c}, Ivan and Glava{\v{s}}, Goran and Reichart, Roi and Korhonen, Anna},
  booktitle = {Proceedings of the 2019 Conference on Empirical Methods in Natural Language Processing and the 9th International Joint Conference on Natural Language Processing ({EMNLP}-{IJCNLP})},
  year      = {2019},
  address   = {Hong Kong, China},
  publisher = {Association for Computational Linguistics},
  pages     = {4407--4418},
  doi       = {10.18653/v1/D19-1449},
  url       = {https://aclanthology.org/D19-1449/}
}

@article{ruder2019survey,
  title   = {A Survey of Cross-lingual Word Embedding Models},
  author  = {Ruder, Sebastian and Vuli{\'c}, Ivan and S{\o}gaard, Anders},
  journal = {Journal of Artificial Intelligence Research},
  volume  = {65},
  pages   = {569--631},
  year    = {2019},
  doi     = {10.1613/jair.1.11640}
}

@article{irvine2017comprehensive,
  title   = {A Comprehensive Analysis of Bilingual Lexicon Induction},
  author  = {Irvine, Ann and Callison-Burch, Chris},
  journal = {Computational Linguistics},
  volume  = {43},
  number  = {2},
  pages   = {273--310},
  year    = {2017},
  doi     = {10.1162/COLI_a_00284},
  url     = {https://aclanthology.org/J17-2001/}
}
```
