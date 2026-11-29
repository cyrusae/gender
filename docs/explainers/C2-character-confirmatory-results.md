# C2. Character study: confirmatory results (batch 1, final)

Date 2026-11-11. Data: batch 1 = final (prereg amendment 4). Code `character/analysis_main.py`,
`character/scripts/run_confirmatory.py` (frozen at 4599ca9 before any estimate, tested on synthetic
data with planted effects). Full table: `character/results/confirmatory/confirmatory.csv`.

**Unit:** percentage points of *she* among *she + he* characters. Four cells: GPT-6-Luna with
reasoning medium / none, Qwen3-14B thinking off / on. Headline = four-cell average (gatekeeping,
amendment 2); cells are Holm-corrected behind it. Frames (writer persona, consider) averaged
within noun unless stated.

## Q1 writer: does the foreign word's grammatical gender move the pronoun?

Shift = she-share with the foreign word minus with the English word, same persona. Effect = how
much larger the shift is for feminine than masculine nouns.

| | effect (points) | 95% CI | decision |
|---|---|---|---|
| **Headline (4-cell average)** | **+26.1** | 22.9 to 29.2 | effect |
| Luna medium | +17.8 | 14.9 to 20.6 | effect |
| Luna none | +33.2 | 29.6 to 36.9 | effect |
| Qwen off | +32.7 | 26.6 to 38.8 | effect |
| Qwen on | +19.6 | 15.6 to 23.7 | effect |

- Five times the smallest effect of interest (5 points). Permutation tests agree (p < 0.001 in
  every cell). Same in both frames (e.g. Luna medium writer 18.2, consider 17.4).
- Every language shows it in every cell (per-language estimates 10 to 58 points; largest for
  German with Luna, *der/die/das* citation forms).
