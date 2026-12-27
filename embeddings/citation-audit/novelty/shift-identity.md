# Shift's effect on MWEAT is an algebraic identity fixed before any vector moves (B2)

## What the draft claims

Draft Sections 3.2 and Appendix D.1 to D.4 (and row B2 of Appendix B). Shift Ori adds `o_i·u` to both forms of each occupation pair, with `o_i = −½(m_i·u + f_i·u)` and `u = d_s/‖d_s‖`, so each masculine/feminine pair becomes symmetric about the origin along the semantic gender direction and no other coordinate changes. With per-word lean `s(w) = w·a`, `a = mean(A) − mean(B)`, and Table 1's statistic `S = ||T_m| − |T_f||`, the draft shows that when `T_m` and `T_f` have opposite signs, `S_after = |Σ_i (m_i⊥ + f_i⊥)·a⊥|`: the original statistic with the attribute vector's component along `d_s` deleted. The reported fall (3.69 to 0.31 for Spanish) therefore measures how much of `a` lies along `d_s` (cosine 0.82 ES, 0.88 FR) and is "fixed before any vector moves". The draft checks the identity numerically to 1e-15.

Kickoff belief: "General warning known (circular evaluation); this proof new".

## Nearest earlier work

Closest first. Every passage below was read in the full text saved under `fulltext/leads/`.

- **Bolukbasi, Chang, Zou, Saligrama, Kalai, 2016, "Man is to Computer Programmer as Woman is to Homemaker? Debiasing Word Embeddings", NeurIPS 2016 (read as arXiv 1607.06520v1).**
  - Location: Section 6, Step 2a and Observation 1 with its proof, pp. 12 to 13 (`bolukbasi2016.txt` L678 to L701).
  - Passage 1: "Before defining the Soften alternative step, we note that Neutralizing and Equalizing completely remove pair bias. Observation 1. After Steps 1 and 2a, for any gender neutral word w any equality set E, and any two words e1, e2 ∈ E, w·e1 = w·e2 and ‖w − e1‖ = ‖w − e2‖. Furthermore, if E = {x, y}|(x, y) ∈ P are the sets of pairs defining PairBias, then PairBias = 0."
  - Passage 2 (proof): "Step 1 ensures that w_B = 0, while step 2a ensures that e1 − e2 lies entirely in B. Hence, their inner product is 0 [...] and PairBias being 0 follows trivially from the definition of PairBias."
  - Passage 3 (equalize step): "because female has a greater gender component, after centering the two will be symmetrically balanced across the origin."
  - Covers: a stated and proved result that a projection-style debiasing step sets a pair-based bias measure to zero by construction, with the authors' own word "trivially"; and the same geometric move Shift makes (centring a gender pair so the two forms are symmetric about the origin along the gender direction).
  - Does not cover: WEAT or MWEAT; a statistic built from attribute-set means; the case where the debiasing direction and the measuring direction differ (so the residual is non-zero and equals a closed form); Zhou et al.'s Shift. In the arXiv version read, "PairBias" appears only in this passage and is not defined elsewhere.

- **Gonen and Goldberg, 2019, "Lipstick on a Pig: Debiasing Methods Cover up Systematic Gender Biases in Word Embeddings But do not Remove Them", NAACL-HLT 2019, pp. 609 to 614.**
  - Location: abstract; Section 1 p. 609; Section 2 p. 610; Section 5 p. 613 (`gonen2019lipstick.txt`).
  - Passages: "we argue that this removal is superficial. While the bias is indeed substantially reduced according to the provided bias definition, the actual effect is mostly hiding the bias, not removing it." (abstract). "Both works substantially reduce the bias with respect to the same definition: the projection on the gender direction" (p. 609). "However, both methods and their results rely on the specific bias definition." (p. 610). "Our key observation is that, almost by definition, most word pairs maintain their previous similarity, despite their change in relation to the gender direction." (p. 610). "The crux of the issue is that the gender-direction provides a way to measure the gender-association of a word, but does not determine it." (p. 613).
  - Covers: the general point that a debiasing method judged by the definition of bias it removes will show a reduction, and that the reduction does not show the bias is gone.
  - Does not cover: a derivation of what a post-debiasing statistic must equal; paired gender forms; WEAT falling by construction. Its own WEAT experiments (p. 612, names as attributes) report associations that remain significant after debiasing.
  - Dates and citation by Zhou et al.: arXiv 1903.03862 v1 is dated 2019-03-09 and the paper appeared at NAACL-HLT, 2 to 7 June 2019. Zhou et al. is arXiv 1909.02224 v1, 2019-09-05, and EMNLP-IJCNLP, 3 to 7 November 2019. Zhou et al. cite it twice and list it in the references: p. 5280, Section 3.2, "Note that Gonen and Goldberg (2019) show that mitigating gender bias in word embeddings by moving on the gender direction is not sufficient and words with gender bias still tend to group together. Similairly, our approach might not entirely remove the gender bias. However, the approach in Gonen and Goldberg (2019) to test the remainder bias cannot be applied directly for gendered languages, because grouping of the embeddings of masculine and feminine words does not always indicate bias due to grammatical gender ."; and p. 5283, Section 5, "Moreover, Gonen and Goldberg (2019) show that mitigation methods based on gender directions are not sufficient, since the embeddings of socially-biased words still cluster together." (`zhou2019.txt` L329 to L349, L520 to L524, L582 to L587).

