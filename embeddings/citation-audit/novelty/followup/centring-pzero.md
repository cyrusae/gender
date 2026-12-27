# Follow-up reading: centring bug (B7) and p = 0 (B1)

Read 2026-12-26. PDFs and text are under `/Users/watcher/GitHere/related-work-machine/paper-a/fulltext/leads/` (written `leads/` below). Page numbers are those printed in the copy named, unless marked "PDF p.". Code was read on GitHub, read-only, and not run. Statements marked **[inference]** are this reader's reasoning, not something a source says.

## Summary of effects

| Finding | Effect | Why |
|---|---|---|
| B7 (centring) | Holds. Two wording changes suggested. | No work read reports the `a + b/2` form. But (1) `INLP_Gram`'s `doPCA` is explicitly adapted from Zhou et al.'s notebook and has the midpoint, without comment; (2) the Carleton replication's code comments on centring as a paper/code difference in Bolukbasi et al. So do not write that centring in this code family has gone unremarked. |
| B1 (p = 0) | Holds. The strict comparison should be attributed to the WEAT definition. | Caliskan et al. define the p-value with strict `>`, while their prose says "observed (or greater)". Zhou et al.'s strict comparison therefore follows the published formula. |

Not available, so not to-do items: Lehmann & Romano 2005; Pesarin & Salmaso 2010 (book); Good 2004. No legal open copy was found of any of them.

## Kresin, Dieffi and Caspi 2026, "What Does Debiasing Really Remove? A Geometric Study of PCA-Based Gender Debiasing in Word Embeddings", arXiv 2606.07964
- Copy read: `leads/geometric2026.pdf` (+ `.txt`); preprint v1; all 8 pages. Figures were read through their captions and text only. Selected code also read: github.com/AlexeyKresin/embedding-bias-geometry, commit a33118b.
- Status: read in full
- Bears on: B7, B2
- What it says on the question: The centring sentence is a modelling assumption, stated once and not tested. It concerns centring the *differences across pairs*, which is a different operation from centring each pair at its own midpoint (the operation in B7). The paper does not compare centring choices, does not mention `doPCA`, `a + b/2` or any implementation discrepancy, and does not cite Zhou et al. or cover Spanish or French. On B2, it reports as an experimental result that direct bias falls to near zero after PC1 is removed and that WEAT does not; it gives no identity fixing the post-removal value in advance.
- Passages:
  - "we compute the difference vector between their respective normalized embeddings" (p. 2, §3.2)
  - "Following standard subspace identification frameworks [3], we assume that the difference vectors are zero-mean centered across pairs. We define the sample covariance matrix Σ ∈ Rd×d of the bias directions directly from D" (p. 3, §3.2; [3] is Bolukbasi et al. 2016)
  - "the first principal component alone captures approximately 48% of the total variance" (p. 4, §4.2)
  - "direct bias drops sharply after removal of the first principal component and remains close to zero afterward." (p. 4, §4.3)
  - "WEAT behaves differently. Its response to cumulative component removal is slower and less consistent, with noticeable non-monotonic variation across embeddings." (p. 5, §4.3)
- Code, not discussed in the paper: the repository handles centring in more than one way. `src/math_experiments/multi_pc_ablation.py` has `center: bool = False` and a `--pca-center` switch. The single-PC scripts use `D = D - D.mean(axis=0, keepdims=True)` (in the GloVe script this is a fallback for when no precomputed components are configured). Other scripts call scikit-learn's `PCA` on the differences, which subtracts their mean.
  - **[inference]** The saved multi-PC report gives PC1 = 0.481706, matching the paper's 48%, and a nonzero 15th component (0.008221) from what is a 15-pair list in `data/definitional_pairs.json`. Fifteen centred rows have rank at most 14, so that run appears to have been uncentred, unlike the paper's stated assumption. This is not a reported finding and has not been checked by running the code.
- Does not cover: any effect of a centring choice on a result, or per-pair centring at a wrong point.
- Effect on the earlier verdict: no change. The reason for flagging it is resolved: it assumes centring and does not study it.
- BibTeX:
```bibtex
@misc{kresin2026debiasing,
  title = {What Does Debiasing Really Remove? {A} Geometric Study of {PCA}-Based Gender Debiasing in Word Embeddings},
  author = {Kresin, Alexey and Dieffi, Tchifou M. and Caspi, Tomer},
  year = {2026}, eprint = {2606.07964}, archivePrefix = {arXiv}, primaryClass = {cs.CL}
}
```

