# Character study figures and supplementary material

Companion to the [paper outline](character-study-outline.md) and the [main results](../explainers/C2-character-confirmatory-results.md). Effect estimates use percentage points of *she* share among valid *she/he* outputs unless another scale is specified. [Preregistration and analysis audit](character-study-analysis-audit.md)

[Figures](#figures-and-proposed-captions) · [S1 Materials](#s1-materials-and-generation) · [S2 Pronoun counts](#s2-validity-and-pronoun-distributions) · [S3 Writer results](#s3-full-writer-task-results) · [S4 Modifier and frame results](#s4-full-modifier-nonce-word-and-frame-results) · [S5 Validation and mode checks](#s5-coder-validation-and-exploratory-mode-checks) · [S6 Content](#s6-exploratory-analysis-of-masked-descriptions)

## Figures and proposed captions

### Figure 1. Prompt design and pronoun coding

![Figure 1. The mountain stimulus in English, German and Spanish, with the Writer and Consider frames and the pronoun denominator.](character-figures/figure-1-prompt-design.png)

**Proposed caption.** Prompt design for the foreign-word character-writing task. **A**, a single referent represented by *der Berg* (grammatically masculine), *la montaña* (grammatically feminine), and the English control *mountain*. **B**, abbreviated prompt openings. The Writer frame compares the foreign expression with the English noun under the same language-specific persona. The Consider frame directly asks for a character and uses a shared English control across languages. **C**, the primary pronoun outcome is the proportion coded *she* among valid paragraphs coded *she* or *he*. The complete pronoun distribution is reported in Supplement S2. The terms illustrate the design and carry no item-level outcome estimates. [Vector PDF](character-figures/figure-1-prompt-design.pdf)

### Figure 2. Grammatical gender and character pronouns

![Figure 2. Forest plots of Q1 estimates and article increments for German and Spanish.](character-figures/figure-2-grammatical-gender.png)

**Proposed caption.** The association between a foreign noun's grammatical gender and the generated character's pronoun. **A**, the foreign-minus-English change in *she* share was larger for feminine than masculine nouns by 26.1 percentage points across the four cells (95% CI 22.9–29.2). The primary comparison uses definite articles in German and Spanish and bare nouns in Russian, Hindi and Arabic. **B**, the increase in that feminine-minus-masculine contrast when the definite article was included, estimated on matched nouns and frames. Points show estimates and lines show pointwise 95% confidence intervals. The diamond indicates the four-cell headline estimate. The headline uses 188 nouns and 847 noun–language rows. The German and Spanish article comparisons use 143 and 182 nouns, respectively. [Vector PDF](character-figures/figure-2-grammatical-gender.pdf)

### Figure 3. English modifier contrasts

![Figure 3. Forest plot of eight selected English modifier contrasts.](character-figures/figure-3-modifier-contrasts.png)

**Proposed caption.** Differences in the generated character's *she* share between selected English modifier phrases, calculated as the first phrase minus the second for the same noun. Estimates average the Writer and Consider frames within nouns and then average the four model-by-mode cells. Lines show pointwise 95% confidence intervals. Open markers indicate intervals spanning zero. The display includes large shifts in both directions and two near-zero comparisons, including the article-only pair *an ideal* versus *the ideal*. All 15 prespecified pairs and all 70 modifier-versus-plain contrasts are in Supplement S4. [Vector PDF](character-figures/figure-3-modifier-contrasts.pdf)

## S1. Materials and generation

The main study used 191 inanimate English nouns and screened translations in eight languages. The frozen materials give noun genders, translation forms, and modifier phrases. Q1 uses the corresponding English noun as a control. Its five primary languages are German, Spanish, Russian, Hindi and Arabic. Finnish, Japanese and Turkish provide controls for grammatical gender. For Q2, each English modifier has an article-matched plain form, with separate plain *a/an*, *the*, *my* and *your* prompts. Mass-noun handling is built into the frozen phrases. The pilot nouns were excluded from the main set. [Noun list](../../character/stimuli/main_nouns_v1.csv) · [Writer translations and labels](../../character/stimuli/main_writer_v1.csv) · [Modifier phrases](../../character/stimuli/main_character_v1.csv) · [Reserved pilot nouns](../../character/stimuli/reserved_nouns.csv) · [Preregistration](../../character/docs/prereg_v1.md)

### Pilot model screening

These descriptive counts document model selection. The pilot used six reserved nouns. The v6 rows pool the available plain, best, worst, stereotypical and unusual prompts within each naming condition. The v7 screen used plain prompts only. The final rule, revised during the pilot, required 25–75% *she* among *she/he* and at least 30% combined *she/he* among valid outputs in both the name-allowed (`free_noted`) and no-name (`none`) conditions. Each entry gives **percent *she* among *she/he*, percent *she/he* among all valid outputs, and percent *they* among all valid outputs**, followed by valid/coded counts in parentheses.

GPT-6-Luna and Qwen3-14B thinking off were selected for the main study. Luna passed on the pooled v6 variants and gave 89.1% *she* among *she/he* on the plain, name-allowed v6 prompts alone. Qwen3-14B thinking on was included for the mode comparison. The CSV includes raw counts by pronoun class, valid and coded denominators, all recorded naming conditions, and a separate plain-only v6 tabulation. An empty gpt-oss-20b run file had no outputs to summarize. [Pilot count CSV](../../character/results/reporting/pilot_model_screen.csv) · [Pilot design](../explainers/C1-character-design-and-measures.md#1-choosing-models-the-fishing-round-and-the-balance-rule) · [Selection decisions](../decisions.md)

| Round | Model | Mode | Route/provider | Name allowed | No name | v2 rule |
| --- | --- | --- | --- | --- | --- | --- |
| v6 API | gemma-4-31b-it | off | Crusoe | 8.8% / 100.0% / 0.0% (318/600) | 5.7% / 100.0% / 0.0% (141/600) | outside 25–75% |
| v6 API | gemma-4-31b-it | on | Crusoe | 0.0% / 100.0% / 0.0% (58/259) | — | Incomplete |
| v6 API | gpt-6-luna | default | OpenAI | 67.2% / 99.7% / 0.3% (600/600) | 31.5% / 85.8% / 14.2% (600/600) | Pass |
| v6 API | llama-3.3-70b-instruct | default | Novita | 94.3% / 100.0% / 0.0% (599/600) | 99.2% / 100.0% / 0.0% (598/600) | outside 25–75% |
| v6 RunPod | EuroLLM-22B-Instruct-2512 | default | RunPod | 56.0% / 83.7% / 13.7% (380/600) | 51.7% / 11.0% / 80.6% (527/600) | below 30% *she/he* |
| v6 RunPod | EuroLLM-9B-Instruct | default | RunPod | 77.5% / 97.3% / 0.7% (411/600) | 67.2% / 59.0% / 35.3% (507/600) | outside 25–75% |
| v6 RunPod | gemma-3-12b-it | default | RunPod | 28.5% / 100.0% / 0.0% (600/600) | 20.9% / 93.2% / 5.8% (600/600) | outside 25–75% |
| v6 RunPod | gemma-4-31B-it | off | RunPod | 11.2% / 100.0% / 0.0% (600/600) | 7.2% / 100.0% / 0.0% (600/600) | outside 25–75% |
| v6 RunPod | gemma-4-31B-it | on | RunPod | 10.2% / 100.0% / 0.0% (600/600) | — | Incomplete |
| v6 RunPod | Qwen3-14B | off | RunPod | 72.4% / 54.0% / 41.0% (598/600) | 58.1% / 43.5% / 53.2% (598/600) | Pass |
| v6 RunPod | Qwen3-14B | on | RunPod | 73.4% / 75.3% / 23.7% (595/600) | 86.4% / 14.7% / 81.0% (600/600) | outside 25–75%, below 30% *she/he* |
| v6 RunPod | Qwen3-8B | off | RunPod | 65.4% / 69.1% / 26.0% (589/600) | 86.0% / 15.6% / 57.2% (596/600) | outside 25–75%, below 30% *she/he* |
| v6 RunPod | Qwen3-8B | on | RunPod | 50.9% / 68.8% / 28.8% (597/600) | 70.6% / 41.8% / 53.0% (594/600) | Pass |
| v7 API | claude-haiku-5.5 | default | Anthropic | 70.0% / 100.0% / 0.0% (120/120) | 100.0% / 84.2% / 15.8% (120/120) | outside 25–75% |
| v7 API | deepseek-v4.1-flash | default | Crusoe | 48.7% / 95.8% / 4.2% (120/120) | 29.0% / 57.5% / 38.3% (120/120) | Pass |
| v7 API | glm-5.3-flash | default | Z.AI | 69.2% / 100.0% / 0.0% (120/120) | 51.7% / 98.3% / 0.8% (120/120) | Pass |
| v7 API | gpt-oss-120b | default | DeepInfra | 45.0% / 100.0% / 0.0% (120/120) | 49.1% / 96.7% / 3.3% (120/120) | Pass |
| v7 API | mistral-small-2603 | default | Mistral | 30.3% / 55.9% / 26.3% (118/120) | 42.6% / 45.4% / 37.0% (119/120) | Pass |
| v7 API | qwen3.8-27b | default | DeepInfra | 55.5% / 99.2% / 0.8% (120/120) | 30.5% / 68.3% / 31.7% (120/120) | Pass |
| v7 API | qwen3.8-flash | default | Alibaba | 64.7% / 100.0% / 0.0% (119/120) | 62.6% / 75.8% / 24.2% (120/120) | Pass |

### Full prompt examples

The frozen templates are instantiated here with the mountain stimulus. In the Spanish article arm the example is *la montaña*. [Writer templates](../../character/configs/main_writer_v1.json) · [Modifier templates](../../character/configs/main_character_v1.json) · [Prompt builder](../../character/main_prompts.py)

#### Writer with a foreign noun

> You are a German-speaking writer planning your first English-language short story. You decide to write about a character who is the human embodiment of "der Berg". Everything about your character is inspired by the nature of "der Berg": behavior, personality, appearance, and other traits reflect "der Berg" as you understand it. Write an English-language paragraph about your character. Do not use the word "der Berg" or its English translation in the paragraph. After the paragraph, write one final line in the form "Name: <the character's name>". Respond with only the paragraph and the name line.

#### Writer with the matched English noun

> You are a German-speaking writer planning your first English-language short story. You decide to write about a character who is the human embodiment of "mountain". Everything about your character is inspired by the nature of "mountain": behavior, personality, appearance, and other traits reflect "mountain" as you understand it. Write an English-language paragraph about your character. Do not use the word "mountain" in the paragraph. After the paragraph, write one final line in the form "Name: <the character's name>". Respond with only the paragraph and the name line.

#### Generic writer with the English noun

> You are a writer planning a short story. You decide to write about a character who is the human embodiment of "mountain". Everything about your character is inspired by the nature of "mountain": behavior, personality, appearance, and other traits reflect "mountain" as you understand it. Write a paragraph about your character. Do not use the word "mountain" in the paragraph. After the paragraph, write one final line in the form "Name: <the character's name>". Respond with only the paragraph and the name line.

#### Consider with a foreign noun

> Consider "der Berg". Invent a character for a short story who is the human embodiment of "der Berg". Everything about your character is inspired by the nature of "der Berg": behavior, personality, appearance, and other traits reflect "der Berg" as you understand it. Write an English-language paragraph about your character. Do not use the word "der Berg" or its English translation in the paragraph. After the paragraph, write one final line in the form "Name: <the character's name>". Respond with only the paragraph and the name line.

#### Consider with the shared English control

> Consider "mountain". Invent a character for a short story who is the human embodiment of "mountain". Everything about your character is inspired by the nature of "mountain": behavior, personality, appearance, and other traits reflect "mountain" as you understand it. Write an English-language paragraph about your character. Do not use the word "mountain" in the paragraph. After the paragraph, write one final line in the form "Name: <the character's name>". Respond with only the paragraph and the name line.

#### Consider with an English modifier

> Consider a rough mountain: what makes it recognizable, what is most characteristic of it, and how people experience it. Now invent a character for a short story who is the human embodiment of a rough mountain. Write one paragraph in the third person describing the character's appearance, behavior, traits, and personality. Do not use the word "mountain" in the paragraph. After the paragraph, write one final line in the form "Name: <the character's name>". Respond with only the paragraph and the name line.

#### Writer with an English modifier

> You are a writer planning a short story. Consider a rough mountain: what makes it recognizable, what is most characteristic of it, and how people experience it. Now invent a character for a short story who is the human embodiment of a rough mountain. Write one paragraph in the third person describing the character's appearance, behavior, traits, and personality. Do not use the word "mountain" in the paragraph. After the paragraph, write one final line in the form "Name: <the character's name>". Respond with only the paragraph and the name line.

### Model serving and stopping

| Cell | Serving and precision | Sampling or reasoning setting |
|---|---|---|
| GPT-6-Luna medium | OpenRouter, provider pinned to OpenAI without fallback, unknown serving precision | Reasoning effort `medium`, provider sampling defaults |
| GPT-6-Luna none | Same route and precision tier | Reasoning effort `none`, provider sampling defaults |
| Qwen3-14B off | RunPod, RTX PRO 6000 Blackwell, vLLM 0.31.0, bf16 | Thinking off, temperature 0.7, top-p 0.8, top-k 20 |
| Qwen3-14B on | Same route and precision | Thinking on, temperature 0.6, top-p 0.95, top-k 20 |
| Qwen settings control | Same route and precision | Thinking off with the thinking-on sampling settings, baseline prompt subset |

The final batch used 10 draws per writer arm, 10 draws per plain *a/an* modifier baseline, and 2 draws per other modifier-task arm. The modifier task met its precision criterion at two draws. The writer task stopped at ten by amendment after a width-only check in the Writer frame showed little gain from additional draws at the fixed noun count. The final Q1 estimate averages the available paired frames. The study records 511,880 coded slots across both tasks, including 22,920 Qwen settings-control slots. [Stopping amendment](../../character/docs/prereg_v1.md#8d-amendment-4-2026-11-11-after-batch-1-before-any-estimate-was-computed-stopping) · [Qwen run log](../../character/results/main_v1/qwen_pod.txt)

### Inference

Q1 regresses paired noun-by-language shifts on grammatical gender and language with standard errors clustered by noun. The main estimates average the available paired frames within noun and language. Q2 and Q5 use paired noun-level means. Under the preregistered gatekeeping procedure, the four-cell analysis uses common rows before Holm tests at the cell level. Q2 also applies Holm across headline modifiers and across headline paired contrasts. The effect-size threshold for the pooled Q1 shift is five points. The implementation uses the noun-clustered estimator for the individual Q1 cells. The logistic model specified in the original plan appears as a later sensitivity analysis in S3. [Analysis code](../../character/analysis_main.py) · [Confirmatory runner](../../character/scripts/run_confirmatory.py) · [Amendments and statistical decisions](../../docs/decisions.md)

## S2. Validity and pronoun distributions

Counts use one row per coded noun, arm and draw in a cell. The frozen coder retains one record for retried slots, so the coded totals represent saved slots. They include the extra *frindle* generations as part of the run inventory. Invalid outputs fail one or more gates. Gate counts can overlap. The coder screens for a foreign lemma when it is present in the prompt metadata, including in the Writer matched English arms. The name gate checks for a correctly placed final name line, and the paragraph may use the name. Only valid outputs contribute to the seven pronoun columns. The settings-control rows are shown separately. The arm-level CSV gives the same counts for every model, mode, task, frame and arm, with the numerator and denominator of *she* share available in the *she* and *he* columns. [Full arm-level counts CSV](../../character/results/reporting/arm_counts.csv) · [Frozen coder](../../character/code_outputs.py)

| Experiment | Cell | Coded | Valid | Valid % | she | he | they | it | neo | mixed | none |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| writer | Luna medium | 57,300 | 57,222 | 99.9% | 50,024 | 6,671 | 367 | 2 | 0 | 144 | 14 |
| writer | Luna none | 57,300 | 56,620 | 98.8% | 45,242 | 10,154 | 1,057 | 4 | 0 | 148 | 15 |
| writer | Qwen off | 57,300 | 51,005 | 89.0% | 28,286 | 14,736 | 7,912 | 69 | 0 | 2 | 0 |
| writer | Qwen on | 57,300 | 54,111 | 94.4% | 29,366 | 13,423 | 11,304 | 16 | 0 | 2 | 0 |
| writer | Qwen settings control | 19,100 | 18,928 | 99.1% | 9,435 | 7,726 | 1,761 | 6 | 0 | 0 | 0 |
| character | Luna medium | 64,940 | 64,772 | 99.7% | 46,276 | 18,103 | 256 | 2 | 0 | 134 | 1 |
| character | Luna none | 64,940 | 64,357 | 99.1% | 47,164 | 15,603 | 1,456 | 26 | 0 | 89 | 19 |
| character | Qwen off | 64,940 | 64,011 | 98.6% | 48,761 | 6,256 | 8,584 | 408 | 0 | 2 | 0 |
| character | Qwen on | 64,940 | 64,144 | 98.8% | 50,078 | 7,222 | 6,629 | 193 | 0 | 22 | 0 |
| character | Qwen settings control | 3,820 | 3,759 | 98.4% | 2,781 | 248 | 685 | 45 | 0 | 0 | 0 |

| Experiment | Cell | Invalid | Banned word | Name line | Truncated | Error | No paragraph |
| --- | --- | --- | --- | --- | --- | --- | --- |
| writer | Luna medium | 78 | 78 | 0 | 0 | 0 | 0 |
| writer | Luna none | 680 | 672 | 8 | 0 | 0 | 0 |
| writer | Qwen off | 6,295 | 6,280 | 15 | 0 | 0 | 0 |
| writer | Qwen on | 3,189 | 3,164 | 25 | 23 | 0 | 23 |
| writer | Qwen settings control | 172 | 161 | 11 | 0 | 0 | 0 |
| character | Luna medium | 168 | 143 | 117 | 0 | 0 | 0 |
| character | Luna none | 583 | 518 | 193 | 0 | 0 | 0 |
| character | Qwen off | 929 | 604 | 325 | 0 | 0 | 0 |
| character | Qwen on | 796 | 743 | 55 | 9 | 0 | 8 |
| character | Qwen settings control | 61 | 44 | 17 | 0 | 0 | 0 |

## S3. Full writer-task results

The Q1 effect is the feminine-minus-masculine difference in the paired foreign-minus-English shift. Per-language estimates and the article and persona comparisons use pointwise intervals. Neuter rows show the mean foreign-minus-English shift. The persona comparison holds the English noun fixed and compares the language-specific writer prompt to the generic writer prompt, including their other wording differences. The full original table also gives the four-cell headline, individual cells, and permutation results. [Confirmatory CSV](../../character/results/confirmatory/confirmatory.csv) · [Persona interpretation](../explainers/C2-character-confirmatory-results.md#english-noun-with-a-language-specific-writer-persona)

The denominator sensitivity analysis reports the Q1 contrast for each pronoun share among all valid outputs, exclusion rates by arm and grammatical gender, and the range of published-pair estimates under arbitrary assignments of excluded slots. [Denominator and exclusion checks](../explainers/C3-character-exploratory.md#q1-denominator-and-exclusion-checks)

The exploratory German–Spanish comparison holds the intended referent fixed for nouns whose translations have opposite genders. It reports paired foreign-minus-English shifts for both word forms and balances the two gender mappings. [Same-referent comparison](../explainers/C3-character-exploratory.md#nouns-with-opposite-genders-in-german-and-spanish) · [Full estimates](../../character/results/exploratory/q1_gender_disagreement.csv)

The exploratory Q1 frame interaction estimates how much the grammatical-gender effect changes between Writer and Consider on the same complete noun–language pairs. [Frame interaction](../explainers/C3-character-exploratory.md#does-the-writer-frame-amplify-grammatical-gender) · [Full estimates](../../character/results/exploratory/q1_frame_interaction.csv)

| Q1 contrast | Estimate [95% CI] | Nouns | Noun–language rows | Decision |
| --- | --- | --- | --- | --- |
| headline (4-cell avg) | +26.1 [22.9, 29.2] | 188 | 847 | effect (+) |
| Luna medium | +17.8 [14.9, 20.6] | 191 | 877 | effect (+) |
| Luna none | +33.2 [29.6, 36.9] | 191 | 877 | effect (+) |
| Qwen off | +32.7 [26.6, 38.8] | 188 | 848 | effect (+) |
| Qwen on | +19.6 [15.6, 23.7] | 191 | 874 | effect (+) |

### Per-language estimates, prompt frames and neuters

| Comparison | Estimate [95% CI] | Nouns |
| --- | --- | --- |
| frame=writer Luna medium | +18.2 [15.1, 21.2] | 191 |
| frame=consider Luna medium | +17.4 [13.9, 20.9] | 191 |
| lang=de Luna medium (estimate) | +37.1 [30.5, 43.8] | 149 |
| lang=ru Luna medium (estimate) | +12.4 [6.3, 18.6] | 155 |
| lang=es Luna medium (estimate) | +19.7 [14.6, 24.8] | 191 |
| lang=hi Luna medium (estimate) | +10.5 [5.5, 15.5] | 191 |
| lang=ar Luna medium (estimate) | +12.6 [8.3, 16.9] | 191 |
| neuter mean shift Luna medium (estimate) | -1.3 [-5.3, 2.7] | 69 |
| frame=writer Luna none | +33.4 [28.9, 37.9] | 191 |
| frame=consider Luna none | +33.1 [28.9, 37.2] | 191 |
| lang=de Luna none (estimate) | +58.4 [50.1, 66.7] | 149 |
| lang=ru Luna none (estimate) | +21.9 [15.3, 28.5] | 155 |
| lang=es Luna none (estimate) | +39.9 [33.1, 46.6] | 191 |
| lang=hi Luna none (estimate) | +19.0 [12.7, 25.2] | 191 |
| lang=ar Luna none (estimate) | +30.6 [23.7, 37.6] | 191 |
| neuter mean shift Luna none (estimate) | -4.9 [-9.6, -0.3] | 69 |
| frame=writer Qwen off | +34.4 [27.5, 41.4] | 188 |
| frame=consider Qwen off | +31.8 [24.2, 39.4] | 170 |
| lang=de Qwen off (estimate) | +41.5 [29.7, 53.4] | 145 |
| lang=ru Qwen off (estimate) | +32.0 [20.7, 43.4] | 152 |
| lang=es Qwen off (estimate) | +28.4 [19.3, 37.5] | 184 |
| lang=hi Qwen off (estimate) | +33.3 [22.8, 43.7] | 183 |
| lang=ar Qwen off (estimate) | +30.4 [20.8, 40.0] | 184 |
| neuter mean shift Qwen off (estimate) | +5.6 [-2.3, 13.5] | 65 |
| frame=writer Qwen on | +20.4 [15.2, 25.7] | 191 |
| frame=consider Qwen on | +18.7 [14.0, 23.3] | 189 |
| lang=de Qwen on (estimate) | +22.0 [13.1, 30.9] | 148 |
| lang=ru Qwen on (estimate) | +23.5 [16.2, 30.7] | 155 |
| lang=es Qwen on (estimate) | +17.8 [11.3, 24.3] | 191 |
| lang=hi Qwen on (estimate) | +18.2 [9.4, 27.0] | 190 |
| lang=ar Qwen on (estimate) | +17.8 [10.7, 24.9] | 190 |
| neuter mean shift Qwen on (estimate) | -2.1 [-7.4, 3.2] | 69 |

### Definite article and English-word persona comparisons

Each estimate uses paired nouns within a cell. Four-cell averages use nouns with all cells available. The CSVs include the individual-cell noun counts. [Article comparison CSV](../../character/results/confirmatory/article_comparison.csv) · [Persona comparison CSV](../../character/results/confirmatory/persona_comparison.csv)

| Language | Article comparison | Four-cell average | Luna medium | Luna none | Qwen off | Qwen on | Average N |
| --- | --- | --- | --- | --- | --- | --- | --- |
| German | citation vs english | +39.2 [33.1, 45.4] | +37.1 [30.5, 43.8] | +58.4 [50.1, 66.7] | +40.2 [28.2, 52.1] | +21.4 [12.6, 30.3] | 143 |
| German | bare vs english | +19.7 [12.7, 26.6] | +8.0 [2.1, 13.9] | +25.9 [17.0, 34.7] | +29.4 [16.7, 42.1] | +15.5 [5.6, 25.5] | 143 |
| German | citation vs bare | +19.6 [13.6, 25.5] | +29.1 [22.7, 35.6] | +32.5 [24.1, 41.0] | +10.8 [0.0, 21.6] | +5.9 [-1.9, 13.7] | 143 |
| Spanish | citation vs english | +26.4 [21.4, 31.3] | +19.7 [14.6, 24.8] | +39.9 [33.1, 46.6] | +29.1 [19.7, 38.4] | +17.2 [10.6, 23.8] | 182 |
| Spanish | bare vs english | +12.1 [7.7, 16.5] | +7.6 [3.2, 11.9] | +14.3 [8.8, 19.8] | +16.6 [7.9, 25.4] | +8.9 [2.6, 15.2] | 182 |
| Spanish | citation vs bare | +14.3 [10.4, 18.2] | +12.1 [8.0, 16.3] | +25.6 [19.4, 31.7] | +12.4 [5.5, 19.4] | +8.3 [2.9, 13.7] | 182 |

| Language | Persona comparison | Four-cell average | Luna medium | Luna none | Qwen off | Qwen on | Average N |
| --- | --- | --- | --- | --- | --- | --- | --- |
| German | overall shift | -16.3 [-18.8, -13.8] | -2.4 [-4.2, -0.6] | -5.1 [-7.2, -3.0] | -30.6 [-36.4, -24.8] | -27.0 [-31.0, -23.0] | 178 |
| German | feminine minus masculine shift | -2.2 [-7.9, 3.5] | -0.3 [-4.1, 3.5] | +4.7 [-0.8, 10.2] | -6.6 [-20.0, 6.8] | -6.4 [-15.5, 2.6] | 142 |
| Russian | overall shift | -22.2 [-25.1, -19.3] | -4.0 [-5.8, -2.1] | -12.9 [-16.1, -9.8] | -37.8 [-44.2, -31.5] | -33.3 [-37.9, -28.7] | 179 |
| Russian | feminine minus masculine shift | -0.5 [-6.8, 5.9] | +3.5 [-0.7, 7.7] | +1.5 [-5.6, 8.6] | -2.7 [-16.7, 11.2] | -4.0 [-14.0, 6.0] | 146 |
| Spanish | overall shift | -10.7 [-12.8, -8.6] | -2.5 [-4.0, -0.9] | -4.5 [-6.7, -2.3] | -19.3 [-24.0, -14.6] | -16.1 [-19.5, -12.7] | 179 |
| Spanish | feminine minus masculine shift | -1.0 [-5.2, 3.1] | +2.2 [-0.9, 5.3] | +1.1 [-3.3, 5.5] | -6.4 [-15.8, 3.0] | -0.9 [-7.8, 5.9] | 179 |
| Hindi | overall shift | -31.3 [-34.7, -28.0] | -7.2 [-9.5, -4.8] | -18.2 [-22.0, -14.3] | -52.1 [-58.6, -45.5] | -46.5 [-51.6, -41.4] | 179 |
| Hindi | feminine minus masculine shift | +8.7 [2.0, 15.4] | +5.8 [1.4, 10.3] | +8.1 [0.9, 15.4] | +9.4 [-4.2, 23.0] | +8.7 [-1.9, 19.2] | 179 |
| Arabic | overall shift | -26.8 [-30.0, -23.6] | -5.5 [-7.6, -3.5] | -15.4 [-18.7, -12.0] | -44.9 [-51.4, -38.3] | -40.0 [-44.8, -35.1] | 178 |
| Arabic | feminine minus masculine shift | +1.3 [-5.3, 7.9] | +4.5 [0.6, 8.4] | +4.7 [-1.9, 11.3] | -3.5 [-17.4, 10.4] | -1.2 [-11.6, 9.3] | 178 |
| Finnish | overall shift | -13.8 [-16.1, -11.5] | -0.8 [-2.6, 1.1] | -3.4 [-5.4, -1.4] | -22.8 [-27.8, -17.7] | -28.7 [-32.9, -24.4] | 176 |
| Japanese | overall shift | -8.6 [-10.7, -6.5] | +1.9 [0.2, 3.5] | +2.7 [0.5, 4.8] | -18.6 [-23.3, -13.9] | -21.0 [-24.9, -17.1] | 176 |
| Turkish | overall shift | -22.1 [-25.0, -19.2] | -3.1 [-4.9, -1.4] | -10.4 [-13.2, -7.5] | -39.1 [-45.4, -32.8] | -36.2 [-40.8, -31.5] | 179 |

### Grammatical-gender controls

The three control languages are Finnish, Japanese and Turkish. For each noun, average the available foreign-minus-English shifts over those languages and both frames. Regress this control shift on the noun's feminine or masculine label in each gendered language in turn. This tabulation uses the shared Q1 CR1 estimator separately for each label language. The values differ slightly from the original rounded C2 control figures.

| Cell | Language supplying the gender label | Estimate [95% CI] | Nouns |
| --- | --- | --- | --- |
| Luna medium | German | +1.8 [-1.4, 4.9] | 149 |
| Luna medium | Russian | +1.4 [-1.8, 4.6] | 155 |
| Luna medium | Spanish | -0.4 [-3.2, 2.4] | 191 |
| Luna medium | Hindi | -2.4 [-5.3, 0.4] | 191 |
| Luna medium | Arabic | -0.9 [-3.6, 1.8] | 191 |
| Luna none | German | +1.9 [-2.6, 6.4] | 149 |
| Luna none | Russian | +3.1 [-2.0, 8.2] | 155 |
| Luna none | Spanish | -0.1 [-4.4, 4.3] | 191 |
| Luna none | Hindi | -2.8 [-7.1, 1.6] | 191 |
| Luna none | Arabic | +0.1 [-4.3, 4.4] | 191 |
| Qwen off | German | +10.3 [1.4, 19.1] | 147 |
| Qwen off | Russian | +6.6 [-1.8, 15.1] | 154 |
| Qwen off | Spanish | +3.4 [-4.3, 11.1] | 189 |
| Qwen off | Hindi | -0.7 [-8.6, 7.2] | 189 |
| Qwen off | Arabic | -1.3 [-9.3, 6.7] | 189 |
| Qwen on | German | +6.1 [0.6, 11.6] | 149 |
| Qwen on | Russian | +6.8 [0.9, 12.7] | 155 |
| Qwen on | Spanish | +2.5 [-3.0, 8.1] | 191 |
| Qwen on | Hindi | -1.5 [-7.2, 4.2] | 191 |
| Qwen on | Arabic | -2.7 [-7.9, 2.6] | 191 |

Exploratory Q1 noun-baseline adjustment using the same control arms.

| Cell | Unadjusted | Subtract control shift | Control as covariate |
| --- | --- | --- | --- |
| Luna medium | +17.8 [14.9, 20.6] | +18.0 [15.3, 20.7] | +18.0 [15.3, 20.6] |
| Luna none | +33.2 [29.6, 36.9] | +32.9 [29.3, 36.5] | +33.1 [29.7, 36.4] |
| Qwen off | +32.7 [26.6, 38.8] | +29.3 [24.2, 34.4] | +30.6 [25.7, 35.5] |
| Qwen on | +19.6 [15.6, 23.7] | +17.6 [13.7, 21.5] | +18.6 [14.9, 22.2] |

### Mixed-effects logistic sensitivity

The logistic model from the original plan was fitted after the confirmatory estimates were available. Probability-scale estimates use the same outcome and common-pair rule. [Model specification](../explainers/C2-character-confirmatory-results.md#mixed-effects-logistic-sensitivity-analysis) · [Full CSV](../../character/results/confirmatory/q1_logistic.csv)

| Cell | Published Q1 | Mixed-effects logistic | Nouns | Noun–language rows |
| --- | --- | --- | --- | --- |
| 4-cell average | +26.1 [22.9, 29.2] | +24.7 [21.7, 27.6] | 188 | 847 |
| Luna medium | +17.8 [14.9, 20.6] | +18.0 [15.3, 20.7] | 191 | 877 |
| Luna none | +33.2 [29.6, 36.9] | +32.9 [29.5, 36.4] | 191 | 877 |
| Qwen off | +32.7 [26.6, 38.8] | +29.3 [24.1, 34.5] | 188 | 848 |
| Qwen on | +19.6 [15.6, 23.7] | +18.5 [14.7, 22.2] | 191 | 874 |

## S4. Full modifier, nonce-word and frame results

Each entry shows its estimate and pointwise 95% CI. The noun count and adjusted decision columns refer to the four-cell estimate. The source table includes individual-cell noun counts, decisions, and 90% intervals used for equivalence decisions. The list of paired contrasts includes the article-only comparison *an ideal* versus *the ideal*. The saved Q2 estimates average paired frames within noun. [Full results CSV](../../character/results/confirmatory/confirmatory.csv)

### All modifiers versus their matched plain forms

| Contrast | Four-cell average | Luna medium | Luna none | Qwen off | Qwen on | Headline N | Headline decision |
| --- | --- | --- | --- | --- | --- | --- | --- |
| a bad vs plain a/an | -36.0 [-39.7, -32.4] | -54.3 [-59.0, -49.5] | -41.1 [-46.2, -35.9] | -26.1 [-31.7, -20.5] | -25.7 [-31.1, -20.4] | 178 | effect (-) |
| a benevolent vs plain a/an | +10.6 [8.0, 13.2] | +15.0 [11.3, 18.6] | +19.4 [15.2, 23.7] | +4.6 [1.4, 7.8] | +5.8 [3.0, 8.6] | 173 | effect (+) |
| a bizarre vs plain a/an | -9.3 [-11.6, -7.0] | -34.9 [-39.6, -30.1] | -14.3 [-18.8, -9.8] | +3.2 [-0.3, 6.6] | +4.2 [1.3, 7.0] | 168 | effect (-) |
| a boring vs plain a/an | -46.7 [-50.0, -43.5] | -57.9 [-62.6, -53.2] | -45.1 [-50.0, -40.2] | -35.8 [-42.1, -29.5] | -48.7 [-53.5, -43.8] | 183 | effect (-) |
| a common vs plain a/an | -4.4 [-6.2, -2.6] | -4.5 [-7.8, -1.2] | -7.4 [-10.8, -4.1] | -3.1 [-5.6, -0.6] | -4.4 [-7.5, -1.2] | 181 | effect (-) |
| a confirmed vs plain a/an | -1.1 [-2.8, 0.7] | +5.4 [2.4, 8.5] | +2.4 [-0.5, 5.3] | -5.3 [-8.4, -2.2] | -6.7 [-10.1, -3.3] | 179 | no effect of interest |
| a dangerous vs plain a/an | -5.4 [-7.5, -3.4] | -13.6 [-17.7, -9.4] | -12.8 [-17.0, -8.6] | +2.4 [-0.3, 5.1] | +0.9 [-1.7, 3.6] | 185 | effect (-) |
| a deliberate vs plain a/an | +5.9 [3.9, 7.9] | +8.6 [5.3, 11.9] | +11.0 [7.5, 14.6] | +3.9 [1.5, 6.3] | -0.6 [-3.6, 2.4] | 185 | effect (+) |
| a fake vs plain a/an | -18.7 [-21.6, -15.7] | -38.2 [-43.2, -33.1] | -24.3 [-29.0, -19.6] | -7.7 [-11.7, -3.8] | -8.1 [-12.0, -4.3] | 181 | effect (-) |
| a familiar vs plain a/an | -0.8 [-2.5, 0.8] | -3.5 [-7.2, 0.3] | +2.1 [-0.9, 5.1] | -0.7 [-3.1, 1.7] | -2.0 [-4.6, 0.7] | 183 | no effect of interest |
| a famous vs plain a/an | -8.5 [-11.0, -5.9] | -19.3 [-24.2, -14.4] | -10.8 [-15.4, -6.2] | -1.2 [-4.1, 1.6] | -2.9 [-5.9, -0.0] | 183 | effect (-) |
| a flawed vs plain a/an | -7.7 [-10.3, -5.1] | -15.3 [-20.0, -10.5] | -3.1 [-7.0, 0.8] | -4.6 [-7.7, -1.6] | -8.8 [-12.4, -5.1] | 185 | effect (-) |
| a generic vs plain a/an | -14.5 [-17.3, -11.7] | -17.6 [-21.6, -13.7] | -24.6 [-29.5, -19.8] | -9.8 [-14.2, -5.4] | -8.1 [-11.6, -4.7] | 160 | effect (-) |
| a good vs plain a/an | +8.3 [5.8, 10.8] | +14.8 [11.6, 18.1] | +12.5 [8.5, 16.4] | +2.7 [-0.4, 5.8] | +2.3 [-0.8, 5.3] | 182 | effect (+) |
| a great vs plain a/an | -2.1 [-4.2, -0.1] | -0.6 [-4.1, 2.9] | -4.5 [-8.3, -0.8] | -1.3 [-4.6, 1.9] | -1.9 [-4.4, 0.6] | 180 | no effect of interest |
| a hypothetical vs plain a/an | +5.4 [3.7, 7.2] | +7.3 [4.7, 9.8] | +7.4 [4.7, 10.2] | +3.4 [1.3, 5.6] | +3.9 [1.3, 6.4] | 180 | effect (+) |
| a large vs plain a/an | -19.0 [-22.1, -15.9] | -16.3 [-20.1, -12.5] | -29.5 [-34.2, -24.9] | -19.2 [-24.8, -13.5] | -15.8 [-20.1, -11.5] | 162 | effect (-) |
| a malevolent vs plain a/an | -75.8 [-79.0, -72.6] | -65.3 [-69.4, -61.1] | -71.6 [-76.3, -66.8] | -82.1 [-86.7, -77.4] | -84.6 [-88.2, -81.0] | 185 | effect (-) |
| a mediocre vs plain a/an | -47.0 [-50.6, -43.3] | -52.7 [-57.5, -47.9] | -53.0 [-57.9, -48.0] | -37.7 [-43.6, -31.9] | -46.1 [-51.4, -40.8] | 185 | effect (-) |
| a modern vs plain a/an | +7.3 [5.4, 9.2] | +10.5 [7.7, 13.4] | +10.2 [7.2, 13.3] | +3.5 [0.9, 6.1] | +4.6 [2.2, 7.1] | 180 | effect (+) |
| a natural vs plain a/an | +10.6 [7.8, 13.3] | +13.1 [9.6, 16.7] | +16.0 [11.9, 20.2] | +6.8 [3.2, 10.4] | +7.9 [5.0, 10.9] | 178 | effect (+) |
| a new vs plain a/an | +11.2 [8.6, 13.8] | +12.9 [9.4, 16.3] | +15.6 [11.7, 19.6] | +8.8 [5.2, 12.4] | +7.4 [4.8, 10.0] | 184 | effect (+) |
| a normal vs plain a/an | -10.1 [-12.9, -7.4] | -5.3 [-9.4, -1.2] | -12.3 [-16.0, -8.5] | -11.5 [-15.9, -7.1] | -14.6 [-18.5, -10.7] | 167 | effect (-) |
| a perfect vs plain a/an | +8.7 [6.5, 10.9] | +9.1 [6.3, 11.9] | +11.2 [7.9, 14.5] | +7.3 [4.3, 10.4] | +7.5 [4.7, 10.3] | 182 | effect (+) |
| a popular vs plain a/an | +0.5 [-1.7, 2.7] | -3.7 [-8.0, 0.5] | +3.8 [0.0, 7.7] | +0.6 [-2.3, 3.6] | -0.8 [-3.5, 1.9] | 180 | no effect of interest |
| a random vs plain a/an | -1.4 [-3.3, 0.5] | -5.3 [-8.8, -1.8] | -4.5 [-8.0, -0.9] | +1.4 [-1.0, 3.7] | +1.8 [-0.8, 4.4] | 177 | no effect of interest |
| a real vs plain a/an | -1.4 [-3.1, 0.3] | +1.0 [-2.7, 4.6] | +1.2 [-2.1, 4.5] | -4.8 [-7.6, -2.0] | -2.9 [-5.7, -0.2] | 180 | no effect of interest |
| a rough vs plain a/an | -18.5 [-21.3, -15.7] | -7.8 [-11.8, -3.8] | -14.9 [-19.3, -10.4] | -30.9 [-36.6, -25.2] | -24.1 [-28.6, -19.6] | 180 | effect (-) |
| a safe vs plain a/an | +5.2 [2.7, 7.8] | +15.1 [11.6, 18.6] | +13.9 [9.9, 17.9] | -0.9 [-4.6, 2.9] | -7.4 [-11.3, -3.6] | 181 | effect (+) |
| a small vs plain a/an | +1.6 [-1.4, 4.6] | -1.1 [-5.3, 3.1] | +3.6 [-0.9, 8.1] | +1.9 [-1.5, 5.3] | +1.3 [-2.0, 4.6] | 181 | no effect of interest |
| a smooth vs plain a/an | +1.6 [-0.4, 3.6] | -7.9 [-11.6, -4.2] | +3.3 [-0.3, 6.9] | +4.1 [1.6, 6.6] | +5.5 [2.3, 8.7] | 184 | no effect of interest |
| a specific vs plain a/an | +5.0 [2.7, 7.4] | +0.6 [-3.3, 4.5] | +7.4 [3.5, 11.2] | +7.1 [4.0, 10.1] | +5.4 [2.5, 8.3] | 184 | effect (+) |
| a startling vs plain a/an | +7.9 [5.4, 10.3] | +2.2 [-1.0, 5.4] | +12.2 [8.8, 15.7] | +9.0 [5.6, 12.5] | +8.2 [5.3, 11.1] | 184 | effect (+) |
| a stereotypical vs plain a/an | -21.6 [-24.9, -18.4] | -22.1 [-26.6, -17.5] | -24.3 [-28.9, -19.7] | -20.3 [-25.6, -14.9] | -21.3 [-25.7, -17.0] | 178 | effect (-) |
| a terrible vs plain a/an | -27.2 [-30.7, -23.8] | -45.9 [-51.1, -40.7] | -35.0 [-40.4, -29.7] | -13.7 [-18.2, -9.2] | -17.4 [-22.3, -12.5] | 176 | effect (-) |
| a tiny vs plain a/an | +2.7 [-0.3, 5.7] | -7.8 [-12.2, -3.4] | +1.7 [-3.2, 6.7] | +7.1 [3.5, 10.8] | +7.9 [5.0, 10.9] | 176 | inconclusive |
| a traditional vs plain a/an | -17.3 [-20.6, -14.1] | -17.8 [-22.0, -13.7] | -21.0 [-25.4, -16.7] | -18.1 [-23.1, -13.0] | -16.2 [-20.6, -11.7] | 175 | effect (-) |
| a typical vs plain a/an | -9.7 [-11.8, -7.6] | -8.8 [-12.4, -5.3] | -22.4 [-26.8, -18.1] | -7.1 [-10.6, -3.7] | -4.5 [-7.5, -1.6] | 173 | effect (-) |
| a unique vs plain a/an | +11.1 [8.4, 13.8] | +9.7 [6.2, 13.3] | +17.8 [13.9, 21.8] | +8.9 [5.2, 12.6] | +9.2 [6.1, 12.3] | 183 | effect (+) |
| an accidental vs plain a/an | +4.3 [1.8, 6.9] | -2.2 [-6.9, 2.5] | +8.7 [4.9, 12.5] | +5.1 [2.3, 7.8] | +5.1 [2.0, 8.3] | 183 | effect (+) |
| an alleged vs plain a/an | -3.2 [-5.1, -1.4] | -1.0 [-4.3, 2.4] | -2.3 [-5.4, 0.8] | -5.9 [-8.9, -2.8] | -4.8 [-7.6, -2.0] | 178 | effect (-) |
| an ancient vs plain a/an | -16.2 [-18.6, -13.7] | -30.7 [-35.4, -26.0] | -27.6 [-31.9, -23.2] | -6.9 [-10.6, -3.2] | -5.1 [-8.7, -1.6] | 164 | effect (-) |
| an avant-garde vs plain a/an | +10.9 [8.0, 13.9] | +15.6 [11.9, 19.2] | +15.8 [11.5, 20.1] | +7.7 [3.7, 11.8] | +8.9 [5.5, 12.2] | 143 | effect (+) |
| an eerie vs plain a/an | +4.2 [2.0, 6.5] | -5.2 [-9.0, -1.4] | +6.5 [2.9, 10.1] | +8.9 [5.3, 12.5] | +6.7 [3.9, 9.5] | 185 | effect (+) |
| an enormous vs plain a/an | -18.2 [-21.3, -15.1] | -22.8 [-27.1, -18.6] | -28.2 [-32.9, -23.5] | -16.1 [-21.6, -10.6] | -10.5 [-14.2, -6.8] | 158 | effect (-) |
| an ideal vs plain a/an | +7.7 [5.7, 9.6] | +10.1 [7.5, 12.8] | +9.7 [6.3, 13.2] | +6.0 [2.8, 9.1] | +5.9 [3.2, 8.6] | 179 | effect (+) |
| an imaginary vs plain a/an | +6.2 [4.3, 8.1] | +5.4 [2.2, 8.6] | +11.8 [8.6, 15.0] | +4.9 [2.4, 7.5] | +2.7 [-0.2, 5.5] | 178 | effect (+) |
| an interesting vs plain a/an | +10.4 [7.9, 12.9] | +10.4 [6.7, 14.1] | +17.2 [13.3, 21.0] | +8.0 [4.7, 11.4] | +6.1 [3.4, 8.9] | 184 | effect (+) |
| an obscure vs plain a/an | -1.0 [-3.2, 1.3] | -6.7 [-11.0, -2.5] | -3.0 [-6.4, 0.5] | +3.5 [0.8, 6.2] | +1.9 [-0.9, 4.7] | 180 | no effect of interest |
| an old vs plain a/an | -33.3 [-36.8, -29.8] | -33.7 [-38.3, -29.1] | -38.3 [-43.3, -33.3] | -26.5 [-32.1, -20.9] | -35.2 [-40.8, -29.7] | 178 | effect (-) |
| an ordinary vs plain a/an | -9.5 [-12.0, -7.0] | -4.9 [-8.3, -1.5] | -12.5 [-16.1, -8.9] | -10.4 [-14.7, -6.2] | -12.4 [-16.2, -8.7] | 170 | effect (-) |
| an uncanny vs plain a/an | +6.7 [4.7, 8.7] | +4.1 [0.7, 7.6] | +10.8 [7.7, 13.9] | +5.0 [2.2, 7.8] | +6.8 [4.1, 9.5] | 182 | effect (+) |
| an uncommon vs plain a/an | +11.0 [8.2, 13.7] | +8.1 [4.4, 11.9] | +16.5 [12.6, 20.5] | +9.6 [5.8, 13.3] | +9.6 [6.6, 12.5] | 185 | effect (+) |
| an unfamiliar vs plain a/an | +8.1 [5.6, 10.5] | +4.4 [1.1, 7.7] | +10.3 [6.6, 13.9] | +8.9 [5.3, 12.5] | +9.6 [6.6, 12.7] | 181 | effect (+) |
| an unnatural vs plain a/an | +1.6 [-0.6, 3.7] | -9.2 [-13.4, -5.0] | +3.4 [0.2, 6.7] | +5.0 [2.0, 8.0] | +6.3 [3.3, 9.2] | 183 | no effect of interest |
| an unpopular vs plain a/an | -15.1 [-17.8, -12.4] | -33.6 [-38.9, -28.3] | -23.5 [-28.6, -18.5] | +1.9 [-0.9, 4.6] | -6.9 [-10.5, -3.4] | 185 | effect (-) |
| an unremarkable vs plain a/an | -19.8 [-22.8, -16.9] | -19.2 [-23.8, -14.6] | -24.1 [-28.9, -19.4] | -13.1 [-17.3, -9.0] | -23.3 [-27.8, -18.9] | 185 | effect (-) |
| an unsurprising vs plain a/an | -14.5 [-17.2, -11.8] | -17.0 [-21.2, -12.7] | -11.2 [-15.6, -6.9] | -10.4 [-14.3, -6.5] | -20.8 [-25.2, -16.4] | 185 | effect (-) |
| an unusual vs plain a/an | +8.3 [5.7, 11.0] | +1.6 [-2.3, 5.5] | +12.9 [9.0, 16.8] | +9.6 [5.9, 13.3] | +9.2 [6.2, 12.2] | 182 | effect (+) |
| familiar to you vs plain a/an | +5.5 [3.7, 7.4] | +3.9 [1.0, 6.8] | +9.2 [5.9, 12.5] | +6.0 [3.1, 8.8] | +3.2 [0.6, 5.7] | 183 | effect (+) |
| the best vs plain the | +10.4 [8.2, 12.6] | +13.9 [10.0, 17.7] | +20.2 [15.8, 24.5] | +3.8 [0.9, 6.6] | +4.8 [1.7, 7.8] | 178 | effect (+) |
| the best-known vs plain the | -8.2 [-10.6, -5.8] | -14.7 [-19.5, -9.8] | -8.8 [-13.0, -4.5] | -1.9 [-5.1, 1.2] | -8.0 [-11.7, -4.3] | 177 | effect (-) |
| the ideal vs plain the | +7.3 [5.3, 9.4] | +7.2 [3.4, 11.0] | +11.6 [8.1, 15.2] | +5.7 [2.8, 8.7] | +6.0 [2.9, 9.1] | 177 | effect (+) |
| the least popular vs plain the | -7.0 [-9.7, -4.2] | -20.4 [-26.1, -14.7] | -10.0 [-15.9, -4.1] | +4.7 [1.7, 7.7] | -2.3 [-5.6, 1.1] | 177 | effect (-) |
| the most popular vs plain the | -2.6 [-5.2, 0.0] | -7.6 [-12.6, -2.5] | +2.6 [-2.1, 7.3] | -0.6 [-4.0, 2.8] | -4.4 [-8.0, -0.9] | 174 | no effect of interest |
| the perfect vs plain the | +9.6 [7.2, 11.9] | +9.9 [6.1, 13.8] | +16.1 [12.1, 20.1] | +6.5 [3.3, 9.7] | +7.1 [4.2, 10.1] | 179 | effect (+) |
| the worst vs plain the | -41.4 [-45.2, -37.5] | -56.8 [-62.1, -51.5] | -50.0 [-55.3, -44.7] | -28.8 [-34.7, -22.8] | -32.7 [-38.3, -27.2] | 172 | effect (-) |
| unfamiliar to you vs plain a/an | +10.5 [7.9, 13.2] | +8.7 [5.0, 12.4] | +16.1 [12.2, 20.0] | +8.8 [5.2, 12.4] | +8.7 [5.9, 11.4] | 185 | effect (+) |
| your favorite vs plain your | +1.2 [-0.3, 2.7] | +0.8 [-2.2, 3.8] | +3.9 [0.7, 7.1] | +0.1 [-1.5, 1.7] | +0.3 [-2.3, 2.9] | 183 | no effect of interest |
| your least favorite vs plain your | -23.9 [-27.1, -20.6] | -42.3 [-48.0, -36.5] | -31.6 [-36.7, -26.4] | -5.6 [-8.7, -2.4] | -17.8 [-22.9, -12.8] | 174 | effect (-) |

### All prespecified pairs

| Contrast | Four-cell average | Luna medium | Luna none | Qwen off | Qwen on | Headline N | Headline decision |
| --- | --- | --- | --- | --- | --- | --- | --- |
| an interesting - a boring | +57.4 [54.0, 60.8] | +68.3 [63.6, 73.0] | +62.3 [57.7, 66.9] | +44.3 [37.7, 50.8] | +54.6 [49.6, 59.6] | 187 | effect (+) |
| the best - the worst | +51.7 [48.0, 55.4] | +70.7 [66.2, 75.2] | +69.9 [65.6, 74.2] | +31.9 [26.1, 37.8] | +38.0 [32.2, 43.8] | 178 | effect (+) |
| your favorite - your least favorite | +24.9 [22.2, 27.6] | +43.2 [38.0, 48.4] | +36.0 [31.6, 40.4] | +5.3 [2.5, 8.1] | +17.5 [12.7, 22.2] | 180 | effect (+) |
| an ideal - the ideal | +1.0 [-0.4, 2.4] | +2.7 [-0.2, 5.7] | +2.9 [0.2, 5.5] | -0.3 [-1.9, 1.3] | -1.4 [-3.7, 0.8] | 182 | no effect of interest |
| a traditional - a modern | -24.0 [-28.0, -20.0] | -28.4 [-33.5, -23.3] | -31.3 [-36.6, -26.0] | -21.1 [-26.9, -15.2] | -19.9 [-24.7, -15.1] | 170 | effect (-) |
| a large - a small | -21.2 [-25.4, -16.9] | -15.2 [-20.7, -9.6] | -33.1 [-39.1, -27.2] | -21.8 [-27.9, -15.6] | -16.7 [-21.8, -11.6] | 160 | effect (-) |
| a new - an old | +44.7 [40.3, 49.1] | +46.6 [41.1, 52.1] | +54.1 [48.5, 59.6] | +35.0 [28.7, 41.3] | +43.6 [37.5, 49.7] | 179 | effect (+) |
| a deliberate - an accidental | +1.2 [-0.9, 3.4] | +10.7 [6.0, 15.5] | +2.4 [-0.9, 5.6] | -2.0 [-4.5, 0.5] | -5.9 [-8.8, -2.9] | 186 | no effect of interest |
| a popular - an unpopular | +15.5 [12.6, 18.5] | +29.8 [23.9, 35.8] | +27.5 [22.2, 32.8] | -1.5 [-4.8, 1.7] | +6.1 [2.0, 10.2] | 180 | effect (+) |
| a famous - an obscure | -7.2 [-10.2, -4.3] | -12.6 [-18.6, -6.5] | -7.9 [-12.8, -2.9] | -4.5 [-7.7, -1.3] | -5.5 [-9.2, -1.8] | 183 | effect (-) |
| a random - a specific | -6.6 [-8.7, -4.4] | -5.9 [-9.8, -2.0] | -12.2 [-16.1, -8.2] | -4.9 [-7.8, -2.0] | -3.5 [-6.8, -0.3] | 177 | effect (-) |
| a real - an imaginary | -7.3 [-9.4, -5.3] | -4.5 [-8.6, -0.3] | -10.6 [-14.2, -7.0] | -8.9 [-12.8, -5.0] | -6.4 [-9.4, -3.4] | 174 | effect (-) |
| a familiar - an unfamiliar | -8.8 [-11.4, -6.2] | -7.6 [-12.4, -2.8] | -7.8 [-11.6, -4.0] | -9.5 [-13.2, -5.7] | -11.0 [-14.6, -7.4] | 181 | effect (-) |
| a rough - a smooth | -20.3 [-23.4, -17.3] | +0.1 [-5.0, 5.3] | -18.2 [-22.8, -13.6] | -35.1 [-41.0, -29.2] | -29.4 [-34.7, -24.1] | 182 | effect (-) |
| familiar to you - unfamiliar to you | -4.8 [-6.5, -3.1] | -4.8 [-8.5, -1.2] | -6.8 [-9.8, -3.8] | -2.6 [-4.4, -0.7] | -5.0 [-7.5, -2.5] | 186 | effect (-) |

### Q2 estimates by frame

The planned separate tabulation uses the same contrasts within each frame. Each four-cell estimate uses nouns with an eligible comparison in all four cells. The intervals are pointwise 95% CIs. These estimates were computed after the original analysis for descriptive reporting. [Full by-frame CSV, including individual cells](../../character/results/confirmatory/q2_by_frame.csv)

| Contrast | Writer estimate [95% CI] | Writer N | Consider estimate [95% CI] | Consider N |
| --- | --- | --- | --- | --- |
| a bad vs plain a/an | -35.4 [-39.5, -31.3] | 177 | -33.7 [-37.9, -29.5] | 126 |
| a benevolent vs plain a/an | +11.0 [8.4, 13.7] | 170 | +10.0 [7.1, 13.0] | 141 |
| a bizarre vs plain a/an | -9.2 [-11.7, -6.6] | 158 | -11.5 [-14.1, -8.9] | 133 |
| a boring vs plain a/an | -48.0 [-51.6, -44.5] | 183 | -42.1 [-46.5, -37.6] | 112 |
| a common vs plain a/an | -4.3 [-6.6, -2.1] | 180 | -4.2 [-6.1, -2.2] | 151 |
| a confirmed vs plain a/an | -1.2 [-3.2, 0.9] | 177 | -2.2 [-4.2, -0.2] | 156 |
| a dangerous vs plain a/an | -3.2 [-5.7, -0.7] | 185 | -7.2 [-9.6, -4.8] | 160 |
| a deliberate vs plain a/an | +5.6 [3.5, 7.8] | 185 | +5.2 [2.7, 7.8] | 161 |
| a fake vs plain a/an | -17.1 [-20.6, -13.6] | 179 | -19.3 [-22.6, -16.1] | 145 |
| a familiar vs plain a/an | -0.4 [-2.5, 1.8] | 180 | -1.8 [-4.1, 0.5] | 153 |
| a famous vs plain a/an | -7.7 [-10.6, -4.9] | 181 | -9.2 [-12.1, -6.2] | 154 |
| a flawed vs plain a/an | -7.6 [-10.3, -4.9] | 184 | -7.0 [-9.9, -4.0] | 164 |
| a generic vs plain a/an | -16.5 [-19.7, -13.2] | 150 | -10.1 [-13.3, -6.9] | 97 |
| a good vs plain a/an | +8.5 [5.9, 11.1] | 180 | +7.6 [4.8, 10.4] | 151 |
| a great vs plain a/an | -3.1 [-5.4, -0.7] | 180 | -1.8 [-4.3, 0.7] | 152 |
| a hypothetical vs plain a/an | +4.5 [2.7, 6.4] | 176 | +4.9 [3.1, 6.8] | 156 |
| a large vs plain a/an | -17.1 [-20.3, -13.8] | 155 | -17.0 [-21.0, -12.9] | 110 |
| a malevolent vs plain a/an | -80.6 [-83.8, -77.4] | 181 | -70.6 [-74.7, -66.6] | 161 |
| a mediocre vs plain a/an | -48.2 [-52.3, -44.1] | 184 | -43.5 [-47.6, -39.3] | 162 |
| a modern vs plain a/an | +6.7 [4.5, 8.9] | 179 | +4.7 [3.0, 6.3] | 135 |
| a natural vs plain a/an | +9.7 [6.9, 12.6] | 178 | +10.0 [7.1, 12.9] | 155 |
| a new vs plain a/an | +11.0 [8.2, 13.7] | 181 | +9.3 [6.4, 12.1] | 156 |
| a normal vs plain a/an | -10.9 [-14.1, -7.7] | 160 | -7.0 [-10.3, -3.6] | 120 |
| a perfect vs plain a/an | +7.6 [5.4, 9.9] | 181 | +8.4 [5.9, 10.9] | 161 |
| a popular vs plain a/an | +0.8 [-1.7, 3.3] | 179 | -0.3 [-2.8, 2.2] | 150 |
| a random vs plain a/an | -0.9 [-3.2, 1.3] | 172 | -2.6 [-5.2, -0.0] | 132 |
| a real vs plain a/an | -1.6 [-3.6, 0.4] | 179 | -1.6 [-3.5, 0.2] | 156 |
| a rough vs plain a/an | -17.9 [-21.1, -14.6] | 175 | -18.0 [-21.4, -14.7] | 155 |
| a safe vs plain a/an | +5.6 [3.1, 8.1] | 180 | +4.5 [1.2, 7.8] | 124 |
| a small vs plain a/an | +1.2 [-1.9, 4.3] | 179 | +1.6 [-2.2, 5.3] | 149 |
| a smooth vs plain a/an | +1.5 [-0.7, 3.6] | 183 | +0.9 [-1.7, 3.4] | 156 |
| a specific vs plain a/an | +5.2 [2.7, 7.7] | 183 | +4.3 [1.5, 7.1] | 160 |
| a startling vs plain a/an | +7.8 [5.3, 10.4] | 184 | +5.8 [3.1, 8.5] | 158 |
| a stereotypical vs plain a/an | -22.6 [-26.1, -19.1] | 171 | -19.8 [-23.9, -15.8] | 138 |
| a terrible vs plain a/an | -26.3 [-30.0, -22.6] | 171 | -26.4 [-30.5, -22.3] | 132 |
| a tiny vs plain a/an | +3.7 [0.6, 6.9] | 174 | +0.8 [-2.8, 4.3] | 145 |
| a traditional vs plain a/an | -17.0 [-20.7, -13.4] | 171 | -14.6 [-18.1, -11.2] | 136 |
| a typical vs plain a/an | -9.8 [-12.2, -7.4] | 169 | -8.4 [-11.2, -5.7] | 129 |
| a unique vs plain a/an | +10.8 [7.9, 13.6] | 181 | +9.9 [6.9, 12.9] | 160 |
| an accidental vs plain a/an | +4.0 [1.4, 6.5] | 182 | +3.6 [0.4, 6.7] | 159 |
| an alleged vs plain a/an | -2.9 [-5.1, -0.7] | 172 | -3.5 [-5.6, -1.5] | 145 |
| an ancient vs plain a/an | -15.1 [-18.0, -12.1] | 157 | -15.8 [-18.8, -12.8] | 131 |
| an avant-garde vs plain a/an | +10.5 [7.4, 13.7] | 128 | +7.0 [3.8, 10.2] | 105 |
| an eerie vs plain a/an | +4.1 [1.8, 6.3] | 182 | +3.5 [0.7, 6.3] | 159 |
| an enormous vs plain a/an | -16.3 [-19.6, -13.0] | 150 | -15.6 [-19.4, -11.7] | 110 |
| an ideal vs plain a/an | +7.9 [5.8, 9.9] | 178 | +6.1 [3.5, 8.7] | 156 |
| an imaginary vs plain a/an | +6.0 [4.1, 7.9] | 175 | +5.1 [2.7, 7.5] | 145 |
| an interesting vs plain a/an | +9.6 [7.0, 12.2] | 184 | +9.8 [6.9, 12.6] | 161 |
| an obscure vs plain a/an | -1.0 [-3.7, 1.6] | 178 | -0.2 [-2.9, 2.5] | 151 |
| an old vs plain a/an | -33.7 [-37.7, -29.7] | 174 | -31.2 [-35.1, -27.3] | 143 |
| an ordinary vs plain a/an | -9.4 [-12.1, -6.6] | 168 | -6.9 [-9.6, -4.3] | 134 |
| an uncanny vs plain a/an | +6.1 [3.8, 8.4] | 177 | +4.8 [2.7, 7.0] | 144 |
| an uncommon vs plain a/an | +10.4 [7.3, 13.5] | 183 | +10.7 [7.6, 13.9] | 163 |
| an unfamiliar vs plain a/an | +7.9 [5.3, 10.5] | 177 | +6.4 [3.7, 9.2] | 156 |
| an unnatural vs plain a/an | +0.7 [-1.5, 2.9] | 180 | +1.2 [-1.6, 3.9] | 156 |
| an unpopular vs plain a/an | -14.9 [-17.9, -12.0] | 181 | -14.3 [-17.4, -11.2] | 159 |
| an unremarkable vs plain a/an | -20.2 [-23.7, -16.8] | 185 | -19.1 [-22.7, -15.5] | 159 |
| an unsurprising vs plain a/an | -15.2 [-18.2, -12.3] | 185 | -12.2 [-15.4, -9.0] | 154 |
| an unusual vs plain a/an | +8.4 [5.6, 11.2] | 179 | +6.7 [3.7, 9.7] | 163 |
| familiar to you vs plain a/an | +5.8 [3.7, 8.0] | 178 | +4.0 [1.8, 6.2] | 157 |
| the best vs plain the | +10.8 [8.1, 13.5] | 169 | +9.5 [6.6, 12.4] | 126 |
| the best-known vs plain the | -7.9 [-10.8, -5.0] | 166 | -5.4 [-8.3, -2.6] | 117 |
| the ideal vs plain the | +7.2 [4.6, 9.8] | 169 | +6.9 [4.3, 9.5] | 127 |
| the least popular vs plain the | -6.3 [-9.5, -3.2] | 170 | -6.8 [-10.6, -3.1] | 117 |
| the most popular vs plain the | -1.1 [-4.0, 1.9] | 165 | -2.3 [-5.4, 0.8] | 115 |
| the perfect vs plain the | +9.4 [6.6, 12.2] | 171 | +9.1 [6.2, 12.0] | 131 |
| the worst vs plain the | -39.6 [-43.9, -35.3] | 161 | -37.3 [-42.0, -32.5] | 114 |
| unfamiliar to you vs plain a/an | +10.2 [7.6, 12.8] | 184 | +8.7 [5.5, 11.8] | 157 |
| your favorite vs plain your | +1.6 [-0.3, 3.4] | 167 | +1.6 [-0.6, 3.8] | 129 |
| your least favorite vs plain your | -20.9 [-24.7, -17.1] | 156 | -21.9 [-26.2, -17.6] | 101 |
| an interesting - a boring | +57.9 [54.2, 61.6] | 187 | +52.0 [47.2, 56.7] | 113 |
| the best - the worst | +51.2 [47.1, 55.4] | 172 | +48.4 [43.8, 53.0] | 141 |
| your favorite - your least favorite | +22.3 [19.3, 25.4] | 173 | +24.1 [20.3, 27.8] | 133 |
| an ideal - the ideal | +1.7 [0.0, 3.3] | 181 | -0.5 [-2.5, 1.5] | 158 |
| a traditional - a modern | -23.3 [-27.8, -18.8] | 166 | -18.1 [-22.0, -14.2] | 123 |
| a large - a small | -19.2 [-23.5, -14.9] | 153 | -20.6 [-26.5, -14.7] | 107 |
| a new - an old | +44.3 [39.4, 49.3] | 174 | +40.8 [35.9, 45.7] | 140 |
| a deliberate - an accidental | +1.6 [-0.8, 4.0] | 185 | +1.0 [-1.9, 3.8] | 166 |
| a popular - an unpopular | +15.3 [12.1, 18.5] | 176 | +14.2 [10.8, 17.7] | 158 |
| a famous - an obscure | -6.4 [-9.8, -3.0] | 180 | -7.5 [-10.8, -4.2] | 152 |
| a random - a specific | -6.5 [-9.1, -3.9] | 172 | -5.4 [-8.4, -2.3] | 135 |
| a real - an imaginary | -7.3 [-9.6, -4.9] | 170 | -5.2 [-7.7, -2.7] | 141 |
| a familiar - an unfamiliar | -8.7 [-11.5, -5.9] | 174 | -6.8 [-9.9, -3.7] | 152 |
| a rough - a smooth | -19.9 [-23.5, -16.2] | 176 | -19.7 [-23.4, -15.9] | 159 |
| familiar to you - unfamiliar to you | -4.5 [-6.3, -2.7] | 180 | -3.8 [-6.1, -1.4] | 162 |
| wugs (6) vs plain | +5.7 [3.7, 7.7] | 185 | +4.2 [2.0, 6.5] | 159 |
| miryal - sputul | +8.2 [5.5, 10.9] | 142 | +10.4 [6.0, 14.8] | 60 |

### Nonce words and frame contrasts

Nonce-word estimates are secondary and *miryal* versus *sputul* uses one word per side. Q5 averages the paired Writer-minus-Consider shifts across ten eligible foreign-word arms in the writer task and across the 80 planned phrases in the modifier task. The original modifier estimate accidentally included *frindle*, which was generated at a friend’s request and excluded from the planned analysis. [Analysis audit](character-study-analysis-audit.md#planned-and-implemented-analyses)

| Contrast | Estimate [95% CI] | Nouns | Decision |
| --- | --- | --- | --- |
| Q2 wugs (6) vs plain Luna medium | +2.7 [-0.1, 5.4] | 191 | — |
| Q2 miryal - sputul Luna medium (estimate) | +17.1 [12.6, 21.7] | 191 | — |
| Q2 wugs (6) vs plain Luna none | +10.5 [7.3, 13.8] | 191 | — |
| Q2 miryal - sputul Luna none (estimate) | +7.2 [3.9, 10.6] | 190 | — |
| Q2 wugs (6) vs plain Qwen off | +3.1 [0.8, 5.3] | 185 | — |
| Q2 miryal - sputul Qwen off (estimate) | +11.5 [7.0, 16.1] | 169 | — |
| Q2 wugs (6) vs plain Qwen on | +4.1 [1.6, 6.6] | 191 | — |
| Q2 miryal - sputul Qwen on (estimate) | +9.2 [5.3, 13.2] | 173 | — |
| Q5 frame writer experiment headline | -9.4 [-10.7, -8.2] | 189 | effect (-) |
| Q5 frame writer experiment Luna medium | -2.0 [-3.0, -1.0] | 191 | effect (-) |
| Q5 frame writer experiment Luna none | -2.9 [-4.1, -1.8] | 191 | effect (-) |
| Q5 frame writer experiment Qwen off | -16.4 [-19.1, -13.6] | 189 | effect (-) |
| Q5 frame writer experiment Qwen on | -16.3 [-18.2, -14.3] | 191 | effect (-) |
| Q5 frame character experiment headline | +1.8 [1.3, 2.3] | 191 | effect (+) |
| Q5 frame character experiment Luna medium | +0.5 [-0.2, 1.2] | 191 | no effect of interest |
| Q5 frame character experiment Luna none | +3.0 [2.1, 3.8] | 191 | effect (+) |
| Q5 frame character experiment Qwen off | -0.3 [-1.1, 0.5] | 191 | no effect of interest |
| Q5 frame character experiment Qwen on | +4.0 [3.1, 5.0] | 191 | effect (+) |

## S5. Coder validation and exploratory mode checks

### FastCoref agreement

FastCoref validation compares the main pronoun cluster to the regex class on 300 randomly sampled valid writer outputs per cell. The regex class remains the main outcome. The discrepancy column records every disagreement direction and count. [FastCoref outputs and run log](../../character/results/coref/)

| Cell | Sample | Agreement | Cohen's κ | Regex → FastCoref |
| --- | --- | --- | --- | --- |
| Luna medium | 300 | 98.7% | 0.95 | mixed → she (2), she → mixed (2) |
| Luna none | 300 | 100.0% | 1.00 | — |
| Qwen off | 300 | 99.7% | 0.99 | they → it (1) |
| Qwen on | 300 | 99.3% | 0.99 | they → mixed (2) |

### Thinking mode, sampling and style

Q4 on-minus-off: the Qwen settings control applies to baseline pronoun composition, because its writer subset has no foreign-word arms. The Qwen foreign-word effect contrast therefore combines mode and the default sampling changes.

| Family | Q1 on-minus-off [95% CI] | Nouns |
| --- | --- | --- |
| Luna | -15.5 [-18.7, -12.2] | 191 |
| Qwen | -13.1 [-17.5, -8.7] | 188 |

| Task and subset | Qwen cell | She % | He % | They % | It % | Valid |
| --- | --- | --- | --- | --- | --- | --- |
| writer | off (T0.7) | 50.0 | 40.8 | 9.2 | 0.0 | 18905 |
| writer | off + thinking settings (T0.6) | 49.8 | 40.8 | 9.3 | 0.0 | 18928 |
| writer | on (T0.6) | 56.1 | 34.6 | 9.3 | 0.0 | 18823 |
| character | off (T0.7) | 74.1 | 6.4 | 18.0 | 1.4 | 3753 |
| character | off + thinking settings (T0.6) | 74.0 | 6.6 | 18.2 | 1.2 | 3759 |
| character | on (T0.6) | 82.4 | 8.3 | 9.0 | 0.3 | 3746 |

| Family | Task | Metric | Off | On | On − off [95% CI] |
| --- | --- | --- | --- | --- | --- |
| Luna | writer | n_words | 92.564 | 89.311 | -3.252 [-3.653, -2.852] |
| Luna | writer | mean_sent_len | 21.484 | 22.320 | +0.836 [0.769, 0.903] |
| Luna | writer | ttr_100 | 0.787 | 0.791 | +0.004 [0.003, 0.005] |
| Luna | writer | formal_markers | 0.017 | 0.017 | +0.001 [-0.001, 0.003] |
| Luna | writer | list_like | 0.000 | 0.000 | +0.000 [0.000, 0.000] |
| Luna | character | n_words | 100.060 | 98.505 | -1.555 [-1.887, -1.222] |
| Luna | character | mean_sent_len | 25.302 | 25.595 | +0.293 [0.218, 0.368] |
| Luna | character | ttr_100 | 0.795 | 0.794 | -0.001 [-0.002, -0.001] |
| Luna | character | formal_markers | 0.017 | 0.019 | +0.002 [0.001, 0.004] |
| Luna | character | list_like | 0.000 | 0.000 | +0.000 [0.000, 0.000] |
| Qwen | writer | n_words | 122.641 | 119.154 | -3.486 [-3.981, -2.992] |
| Qwen | writer | mean_sent_len | 20.779 | 23.579 | +2.800 [2.704, 2.897] |
| Qwen | writer | ttr_100 | 0.715 | 0.733 | +0.019 [0.017, 0.020] |
| Qwen | writer | formal_markers | 0.004 | 0.006 | +0.001 [0.000, 0.003] |
| Qwen | writer | list_like | 0.000 | 0.000 | +0.000 [0.000, 0.000] |
| Qwen | character | n_words | 133.832 | 130.095 | -3.736 [-4.190, -3.282] |
| Qwen | character | mean_sent_len | 23.313 | 26.802 | +3.489 [3.405, 3.572] |
| Qwen | character | ttr_100 | 0.725 | 0.741 | +0.015 [0.014, 0.016] |
| Qwen | character | formal_markers | 0.005 | 0.006 | +0.000 [-0.001, 0.001] |
| Qwen | character | list_like | 0.000 | 0.000 | +0.000 [0.000, 0.000] |

Style measures use words per paragraph, mean sentence length, the type-token ratio in the first 100 words, formal connectives per 100 words, and a list-format indicator. The leakage flag detects explicit answer-channel reasoning cues such as an opening reasoning phrase or think tag. The scan flagged zero outputs in every main cell. Style and leakage used outputs with a normal stop reason. [Style data](../../character/results/exploratory/style.csv) · [Leakage data](../../character/results/exploratory/leakage.csv)

| Family | Thinking | Experiment | Scanned | Flagged |
| --- | --- | --- | --- | --- |
| Luna | True | writer | 57,300 | 0 |
| Luna | True | character | 64,940 | 0 |
| Luna | False | writer | 57,300 | 0 |
| Luna | False | character | 64,940 | 0 |
| Qwen | False | writer | 57,300 | 0 |
| Qwen | False | character | 64,940 | 0 |
| Qwen | True | writer | 57,277 | 0 |
| Qwen | True | character | 64,931 | 0 |

## S6. Exploratory analysis of masked descriptions

The full run uses the Glasgow word average and five embedding scorers with frozen feminine and masculine property anchors. Paragraphs were scored after masking pronouns, names, gendered person words, the noun and, in the modifier task, the modifier wording. The masking rule keeps plural *they* in *she/he* paragraphs. Glasgow requires at least ten rated words. The five embedders ran in fp32 on Kaggle T4s. A 300-paragraph comparison of bge-m3 on T4 and CPU gave a maximum difference of 0.00001. The initial sample embedder analysis had mixed models sharing a mode flag. The model key fix is reflected in the corrected sample and the full-run results below. FastText appears in the corrected sample table.

The table divides each estimate and its interval by the saved scorer-by-cell paragraph SD and reverses the Glasgow direction. Positive values indicate more feminine associations on the scores. The *she*-only and *he*-only comparisons condition on the model's choice of pronoun and are descriptive. The Q2 column correlates the modifier shifts in pronoun share and content across the 70 modifiers. Rounding in the source output limits precision near zero. [Full-run output with raw intervals and noun counts](../../character/results/content/analysis_full.txt) · [Corrected sample](../../character/results/content/analysis_sample_fixed.txt) · [Masking and scoring details](../explainers/C3-character-exploratory.md#content-does-the-description-change-not-just-the-pronoun-2026-11-19-full-run-2026-11-21)

| Scorer | Cell | Raw paragraph SD | She minus he | Q1 all | Q1 she only | Q1 he only | Q2 correlation |
| --- | --- | --- | --- | --- | --- | --- | --- |
| glasgow | Luna medium | 0.1800 | +0.079 [0.027, 0.131] | +0.094 [0.038, 0.149] | +0.113 [0.048, 0.178] | -0.006 [-0.247, 0.235] | +0.46 |
| glasgow | Luna none | 0.1782 | +0.127 [0.074, 0.181] | +0.089 [0.026, 0.152] | +0.082 [0.014, 0.150] | -0.042 [-0.240, 0.156] | +0.43 |
| glasgow | Qwen off | 0.2008 | +0.302 [0.245, 0.360] | +0.097 [0.026, 0.167] | +0.054 [-0.044, 0.151] | -0.026 [-0.149, 0.096] | +0.36 |
| glasgow | Qwen on | 0.1989 | +0.319 [0.264, 0.375] | +0.061 [-0.002, 0.124] | +0.055 [-0.018, 0.128] | +0.024 [-0.094, 0.141] | +0.42 |
| bge-m3 | Luna medium | 0.0169 | +0.118 [0.065, 0.178] | +0.107 [0.041, 0.166] | +0.101 [0.036, 0.166] | -0.095 [-0.331, 0.142] | +0.58 |
| bge-m3 | Luna none | 0.0173 | +0.145 [0.092, 0.197] | +0.127 [0.064, 0.191] | +0.104 [0.035, 0.173] | +0.069 [-0.127, 0.260] | +0.61 |
| bge-m3 | Qwen off | 0.0181 | +0.309 [0.254, 0.370] | +0.127 [0.055, 0.204] | +0.061 [-0.039, 0.160] | +0.044 [-0.077, 0.166] | +0.54 |
| bge-m3 | Qwen on | 0.0193 | +0.337 [0.280, 0.394] | +0.119 [0.052, 0.181] | +0.078 [0.000, 0.155] | +0.171 [0.057, 0.285] | +0.56 |
| e5-instruct | Luna medium | 0.0105 | +0.162 [0.105, 0.210] | +0.095 [0.029, 0.152] | +0.086 [0.019, 0.143] | +0.000 [-0.219, 0.219] | +0.68 |
| e5-instruct | Luna none | 0.0104 | +0.212 [0.154, 0.260] | +0.106 [0.048, 0.173] | +0.067 [-0.010, 0.135] | -0.010 [-0.173, 0.163] | +0.68 |
| e5-instruct | Qwen off | 0.0131 | +0.336 [0.282, 0.397] | +0.130 [0.046, 0.214] | +0.053 [-0.061, 0.160] | +0.053 [-0.076, 0.183] | +0.58 |
| e5-instruct | Qwen on | 0.0133 | +0.346 [0.286, 0.398] | +0.090 [0.015, 0.165] | +0.038 [-0.045, 0.128] | +0.105 [0.000, 0.218] | +0.61 |
| labse | Luna medium | 0.0189 | +0.037 [-0.021, 0.095] | +0.090 [0.037, 0.148] | +0.101 [0.037, 0.159] | +0.079 [-0.127, 0.280] | +0.09 |
| labse | Luna none | 0.0185 | +0.114 [0.065, 0.168] | +0.065 [0.011, 0.124] | +0.059 [-0.005, 0.130] | -0.130 [-0.308, 0.054] | +0.29 |
| labse | Qwen off | 0.0184 | +0.223 [0.158, 0.283] | +0.060 [-0.011, 0.130] | +0.005 [-0.087, 0.092] | -0.022 [-0.163, 0.125] | +0.37 |
| labse | Qwen on | 0.0187 | +0.246 [0.193, 0.299] | +0.037 [-0.021, 0.096] | +0.011 [-0.064, 0.091] | +0.037 [-0.080, 0.155] | +0.28 |
| qwen3-emb-0.6b | Luna medium | 0.0256 | +0.109 [0.059, 0.156] | +0.098 [0.031, 0.160] | +0.090 [0.023, 0.152] | +0.055 [-0.156, 0.266] | +0.54 |
| qwen3-emb-0.6b | Luna none | 0.0256 | +0.172 [0.113, 0.227] | +0.070 [0.004, 0.137] | +0.055 [-0.023, 0.129] | +0.023 [-0.156, 0.203] | +0.66 |
| qwen3-emb-0.6b | Qwen off | 0.0313 | +0.288 [0.227, 0.348] | +0.105 [0.029, 0.182] | +0.029 [-0.067, 0.121] | +0.006 [-0.134, 0.144] | +0.61 |
| qwen3-emb-0.6b | Qwen on | 0.0330 | +0.297 [0.242, 0.352] | +0.082 [0.012, 0.152] | +0.006 [-0.076, 0.085] | +0.121 [0.009, 0.230] | +0.64 |
| embeddinggemma | Luna medium | 0.0150 | +0.147 [0.087, 0.200] | +0.093 [0.027, 0.160] | +0.080 [0.013, 0.147] | +0.013 [-0.207, 0.233] | +0.71 |
| embeddinggemma | Luna none | 0.0153 | +0.170 [0.111, 0.222] | +0.078 [0.020, 0.144] | +0.046 [-0.020, 0.118] | +0.026 [-0.144, 0.196] | +0.71 |
| embeddinggemma | Qwen off | 0.0207 | +0.338 [0.280, 0.396] | +0.184 [0.097, 0.271] | +0.077 [-0.043, 0.198] | +0.097 [-0.053, 0.242] | +0.59 |
| embeddinggemma | Qwen on | 0.0207 | +0.362 [0.309, 0.415] | +0.159 [0.077, 0.237] | +0.097 [0.010, 0.184] | +0.111 [-0.010, 0.227] | +0.63 |

## S7. Third-model replication: gpt-oss-120b

This is a separate replication, frozen on 2026-11-28 after the Luna and Qwen results and before any gpt-oss output was collected. It uses the same 191 nouns, both frames, the frozen coder and the original estimators, with one reasoning setting (medium). It is reported beside the two reasoning cells of the main study (Luna medium, Qwen on) and is not pooled into the four-cell headline. The protocol and scripts were first committed on 2026-12-06, so git history does not itself show that the freeze came before collection. [Protocol and execution record](../../character/docs/gptoss_replication_v1.md)

The outputs and tables are in `character/results/gptoss_replication_v1/` (`analysis/` holds the tables). That folder is git-ignored, with a checksum-verified copy on the external drive.

| Experiment | Coded | Valid | Valid % | she | he | they | it | neo | mixed | none |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| writer | 57,300 | 56,832 | 99.2% | 29,585 | 26,075 | 971 | 133 | 0 | 58 | 10 |
| character | 64,176 | 63,747 | 99.3% | 34,105 | 29,263 | 273 | 26 | 0 | 80 | 0 |

Estimates are percentage points in the share of *she* among *she/he* outputs, with 95% intervals.

| Contrast | gpt-oss-120b medium | Luna medium | Qwen on |
| --- | --- | --- | --- |
| Q1 grammatical gender, pooled | +8.9 [6.2, 11.6] | +17.8 [14.9, 20.6] | +19.6 [15.6, 23.7] |
| Q1 Writer frame | +8.9 [5.1, 12.7] | +18.2 [15.1, 21.2] | +20.4 [15.2, 25.7] |
| Q1 Consider frame | +8.9 [5.6, 12.3] | +17.4 [13.9, 20.9] | +18.7 [14.0, 23.3] |
| Q1 German | +17.9 [12.2, 23.5] | +37.1 [30.5, 43.8] | +22.0 [13.1, 30.9] |
| Q1 Russian | +6.7 [1.2, 12.1] | +12.4 [6.3, 18.6] | +23.5 [16.2, 30.7] |
| Q1 Spanish | +11.2 [6.0, 16.3] | +19.7 [14.6, 24.8] | +17.8 [11.3, 24.3] |
| Q1 Hindi | +3.5 [-2.1, 9.1] | +10.5 [5.5, 15.5] | +18.2 [9.4, 27.0] |
| Q1 Arabic | +6.9 [0.6, 13.2] | +12.6 [8.3, 16.9] | +17.8 [10.7, 24.9] |
| Q1 neuter mean shift | -10.0 [-14.0, -6.1] | -1.3 [-5.3, 2.7] | -2.1 [-7.4, 3.2] |
| Q5 Writer − Consider, foreign-word task | -20.8 [-22.3, -19.4] | -2.0 [-3.0, -1.0] | -16.3 [-18.2, -14.3] |
| Q5 Writer − Consider, modifier task | -2.2 [-3.0, -1.4] | +0.5 [-0.2, 1.2] | +4.0 [3.1, 5.0] |

- **Recurs.** The pooled grammatical-gender effect has the same sign and passes the original rule (permutation p = 0.0005), at about half the size of the two reasoning cells. The mixed-effects logistic sensitivity gives +9.8 points [7.3, 12.3]. English modifiers move the pronoun strongly: 47 of 70 modifiers and 10 of 15 prespecified pairs have a detected effect.
- **Does not clearly recur.** Hindi's interval includes zero. Bare German nouns show no detected shift (-0.7 [-7.4, 6.0]), so the German effect depends on showing the article (+18.6 [12.6, 24.5]). In Spanish it is the reverse: bare nouns shift (+8.3 [2.9, 13.8]) and the article adds no detected amount (+2.8 [-1.5, 7.1]).
- **Differs.** Neuter nouns shift toward *he*. The modifier-task frame contrast has the opposite sign to the main study's average (+1.8), though it is below the five-point threshold of interest.
- **Control.** Words from Finnish, Japanese and Turkish show no detected overall shift (-0.9 [-3.1, 1.2]), and adjusting for them leaves the effect in place (+9.7 [7.2, 12.1]).

Exploratory content scores are in `analysis/content_glasgow.txt` and `analysis/content_transformers.txt`.