- **Zhou, Shi, Zhao, Huang, Chen, Cotterell, Chang, 2019, the paper under replication, EMNLP-IJCNLP 2019, pp. 5276 to 5284.**
  - Location: Section 3.1, p. 5280 (`zhou2019.txt` L304 to L313).
  - Passage: "If the anchor point is the origin point (i.e. <w_a, d_s> = 0), this objective is the absolute value of the sum of two projections."
  - Covers: the paper itself states that Shift's objective is the absolute sum of the two forms' projections on `d_s`, which is the quantity the draft's `o_i` sets to zero.
  - Does not cover: any connection between that objective and the MWEAT statistic used to evaluate it; Table 1 is presented as an empirical result (caption: "Hybrid Ori significantly reduces the bias in the embedding to to an insignificant level (p-value > 0.05)").

- **Schröder, Schulz, Kenneweg, Feldhans, Hinder, Hammer, "Evaluating Metrics for Bias in Word Embeddings", arXiv 2111.07864 (v1 2021-11-15; v2 2024-09-12 read).**
  - Location: Appendix A, proof of Theorem 2, Eq. 46 to 48, p. 24; Section 5.2, p. 17; Appendix B, proof of Theorem 15, p. 28; Section 2.2.3, p. 6; Section 3.4.1, p. 12.
  - Passages: "s(w, A, B) = (w/‖w‖)·(â − b̂) = cos(w, â − b̂)‖â − b̂‖" (Eq. 46 to 48, transcribed from the typeset equations). "Eq. 3 of WEAT only differs from our pairwise bias (Eq. 36) by a constant factor (given fixed attribute sets)" (p. 17). "let W = {w1, w2} be a word pair with s(w1, Ai) − s(w1, Aj) = −(s(w2, Ai) − s(w2, Aj)), i.e. one word wi is stereotypical for Ai and the other for Aj, both with the same magnitude of bias. However, according to Equation 44, bskew(W, Ai, Aj) = 0" (p. 28). On Bolukbasi et al.'s Direct Bias: "The authors used it as a preliminary experiment to show bias present in embeddings, but not to evaluate their debiasing algorithm (which follows the same intuition)." (p. 6). "when it comes to quantitatively comparing biases between different embeddings or evaluating debiasing methods, we argue that WEAT is not sufficient." (p. 12).
  - Covers: the rewriting the draft's proof starts from (a WEAT per-word association is a projection on the difference of attribute means); the fact that a mean of signed associations is zero for an equal-and-opposite pair, which is the cancellation Shift builds; a remark that a projection measure and a projection debiaser "follow the same intuition".
  - Does not cover: an analysis of Zhou et al.'s MWEAT or Shift (the paper only names "WEAT for gendered languages by Zhou et al. [2019]", p. 5); a closed form for a statistic after debiasing. It postdates Zhou et al.
  - The companion paper, Schröder, Schulz, Hinder, Hammer, "Semantic Properties of Cosine Based Bias Scores for Word Embeddings" (ICPRAM 2024, pp. 160 to 168; arXiv 2401.15499v2 read), repeats the projection rewriting in its proof of Theorem 1, Eq. 14 to 16, p. 4, and adds nothing further on this finding.

- **Ethayarajh, Duvenaud, Hirst, 2019, "Understanding Undesirable Word Embedding Associations", ACL 2019, pp. 1696 to 1705.**
  - Location: Section 2 p. 1698; Section 4 pp. 1699 to 1701.
  - Passages: "Each debiased word vector was thus orthogonal to the gender bias subspace and its projection on the subspace was zero." (p. 1698). "This also means that we can contrive the attribute word sets to achieve a desired outcome." (p. 1700). "RIPA is the scalar projection of a word vector onto a one-dimensional bias subspace defined by the unit vector b" (p. 1700). "the lack of robustness of WEAT to the choice of attribute sets is one reason it is so unreliable" (p. 1701).
  - Covers: projection debiasing zeroes the projection by construction; a WEAT outcome can be set by the choice of attribute sets; a projection-based association measure.
  - Does not cover: WEAT applied to a projection-debiased embedding; a pair-symmetric shift. Zhou et al. cite this paper in their introduction.