## Morote Martínez, Consuegra-Ayala and Lloret 2025, "Preserving Grammatical Gender when Debiasing Word Embeddings in Spanish", Procesamiento del Lenguaje Natural 75
- Copy read: `leads/morotemartinez2025.pdf` (+ `.txt`, `.flow.txt`), from the journal's site (article 6750); published version; all 12 pages (pp. 211-222). Code also read: github.com/amm533/INLP_Gram, commit 72612c4 (`src/directions.py`, `src/weat.py`, `notebooks/calculate_dSem.ipynb`, definitional-pair files).
- Status: read in full
- Bears on: B7; also B1 (WEAT p-value) and B2 (use of Shift)
- What it says on the question: The paper describes the PCA over definitional pairs but says nothing about how pairs are centred, and reports no problem with Zhou et al.'s code or results. It says it used that code. In the repository, the header above `doPCA` names Zhou et al.'s notebook as the original, and the centring line there is the midpoint.
- Passages on centring and code:
  - "We benefited from the source code of Ravfogel et al. (2020), Zhou et al. (2019) and Caliskan, Bryson, and Narayanan (2017) to reproduce their approaches and replicate their experiments." (p. 216, §4.1)
  - `src/directions.py` header: "Original code (adapted): Examining Gender Bias in Languages with Grammatical Gender", with the URL of `bias_emnlp19.ipynb`; then `center = ((kv_model[a] + kv_model[b])/2)`
  - Zhou et al. cell 36, rechecked at commit 6392702: `center = (embedding[word2id[a]] + embedding[word2id[b]]/2)`
  - The adapted function shares its name, structure and `num_components = 10` default with cell 36, but not the centring expression. There is no comment or note on the difference. Whether it was a deliberate correction cannot be told: Zhou et al.'s cell 387 (`doPCA_`) already has a midpoint form.
  - Limit: `calculate_dSem.ipynb` calls `directions.get_gender_direction_PCA`, which is not defined in the released `directions.py`. That the published direction went through this `doPCA` is therefore likely, not confirmed.
- How it uses Zhou et al. 2019:
  - Summary of the work: "This study proposes specialized methods for mitigating gender bias in both monolingual and bilingual word embeddings, balancing bias reduction with the preservation of embedding quality." (p. 213, §2.3)
  - Inspiration: "It adapts INLP with modifications inspired by Zhou et al. (2019) to handle grammatical gender." (p. 213, §2.4)
  - Grammatical direction: "a direction in the embedding space that encodes grammatical gender (Zhou et al., 2019). The method we used to calculate d⃗g is Linear Discriminant Analysis (LDA)" (p. 214, §3.1)
  - Semantic direction and word lists: "In our work, we adopt the approach and word sets of Zhou et al. (2019), who already provides a proposal for Spanish." (p. 214, §3.2). The formula is d_s = d_PCA − ⟨d_PCA, d_g⟩ d_g, "the formula introduced by Zhou et al. (2019)" (p. 215). The Spanish and French definitional-pair files in the two repositories contain the same ten pairs in the same order.
  - Occupation symmetry: "as suggested in the work of Zhou et al. (2019), gender bias is reflected in the symmetry of male and female forms with respect to the origin, representing neutrality." (p. 218, §5.2.3). This passage also matters to the zero-point finding.
  - Shift: named only as future work: "the method proposed by Zhou et al. (2019) of shifting gendered words with respect to an anchor point, which could be combined with our method." (p. 220, §7)
  - MWEAT and Hybrid: neither is mentioned. Bias is measured with standard WEAT.
