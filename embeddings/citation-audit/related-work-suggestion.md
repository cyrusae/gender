# Related-work section: suggested revisions

Advisory only. These are suggestions for §1.2 of `draft/Zhou-replication.md`; the draft itself was not edited. Evidence for each point is in `citing-works.csv` (work ids W…), `novelty.md` and `SUMMARY.md`. Counts are of the 132 citing works that could be read in full.

## What §1.2 does now

Three paragraphs: bias in embeddings in general; grammatical gender and the target paper, with pointers to other WEAT work on gendered languages; and whether intrinsic embedding bias is the right thing to measure. It does not yet say how the target paper has been used by later work, and it does not place the draft's own findings against earlier methodological work.

## Suggested outline

1. **Bias in embeddings** (keep as is).
2. **Grammatical gender and the target paper** (keep; one change, below).
3. **How the paper has been used** (new paragraph; the audit's Job 1).
4. **Earlier methodological work the reanalysis builds on** (new paragraph; the audit's Job 2).
5. **Intrinsic versus extrinsic bias** (keep).
6. **Replication terminology** (one or two sentences, here or in §1.1).

## Paragraph 2: one change

"Foundational" is a claim about influence. The coding supports a narrower statement: the paper is cited widely as the reference point for gender bias in gendered-language embeddings, but few works build on its instruments. If you keep "foundational", paragraph 3 below is what backs it.

## Paragraph 3 (new): how the paper has been used

What the coding supports saying:

- **Most citations are background.** Of 132 works read, both coders gave 56 only `mention`, and a further 40 only a restated result (`finding`), nearly always one generic sentence that the work's own conclusions do not depend on.
- **Few works use the paper's instruments.** MWEAT is computed by two or three works (W044 for Romanian, W119 for Arabic in an uncited adapted form, and possibly W056). Two use its word lists (W119, which translates about 6,000 of the French nouns, and W071, whose Spanish attribute list is identical item for item). One compares against a mitigation (W015, De-Align under another name). No work was found that uses Shift or Hybrid.
- **The idea that travelled is the two-direction decomposition.** Eight works borrow the separation of a grammatical from a semantic gender direction (W014, W037, W045, W051, W071, W089, W119, W134), including one outside NLP (W089, recommender systems). Two of them describe the estimator as an SVM/SVC, matching the released code, and two as LDA, matching the paper's text (issue B9).
- **Where conclusions rest on the paper.** Both coders flagged a dependence in W014 (Spanish results built on the borrowed directions), W015 (cites the paper's WEAT results as "demonstrating the validity of our metric"), W044 (leaderboard baseline compared with the paper's 3.69 and 2.34), W046 (cites the paper as showing WEAT is suitable for gendered languages, then runs standard WEAT on Russian), W119 (symmetry standard and metric), W028 and W102 (surveys). These are flags for you to check, not verdicts on those works.
- **Critiques are about scope and framing, not results.** 24 works carry a `critique`. They say the paper is limited to static embeddings, does not test downstream effects, assumes binary gender, states a vague motivation (W018, W052), or is technically hard for domain experts to apply (W056, W057, W086). No citing work was found that questions the permutation test, the zero point, the Shift result, the word lists or the translation evaluation.
- **The paper is often described as something it is not.** Several works cite it for machine-translation output (W098, W145, W033), for contextual or large language models (W108, W112, W113, W034), or for claims it does not make (W007, W023, W061, W132, W135). One repeats as a result that inanimate nouns were measured and found neutral (W109), the score issue B5 says was never reported.

A draft paragraph, for you to rewrite in your own voice:

> Zhou et al. (2019) is cited mainly as the reference point for gender bias in the embeddings of gendered languages. In a coding of 132 citing works whose full text we could read (Appendix X), three quarters cite it only as background or restate one of its results in a sentence. Its instruments are rarely reused: we found MWEAT computed in two or three works and its word lists reused in two. What later work has taken up is its separation of a grammatical from a semantic gender direction, which eight works borrow, including for contextual embeddings and outside NLP. Where citing works criticise the paper, they address its scope (static embeddings, binary gender, no downstream test) and not its statistical tests, its word lists or its evaluation, which are the subject of this paper.

Check every number against `SUMMARY.md` before using it, and decide whether to name individual works; naming W044, W046 or W119 as depending on a result you then show to be unsound is a claim about those papers that you would need to verify yourself.

## Paragraph 4 (new): earlier methodological work

The novelty check found close earlier work for most findings. Citing it costs nothing and removes the easiest objection a reviewer could raise. Per finding (details and passages in `novelty.md`):

- **Zero point (§3.1).** Cite the IAT literature the measure descends from: Blanton & Jaccard (2006) argue that a zero on a difference-based association measure is not shown to be a meaningful neutral point; Greenwald, Nosek & Sriram (2006) defend it; the Blanton & Jaccard rejoinder answers. For embeddings, Ethayarajh, Duvenaud & Hirst (2019) and Dobrzeniecka & Urbaniak (2024). Present your point as applying an established measurement critique to MWEAT. Their rejoinder also limits the point: a scale without a true zero is not thereby faulty; the problem is reading scores against it.
- **p = 0 (B1).** Phipson & Smyth (2010) and Hemerik & Goeman (2018) for why a permutation p-value cannot be zero; Ethayarajh et al. (2019) as the nearest WEAT-specific precedent. State that the degenerate result needs both the bound and the strict comparison.
- **Shift identity (B2).** Bolukbasi et al. (2016) note that the corresponding property of hard debiasing "follows trivially from the definition", and Gonen & Goldberg (2019) show that debiasing by construction satisfies the metric it is defined on. Gonen & Goldberg predates the target paper, which cites it; say so.
- **Orthogonal alignment (B3).** Artetxe, Labaka & Agirre (2016) state monolingual invariance under orthogonal maps; Conneau et al. (2018) rely on it. Credit them and say what you add: the consequence for MWEAT before and after alignment. The argument holds only for an exactly orthogonal map.
- **Centring bug (B7).** No earlier report was found, in the paper's repository or in the upstream code it was adapted from. Scope the statement to what was searched.
- **Word lists (B4, B8, B20, B21).** Antoniak & Mimno (2021) and Zhang, Sneyd & Stevenson (2020) on the sensitivity of bias measures to seed lists; Du, Fang & Nguyen (2021) as a counterweight on reliability.
- **Feminine cues (B6).** Narrow the claim: the cues are in a data file the repository's README points to, and the paper gives the number of adjectives used.
- **Candidate set (B15).** Czarnowska et al. (2019), Ruder et al. (2018) and Conneau et al. (2018) on how the evaluation vocabulary affects lexicon-induction scores. Kementchedjhieva et al. (2019) does not discuss candidate vocabulary size; cite it only for benchmark problems generally.

## Paragraph 6: replication terminology

The draft's title says "reanalyzing", the body uses "replication" and "reproduction", and none is defined. Cohen et al. (2018) distinguish reproducing a value, a finding and a conclusion, which fits what the draft does (values mostly reproduce; several conclusions do not). Belz et al. (2021) give the base rate: in their review, 14.03% of reproduced scores were exactly the same and 59.2% of the rest were worse. One sentence adopting a definition would be enough.

## Smaller points

- The draft cites Omrani Sabbaghi & Caliskan (2022) by a short title; the published title is "Measuring Gender Bias in Word Embeddings of Gendered Languages Requires Disentangling Grammatical Gender Signals".
- **The Spanish attribute list comes from Project Implicit.** The legacy Spain and Mexico versions of Project Implicit's Gender-Science IAT print the same 16 words in the same order as the target paper's notebook, including *Tio* without the accent (files dated 2008 and 2010, saved in `raw/project-implicit/`). So the *tio* misspelling (B8, Spanish part) originates upstream, and B21 can say what the lists are: Project Implicit's Gender-Science stimuli, not translations of Caliskan et al.'s WEAT lists. One item differs: Project Implicit has *Femenino* where the notebook has *femenina*, so the form mismatch in B20 is not in any of the 20 Spanish-language Project Implicit files found (Spain, Mexico, Argentina, Colombia; all last modified 2008–2012, all *Femenino*). *Tio* is in 19 of the 20; the Colombia instructions page has *Tío* and a different word order, and the target paper's order matches the Spain, Mexico and Argentina instructions pages (Argentina's has *Tia* for *Tía*, so the exact match is with Spain and Mexico). A pre-2019 record exists: Project Implicit's OSF release of the Spain materials (osf.io/dfqbz, uploaded 2018-07-25) is byte-identical to the live files. Omrani Sabbaghi & Caliskan cite the website for their stimuli; their dataset reference (Xu et al. 2021, the US demo-site data) is cited for IAT results, not stimuli. Their English, French, German, Italian and Polish men/women lists follow Project Implicit's files; Spanish is the only one of the six that differs. Omrani Sabbaghi & Caliskan (W071) also have *femenina*, which matches the target paper's list and not those files.
- Two citing works (W028, W102) list the paper as "Analyzing and Mitigating Gender Bias in Languages with Grammatical Gender and Bilingual Word Embeddings", ACL, Montréal, without Cotterell. I could not trace that title to a source.
