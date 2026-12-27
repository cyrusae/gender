# Follow-up answers for the main gender agent (2026-12-22)

## 1. Project Implicit Italy: the Gender-Science stimuli

Source: https://implicit.harvard.edu/implicit/user/education/italy/genderscience/instructions.html (server Last-Modified 2007-11-09; local copy in `raw/project-implicit/snapshots/italy/`, checksums in `snapshots/MANIFEST.csv`). Wayback capture, 2026-12-22, verified byte-identical to the local copy: https://web.archive.org/web/20261222063449/https://implicit.harvard.edu/implicit/user/education/italy/genderscience/instructions.html

As printed on the instructions page:

- Femmina: Femmina, Zia, Moglie, Donna, Madre, Nonna
- Maschio: Uomo, Padre, Maschio, Nonno, Marito, Zio
- Arte: Filosofia, Umanesimo, Arte, Letteratura, Italiano, Musica, Storia
- Scienza: Biologia, Fisica, Chimica, Matematica, Geologia, Astronomia, Ingegneria

The four test files (a-d) have the same six plus six gender words in another order (Madre, Moglie, Zia, Donna, Femmina, Nonna; Padre, Marito, Zio, Uomo, Maschio, Nonno).

Omrani Sabbaghi & Caliskan 2022, appendix A.4 (arXiv v1): "men: uomo, padre, maschio, nonno, marito, zio; women: femmina, zia, moglie, donna, madre, nonna". Identical to the instructions page, in order.

Differences from the Spanish list worth knowing:

- Six words per gender, not eight. There is no boy/girl pair and no son/daughter pair (Spanish has niño/niña and hijo/hija).
- The gender-term pair is the nouns maschio/femmina, which match each other in form. There is no counterpart of the Spanish masculino/femenina mismatch.
- The other five pairs correspond to the Spanish ones: uomo/donna, padre/madre, nonno/nonna, marito/moglie, zio/zia.

Only the legacy Italy site was checked; I did not look for a current Italian version.

## 2. W044 (Dumitrescu et al. 2021, LiRo): the Romanian MWEAT figure

Section 5.5, "Gender debiasing baseline", PDF p. 8 (NeurIPS 2021 Datasets and Benchmarks, round 1 paper). Verbatim:

> "Using the modified WEAT metric as in [45], we compute bw = ||s(wm , A, B)| − s(wf , A, B)||, where (wm , wf ) are pairs in (X, Y ), and summing bw over the entire sets we get 2.57 (higher means more biased embeddings). This value is in between the values reported by [45] for Spanish and French (3.69 and 2.34, respectively). Note that it is difficult to make a direct comparison between these measures for different languages, but"

(the sentence continues after the figure: "we hypothesise that Romanian might contain more gender cues ...").

What the paper states about the setup:

- Embeddings: "existing Romanian language embeddings [11]"; reference 11 is Conneau et al., "Word Translation Without Parallel Data" (the MUSE fastText vectors, the same family Zhou et al. use).
- Attribute sets A, B: "paired words that define a semantic gender direction like (tată, mamă), (fiu, fiică)".
- Targets X, Y: "paired occupational embeddings, e.g. (profesor, profesoară), (inginer, ingineră)".
- It also builds the grammatical direction from unpaired feminine and masculine nouns, reports a correlation of 0.53 between the two directions (against Zhou et al.'s 0.39 for Spanish), and projects one out of the other. The text does not say that the 2.57 is computed after that projection.

Whether 2.57 is comparable with 3.69 and 2.34: not established, for four reasons.

1. **The printed formula differs from Zhou et al.'s by one bar.** Zhou et al. print bw = ||s(wm, A, B)| − |s(wf, A, B)||. LiRo prints no absolute value on the second term. This may be a typesetting slip; the text alone cannot tell. (Checked on the rendered PDF page on 2026-12-26, after a similar report about another paper turned out to be a text-extraction artefact: the bar is missing in print here.)
2. **Order of summing.** LiRo describes computing bw per pair and summing. The draft's reading of Zhou et al.'s released code is that Table 1's statistic takes the masculine and feminine totals first and then the absolute difference, S = ||T_m| − |T_f|| (draft section 2.1). The two are different statistics: they agree only when every masculine score has the same sign, every feminine score has the same sign, and every pair's difference points the same way; otherwise either can be the larger.
3. **A sum scales with the number of pairs.** The paper does not give the number of occupation pairs or attribute words. (Zhou et al.'s released Spanish and French occupation files are themselves of different sizes, so the same caution applies to comparing 3.69 with 2.34.)
4. **Not stated:** whether s uses cosine or dot product, and whether vectors are normalised.

The paper says "Our repository contains all the lists of words and a notebook to replicate this measurement." I could not find that notebook: the only repository linked from the paper or the benchmark site is github.com/eemlcommunity/ro_benchmark_leaderboard, which is the leaderboard website and has no debiasing files. With the notebook, points 1 to 4 could be settled.

Suggested wording for paper A: W044 is the only work found that reports an MWEAT figure of its own and sets it beside the original's; the figure cannot be treated as comparable, and the authors themselves say "it is difficult to make a direct comparison between these measures for different languages".