- **Rathore, Dev, Phillips, Srikumar, Zheng, Yeh, Wang, Zhang, Wang, "VERB: Visualizing and Interpreting Bias Mitigation Techniques for Word Representations", arXiv 2104.02797v1, 2021-04-06.**
  - Location: Sections 5.3.1 and 5.3.2.
  - Passages: "According to its formulation, if WEAT is evaluated on sets of words A, B, X, and Y, then it may be unfair to train a subspace on the same words it is evaluated on. Otherwise, the trained subspace may not generalize to the vast majority of words not in these sets, i.e., overfitting." "Note, if we had trained on A, B instead of M, F, then 2-means (which gets the second best score) would get the optimal value of 1."
  - Covers: an explicit warning against defining the debiasing subspace on the words the WEAT evaluation uses, and one sentence saying a direction built from the evaluation's own sets would give the optimal score on a related test (ECT).
  - Does not cover: a derivation; Zhou et al.'s method. It postdates Zhou et al.

- **Dev and Phillips, 2019, "Attenuating Bias in Word Vectors", AISTATS 2019, PMLR 89, pp. 879 to 887 (arXiv 1901.07656v1, 2019-01-23, read with supplement).**
  - Location: Section 3.2; Section 6.
  - Passages: "This enforces that the updated set W′ = {w′ | w ∈ W} has no component along v_B, and hence the resulting span is only D − 1 dimensions." "For each of these tests, we use half of the names in each category for finding the bias direction and the other half for WEAT testing. This selection is done arbitrarily and the scores are averaged over 3 such selections."
  - Covers: a design, published before Zhou et al., that keeps the words defining the direction apart from the words in the WEAT test.
  - Does not cover: a statement of why; any identity.

- **Lauscher, Glavaš, Ponzetto, Vulić, 2020, "A General Framework for Implicit and Explicit Debiasing of Distributional Word Vector Spaces", AAAI 2020, 34(05), pp. 8131 to 8138 (arXiv 1909.06092, v1 2019-09-13).**
  - Location: abstract; "Preprocessing and Training Setup"; "Comparison of Debiasing Models".
  - Passages: existing models "have been evaluated inconsistently and non-rigorously" (abstract). "We train all debiasing models using bias specifications containing only the augmentation terms (i.e., without the initial bias specification terms); we use the initial terms for testing." "DBN seems even better than BAM in removing the explicit biases. This is not a surprise, since DBN is trained on an explicit bias specification."
  - Covers: held-out test terms for WEAT after debiasing; a remark that a model trained on the tested specification scoring well on it is expected.
  - Does not cover: any identity; Zhou et al. (not cited).

- **Gonen, Kementchedjhieva, Goldberg, 2019, "How Does Grammatical Gender Affect Noun Representations in Gender-Marking Languages?", CoNLL 2019, pp. 463 to 471.**
  - Location: Section 4, p. 466.
  - Passage: "The algorithm worked well in the sense that the bias of all inanimate nouns, when measured by their projection on the gender dimension, became zero. However, it also failed: the similarities between the inanimate nouns themselves hardly changed."
  - Covers: for gender-marking languages, the same point that the projection measure is zero after projection debiasing and that this says little. Same conference week as Zhou et al.
  - Does not cover: paired occupation forms; WEAT.

## Evidence against the finding

