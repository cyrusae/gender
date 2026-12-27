# The released `doPCA` centres each definitional pair at `a + b/2`, and this sets the size of Shift's reported effect (B7)

## What the draft claims

Draft Section 3.2, Appendix B row B7 and Appendix D.5. In the released notebook (`bias_emnlp19.ipynb`, repository github.com/shaoxia57/Bias_in_Gendered_Languages, commit 6392702, cell 36) the function `doPCA` centres each definitional pair with `center = (embedding[word2id[a]] + embedding[word2id[b]]/2)`, that is `a + b/2`, where the pair midpoint `(a + b)/2` is the defined procedure. The draft needs the released line to reproduce the paper's cosine of 0.389 (0.374 with the midpoint). The semantic gender direction barely moves (cosine 0.994 ES, 0.980 FR between the two versions), but because the post-Shift statistic is a small residual of two large, nearly equal terms, Shift Ori changes from 0.3087 to 0.0369 (ES) and from 0.0650 to 0.2935 (FR) when the centring is corrected.

No kickoff belief was recorded for this finding.

## Nearest earlier work

Closest first. Papers were read in the full text saved under `fulltext/leads/`; code was read on GitHub, read-only, on 2026-12-21.

- **Upstream code: Bolukbasi et al., `tolga-b/debiaswe`, `debiaswe/we.py`, function `doPCA` (L235 to L245; file committed 2016-12-28, last changed 2017-12-10).**
  - Passage: `center = (embedding.v(a) + embedding.v(b))/2`
  - Covers: the function Zhou et al.'s `doPCA` is derived from centres at the pair midpoint. The `a + b/2` form is not inherited from upstream.
  - Does not cover: anything about the Zhou et al. release.

- **Zhou et al.'s own release, same notebook, other cells.**
  - Passages: cell 36 `doPCA` and `doPCA_multi`, and inline code in cells 40 (ES), 45 (DE) and 48 (FR): `center = (embedding[word2id[a]] + embedding[word2id[b]]/2)`. Cell 387 `doPCA_` and cell 59 `doPCA_grammatical2` use the midpoint form `( ... + ... )/2`. Cells 123 to 124 use a cumulative `center += (... + ...)/2`.
  - Covers: the release contains both forms, so the midpoint was the intended operation in at least some cells.
  - Does not cover: which cells produced the paper's numbers; that rests on the draft's own reproduction of 0.389.
  - Issue tracker: the repository (created 2019-02-07, last push 2019-09-06) has no issues and no pull requests in any state. Its four forks (dsolanno, jordiluque, Noixas, ChristineBasta) have the same last-push time as the parent, so none carries a fix.

- **Bolukbasi, Chang, Zou, Saligrama, Kalai, 2016, NeurIPS 2016 (read as arXiv 1607.06520v1).**
  - Location: Section 6, Step 1, p. 12; Section 5.1, p. 9.
  - Passages: "Let µi := Σ_{w∈Di} w/|Di| be the means of the defining sets. Let the bias subspace B be the first k rows of SVD(C) where C := Σ_{i=1..n} Σ_{w∈Di} (w − µi)ᵀ(w − µi)/|Di|." (equations transcribed from the typeset text). "To identify the gender subspace, we took the ten gender pair difference vectors and computed its principal components (PCs)."
  - Covers: the definition the released line departs from: each defining set is centred at its mean.
  - Does not cover: sensitivity of results to the centring.

- **Vargas and Cotterell, 2020, "Exploring the Linear Subspace Hypothesis in Gender Bias Mitigation", EMNLP 2020, pp. 2902 to 2913 (arXiv 2009.09435v4 read; main text).**
  - Location: Section 2.1 and 2.2, pp. 2 to 3 of the arXiv version; Section 4.3, p. 5.
  - Passages: "As briefly noted by Bolukbasi et al. (2016), this can thus be cast as performing principal component analysis (PCA) on a recentered input matrix. We prove this assertion more formally." "Next, we show that the matrix is centered, which is a requirement for PCA." "Proposition 2. The matrix W is row-wise centered." "For the case of equality sets of size 2, which is what Bolukbasi et al. use in practice, we realize that the centered design matrix reduces to pairwise differences".
  - Covers: a formal statement that pair-mean centring is what makes the procedure a PCA, and that for pairs the centred vectors are (half) the pair differences. One author is also an author of Zhou et al.
  - Does not cover: an implementation that centres elsewhere, or the effect of doing so.

