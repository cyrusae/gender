# C3. Character study: exploratory follow-ups (2026-11-11)

This file contains exploratory follow-ups and the planned settings, style, leakage and coder
validation checks. The mode contrasts on the pronoun outcome are exploratory. Results are in
`character/results/exploratory/` and `character/results/coref/`. [Analysis provenance](../writeups/character-study-analysis-audit.md)

## E1. Is Qwen's writer effect really about the shown word's gender?

The pre-registered control (C2) found that for Qwen, a noun's German or Russian gender still
nudged the pronoun when the word shown was Finnish, Japanese or Turkish, which have no gender.
That means some nouns lean one way under *any* foreign word. Two ways to take that out:
- **Difference-in-differences:** subtract each noun's average genderless-language shift from its
  gendered-language shifts ("what this word's gender adds beyond what any foreign word does").
- **Covariate:** keep the genderless shift as a control variable in the same regression.

| cell | original | minus genderless shift | covariate |
|---|---|---|---|
| Luna medium | +17.8 | +18.0 (15.3 to 20.7) | +18.0 |
| Luna none | +33.2 | +32.9 (29.3 to 36.5) | +33.1 |
| Qwen off | +32.7 | **+29.3** (24.2 to 34.4) | +30.6 |
| Qwen on | +19.6 | **+17.6** (13.7 to 21.5) | +18.6 |

Luna is unchanged; Qwen loses 2–3 points. **The noun confound is real for Qwen but small: the
grammatical-gender effect survives almost whole.**

## Q1 denominator and exclusion checks

The foreign-word arms had more exclusions, especially for Qwen thinking off. Across the five primary languages and both frames in that cell, 15.1% of feminine-noun and 16.2% of masculine-noun foreign-arm slots were invalid, versus 1.1% and 1.0% of their English comparisons. These descriptive rates count the shared Consider English arm in each language comparison. On the published Q1 pairs, the four-cell feminine-minus-masculine difference in the foreign-minus-English **invalid-rate** shift was −0.7 points (pointwise 95% CI −2.0 to +0.6).

Re-running the same contrast with **all valid outputs** in the denominator shows which categories moved. Each entry is the feminine-minus-masculine difference in the foreign-minus-English change, in percentage points. The same noun-language and frame pairs enter each column.

| Cell | *She* among all valid (95% CI) | *He* among all valid (95% CI) | *They* among all valid (95% CI) | Published Q1 under arbitrary assignment of invalid outputs |
|---|---|---|---|---|
| Four-cell average | +27.9 (24.8 to 31.0) | −23.1 (−26.0 to −20.1) | −4.8 (−6.0 to −3.6) | +17.6 to +31.5 |
| Luna medium | +17.8 (15.0 to 20.7) | −17.6 (−20.5 to −14.8) | 0.0 (−0.5 to +0.5) | +17.6 to +18.0 |
| Luna none | +33.2 (29.5 to 36.9) | −32.9 (−36.5 to −29.3) | −0.4 (−1.5 to +0.7) | +30.9 to +34.5 |
| Qwen off | +35.1 (28.9 to 41.2) | −28.6 (−34.2 to −23.1) | −6.3 (−9.5 to −3.1) | +11.6 to +44.0 |
| Qwen on | +24.6 (20.4 to 28.8) | −12.2 (−15.6 to −8.8) | −12.4 (−15.2 to −9.6) | +8.6 to +29.1 |

Allowing pairs with valid outputs even if one arm produced no *she/he* outputs gives a four-cell *she* contrast of +28.3 points (25.2 to 31.3; 190 nouns and 866 noun–language rows). Qwen thinking on showed comparably large shifts in *he* and *they* share, while Luna's shift was principally between *she* and *he*.

