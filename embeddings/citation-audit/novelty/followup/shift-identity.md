# Follow-up reading: Shift's effect on MWEAT as an algebraic identity (B2)

Read on 2026-12-26 for `novelty/shift-identity.md`. The question for each work: does it derive, state or acknowledge that a bias statistic must fall or reach a fixed value after debiasing by construction; does it warn against testing with the definition of bias that was removed; does it report post-debiasing statistics in a way that parallels the draft's Table 1 finding; does anything in it argue against the draft's point.

**Overall.** The verdict stays "needs narrowing", with two more precedents for the general idea. None of the four works derives the value of WEAT, MWEAT or a similar association statistic after debiasing, and none discusses Zhou et al.'s Shift. Two state related by-construction results: Ravfogel et al. (a removed classifier's score is zero for every input) and Hall Maudslay et al. (bias defined as a projection can be removed perfectly; equalised pairs are proved equidistant to neutral words). None gives an explicit warning against testing with the same word sets used for debiasing; Hall Maudslay et al. come closest.

Items marked "Reader's note" are inferences from the paper's content, not statements the paper makes.

## Karve, Ungar, Sedoc 2019, "Conceptor Debiasing of Word Representations Evaluated on WEAT", First Workshop on Gender Bias in NLP (ACL 2019 workshop)
- Copy read: `fulltext/leads/karve2019.pdf` (arXiv 1906.05993v1, 2019-06-14), all 9 pages. The published version was also saved (`karve2019acl.pdf`) and used to check the quoted Section 3.1 and conclusion passages and to give page numbers (pp. 40 to 48).
- Status: read in full
- Bears on: B2
- What it says on the question: It writes a generalised WEAT as a matrix product and puts the debiasing matrix G inside it, so the debiaser is motivated by the evaluation statistic itself. It says G is selected to minimise that quantity, and that the conceptor is computed from the test's own two target sets. It gives no derivation that the statistic must fall, no closed form for its value afterwards, and no comment that the test and the method share a definition or word sets. The reductions are presented as empirical results.
- Passages:
  - "We can then write WEAT as, ‖XᵀA − XᵀB − (YᵀA − YᵀB)‖_F = ‖(X − Y)ᵀ(A − B)‖_F" (p. 43, §3.1; equation transcribed from the typeset page).
  - "Suppose we want to mitigate bias by applying the k × k bias mitigating matrix, G = ¬C, which optimally removes bias from any matrix of word embeddings. We select G to minimize ‖(G(X − Y))ᵀG(A − B)‖_F, = ‖(X − Y)ᵀGᵀG(A − B)‖_F. Since the conceptor, C, is calculated using the word embeddings of Z = X ∪ Y, the negated conceptor will mitigate the variance from the target sets, which hopefully identifies the most important bias directions." (p. 43, §3.1; equations transcribed).
  - "We would like the absolute value of the effect size to be zero. Since the p-value measures the likelihood that a random permutation of the attribute words would produce at least the observed test statistic, it should be high (at least 0.05) to indicate lack of bias in the positive direction." (p. 43, §5).
  - "Finally, we note that embedding debiasing may leave bias which is undetected by measures such as WEAT Gonen and Goldberg (2019); thus, all debiasing methods should be tested on end-tasks such as emotion classification and co-reference resolution." (p. 47, §7).
- Statistics after debiasing: effect sizes and one-sided p-values, with p > 0.05 read as lack of bias, the same reading as in Zhou et al.'s Table 1. Career/Family on GloVe goes from d = 1.78, p = 0.00 to d = 0.13, p = 0.40 with the pronoun conceptor and d = −0.51, p = 0.81 with the OR conceptor (Table 1, p. 44).
- Against the draft's point: the outcome is not fixed at zero or always lower. word2vec Career/Family stays at d = 1.09, p = 0.02 with the pronoun conceptor (Table 1), and BERT Career/Family rises from 1.21 to 1.31 (Table 2). This supports the caveat already in the earlier write-up: the identity belongs to Shift and this statistic, not to debiasing in general.
- Reader's note: the statement that G minimises the generalised WEAT is asserted, not shown; the conceptor's stated objective (Eq. 1, p. 41) is a regularised reconstruction loss. The paper tests with male and female names and builds one conceptor from a names list, but does not say how far the two overlap.
- Does not cover: gendered noun pairs, MWEAT, a shift that makes pairs symmetric, or a derived post-debiasing value.
- Effect on the earlier verdict: no change. It is worth citing as a debiaser motivated by the WEAT expression it is then tested on, not as an earlier statement of the identity.
- BibTeX:
```
@inproceedings{karve-etal-2019-conceptor,
    title = "Conceptor Debiasing of Word Representations Evaluated on {WEAT}",
    author = "Karve, Saket and Ungar, Lyle and Sedoc, Jo{\~a}o",
    booktitle = "Proceedings of the First Workshop on Gender Bias in Natural Language Processing",
    month = aug,
    year = "2019",
    address = "Florence, Italy",
    publisher = "Association for Computational Linguistics",
    url = "https://aclanthology.org/W19-3806/",
    doi = "10.18653/v1/W19-3806",
    pages = "40--48"
}
```