- **Rathore, Dev, Phillips, Srikumar, Zheng, Yeh, Wang, Zhang, Wang, "VERB", arXiv 2104.02797v1, 2021-04-06.**
  - Location: Section 3.1, "Paired-PCA", p. 3.
  - Passage: "A subtle note: because these vectors are the result of differences, we do not need to "center" them (remove their mean) first as when PCA is used on word vectors."
  - Covers: a published remark that centring is a choice to be made in pair-based gender-direction PCA.
  - Does not cover: what happens to results under different choices.

- **Dev and Phillips, 2019, "Attenuating Bias in Word Vectors", AISTATS 2019, PMLR 89, pp. 879 to 887 (arXiv 1901.07656v1 read with supplement).**
  - Location: Supplementary Material C, p. 13 of the arXiv version; Section 3.1.
  - Passages: "We should note here that the gender subspace defined here passes through the origin. Centering the data and using PCA to define the gender subspace lets the gender subspace not pass through the origin. We see a comparison in the two methods in Section 5 as HD uses PCA and we use SVD to define the gender direction". "each e ∈ Ej in each equality set Ej is first centered using their average".
  - Covers: a note that centring changes the subspace obtained, with a pointer to an empirical comparison of two ways of defining the direction.
  - Does not cover: a mis-placed centre; the comparison in their Section 5 is between whole debiasing methods, not between centring choices.

- **Schröder, Schulz, Kenneweg, Feldhans, Hinder, Hammer, "Evaluating Metrics for Bias in Word Embeddings", arXiv 2111.07864v2; and Schröder, Schulz, Hinder, Hammer, "Semantic Properties of Cosine Based Bias Scores for Word Embeddings", ICPRAM 2024, pp. 160 to 168 (arXiv 2401.15499v2).**
  - Location: 2111.07864 Section 3.4.3, p. 13, and Section 5.2.1, pp. 18 to 19; 2401.15499 Section 5.3, p. 8.
  - Passages: "a bias direction obtained by the PCA does not necessarily represent individual bias directions appropriately. This can lead to both over- and underestimation bias." "using the mean bias direction is preferable to the bias direction by PCA." (2111.07864). "only one or few "outlier" pairs are sufficient to make the Direct Bias measure "bias" in a completely different way" and "one should verify how well the bias direction or bias subspace obtained by PCA represents individual bias directions" (2401.15499).
  - Covers: the general point that a PCA-derived gender direction is fragile and that downstream bias numbers depend on how it is computed.
  - Does not cover: centring; any implementation error. Both describe the centring as subtraction of the defining-set mean.

- **Sibling code for Spanish grammatical gender: `amm533/INLP_Gram`, `src/directions.py` L16 to L24 (repository created 2025-01-08; accompanies Morote Martínez, Consuegra-Ayala, Lloret 2025, "Preserving Grammatical Gender when Debiasing Word Embeddings in Spanish", Procesamiento del Lenguaje Natural 75; the paper itself was read in the follow-up round of 2026-12-26; see `novelty/followup/centring-pzero.md`).**
  - Passage: `center = ((kv_model[a] + kv_model[b])/2)`
  - Covers: a later `doPCA` for Spanish with the same signature as Zhou et al.'s uses the midpoint.
  - Does not cover: any comment on the Zhou et al. line.

- **Other repositories derived from `debiaswe`.** GitHub code search (eight queries, listed below) returned 110 file hits in 69 repositories. In the files that could be downloaded there were 60 pair-centring lines in 42 repositories; every one has the form `(a + b)/2` (26 are character-for-character the upstream line), and none has `a + b/2`.
  - Covers: the mis-parenthesised line was not found anywhere outside the Zhou et al. release.
  - Does not cover: repositories GitHub's code search does not index. The Zhou et al. notebook itself did not come back for these queries, so notebooks are under-covered, and six files failed to download because of rate limiting.

## Evidence against the finding