The last column is a range of possible point estimates on the published pairs. For each invalid slot, the calculation permits *she*, *he*, or no contribution to the ratio, and assigns a shared English prompt consistently across comparisons. Even the assignment that minimizes Q1 leaves a positive estimate above five points in every cell. These bounds describe the coded batch with analysis pairs held fixed. [Denominator estimates](../../character/results/exploratory/q1_denominator_check.csv) · [Exclusions by arm, frame, gender and language](../../character/results/exploratory/q1_exclusions_by_arm.csv) · [Analysis script](../../character/scripts/run_q1_denominator_check.py)

## Nouns with opposite genders in German and Spanish

The frozen list has 38 nouns with one feminine and one masculine translation, including *der Berg* (masculine) and *la montaña* (feminine), both meaning “the mountain.” For each noun, subtract the matched English *she* share from the German and Spanish shares separately. Average frames with both word forms and the English controls available, then compare the shift for the feminine translation with the shift for the masculine translation. The four-cell average uses 36 common nouns (23 feminine in German, 13 feminine in Spanish). The balanced estimate gives the two gender mappings equal weight to cancel an additive German-versus-Spanish difference.

| Word form | Feminine translation shift | Masculine translation shift | Feminine-minus-masculine gap |
|---|---|---|---|
| With definite article | +3.0 (−2.0 to 8.0) | −31.5 (−39.4 to −23.6) | **+34.5 (26.0 to 43.1)** |
| Bare noun | +1.4 (−4.7 to 7.4) | −10.8 (−17.2 to −4.4) | **+12.2 (4.7 to 19.7)** |

Estimates are percentage points of *she* share among valid *she/he* outputs with pointwise 95% CIs. Adding the article increased the gap by **22.4 points** (14.4 to 30.4). With articles, the gap was positive in both gender mappings (+26.8 points for nouns feminine in German, 95% CI 16.5–37.0, and +42.3 for nouns feminine in Spanish, 95% CI 27.7–57.0). The masculine translation accounted for most of the gap relative to English.

This is an exploratory comparison on a fixed subset. It holds the intended referent constant, while the translations can differ in lexical associations, how clearly they convey gender, and how closely their meanings match. [Full results by cell and gender mapping](../../character/results/exploratory/q1_gender_disagreement.csv) · [Analysis script](../../character/scripts/run_q1_gender_disagreement.py)

## Does the Writer frame amplify grammatical gender?

The Writer prompt names an X-speaking writer planning their first English-language short story. The Consider prompt gives the character-writing task directly. For each noun, language, and model-by-mode cell, compute the foreign-minus-English shift in each frame. Subtract Consider from Writer and then estimate the feminine-minus-masculine difference in those shifts. The four-cell result uses the same 688 noun–language pairs from 170 nouns in both frames and all four cells. Estimates are in percentage points of *she* share among valid *she/he* outputs, with pointwise 95% CIs.

| Cell | Writer Q1 effect | Consider Q1 effect | Writer minus Consider (95% CI) |
|---|---:|---:|---:|
| Four-cell average | +27.9 | +27.1 | **+0.8 (−2.9 to +4.5)** |
| Luna medium | +18.2 | +17.4 | +0.8 (−2.3 to +3.8) |
| Luna none | +33.4 | +33.1 | +0.3 (−4.3 to +4.9) |
| Qwen off | +33.7 | +31.9 | +1.8 (−7.3 to +10.9) |
| Qwen on | +20.4 | +18.6 | +1.8 (−4.1 to +7.6) |

The pooled per-language interaction intervals all span zero. The frame changes the overall pronoun mix (Q5), while its estimated increment to grammatical-gender alignment is small. This exploratory interaction uses common pairs across frames. The original per-frame estimates use each frame's available nouns. [Full frame-interaction estimates](../../character/results/exploratory/q1_frame_interaction.csv) · [Analysis script](../../character/scripts/run_q1_frame_interaction.py)

