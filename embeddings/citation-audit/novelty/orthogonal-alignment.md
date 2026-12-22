# An orthogonal alignment cannot change Table 1's within-language statistic, so De-Align must equal Original and Hybrid must equal Shift (B3)

## What the draft claims

Draft Section 3.4 and Appendix D.5 (and row B3 of Appendix B). De-Align and Hybrid apply an orthogonal map `Q` (`QᵀQ = I`) to the Spanish (or French) vectors. Such a map preserves every dot product between vectors of the same language, and Table 1's MWEAT statistic uses only Spanish-internal dot products, so De-Align must equal Original (3.6918) and Hybrid Ori must equal Shift Ori. Zhou et al.'s Table 1 prints Hybrid Ori 0.3090 equal to Shift Ori 0.3090, as the argument requires, but De-Align 3.5748 against Original 3.6918. The draft's own Procrustes rebuild reproduces the equalities to 1e-10 and leaves the source of 3.5748 undetermined because the alignment code was not released. The draft concludes that anything De-Align changes comes from the English side, so an alignment-based mitigation can only be evaluated cross-lingually.

No kickoff belief was recorded for this finding.

## Nearest earlier work

Closest first. Every passage below was read in the full text saved under `fulltext/leads/`.

- **Lauscher, Glavaš, Ponzetto, Vulić, 2020, "A General Framework for Implicit and Explicit Debiasing of Distributional Word Vector Spaces", AAAI 2020, 34(05), pp. 8131 to 8138 (arXiv 1909.06092, v1 2019-09-13; v2 read).**
  - Location: "Bias-Alignment Model (BAM)" with footnote 7, and "Cross-Lingual Transfer of Debiasing" with footnote 8, p. 3 of the arXiv version (`lauscher2020.txt` L160 to L206).
  - Passage 1: "We then learn the orthogonal map W_X = UV⊤, where UΣV⊤ is the singular value decomposition of X_T2 X_T1⊤. Since W_X is orthogonal, the projection X′ = XW_X is isomorphic to the original space X, and thus equally biased."
  - Passage 2 (footnote 7): "an orthogonal projection W (X′ = WX) preserves all distances in X, making X′ isomorphic to X."
  - Passage 3: "The idea behind this model stems from the research on projection-based cross-lingual word embeddings (CLWEs), where an orthogonal mapping between monolingual embedding spaces is learned from a set of word translations (Smith et al. 2017; Glavaš et al. 2019)."
  - Passage 4 (footnote 8): "Note that we obtain the cross-lingual projection W_CL in the similar way as debiasing projection W_X in BAM".
  - Covers: an explicit statement, in the debiasing literature, that an orthogonally mapped embedding space is "equally biased" because the map preserves all distances; the same paper builds its cross-lingual map by the same Procrustes method and says so.
  - Does not cover: the consequence drawn for a monolingual bias score measured after cross-lingual alignment (the remark is made about the paper's own debiasing map, and the cross-lingual experiments report bias only after a debiasing model is composed with the map); Zhou et al., whom the paper does not cite. The arXiv v1 is dated eight days after Zhou et al.'s arXiv v1 (2019-09-05).

- **Artetxe, Labaka, Agirre, 2016, "Learning principled bilingual mappings of word embeddings while preserving monolingual invariance", EMNLP 2016, pp. 2289 to 2294.**
  - Location: Section 2.1, p. 2290; Table 1 and Section 3, p. 2292.
  - Passage 1: "Monolingual invariance is needed to preserve the dot products after mapping, avoiding performance degradation in monolingual tasks (e.g. analogy). This can be obtained requiring W to be an orthogonal matrix (WᵀW = I)."
  - Passage 2 (Table 1, monolingual analogy accuracy): "Original embeddings - 76.66%"; "Orthogonal mapping 36.73% 76.66%"; "Unconstrained mapping 34.93% 73.80%"; "+ mean centering 39.27% 76.59%".
  - Passage 3: "The results show that the orthogonality constraint is key to preserve monolingual performance".
  - Covers: the premise as a named design property ("monolingual invariance") of orthogonal cross-lingual maps, and a published table in which a within-language score is identical before and after an orthogonal mapping and changes when the map is unconstrained or when centring is added as preprocessing.
  - Does not cover: bias scores.

- **Conneau, Lample, Ranzato, Denoyer, Jégou, 2018, "Word Translation Without Parallel Data", ICLR 2018 (arXiv 1710.04087v3 read). This is the MUSE method Zhou et al. name as their alignment.**
  - Location: Section 3.3, p. 5 (`conneau2018.txt` L292 to L303).
  - Passage 1: "it ensures that the monolingual quality of the embeddings is preserved. Indeed, an orthogonal matrix preserves the dot product of vectors, as well as their ℓ2 distances, and is therefore an isometry of the Euclidean space (such as a rotation)."
  - Passage 2 (on the unsupervised training update, Eq. 7): "This method ensures that the matrix stays close to the manifold of orthogonal matrices after each update. In practice, we observe that the eigenvalues of our matrices all have a modulus close to 1, as expected."
  - Covers: the premise, stated for the exact alignment tool Zhou et al. cite ("MUSE (Conneau et al., 2018) that align English" embeddings, `zhou2019.txt` L289, L359 to L360).
  - Does not cover: bias scores. Passage 2 matters for the draft: the adversarially trained map is described as close to orthogonal, not exactly orthogonal.

- **Joulin, Bojanowski, Mikolov, Jégou, Grave, 2018, "Loss in Translation: Learning Bilingual Word Mapping with a Retrieval Criterion", EMNLP 2018, pp. 2979 to 2984.**
  - Location: Section 2 p. 2980; Section 4 p. 2981; Section 4.5 p. 2983.
  - Passages: "The linear mapping W is constrained to be orthogonal, i.e. such that W⊤W = Id, where Id is the d-dimensional identity matrix. This choice preserves distances between word vectors, and likewise word similarities." "Interestingly, RCSLS achieves a better performance without constraints (+0.8%) for all pairs." "Non-orthogonal mapping of word vectors changes their dot products. We evaluate the impact of this mapping on word analogy tasks".
  - Covers: the premise and its converse; a non-orthogonal aligner (RCSLS) does change within-language scores.
  - Does not cover: bias scores.

- **Zhao, Mukherjee, Hosseini, Chang, Awadallah, 2020, "Gender Bias in Multilingual Embeddings and Cross-Lingual Transfer", ACL 2020, pp. 2896 to 2907.**
  - Location: Section 2 p. 2897; Eq. 1 and Table 1 pp. 2898 to 2900; Section 3.3 p. 2901; Appendix A.1 p. 2906.
  - Passages: "Comparing to Zhou et al. (2019), we show that a different choice of alignment target can help to reduce the bias in multilingual embeddings from both intrinsic and extrinsic perspectives." (p. 2897). "the bias in ES embeddings increases to 0.0889 when aligned to EN while only 0.0634 when aligned to DE." (p. 2900). "For all other embeddings aligned to a target space other than EN, we adopt the RCSLS alignment model (Joulin et al., 2018)" (p. 2899). "We use the default hyperparameters in the RCSLS alignment model" (p. 2906). "Xing et al. (2015) argue that there are some inconsistencies in directly learning the linear mapping. To solve those limitations, they constrain the embeddings to be normalized and enforce an orthogonal transformation." (p. 2897). "Similar to Zhou et al. (2019), we find that when we align other embeddings to the ENDEB space, we can reduce the bias in those embeddings." (p. 2901).
  - Covers: the closest follow-up to Zhou et al.'s alignment mitigation. It reports a within-language bias score (inBias, Spanish occupations against Spanish gender seed words) before and after alignment and finds statistically significant changes.
  - Does not cover: any statement that an orthogonal map would leave such a score unchanged. The paper mentions orthogonal transformations once, in related work, and its aligner is RCSLS, which Joulin et al. describe as changing dot products when unconstrained.

- **Lauscher and Glavaš, 2019, "Are We Consistently Biased? Multidimensional Analysis of Biases in Distributional Word Vectors", *SEM 2019, pp. 85 to 91.**
  - Location: Section 2.2 p. 86; Section 3 pp. 87 to 88; Section 4 p. 89.
  - Passages: "We then compute the orthogonal matrix W that minimizes the Euclidean distance between X_S W and X_T (Smith et al., 2017): W = UV⊤". "For every two languages, L1 and L2 (e.g., DE and IT), we create two cross-lingual bias tests: we pair (1) target translations in L1 with L2 translations of attributes [...] and vice versa". "Generally, the bias effects of bilingual spaces are in between the bias effects of the two corresponding monolingual spaces (cf. Table 5): this means that we can roughly predict the amount of bias in a cross-lingual embedding space from the same bias effects of corresponding monolingual spaces."
  - Covers: bias measured in orthogonally aligned spaces, published before Zhou et al., with every aligned-space test built cross-lingually (targets from one language, attributes from the other). This is the evaluation design the draft's conclusion points to.
  - Does not cover: a same-language test re-run after alignment, or a statement that it would be unchanged.

- **Zhou et al., 2019, the paper under replication.**
  - Location: Section 3.3, p. 5280; Table 1, p. 5281.
  - Passage: "the alignment places the two gender forms of the words in a more symmetric positions in the vector space after the alignment."
  - Covers: the paper's stated mechanism for De-Align, a change in the relative positions of the two Spanish forms.
  - Does not cover: how that could occur under a map that preserves all Spanish-internal dot products. Table 1 itself prints French Original 2.3437 and De-Align 2.3436, and Hybrid Ori equal to Shift Ori in both languages (0.3090 and 0.2446); only Spanish De-Align (3.5748 against 3.6918) departs.

## Evidence against the finding

- The premise and its use are standard: Artetxe et al. (2016) name the property "monolingual invariance" and print a table in which a monolingual score is unchanged to four digits under an orthogonal map, and Conneau et al. (2018) state it for MUSE. Lauscher et al. (2020) draw the bias consequence in one clause ("and thus equally biased"). A referee is likely to see the mathematical step as known, and the draft's contribution as the observation that Zhou et al.'s Table 1 reports a monolingual statistic for an alignment-based method and that one printed value is inconsistent with the invariance.
- "Must equal" holds only if the map applied was exactly orthogonal and nothing else was done to the Spanish vectors. Conneau et al. describe the adversarially trained map as staying "close to the manifold of orthogonal matrices", and Artetxe et al.'s Table 1 shows that preprocessing (mean centring) moves a monolingual score slightly (76.66% to 76.59%) even with an orthogonal map. Zhou et al. do not say which MUSE mode, dictionary or preprocessing they used and the alignment code is not released, so an approximately orthogonal map or a normalisation step is a possible source of a small difference. Whether it could produce a 3 per cent change (3.6918 to 3.5748) while French changes in the fourth decimal is not something the works read can settle. The draft already says the source is undetermined; it should keep that wording and avoid implying an error.
- Zhao et al. (2020), with authors in common with Zhou et al., report significant changes in a within-language score after alignment. This does not contradict the draft, because their aligner is not orthogonal, but a reader who knows that paper may take it as evidence that alignment does change monolingual bias. The draft would need to say that the invariance is specific to orthogonal maps.
- The French row of Zhou et al.'s Table 1 (2.3437 against 2.3436) and both Hybrid Ori entries agree with the invariance. The inconsistency rests on a single printed number.

## Not accessible

None. All works above were open access. Not read, so not used as evidence: Smith et al. 2017 ("Offline bilingual word vectors, orthogonal transformations and the inverted softmax"), cited by Lauscher and Glavaš and by Conneau et al. for the orthogonal constraint; Xing et al. 2015; Doval et al. 2018; Jawanpuria et al. 2019. These would add further statements of the premise and nothing on bias as far as the search results show; their importance is low. Other agents' copies of Søgaard et al. 2018, Ruder et al. 2019, Glavaš et al. 2019 and Vulić et al. 2019 in `fulltext/leads/` were not read by this agent.

## Searches run (query, where, date)

All on 2026-12-21.

- `"orthogonal" alignment cross-lingual word embeddings monolingual bias WEAT unchanged "preserves" inner products bias score invariant rotation`, web search. Returned statements of the isometry premise and Lauscher et al. 2020; no statement about a monolingual bias score after cross-lingual alignment.
- `bias in aligned multilingual word embeddings "orthogonal" mapping "does not change" OR "unchanged" OR "invariant" monolingual WEAT bias after alignment MUSE Procrustes gender`, web search. Led to Artetxe et al. 2016; nothing on bias beyond Zhao et al. 2020 and Lauscher and Glavaš 2019.
- `Lauscher Glavaš "XWEAT" cross-lingual embedding spaces bias "orthogonal" projection monolingual bias preserved bilingual space`, web search. Led to the two Lauscher papers.
- `Zhou 2019 "Examining Gender Bias in Languages with Grammatical Gender" replication OR reproduce OR critique mitigation "Shift" "De-Align" MWEAT`, web search. No critique of De-Align found; a course survey page restates the method.
- grep of `fulltext/W*.txt` (the citing works) for `De-Align|Hybrid Ori|Hybrid EN`: one hit, W033, a restatement.
- grep of `fulltext/W*.txt` for orthogonal map, Procrustes and isometry phrases: W009 (a "rotational null hypothesis" that multiplies name vectors by random orthogonal matrices to build a p-value), W035 (embedding stability measured through a fitted orthogonal transformation), and reference-list entries in W036, W097, W099. None discusses a bias score being unchanged by alignment.
- grep of `fulltext/leads/zhao2020.txt` for `orthogon|rotat|procrustes|invarian|isometr|inner product|preserv`: two hits, the related-work sentence quoted above and a reference entry.
- grep of `fulltext/leads/zhou2019.txt` for `align|orthogon|procrustes|MUSE`: the paper names MUSE and gives no further detail of the alignment.

## Assessment of the current belief (holds / needs narrowing / wrong), in two or three sentences

No belief was recorded, so this assesses the finding as the draft states it: it needs narrowing in how it is credited. That an orthogonal map preserves within-language dot products, and that monolingual scores are therefore unchanged, is established and tabulated (Artetxe et al. 2016; Conneau et al. 2018), and Lauscher et al. (2020) state in passing that an orthogonally mapped space is "equally biased". What was not found in any work read or in the citing works is the application to Zhou et al.'s Table 1: that De-Align and Hybrid are evaluated with a statistic an orthogonal alignment cannot move, and that the printed Spanish De-Align value differs from Original; the draft should present that as its observation and state the exact-orthogonality condition it depends on.