- Nothing read argues that the line is correct or intended. The release's own midpoint cells, the upstream function, the paper definition in Bolukbasi et al. and the formal treatment in Vargas and Cotterell all point the same way.
- The claim that this line "sets the size of Shift's reported effect" is the draft's own computation and has no outside check. The literature gives it indirect support only: Schröder et al. show that small changes to a PCA gender direction can change a bias measurement, and Dev and Phillips note that centring changes the subspace. No work read quantifies the effect of a centring choice on any reported debiasing result.
- The attribution of the paper's numbers to the mis-centred cells is inferred from reproducing 0.389. Because the notebook also contains correctly centred variants, the draft should say which cells it ran and state that the match is the evidence, as it appears to do.
- The upstream issue tracker shows the centring line has drawn no questions: `tolga-b/debiaswe` issues 1 to 11 were listed and none concerns pair centring. Issue 7 (opened 2020-06-30, "Cosine similarity: Top pca component vs she-he") asks about a sign flip of the PCA component, and pull request 1 (2017-01-09, "bug in equalize word pairs") fixes the equalize step ("Fixed bug in debias.py that did not equalize word pairs"). So there is precedent for a reported implementation bug in this code family, but not for this one.

## Not accessible

None for the papers above. **Read in full in the follow-up round (2026-12-26)**, `novelty/followup/centring-pzero.md`: Morote Martínez et al. 2025 (paper and code; its `doPCA`, adapted from Zhou et al.'s notebook, uses `(a + b)/2` without comment); arXiv 2606.07964, Kresin et al. 2026 (assumes centring across pairs, does not test it); the reproduction report on Double-Hard Debias, Aekula et al. 2021 (arXiv 2104.06973; no centring issue reported); and the Carleton College replication of Bolukbasi et al., Ellis et al. 2022, whose `PCA.py` comments "Did a centering of the dataset not found in the paper but on their github". "No report of the `a + b/2` form was found" stands. It concerns Bolukbasi et al.'s code, not Zhou et al.'s, and a correct centring step, not the bug. It changes nothing in the draft, which claims only the `a + b/2` line in Zhou et al.'s notebook; it would matter only if a sentence were added saying no one had remarked on centring in this family of code. (An earlier version of this note called it a wording change for the draft; Cyrus pointed out on 2026-12-26 that it is not.) Repository code was read, not run. Summary in `novelty.md`, entry 5.

## Searches run (query, where, date)

All on 2026-12-21.

- GitHub, read-only via `gh`: repository metadata, issues (state all), pull requests and forks of `shaoxia57/Bias_in_Gendered_Languages`; notebook `bias_emnlp19.ipynb` at commit 6392702; `tolga-b/debiaswe` file `debiaswe/we.py` with its commit history; issues 1 to 11 of `tolga-b/debiaswe` (titles for all, full text of 1 and 7).
- GitHub code search, eight queries: `doPCA embedding center matrix pairs`; `doPCA definitional pairs gender`; `doPCA word2id`; `doPCA_multi`; `doPCA_grammatical2`; `"embedding.v(b)/2"`; `"word2id[b]]/2"`; `doPCA gender_direction components_`. Result as described above.
- `gender direction PCA "centering" definitional pairs Bolukbasi doPCA bug OR error pair mean changes gender subspace results`, web search. No documented `doPCA` bug; led to Rathore et al. 2021, Dev and Phillips 2019, Vargas and Cotterell 2020.
- `reproducibility word embedding debiasing code bug "gender direction" implementation error changes reported results replication study Bolukbasi OR "hard debias" OR "gendered languages"`, web search. Returned the two replication reports named under "Not accessible"; nothing on centring or on Zhou et al.
- `Zhou 2019 "Examining Gender Bias in Languages with Grammatical Gender" replication OR reproduce OR critique mitigation "Shift" "De-Align" MWEAT`, web search. The only replication returned is the repository that holds this draft's own code.
- grep of `fulltext/leads/*.txt` for `cent(er|re)(ed|ing)`, `pair-?mean`, `µi`: the passages quoted above.
- grep of `fulltext/W*.txt` (the citing works) for `doPCA|a \+ b/2|pair (mean|midpoint)|mis-?cent` and for `Bias_in_Gendered_Languages|shaoxia57`: no hit for the code terms; the repository URL appears once, in W144, which is the Zenodo software record for this draft's own replication code and so is not earlier work by others.

## Assessment of the current belief (holds / needs narrowing / wrong), in two or three sentences

No belief was recorded, so this assesses the finding as the draft states it: it holds, with one caveat on scope. The `a + b/2` line was not found in the upstream `debiaswe` code, in 42 derived repositories, or in a later Spanish sibling, no issue or paper read reports it, and the literature read treats pair-mean centring as the defined procedure without measuring what a different centre does to results. The caveat is that code search under-covers notebooks and that one 2026 preprint on the geometry of PCA debiasing was only grepped, so the paper can say the line was not found reported in the places searched, and should not say more than that.