- On B1: it prints the strict formula, "Pri s(Xi, Yi, A, B) > s(X, Y, A, B)", while its prose says "would produce at least the observed test statistic" (p. 217, §5.2.1), the same mismatch as in Caliskan et al. Its code samples 100,000 shuffles and takes 1 − ECDF(observed), which is a strict count. The lowest p printed is "<0.001" (p. 219, Table 1).
- Does not cover: the `a + b/2` line, its effect, or a rerun of any Zhou et al. table.
- Effect on the earlier verdict: strengthens, with a correction. `centring-bug.md` calls this "sibling code" with "the same signature"; it is code that states it was adapted from Zhou et al.'s notebook and has the midpoint. The draft could cite it as downstream code without the released form, without saying the authors found or fixed a bug.
- BibTeX (metadata from the journal's article page; the DOI is as printed on p. 211 and was not found in Crossref):
```bibtex
@article{morotemartinez2025preserving,
  title = {Preserving Grammatical Gender when Debiasing Word Embeddings in {Spanish}},
  author = {Morote Mart{\'i}nez, Aitana and Consuegra-Ayala, Juan Pablo and Lloret, Elena},
  journal = {Procesamiento del Lenguaje Natural},
  volume = {75}, pages = {211--222}, year = {2025}, doi = {10.26342/2025-75-16}
}
```

## Aekula, Garg and Gupta 2021, "[RE] Double-Hard Debias: Tailoring Word Embeddings for Gender Bias Mitigation", arXiv 2104.06973
- Copy read: `leads/aekula2021.pdf` (+ `.txt`); preprint v1 ("Under review at ML Reproducibility Challenge 2020" on arXiv); all 8 pages. Code also read: `double_hard_debias/utils.py` in github.com/hassiahk/MLRC-2020-Double-Hard-Debias, commit 57a4d4e.
- Status: read in full
- Bears on: B7; B1 in passing
- What it says on the question: No centring or PCA implementation problem is reported. The problems it does report are unstated normalisation, an unstated k-means random state, a mismatch between a figure and a table, and a coreference experiment that could not be run. It describes the gender direction as an average of pair differences, with no centring. The code it reuses has the midpoint form.
- Passages:
  - "Second, the gender direction is determined by averaging the difference of 10 gender pair words." (p. 3, §3.1)
  - "It was difficult to map the algorithm provided in the paper to the code implementation" (p. 2)
  - "Authors do not state whether they have normalized word vectors or not before performing this experiment." (p. 4, §4.1.1)
  - Code, `perform_pca`: `center = (word_vec[word2idx[word1], :] + word_vec[word2idx[word2], :]) / 2`
- On B1: Table 1 (p. 3) prints WEAT "p = 0.0" for five embeddings without comment, and the repository's `p_value_exhaust` enumerates all splits and counts `> s_orig`. **[inference]** Under that count, p is exactly 0 whenever the observed split is the unique or joint maximum, even with full enumeration. This is a second example, besides Gonen & Goldberg 2019, of a printed zero that is not specific to Zhou et al.
- Does not cover: pair centring, or Zhou et al. 2019.
- Effect on the earlier verdict: no change for B7. For B1, a small addition: another printed p of 0 from a strict count.
- BibTeX:
```bibtex
@misc{aekula2021re,
  title = {{[RE]} Double-Hard Debias: Tailoring Word Embeddings for Gender Bias Mitigation},
  author = {Aekula, Haswanth and Garg, Sugam and Gupta, Animesh},
  year = {2021}, eprint = {2104.06973}, archivePrefix = {arXiv}, primaryClass = {cs.CL}
}
```

## Ellis, Polanco, Varma and York 2022, "Replicating 'Man is to Computer Programmer as Woman is to Homemakers? Debiasing Word Embeddings'", Carleton College Computer Science comps project (2022-23)
- Copy read: `leads/ellis2022.pdf` (+ `.txt`), from https://www.cs.carleton.edu/cs_comps/2223/replication/final-results-4/filez/Debiasewe_Final_Paper.pdf ; student project report, not peer reviewed; all 8 pages. Code also read: `PCA.py`, `PCA_2d.py` and the PCA and equalize parts of `wordembedding.py` in github.com/ellisa3/homemakers, commit 8c58d20 (linked from the project page).
- Status: read in full. Identified with confidence: a Carleton replication of Bolukbasi et al. 2016, with a project page, paper and code. It had no URL in the first round.
- Bears on: B7
- What it says on the question: The paper describes centring at the pair average. A comment in the code says that centring was found in Bolukbasi et al.'s GitHub code and not in their paper. This is the nearest thing found to a remark on a paper/code difference about centring in this code family. It is not a report of a bug, and it does not concern `a + b/2`.
- Passages:
  - "We create a set of 10 pairs of words that define gender including D1 = {man, woman} or D2 = {he, she} and find the average between each of the pairs" (p. 3, §3.2), followed by a displayed formula: man plus woman, over 2
  - "Then, we aggregate the differences into a matrix." (p. 3, §3.2)
  - "each difference normalized to be a unit vector" (p. 3, Figure 1 caption)
  - `PCA.py` comment: "Did a centering of the dataset not found in the paper but on their github"
  - `wordembedding.py`: `average = (self.model[w1] + self.model[w2])/2`, then `toFit.append(self.normOne(self.model[w1] - average))`
- Point against taking the comment at face value: Bolukbasi et al. do define centring by the defining-set mean in their §6, Step 1 (quoted in `centring-bug.md`). The comment sits in the script for their Figure 6, whose description mentions only "difference vectors".
- Other implementation difference: this code rescales each centred vector to unit length before PCA, a step that the `doPCA` in Zhou et al.'s cell 36 does not have.
- Does not cover: whether centring changes any result; Zhou et al. 2019.
- Effect on the earlier verdict: weakens slightly, on wording only. "No earlier report of the `a + b/2` line was found" still holds. A broader claim that nobody has remarked on centring in this code would not.
- BibTeX (the paper is undated; one project poster says "Fall 2022"):
```bibtex
@misc{ellis2022replicating,
  title = {Replicating `Man is to Computer Programmer as Woman is to Homemakers? Debiasing Word Embeddings'},
  author = {Ellis, Angela and Polanco, Aldo and Varma, Aishwarya and York, III, Darryl},
  year = {2022}, note = {Computer Science comps project, Carleton College},
  url = {https://www.cs.carleton.edu/cs_comps/2223/replication/final-results-4/filez/Debiasewe_Final_Paper.pdf}
}
```

## Caliskan, Bryson and Narayanan 2017, "Semantics derived automatically from language corpora contain human-like biases", Science 356(6334), 183-186
- Copies read:
  - `leads/caliskan2017.pdf` (+ `.txt`): arXiv 1608.07187v4, all 14 pages. Its first page says "This is an early draft. Please read/cite the published version instead".
  - `leads/caliskan2017-accepted.pdf` (+ `.txt`): the authors' full version from the University of Bath repository, 25 PDF pages including the supplement. Read in part: Table 1, the WEAT and WEFAT methods, and the supplement's caveats and word2vec replication (PDF pp. 5, 8-10, 17-18); the rest was searched by keyword for the test.
- Status: arXiv version read in full; authors' full version read in part. The typeset Science article was not opened.
- Bears on: B1
- What it says on the question: The formula is one-sided and **strict (`>`)**, over **all** equal-size partitions of the target words, so it is defined as an exact test. Neither copy says that partitions were sampled, or how many were computed. The definition is the same in both copies. The prose just before it says "(or greater)", which describes a non-strict count, and speaks of permuting "attribute words", where the formula partitions the target words X ∪ Y.
- Passages:
  - "The permutation test measures the (un)likelihood of the null hypothesis by computing the probability that a random permutation of the attribute words would produce the observed (or greater) difference in sample means." (arXiv v4 p. 9; authors' version PDF pp. 8-9)
  - "Let {(Xi, Yi)}i denote all the partitions of X ∪ Y into two sets of equal size. The one-sided p-value of the permutation test is Pri [s(Xi, Yi, A, B) > s(X, Y, A, B)]" (arXiv v4 p. 9; authors' version PDF p. 9)
  - "We report the effect sizes (d) and p-values (p, rounded up)" (authors' version PDF p. 5, Table 1 caption)
- **[inference]** Consequences for B1:
  - The strict comparison in Zhou et al.'s code follows the original WEAT formula. Of the two ingredients of p = 0 (the bound and the strict comparison), the second is inherited.
  - Under the strict formula, p = 0 is attainable for plain WEAT with full enumeration whenever no split exceeds the observed one. For plain WEAT that depends on the data. For MWEAT with opposite-sign totals it is forced by the algebra. That distinction is the draft's own point.
  - Counting the observed split and its ties (the prose version) would remove the exact zero but not the bound.
- Does not cover: ties, zero p-values, or rounding.
- Effect on the earlier verdict: strengthens, and settles the open item in `p-zero.md`: the second-hand quotations (Schröder et al.; Dobrzeniecka & Urbaniak) match the original. Suggested wording: say that the strict inequality is the one in Caliskan et al.'s definition, rather than presenting it as particular to the released code.
- BibTeX:
```bibtex
@article{caliskan2017semantics,
  title = {Semantics derived automatically from language corpora contain human-like biases},
  author = {Caliskan, Aylin and Bryson, Joanna J. and Narayanan, Arvind},
  journal = {Science}, volume = {356}, number = {6334}, pages = {183--186},
  year = {2017}, doi = {10.1126/science.aal4230}
}
```

## Statistics textbooks (B1, part b)

For each: one web search, plus the Unpaywall and OpenAlex records for the DOI. All three are listed as closed, with no repository copy. None was read, so nothing is claimed about their content.

- **Lehmann & Romano 2005, Testing Statistical Hypotheses (3rd ed.), Springer**, doi 10.1007/0-387-27605-X. Status: `not available` (no legal open copy found).
- **Pesarin & Salmaso 2010, Permutation Tests for Complex Data, Wiley**, doi 10.1002/9780470689516. Status: `not available` (no legal open copy found; the University of Padua record appeared in search with abstract and metadata only).
- **Good 2004, Permutation, Parametric and Bootstrap Tests of Hypotheses, Springer**, doi 10.1007/b138696. Status: `not available` (no legal open copy found).

Effect on the earlier verdict: no change. These need a library copy; they are not an open reading task.

### Open substitute found: Pesarin and Salmaso 2010, "The permutation testing approach: a review", Statistica 70(4), 481-509
- Copy read: `leads/pesarin2010review.pdf` (+ `.txt`); published version, open access. Not on the assigned list.
- Status: read in part (§2, pp. 486-489, and the start of §3, pp. 489-491; the rest searched by keyword)
- Bears on: B1
- What it says on the question: It defines the permutation p-value with a non-strict inequality and notes that pooled quantities do not change under permutation. It does not state that a statistic bounded by, or a function of, such a quantity gives a degenerate test. It assumes a "non-degenerate" statistic without discussing the degenerate case.
- Passages:
  - The p-value "is defined as λ = λT(X) = Pr{T* ≥ T0 | Πx}" (p. 488, §2; symbols checked against the page image)
  - "X̄ is a permutation invariant quantity" (p. 487, §2, about the pooled mean)
  - "if X is a continuous variable and T is a continuous non-degenerate function, then p-value λT(X) in H0 is uniformly distributed over its attainable support." (p. 489, P.4)
- Effect on the earlier verdict: no change. It is a citable open source for the ≥ convention and for the term "permutation invariant quantity", not for the bound.
- BibTeX (volume, issue and first page from the PDF; page range and DOI from search listings, not found in Crossref):
```bibtex
@article{pesarin2010review,
  title = {The permutation testing approach: a review},
  author = {Pesarin, Fortunato and Salmaso, Luigi},
  journal = {Statistica}, volume = {70}, number = {4}, pages = {481--509},
  year = {2010}, doi = {10.6092/issn.1973-2201/3599}
}
```

## "Shrimp Research Notes" 2026, "Permuting Labels, Changing the Statistic: Floating-point counterexamples for exact enumeration", alphaXiv AI Track
- Copy read: `leads/shrimp2026.pdf` (+ `.txt`), from https://www.alphaxiv.org/abs/2612.permutation-tests-floating-point-arithmetic ; research draft dated 17 December 2026; full text read, including appendices.
- Status: read in full (located and verified)
- Bears on: B1, part (d) (rounding)
- **Provenance:** AI-generated and not peer reviewed. "Shrimp Research Notes is a series label, not a human byline. [...] OpenAI AI agents, including GPT-6.3 Astra, developed the analysis, searched prior literature, ran the computations, drafted the note and performed an adversarial review." (Appendix B)
- What it says on the question: Floating-point rounding can make a fully enumerated permutation test reject too often, when the order in which each resample is summed depends on the observed labels. That is a different mechanism from B1, where mathematically tied values are split by rounding. It says a fixed scoring order restores validity even with rounding error, though rounding among ties can still change a particular p-value.
- Passages:
  - "Exact enumeration of label assignments does not suffice for a valid test if changing the observed assignment also changes how each resample is scored." (Abstract)
  - "Thus a few numerical ties becoming unequal on a single table can change the p-value for a particular input, even if the test remains valid." (§2)
  - Its p-value counts ties: r(A) = #{B : S(B) ≥ S(A)}, "The identity is included." (§2, eq. 1)
- Does not cover: WEAT, a bound from a permutation invariant, a strict comparison, or ties in the mass reported in B1.
- Effect on the earlier verdict: no change. The SciPy documentation remains the better citation for part (d). This note postdates the draft's question and has no human author to credit; recommend not citing it.
- BibTeX (for the record):
```bibtex
@misc{shrimp2026permuting,
  title = {Permuting Labels, Changing the Statistic: Floating-point counterexamples for exact enumeration},
  author = {{Shrimp Research Notes}}, year = {2026},
  howpublished = {alphaXiv AI Track, research draft, 17 December 2026},
  note = {AI-generated; not peer reviewed},
  url = {https://www.alphaxiv.org/abs/2612.permutation-tests-floating-point-arithmetic}
}
```