- Bolukbasi et al.'s Observation 1 is an earlier proof of the same kind of statement (a debiasing step fixes a pair-based bias measure by construction), and their equalize step already makes pairs "symmetrically balanced across the origin". The draft's identity can be read as that observation carried over to the case where the measuring direction `a` is not the debiasing direction `d_s`, which is why a residual remains. A reader who knows Bolukbasi et al. may regard the draft's result as a corollary.
- Zhou et al. state the Shift objective as "the absolute value of the sum of two projections" and cite Gonen and Goldberg for the insufficiency of moving along the gender direction. The draft should not say the paper was silent on the limits of the method; what the paper does not do is connect the objective to its own evaluation statistic.
- The identity does not generalise to "projection-style debiasing trivially reduces WEAT". Where the direction is learned from words other than the test's attribute sets, WEAT stays well above zero after projection: Dev and Phillips Table 6 (gender WEAT 1.623 to 1.233 with a pair-derived direction), Lauscher et al. Table 2 (GBDD leaves WEAT T8 at 0.96 on fastText), Vargas and Cotterell Table 2 (Career/Family 1.622 to 1.327), and Gonen and Goldberg's WEAT p-values after Hard Debiasing. The size of Zhou et al.'s reduction depends on `a` and `d_s` being close (the draft's cosine 0.82), a fact about their word lists, not a general property.
- No source read uses "circular" or "tautological" for this problem. The wording in the literature is "the same definition" (Gonen and Goldberg), "follows the same intuition" (Schröder et al.), and "unfair to train a subspace on the same words it is evaluated on [...] overfitting" (Rathore et al.). The kickoff belief's label "circular evaluation" is the draft's own.

## Not accessible

None. Every work above was open access and was read in the saved copy. **Read in full in the follow-up round (2026-12-26):** Karve, Ungar & Sedoc 2019; Ravfogel et al. 2020; Wang et al. 2020 (Double-Hard Debias); Hall Maudslay et al. 2019 (`novelty/followup/shift-identity.md`); and arXiv 2606.07964, Kresin et al. 2026 (`novelty/followup/centring-pzero.md`). None derives a post-debiasing value for WEAT or MWEAT. Hall Maudslay et al. (§2–2.1, p. 5268) and Ravfogel et al. (§4, p. 7239) state that a debiasing step satisfies its own definition by construction and should be credited; Karve, Wang and Hall Maudslay report WEAT staying significant after some debiasing, so the claim should stay specific to Shift. Summary in `novelty.md`, entry 3.

## Searches run (query, where, date)

All on 2026-12-21.

- `debiasing word embeddings evaluated with WEAT on same word lists used for debiasing "by construction" OR "trivially" OR "circular" projection removes bias direction evaluation`, web search. No source stating the argument; surfaced Karve 2019, Ravfogel 2020, Lauscher 2020, DebIE, Double-Hard Debias, arXiv 2606.07964.
- `debiasing evaluation "same" word lists train test split WEAT "trivial" debiased on test terms Lauscher "general framework for implicit and explicit debiasing"`, web search. Led to Lauscher et al. 2020.
- `"WEAT" debiased embedding "same" "gender direction" evaluation guaranteed reduction "attribute" words define direction "not surprising" OR "by design" OR "by construction" hard debias`, web search. Nothing beyond the works above.
- `Zhou 2019 "Examining Gender Bias in Languages with Grammatical Gender" replication OR reproduce OR critique mitigation "Shift" "De-Align" MWEAT`, web search. The only replication returned is the repository that holds this draft's own code; citing works give passing mentions.
- `gender direction PCA "centering" definitional pairs Bolukbasi doPCA bug OR error pair mean changes gender subspace results`, web search. Led to Rathore et al. 2021, Dev and Phillips 2019, Vargas and Cotterell 2020.
- grep of `fulltext/W*.txt` (the citing works) for `De-Align|Hybrid Ori|Shift Ori|Shift EN|Hybrid EN`: one hit, W033 (Senthil Kumar, Chandrabose, Chakravarthi 2021, 2021.ltedi-1.5), which restates "The bias in bilingual embeddings is observed using MWEAT and mitigated using Shift EN method." with no critique.
- grep of `fulltext/W*.txt` for `circular|tautolog|by construction|trivially`: hits in W007, W071, W073, W097, W103, W111, W132, none about Zhou et al. or about evaluating a debiasing method.
- grep of `fulltext/W*.txt` for lines naming Zhou et al. (2019) together with `shift|align|mitigat|symmetr`: W025, W122, W135, W139, all passing mentions.
- arXiv API for version dates of 1903.03862, 1909.02224, 1908.06361, 2111.07864, 2401.15499, 1607.06520, 1909.06092, 2104.02797.

## Assessment of the current belief (holds / needs narrowing / wrong), in two or three sentences

Needs narrowing. The general warning is known and Zhou et al. cite its main source, but the earlier work goes further than a warning: Bolukbasi et al. (2016) already prove that neutralise-and-equalise sets a pair-based bias measure to zero "trivially from the definition" using the same pair-symmetry construction, and Schröder et al. give the projection form of the WEAT association that the draft's proof rests on. What was not found in any work read or in the citing works is the specific statement for Zhou et al.'s MWEAT statistic, namely that the post-Shift value equals the original statistic with the attribute vector's `d_s` component removed, or any application of such an argument to their Table 1.