## Ravfogel, Elazar, Gonen, Twiton, Goldberg 2020, "Null It Out: Guarding Protected Attributes by Iterative Nullspace Projection", ACL 2020
- Copy read: `fulltext/leads/ravfogel2020.pdf` (arXiv 2004.07667v2, 2020-04-28), all 20 pages including the appendix. Page numbers below are from the published version, saved as `ravfogel2020acl.pdf` (pp. 7237 to 7256), where the passages were located.
- Status: read in full
- Bears on: B2
- What it says on the question: It states by construction that after projection onto a linear classifier's nullspace, that classifier's score is zero for every input, and says the same of a linear regressor. This is a post-debiasing score fixed algebraically in advance, but it is the removed direction's own score, not WEAT. For WEAT and neighbour bias the paper says its method gives no guarantee and reports the outcome as empirical. It does not warn against same-definition evaluation in those words, but it lists reliance on chosen gender directions as a drawback of earlier methods and adds tests outside what it guarantees (a nonlinear classifier, clustering, neighbours).
- Passages:
  - "We can construct a projection matrix P such that W(Px) = 0 for all x, rendering W useless on dataset X." (p. 7239, §4).
  - "A projection to the nullspace of a linear regressor w enforces wx = 0 for every x, i.e., each input is regressed to the non-informative value of zero." (p. 7239, footnote 1).
  - "The MLP recovers gender with accuracy of 85.0%. This is expected, as the INLP method is only meant to achieve linear guarding" (p. 7242, §6.1.1).
  - "While our method does not guarantee attenuating the bias-by-neighbors phenomena that is discussed in Gonen and Goldberg (2019), it is still valuable to quantify to what extent it does mitigate this phenomenon." (p. 7242, §6.1.1, opening the WEAT paragraph).
  - "we find that the strong association between the groups no longer exists after the projection (non-significant p-values of 0.855, 0.302 and 0.761, respectively)" (p. 7243, §6.1.1).
  - "A key drawback of this approach is that it relies on an intuitive selection of a few (or a single) gender directions" (p. 7238, §2, on Bolukbasi et al. 2016).
- Statistics after debiasing: only the three WEAT p-values above; no effect sizes. As in Zhou et al.'s Table 1, a non-significant p-value is read as the association being gone.
- Against the draft's point: WEAT is treated as an empirical check, and the method learns directions over 35 rounds from labelled words instead of using one fixed direction, so its WEAT result is not shown to be automatic. The WEAT groups are names, "rather than" explicitly gendered words such as pronouns (p. 7243).
- Reader's note: the training labels come from projection on the he − she direction (7,500 most male-biased and 7,500 most female-biased words, p. 7241). The paper does not say whether the WEAT names are among them.
- Does not cover: paired gendered forms, any derivation about WEAT or MWEAT, or a residual when the measuring and debiasing directions differ.
- Effect on the earlier verdict: strengthens (the "needs narrowing" verdict). It is a further explicit statement that a projection score is zero by construction after its direction is removed. It postdates Zhou et al.
- BibTeX:
```
@inproceedings{ravfogel-etal-2020-null,
    title = "Null It Out: Guarding Protected Attributes by Iterative Nullspace Projection",
    author = "Ravfogel, Shauli and Elazar, Yanai and Gonen, Hila and Twiton, Michael and Goldberg, Yoav",
    booktitle = "Proceedings of the 58th Annual Meeting of the {A}ssociation for {C}omputational {L}inguistics",
    month = jul,
    year = "2020",
    address = "Online",
    publisher = "Association for Computational Linguistics",
    url = "https://aclanthology.org/2020.acl-main.647/",
    doi = "10.18653/v1/2020.acl-main.647",
    pages = "7237--7256"
}
```