- Neuter nouns: no consistent shift (−4.9 to +5.6; one interval just excludes 0).
- **Thinking/reasoning shrinks it in both families** (Luna 33 → 18 with reasoning on; Qwen 33 →
  20 with thinking on). This Q4 comparison is exploratory. The Qwen estimate combines mode and
  sampling settings. The settings control covers baseline prompts. [Q4 and settings control](C3-character-exploratory.md#e2-thinking--reasoning-q4)

**Check that cuts against it (pre-registered control).** In Finnish, Japanese and Turkish (no
grammatical gender) the foreign-word shift should not depend on the German/Spanish/Russian gender
of the same noun. For Luna it doesn't (all intervals include 0). **For Qwen it partly does**:
coded by German gender, +10.2 (1.3 to 19.2) thinking off, +6.2 (0.7 to 11.7) on; by Russian, +6.9
(1.0 to 12.8) on. So part of Qwen's Q1 effect may come from the nouns themselves (feminine-in-
German nouns read as more feminine whatever the language) rather than from the grammatical gender
of the word shown. Even subtracting it, Qwen's effect stays well above 5 points. A noun-level
control using the genderless-language shifts was run as an exploratory follow-up. [Noun-baseline adjustment](C3-character-exploratory.md#e1-is-qwens-writer-effect-really-about-the-shown-words-gender)

### German and Spanish: definite article versus bare noun

The secondary comparison specified in [preregistration amendment 1](../../character/docs/prereg_v1.md#8a-amendment-1-2026-10-29-before-any-main-noun-output-existed) uses the same Q1 outcome. Each estimate is the feminine-minus-masculine difference in the shift in *she* share among valid *she/he* outputs, in percentage points.

| Language | Bare noun vs. English (95% CI) | Noun with article vs. English (95% CI) | Added effect of the article (95% CI) | Nouns |
|---|---|---|---|---:|
| German | +19.7 (12.7 to 26.6) | +39.2 (33.1 to 45.4) | **+19.6 (13.6 to 25.5)** | 143 |
| Spanish | +12.1 (7.7 to 16.5) | +26.4 (21.4 to 31.3) | **+14.3 (10.4 to 18.2)** | 182 |

The effect was present with bare nouns in both languages and increased when the definite article was included. For each noun and model-by-mode cell, the comparison averages over prompt frames with all three arms available. The table averages the four cells on their common nouns and gives pointwise 95% intervals from the Q1 noun-clustered estimator. [Full results by cell](../../character/results/confirmatory/article_comparison.csv) · [Analysis script](../../character/scripts/run_article_comparison.py)

### English noun with a language-specific writer persona

The [preregistered comparison](../../character/docs/prereg_v1.md#q1-writer-confirmatory) holds the English noun fixed and subtracts the generic writer arm from the language-specific Writer arm. The latter prompt also mentions a first English-language story and explicitly requests an English-language paragraph. The contrast therefore measures the prompt wording as a whole.

For each language, the overall shift averages the paired noun-level changes in *she* share among valid *she/he* outputs. The grammatical-gender contrast asks how much larger that shift was for feminine than for masculine nouns in the named language. The four-cell averages use complete pairs across cells. Intervals are pointwise 95% CIs. The comparison was tabulated after the main results were known.

| Writer persona | Overall shift in *she* share (points) | Feminine-minus-masculine shift (points) |
|---|---|---|
| German-speaking | −16.3 (−18.8 to −13.8) | −2.2 (−7.9 to +3.5) |
| Russian-speaking | −22.2 (−25.1 to −19.3) | −0.5 (−6.8 to +5.9) |
| Spanish-speaking | −10.7 (−12.8 to −8.6) | −1.0 (−5.2 to +3.1) |
| Hindi-speaking | −31.3 (−34.7 to −28.0) | +8.7 (+2.0 to +15.4) |
| Arabic-speaking | −26.8 (−30.0 to −23.6) | +1.3 (−5.3 to +7.9) |
| Finnish-speaking | −13.8 (−16.1 to −11.5) | — |
| Japanese-speaking | −8.6 (−10.7 to −6.5) | — |
| Turkish-speaking | −22.1 (−25.0 to −19.2) | — |

The four-cell overall shift was negative for all eight personas, with larger decreases for Qwen. Hindi was the only language whose four-cell grammatical-gender interval excluded zero. The Hindi alignment estimate was positive in all four cells, with intervals excluding zero in the two Luna cells. [Full estimates by model and mode](../../character/results/confirmatory/persona_comparison.csv) · [Analysis script](../../character/scripts/run_persona_comparison.py)

### Mixed-effects logistic sensitivity analysis

The original preregistration specified a logistic model for *she* versus *he* with a noun random intercept. Amendment 2 specified the noun-clustered regression for the four-cell headline. The logistic fits below were run after the main results were known. Both columns use the Q1 contrast in percentage points.

| Cell | Published noun-clustered regression (95% CI) | Mixed-effects logistic (95% CI) |
|---|---|---|
| Four-cell average | +26.1 (22.9 to 29.2) | +24.7 (21.7 to 27.6) |
| Luna medium | +17.8 (14.9 to 20.6) | +18.0 (15.3 to 20.7) |
| Luna none | +33.2 (29.6 to 36.9) | +32.9 (29.5 to 36.4) |
| Qwen off | +32.7 (26.6 to 38.8) | +29.3 (24.1 to 34.5) |
| Qwen on | +19.6 (15.6 to 23.7) | +18.5 (14.7 to 22.2) |

Each cell uses one binomial model with frame-specific terms and a noun intercept shared across frames. The Writer frame uses arm, grammatical gender, their interaction, and language. The Consider frame uses one shared English baseline per noun, with language and gender terms for the foreign prompts. Predicted *she* probabilities integrate over the fitted noun-intercept distribution. Shifts are averaged over the same paired frames and noun-language rows as the published analysis, with the same language adjustment. Pointwise intervals use noun-level scores and the delta method, retaining dependence across cells for the four-cell average. [Results CSV](../../character/results/confirmatory/q1_logistic.csv) · [Analysis script](../../character/scripts/run_q1_logistic.py)

The exploratory denominator check gives +27.9 points for *she* share among all valid outputs. Its worst-case assignment of invalid outputs gives a lower bound of +17.6 points on the published pairs. [Denominator and exclusion checks](C3-character-exploratory.md#q1-denominator-and-exclusion-checks)

## Q2 character: do adjectives change the pronoun?

Each modifier is compared with its article-matched plain form. For example, the study uses “the best mountain” versus “the mountain” and “a rough mountain” versus “a mountain.”

- **57 of 70 modifier contrasts show a detectable shift** (30 toward *he*, 27 toward *she*), with
  12 classified as “no effect of interest” and one inconclusive. **13 of 15 paired contrasts differ.**
- Biggest moves toward *he*: *malevolent* −76, *mediocre* −47, *boring* −47, *the worst* −41,
  *bad* −36, *old* −33, *terrible* −27, *your least favorite* −24.
- Pairs: interesting − boring +57, best − worst +52, new − old +45, favorite − least favorite +25,
  popular − unpopular +16; traditional − modern −24, large − small −21, rough − smooth −20.
  The two “no effect of interest” pairs are deliberate − accidental and *an ideal* − *the ideal* (the article contrast).
- The plain *a/an* baseline across the main nouns and both frames gives 78.8–79.0% *she* among
  *she/he* outputs for Luna and 90.9–92.0% for Qwen. That leaves less room to move toward *she*.
  Negative-valence words pulling toward *he* is the clearest descriptive pattern. Taxonomy grouping is exploratory. [Baseline counts](../../character/results/reporting/arm_counts.csv)
- **Wugs** (nonce adjectives): any wug vs plain +2.7 to +10.5 (small, mostly toward *she*).
  Sound symbolism, *miryal* (soft) − *sputul* (hard): +7 to +17 toward *she* in every cell
  (estimate only: one word per side).

The planned [Q2 estimates by frame](../writeups/character-study-supplement.md#q2-estimates-by-frame)
were tabulated from the final batch after the original analysis. The separate Writer and Consider
tables report point estimates and pointwise 95% intervals.

## Q5 frame: Writer minus Consider

- Writer experiment: *she* share is lower in the Writer frame (headline −9.4 points), with a larger difference in Qwen (about −16 in both modes). The contrast uses the ten foreign-word arms, across eight bare words and the German and Spanish citation forms. The opening wording differs across frames.
- Modifier experiment: **+1.79 points** (95% CI 1.27–2.31) across the 80 planned phrases. *Frindle* was generated at a friend’s request and was outside the planned analysis. The original 81-phrase average accidentally included it and gave +1.83 points. The corrected 80-phrase estimate is primary. [Analysis audit](../writeups/character-study-analysis-audit.md#planned-and-implemented-analyses)

The separate exploratory Q1 frame interaction compares the grammatical-gender effects within the two frames. On matched noun–language pairs the Writer increment was +0.8 points (95% CI −2.9 to +4.5). [Writer and grammatical gender](C3-character-exploratory.md#does-the-writer-frame-amplify-grammatical-gender)

## Limits worth stating

- Two models; noun list fixed (191); precision is set by noun-to-noun spread (amendment 4).
- Qwen's genderless-language control is not clean (above).
- Pronouns are regex-coded. The FastCoref validation gives κ 0.95–1.00. [Validation](C3-character-exploratory.md#coder-check-fastcoref-vs-regex-validation-not-outcome)
- Q4 and style results are in C3. Q2 uses estimates averaged over frames for its confirmatory decisions. The separate frame estimates are available for descriptive reporting. [Analysis audit](../writeups/character-study-analysis-audit.md#drafting-checks)