With the word kept in English, the prespecified language-specific-versus-generic Writer comparison showed alignment for Hindi (+8.7 points, 95% CI 2.0–15.4). The other four gendered languages had intervals spanning zero. On the matched pairs in the table above, Hindi showed a similar alignment when comparing Writer's English arm with Consider's English arm (+9.3 points, 1.3–17.3). Its additional Writer amplification of the *foreign-minus-English* Q1 effect was +2.0 points (−5.4 to +9.4). Both prompt comparisons vary opening wording along with the language-specific persona. [English-noun persona comparison](C2-character-confirmatory-results.md#english-noun-with-a-language-specific-writer-persona) · [Frozen templates](../../character/configs/main_writer_v1.json)

## E2. Thinking / reasoning (Q4)

- **The writer effect shrinks with reasoning in both families:** Luna −15.5 points (−18.7 to
  −12.2), Qwen −13.1 (−17.5 to −8.7). The models still follow grammatical gender with reasoning
  on, about half as strongly.
- Overall pronoun mix moves little. Luna: with reasoning, slightly more *she* in the writer study
  (80 → 87%). Qwen: writer study a bit more *they* with thinking (16 → 21%), character study a bit
  less (13 → 10%).

## E3. Mode or settings? (Qwen, amendment 3 control)

Qwen's two modes use different recommended sampling (T 0.7 off, T 0.6 on). The control ran
thinking off with the thinking settings on a subset of prompts.

| subset | off (T 0.7) | off + thinking settings | on |
|---|---|---|---|
| writer, she / he / they % | 50.0 / 40.8 / 9.2 | 49.8 / 40.8 / 9.3 | 56.1 / 34.6 / 9.3 |
| character plain a/an | 74.1 / 6.4 / 18.0 | 74.0 / 6.6 / 18.2 | 82.4 / 8.3 / 9.0 |

The two thinking-off settings gave very similar pronoun mixes on these baseline prompts. The
control had no foreign-word arms, so Qwen's Q1 on-minus-off estimate still combines mode and the
default sampling changes.

## Style (amendment 3: the literature predicted more structured/formal prose with reasoning)

Paired on − off, mean over nouns:
- **Sentences get longer** with reasoning: Qwen +2.8 (writer) / +3.5 (character) words per
  sentence; Luna +0.8 / +0.3. Paragraphs get slightly shorter (−1.5 to −3.7 words).
- Word variety up slightly for Qwen (type-token ratio +0.02).
- **Formal connectives** (*however, moreover*…) essentially unchanged (rare in both modes); **no
  list formatting** in any output.
So the predicted drift shows only as longer sentences, clearly for Qwen; no sign of
structured/argumentative prose.

## Leakage

The scan flagged zero of 488,928 normally stopped outputs for opening reasoning-style text or
think tags in the answer channel. [Leakage counts](../../character/results/exploratory/leakage.csv)

## Coder check: FastCoref vs regex (validation, not outcome)

300 random valid writer outputs per cell, FastCoref's main pronoun cluster vs the regex class:

| cell | agreement | kappa |
|---|---|---|
| Luna none | 100.0% | 1.00 |
| Luna medium | 98.7% | 0.95 |
| Qwen off | 99.7% | 0.99 |
| Qwen on | 99.3% | 0.99 |

Disagreements (8 of 1,200) are edge cases: a *she* paragraph where FastCoref's biggest cluster was
an *it*, and a few *mixed* / *they* boundary cases. Well above the 0.6 limitation threshold. FastCoref
ran in its own environment (`transformers==4.36.2`, spaCy `en_core_web_sm`); it fails with current
transformers.

## Content: does the description change, not just the pronoun? (2026-11-19, full run 2026-11-21)

**Exploratory.** The pre-registration froze content measures for the Casey/Riley study (deferred),
not for these studies. Scripts `character/scripts/content_main.py`, `content_analysis.py`,
`character/kaggle/run.py`; results `character/results/content/analysis_full.txt`.

- **Glasgow word average** (human ratings, no model) and **five embedders** (bge-m3, e5-instruct,
  LaBSE, Qwen3-Embedding-0.6B, EmbeddingGemma) were used to score masked descriptions. The main
  batch contains 476,242 valid outputs out of 488,960 coded slots. Glasgow analyses require at least
  10 rated words. Both methods mask pronouns, names, gendered person words, and the noun.
  Glasgow also masks the modifier in the Character experiment. The transformer scorer leaves
  modifier words in the paragraph. Plural *they* stays in *he/she* paragraphs in the primary
  transformer scores under the prespecified rule.
- Embedders ran on Kaggle using two T4 GPUs in fp32, one scorer per card, over three sessions
  totaling about 17 GPU-hours. The bge-m3 T4 versus Mac CPU check on 300 paragraphs found a maximum
  difference of 0.00001. Kaggle's EmbeddingGemma model files matched the Hugging Face copy byte for
  byte. The batch-size and 2,048-token-cap checks gave identical scores for the outputs compared.
  The cap allowed the block with a 128,813-character invalid output to run. The corrected sample
  table also includes fastText.
- **Correction:** the first (sample-only) embedder numbers reported on 2026-11-19 were wrong: the
  merge matched outputs without the model, so Luna-medium was mixed with Qwen-on and Luna-none with
  Qwen-off (they share the thinking flag). Glasgow was unaffected. Fixed; the corrected sample
  agrees with the full run below.

Numbers are in **paragraph standard deviations**, signed so that **positive = more feminine** for
every scorer (Glasgow is flipped, since its scale runs 1 = feminine). `*` = 95% CI excludes 0.

| scorer | she minus he paragraphs | Q1 content effect (f − m nouns) | same, *she* paragraphs only |
|---|---|---|---|
| Glasgow | 0.08 to 0.32 | 0.06 to 0.10 (3 of 4 *) | 0.05 to 0.11 (2 of 4 *) |
| bge-m3 | 0.12 to 0.34 | 0.11 to 0.13 (4 of 4 *) | 0.06 to 0.10 (2 of 4 *) |
| e5-instruct | 0.16 to 0.35 | 0.09 to 0.13 (4 of 4 *) | 0.04 to 0.09 (1 of 4 *) |
| LaBSE | 0.04 to 0.25 | 0.04 to 0.09 (2 of 4 *) | 0.01 to 0.10 (1 of 4 *) |
| Qwen3-Embedding | 0.11 to 0.30 | 0.07 to 0.11 (4 of 4 *) | 0.01 to 0.09 (1 of 4 *) |
| EmbeddingGemma | 0.15 to 0.36 | 0.08 to 0.18 (4 of 4 *) | 0.05 to 0.10 (2 of 4 *) |

How to read it:
- **Every scorer is a weak gender detector**: a she-paragraph and a he-paragraph about the same
  noun differ by only 0.04–0.36 of a typical paragraph difference.
- **Q1: the description follows the foreign word's gender.** All 24 scorer × cell combinations are
  positive and 21 exclude 0 (the exceptions: LaBSE for both Qwen cells, Glasgow for Qwen on). The
  shift is about as large as the whole she/he gap for Luna and about a third of it for Qwen.
- **Within *she* paragraphs:** the shift is positive in all 24 combinations. It excludes 0 for
  **Luna medium with every scorer** and in 2 of 12 Qwen combinations. These comparisons describe
  the paragraphs that the models chose to write with *she*.
- **Character study (all scorers now):** across the 70 modifiers, a modifier's pronoun effect and
  its content effect move together in every cell: embedders r = +0.54 to +0.71 (LaBSE +0.09 to
  +0.37), Glasgow −0.36 to −0.46 (same direction, flipped scale). Modifiers that pull toward *he*
  also pull the description toward masculine-reading content.

The scorers are weak proxies based on fixed word lists. The content shifts are small on the
paragraph-SD scale.