## Wang, Lin, Rajani, McCann, Ordonez, Xiong 2020, "Double-Hard Debias: Tailoring Word Embeddings for Gender Bias Mitigation", ACL 2020
- Copy read: `fulltext/leads/wang2020.pdf`; published version (ACL Anthology); all 11 pages (5443 to 5453), including the appendix.
- Status: read in full
- Bears on: B2
- What it says on the question: Nothing on a statistic that must fall by construction, and no warning about same-definition evaluation. It restates that Hard Debias leaves neutral words with zero projection on the gender subspace, and describes the neighbourhood metric as one that does not depend on a gender direction, without saying why that matters for evaluation. WEAT results are presented as empirical.
- Passages:
  - "Hard Debias then neutralizes the word embeddings by transforming each w such that every word w ∈ N has zero projection in the gender subspace." (pp. 5445 to 5446, §3.1).
  - "The Neighborhood Metric proposed by (Gonen and Goldberg, 2019) is a bias measurement that does not rely on any specific gender direction." (p. 5446, §3.1).
  - "To be fair, we exclude all gender specific words used in debiasing, so Hard-GloVe and Strong Hard-GloVe have same acurracy performance in Table 3" (p. 5448, footnote 8; spelling as printed). This is about comparing two baselines, not about circular evaluation.
  - "Double-Hard GloVe successfully makes the bias insignificant (p-value > 0.05). Note that in WEAT test, some debiasing methods run the risk of amplifying gender bias" (p. 5448, §4.3.2).
- Statistics after debiasing: Table 2 (p. 5449) gives d and p. Science and Arts goes from 0.88, p = 0.04 to 0.15, p = 0.61; Career and Family stays significant, from 1.81, p = 0.0 to 1.53, p = 2e−4. A p-value above 0.05 is read as "insignificant" bias, as in Zhou et al.'s Table 1.
- Against the draft's point: Career and Family (names as attributes) remains large and significant after the gender direction is projected out, and other debiasing methods raise WEAT (Math and Arts, GN-GloVe, 0.55 to 1.21). A fall in WEAT is therefore not automatic across debiasing methods.
- Reader's note: Algorithm 1 (p. 5446) picks the component to remove by minimising the clustering accuracy of the most biased words, and Table 3 then reports the same kind of clustering accuracy as evidence of debiasing. The paper does not comment on this. It is a tuning overlap, not an identity.
- Does not cover: paired gendered forms, any derivation of a statistic after debiasing, or languages other than English.
- Effect on the earlier verdict: no change.
- BibTeX:
```
@inproceedings{wang-etal-2020-double,
    title = "Double-Hard Debias: Tailoring Word Embeddings for Gender Bias Mitigation",
    author = "Wang, Tianlu and Lin, Xi Victoria and Rajani, Nazneen Fatema and McCann, Bryan and Ordonez, Vicente and Xiong, Caiming",
    booktitle = "Proceedings of the 58th Annual Meeting of the {A}ssociation for {C}omputational {L}inguistics",
    month = jul,
    year = "2020",
    address = "Online",
    publisher = "Association for Computational Linguistics",
    url = "https://aclanthology.org/2020.acl-main.484/",
    doi = "10.18653/v1/2020.acl-main.484",
    pages = "5443--5453"
}
```

## Hall Maudslay, Gonen, Cotterell, Teufel 2019, "It's All in the Name: Mitigating Gender Bias with Name-Based Counterfactual Data Substitution", EMNLP-IJCNLP 2019
- Copy read: `fulltext/leads/hallmaudslay2019.pdf`; published version (ACL Anthology); all 9 pages (5267 to 5275). The appendix is not in that PDF. It was read in arXiv 1909.00871v3 (`hallmaudslay2019arxiv.pdf`, 2020-02-05, pp. 10 to 12), whose arXiv comment is "Correction to proof in appendix and minor changes". The Anthology supplement (`hallmaudslay2019supp.pdf`) contains the same two propositions.
- Status: read in full
- Bears on: B2
- What it says on the question: It says that the chosen definition of bias sets both the mitigation technique and the measure of success, that bias defined as a projection can be removed perfectly with linear algebra, and that it is removed only as far as that definition allows. Its appendix proves that Bolukbasi et al.'s equalise step makes gendered pairs equidistant to every gender-neutral word, a by-construction result about pairs. It does not connect any of this to WEAT, whose results it reports as empirical.
- Passages:
  - "As a direct consequence, how researchers choose to operationalise bias determines both the techniques at one's disposal to mitigate the bias, as well as the yardstick by which success is determined." (p. 5268, §2).
  - "Crucially, under the gender subspace hypothesis, it is only necessary to identify the subspace B as it is possible to perfectly remove the bias under this operationalisation using tools from numerical linear algebra." (p. 5268, §2.1).
  - "However, bias is removed only insofar as the operationalisation allows. In a comprehensive analysis, Gonen and Goldberg (2019) show that the original structure of bias in the WED embedding space remains intact." (p. 5268, §2.1).
  - "Proposition 2. The equalise step of Bolukbasi et al. (2016) ensures that gendered pairs, e.g. man–woman, are equidistant to all gender-neutral words." (arXiv v3 p. 10, App. A). The proof gives e·w = e·ν and ‖e − w‖² = 2 − 2e·ν, the same for either word of a pair (transcribed from the typeset proof).
- Statistics after debiasing: Table 1 (p. 5272) gives d and one-tailed p. On Gigaword, projection debiasing (WED70) takes Art–Maths from 1.32, p < 10⁻² to 0.73, p = .92, and Arts–Sciences from 1.50, p < 10⁻³ to 0.30, p = .29.
- Against the draft's point: Career–Family stays significant after WED70 (1.74 to 1.15 on Gigaword, 1.88 to 1.67 on Wikipedia), and the paper treats the drop there as an achievement because names "were not in WED's gender-equalise word-pair list for treatment" (p. 5272, §5). Corpus-level methods that use no gender direction also lower WEAT (nCDS, Art–Maths, 1.32 to 0.19). A fall in WEAT is therefore not in itself a sign of an identity.
- Reader's note: the Art–Maths and Arts–Sciences attribute words (he, she, man, woman and others, App. B) overlap WED's definitional pairs (Figure 1, p. 5268, shows man–woman and he–she). The paper does not mention the overlap. The two tests with this overlap are also the two where WED70 becomes non-significant on Gigaword; on Wikipedia they stay significant.
- Dates and citation: arXiv v1 is dated 2019-09-02 and the paper appears in the same proceedings as Zhou et al., on the pages directly before it (5267 to 5275; Zhou et al. 5276 to 5284). A search of `zhou2019.txt` finds no citation of it.
- Does not cover: the value of WEAT or MWEAT after debiasing, a residual when the measuring and debiasing directions differ, or grammatical gender.
- Effect on the earlier verdict: strengthens (the "needs narrowing" verdict). The general point, that a projection definition of bias can be satisfied perfectly by linear algebra and also sets the yardstick, is stated here in 2019, close to the draft's framing. The specific identity for MWEAT after Shift is not. It is worth citing beside Bolukbasi et al. (2016) and Gonen and Goldberg (2019).
- BibTeX (the Anthology record has the author as "Maudslay, Rowan Hall"; the surname is changed here to "Hall Maudslay"):
```
@inproceedings{hall-maudslay-etal-2019-name,
    title = "It{'}s All in the Name: Mitigating Gender Bias with Name-Based Counterfactual Data Substitution",
    author = "Hall Maudslay, Rowan and Gonen, Hila and Cotterell, Ryan and Teufel, Simone",
    booktitle = "Proceedings of the 2019 Conference on Empirical Methods in Natural Language Processing and the 9th International Joint Conference on Natural Language Processing ({EMNLP}-{IJCNLP})",
    month = nov,
    year = "2019",
    address = "Hong Kong, China",
    publisher = "Association for Computational Linguistics",
    url = "https://aclanthology.org/D19-1530/",
    doi = "10.18653/v1/D19-1530",
    pages = "5267--5275"
}
```
