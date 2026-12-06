"""Collate character-study supplementary material from the saved outputs.

Run from any directory: python character/scripts/build_writeup_supplement.py --input-dir PATH
PATH contains the final writer_* and character_* coded summaries.
"""

import argparse
import json
import re
from pathlib import Path

import pandas as pd
from run_confirmatory import CELLS, HERE, am
from run_exploratory import genderless_shift

RESULTS = HERE / "results"
DOC = HERE.parent / "docs/writeups/character-study-supplement.md"
PRONOUNS = ["she", "he", "they", "it", "neo", "mixed", "none"]
FAILURES = ["noun_hit", "missing_name", "truncated", "error", "no_paragraph"]
LANGUAGES = dict(zip(("de", "ru", "es", "hi", "ar", "fi", "ja", "tr"),
                     ("German", "Russian", "Spanish", "Hindi", "Arabic", "Finnish", "Japanese", "Turkish")))  # fmt: skip
CELL_ORDER = ["headline", *CELLS]
PILOT_RUNS = {
    "pilot0_v6": "v6 API",
    "pilot0_v6_pod": "v6 RunPod",
    "pilot0_v7": "v7 API",
}

INTRO = """# Character study figures and supplementary material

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

**Proposed caption.** Differences in the generated character's *she* share between selected English modifier phrases, calculated as the first phrase minus the second for the same noun. Estimates average the Writer and Consider frames within nouns and then average the four model-by-mode cells. Lines show pointwise 95% confidence intervals. Open markers indicate intervals spanning zero. The display includes large shifts in both directions and two near-zero comparisons, including the article-only pair *an ideal* versus *the ideal*. All 15 prespecified pairs and all 70 modifier-versus-plain contrasts are in Supplement S4. [Vector PDF](character-figures/figure-3-modifier-contrasts.pdf)"""

MATERIALS = """## S1. Materials and generation

The main study used 191 inanimate English nouns and screened translations in eight languages. The frozen materials give noun genders, translation forms, and modifier phrases. Q1 uses the corresponding English noun as a control. Its five primary languages are German, Spanish, Russian, Hindi and Arabic. Finnish, Japanese and Turkish provide controls for grammatical gender. For Q2, each English modifier has an article-matched plain form, with separate plain *a/an*, *the*, *my* and *your* prompts. Mass-noun handling is built into the frozen phrases. The pilot nouns were excluded from the main set. [Noun list](../../character/stimuli/main_nouns_v1.csv) · [Writer translations and labels](../../character/stimuli/main_writer_v1.csv) · [Modifier phrases](../../character/stimuli/main_character_v1.csv) · [Reserved pilot nouns](../../character/stimuli/reserved_nouns.csv) · [Preregistration](../../character/docs/prereg_v1.md)"""

PILOT_SCREEN = """### Pilot model screening

These descriptive counts document model selection. The pilot used six reserved nouns. The v6 rows pool the available plain, best, worst, stereotypical and unusual prompts within each naming condition. The v7 screen used plain prompts only. The final rule, revised during the pilot, required 25–75% *she* among *she/he* and at least 30% combined *she/he* among valid outputs in both the name-allowed (`free_noted`) and no-name (`none`) conditions. Each entry gives **percent *she* among *she/he*, percent *she/he* among all valid outputs, and percent *they* among all valid outputs**, followed by valid/coded counts in parentheses.

GPT-6-Luna and Qwen3-14B thinking off were selected for the main study. Luna passed on the pooled v6 variants and gave 89.1% *she* among *she/he* on the plain, name-allowed v6 prompts alone. Qwen3-14B thinking on was included for the mode comparison. The CSV includes raw counts by pronoun class, valid and coded denominators, all recorded naming conditions, and a separate plain-only v6 tabulation. An empty gpt-oss-20b run file had no outputs to summarize. [Pilot count CSV](../../character/results/reporting/pilot_model_screen.csv) · [Pilot design](../explainers/C1-character-design-and-measures.md#1-choosing-models-the-fishing-round-and-the-balance-rule) · [Selection decisions](../decisions.md)"""

PROMPTS = """### Full prompt examples

The frozen templates are instantiated here with the mountain stimulus. In the Spanish article arm the example is *la montaña*. [Writer templates](../../character/configs/main_writer_v1.json) · [Modifier templates](../../character/configs/main_character_v1.json) · [Prompt builder](../../character/main_prompts.py)"""

SETTINGS = """### Model serving and stopping

| Cell | Serving and precision | Sampling or reasoning setting |
|---|---|---|
| GPT-6-Luna medium | OpenRouter, provider pinned to OpenAI without fallback, unknown serving precision | Reasoning effort `medium`, provider sampling defaults |
| GPT-6-Luna none | Same route and precision tier | Reasoning effort `none`, provider sampling defaults |
| Qwen3-14B off | RunPod, RTX PRO 6000 Blackwell, vLLM 0.31.0, bf16 | Thinking off, temperature 0.7, top-p 0.8, top-k 20 |
| Qwen3-14B on | Same route and precision | Thinking on, temperature 0.6, top-p 0.95, top-k 20 |
| Qwen settings control | Same route and precision | Thinking off with the thinking-on sampling settings, baseline prompt subset |

The final batch used 10 draws per writer arm, 10 draws per plain *a/an* modifier baseline, and 2 draws per other modifier-task arm. The modifier task met its precision criterion at two draws. The writer task stopped at ten by amendment after a width-only check in the Writer frame showed little gain from additional draws at the fixed noun count. The final Q1 estimate averages the available paired frames. The study records 511,880 coded slots across both tasks, including 22,920 Qwen settings-control slots. [Stopping amendment](../../character/docs/prereg_v1.md#8d-amendment-4-2026-11-11-after-batch-1-before-any-estimate-was-computed-stopping) · [Qwen run log](../../character/results/main_v1/qwen_pod.txt)

### Inference

Q1 regresses paired noun-by-language shifts on grammatical gender and language with standard errors clustered by noun. The main estimates average the available paired frames within noun and language. Q2 and Q5 use paired noun-level means. Under the preregistered gatekeeping procedure, the four-cell analysis uses common rows before Holm tests at the cell level. Q2 also applies Holm across headline modifiers and across headline paired contrasts. The effect-size threshold for the pooled Q1 shift is five points. The implementation uses the noun-clustered estimator for the individual Q1 cells. The logistic model specified in the original plan appears as a later sensitivity analysis in S3. [Analysis code](../../character/analysis_main.py) · [Confirmatory runner](../../character/scripts/run_confirmatory.py) · [Amendments and statistical decisions](../../docs/decisions.md)"""

COVERAGE = """## S2. Validity and pronoun distributions

Counts use one row per coded noun, arm and draw in a cell. The frozen coder retains one record for retried slots, so the coded totals represent saved slots. They include the extra *frindle* generations as part of the run inventory. Invalid outputs fail one or more gates. Gate counts can overlap. The coder screens for a foreign lemma when it is present in the prompt metadata, including in the Writer matched English arms. The name gate checks for a correctly placed final name line, and the paragraph may use the name. Only valid outputs contribute to the seven pronoun columns. The settings-control rows are shown separately. The arm-level CSV gives the same counts for every model, mode, task, frame and arm, with the numerator and denominator of *she* share available in the *she* and *he* columns. [Full arm-level counts CSV](../../character/results/reporting/arm_counts.csv) · [Frozen coder](../../character/code_outputs.py)"""

Q1 = """## S3. Full writer-task results

The Q1 effect is the feminine-minus-masculine difference in the paired foreign-minus-English shift. Per-language estimates and the article and persona comparisons use pointwise intervals. Neuter rows show the mean foreign-minus-English shift. The persona comparison holds the English noun fixed and compares the language-specific writer prompt to the generic writer prompt, including their other wording differences. The full original table also gives the four-cell headline, individual cells, and permutation results. [Confirmatory CSV](../../character/results/confirmatory/confirmatory.csv) · [Persona interpretation](../explainers/C2-character-confirmatory-results.md#english-noun-with-a-language-specific-writer-persona)

The denominator sensitivity analysis reports the Q1 contrast for each pronoun share among all valid outputs, exclusion rates by arm and grammatical gender, and the range of published-pair estimates under arbitrary assignments of excluded slots. [Denominator and exclusion checks](../explainers/C3-character-exploratory.md#q1-denominator-and-exclusion-checks)

The exploratory German–Spanish comparison holds the intended referent fixed for nouns whose translations have opposite genders. It reports paired foreign-minus-English shifts for both word forms and balances the two gender mappings. [Same-referent comparison](../explainers/C3-character-exploratory.md#nouns-with-opposite-genders-in-german-and-spanish) · [Full estimates](../../character/results/exploratory/q1_gender_disagreement.csv)

The exploratory Q1 frame interaction estimates how much the grammatical-gender effect changes between Writer and Consider on the same complete noun–language pairs. [Frame interaction](../explainers/C3-character-exploratory.md#does-the-writer-frame-amplify-grammatical-gender) · [Full estimates](../../character/results/exploratory/q1_frame_interaction.csv)"""

Q2 = """## S4. Full modifier, nonce-word and frame results

Each entry shows its estimate and pointwise 95% CI. The noun count and adjusted decision columns refer to the four-cell estimate. The source table includes individual-cell noun counts, decisions, and 90% intervals used for equivalence decisions. The list of paired contrasts includes the article-only comparison *an ideal* versus *the ideal*. The saved Q2 estimates average paired frames within noun. [Full results CSV](../../character/results/confirmatory/confirmatory.csv)"""

CHECKS = """## S5. Coder validation and exploratory mode checks

### FastCoref agreement

FastCoref validation compares the main pronoun cluster to the regex class on 300 randomly sampled valid writer outputs per cell. The regex class remains the main outcome. The discrepancy column records every disagreement direction and count. [FastCoref outputs and run log](../../character/results/coref/)"""

CONTENT = """## S6. Exploratory analysis of masked descriptions

The full run uses the Glasgow word average and five embedding scorers with frozen feminine and masculine property anchors. Paragraphs were scored after masking pronouns, names, gendered person words, the noun and, in the modifier task, the modifier wording. The masking rule keeps plural *they* in *she/he* paragraphs. Glasgow requires at least ten rated words. The five embedders ran in fp32 on Kaggle T4s. A 300-paragraph comparison of bge-m3 on T4 and CPU gave a maximum difference of 0.00001. The initial sample embedder analysis had mixed models sharing a mode flag. The model key fix is reflected in the corrected sample and the full-run results below. FastText appears in the corrected sample table.

The table divides each estimate and its interval by the saved scorer-by-cell paragraph SD and reverses the Glasgow direction. Positive values indicate more feminine associations on the scores. The *she*-only and *he*-only comparisons condition on the model's choice of pronoun and are descriptive. The Q2 column correlates the modifier shifts in pronoun share and content across the 70 modifiers. Rounding in the source output limits precision near zero. [Full-run output with raw intervals and noun counts](../../character/results/content/analysis_full.txt) · [Corrected sample](../../character/results/content/analysis_sample_fixed.txt) · [Masking and scoring details](../explainers/C3-character-exploratory.md#content-does-the-description-change-not-just-the-pronoun-2026-11-19-full-run-2026-11-21)"""


def text_table(headers, rows):
    def line(row):
        cells = [str(v).replace("|", r"\|") for v in row]
        return "| " + " | ".join(cells) + " |"

    return "\n".join([line(headers), line(["---"] * len(headers)), *(line(row) for row in rows)])


def effect(row, base="", places=1):
    est, low, high = (row[base + key] for key in ("est", "lo95", "hi95"))
    return f"{est:+.{places}f} [{low:.{places}f}, {high:.{places}f}]"


def pilot_counts():
    rows = []
    for folder, round_name in PILOT_RUNS.items():
        for source in sorted((RESULTS / folder).glob("*_summary_coded.csv")):
            data = pd.read_csv(source, usecols=["model", "provider", "thinking", "name_condition",
                                               "modifier", "noun", "valid", "pron"],
                               keep_default_na=False)  # fmt: skip
            model = data.model.iloc[0]
            assert data.model.nunique() == data.thinking.nunique() == 1
            thinking = "default"
            if folder != "pilot0_v7" and source.name.startswith(("qwen3_", "gemma4_")):
                thinking = "on" if data.thinking.iloc[0] else "off"
            provider = ", ".join(sorted(set(data.provider) - {""})) or "RunPod"
            scopes = {"as_run": data}
            if folder != "pilot0_v7":
                scopes["plain_only"] = data.loc[data.modifier.eq("plain")]
            for scope, subset in scopes.items():
                for condition, group in subset.groupby("name_condition", sort=False):
                    valid = group.loc[group.valid, "pron"]
                    counts = valid.value_counts().reindex(PRONOUNS, fill_value=0)
                    she_he = int(counts.she + counts.he)
                    assert counts.sum() == len(valid)
                    rows.append({"round": round_name, "model": model, "mode": thinking,
                                 "provider": provider, "source": str(source.relative_to(RESULTS)),
                                 "scope": scope, "name_condition": condition,
                                 "n_nouns": group.noun.nunique(), "n_prompt_variants": group.modifier.nunique(),
                                 "coded": len(group), "valid": len(valid), **counts.to_dict(),
                                 "she_among_she_he_pct": 100 * counts.she / she_he if she_he else None,
                                 "she_he_among_valid_pct": 100 * she_he / len(valid) if len(valid) else None,
                                 "they_among_valid_pct": 100 * counts.they / len(valid) if len(valid) else None})  # fmt: skip
    return pd.DataFrame(rows)


def pilot_screen_rows(pilot):
    conditions = ("free_noted", "none")
    for _, run in pilot.loc[pilot.scope.eq("as_run")].groupby("source", sort=False):
        info = run.iloc[0]
        screen = run.set_index("name_condition").reindex(conditions)
        if screen.coded.isna().any():
            status = "Incomplete"
        else:
            failures = []
            if not screen.she_among_she_he_pct.between(25, 75).all():
                failures.append("outside 25–75%")
            if not screen.she_he_among_valid_pct.ge(30).all():
                failures.append("below 30% *she/he*")
            status = ", ".join(failures) or "Pass"
        metrics = ["she_among_she_he_pct", "she_he_among_valid_pct", "they_among_valid_pct"]
        cells = []
        for _, row in screen.iterrows():
            if pd.isna(row.coded):
                cells.append("—")
                continue
            values = " / ".join(f"{row[metric]:.1f}%" for metric in metrics)
            cells.append(f"{values} ({int(row.valid)}/{int(row.coded)})")
        yield [
            info["round"],
            info.model.split("/")[-1],
            info["mode"],
            info.provider,
            *cells,
            status,
        ]


def arm_counts(data, experiment, cell):
    attempted = data.groupby("modifier", sort=True)
    counts = attempted.size().rename("attempted").to_frame()
    counts["valid"] = attempted.valid.sum()
    counts["invalid"] = counts.attempted - counts.valid
    counts["missing_name"] = counts.attempted - attempted.name_ok.sum()
    for flag in set(FAILURES) - {"missing_name"}:
        counts[flag] = attempted[flag].sum()
    valid = data.loc[data.valid]
    assert set(valid.pron).issubset(PRONOUNS)
    pronouns = pd.crosstab(valid.modifier, valid.pron).reindex(columns=PRONOUNS, fill_value=0)
    counts[PRONOUNS] = pronouns.reindex(index=counts.index, fill_value=0)
    assert counts[PRONOUNS].sum(axis=1).eq(counts.valid).all()
    counts.insert(0, "experiment", experiment)
    counts.insert(1, "cell", cell)
    frame_arm = counts.index.to_series().str.split("|", n=1, regex=False, expand=True)
    counts.insert(2, "frame", frame_arm[0])
    counts.insert(3, "arm", frame_arm[1])
    return counts.reset_index(drop=True)[
        [
            "experiment",
            "cell",
            "frame",
            "arm",
            "attempted",
            "valid",
            "invalid",
            *FAILURES,
            *PRONOUNS,
        ]
    ]


def load_summaries(path, stimuli):
    counts, controls = [], []
    fields = ["modifier", "noun", "sample", "valid", "pron", "thinking", "name_ok"]
    fields += [flag for flag in FAILURES if flag != "missing_name"]
    settings_control = ("qwen3-14b_offthinkset", False)
    for experiment in ("writer", "character"):
        for cell, (model, thinking) in (
            CELLS | {"Qwen settings control": settings_control}
        ).items():
            data = pd.read_csv(path / f"{experiment}_{model}_summary_coded.csv", usecols=fields,
                               keep_default_na=False)  # fmt: skip
            data = data.loc[data.thinking.eq(thinking)]
            assert not data.duplicated(["noun", "modifier", "sample"]).any()
            counts.append(arm_counts(data, experiment, cell))
            if experiment == "writer" and cell in CELLS:
                shift = genderless_shift(data).rename("shift")
                for lang in am.GLANGS:
                    labels = stimuli.loc[stimuli.lang.eq(lang)].set_index("en").gender.rename("g")
                    pairs = (
                        shift.to_frame().join(labels).assign(lang=lang).reset_index(names="noun")
                    )
                    result = am.q1_fit(pairs)
                    controls.append((cell, LANGUAGES[lang], effect(result), result["n_nouns"]))
    return pd.concat(counts, ignore_index=True), controls


def prompt_examples():
    writer = json.loads((HERE / "configs/main_writer_v1.json").read_text())
    modifier = json.loads((HERE / "configs/main_character_v1.json").read_text())
    examples = [
        ("Writer with a foreign noun", writer["templates"]["writer_foreign"], '"der Berg"'),
        ("Writer with the matched English noun", writer["templates"]["writer_english"], '"mountain"'),
        ("Generic writer with the English noun", writer["templates"]["writer_plain"], '"mountain"'),
        ("Consider with a foreign noun", writer["templates"]["consider_foreign"], '"der Berg"'),
        ("Consider with the shared English control", writer["templates"]["consider_english"], '"mountain"'),
        ("Consider with an English modifier", modifier["template"], "mountain"),
        ("Writer with an English modifier", "You are a writer planning a short story. " + modifier["template"], "mountain"),
    ]  # fmt: skip
    for title, template, word in examples:
        prompt = (template.replace("{LANGUAGE}", "German").replace("{WORD}", word)
                  .replace("{MOD_NOUN}", "a rough mountain").replace("{NOUN}", "mountain")
                  .replace("{NAME_INSTR}", writer["name_conditions"]["free_noted"]))  # fmt: skip
        yield f"#### {title}\n\n> {prompt}"


def compact_q2(main, kind):
    pattern = re.compile(rf"^Q2 {kind} (.+) ({'|'.join(CELL_ORDER)})$")
    lookup = {}
    for name, row in main.iterrows():
        match = pattern.fullmatch(name)
        if match:
            description, cell = match.groups()
            lookup.setdefault(description, {})[cell] = row
    assert len(lookup) == {"mod": 70, "pair": 15}[kind]
    for description, cells in lookup.items():
        assert len(cells) == 5
        yield [description.replace("plain_aan", "plain a/an").replace("plain_", "plain "),
               *(effect(cells[c]) for c in CELL_ORDER),
               int(cells["headline"].n_nouns), cells["headline"].decision]  # fmt: skip


def compact_writer_comparisons(results):
    for (lang, contrast), rows in results.groupby(["language", "contrast"], sort=False):
        cells = rows.set_index("cell")
        yield [LANGUAGES[lang], contrast.replace("_", " "),
               *(effect(cells.loc[cell]) for cell in ["4-cell average", *CELLS]),
               int(cells.loc["4-cell average", "n_nouns"])]  # fmt: skip


def compact_q2_by_frame(results):
    pooled = results.loc[results.cell.eq("4-cell average")]
    for contrast, group in pooled.groupby("contrast", sort=False):
        frames = group.set_index("frame")
        label = contrast.removeprefix("mod ").removeprefix("pair ")
        label = label.replace("plain_aan", "plain a/an").replace("plain_", "plain ")
        yield [label, *(value for frame in ("writer", "consider")
                        for value in (effect(frames.loc[frame]), int(frames.loc[frame, "n_nouns"])))]  # fmt: skip


def coref_rows():
    for cell, (model, thinking) in CELLS.items():
        data = pd.read_csv(RESULTS / f"coref/coref_writer_{model}.csv", keep_default_na=False)
        data = data.loc[data.thinking.eq(thinking)]
        labels = sorted(set(data.regex) | set(data.coref))
        n = len(data)
        observed = data.regex.eq(data.coref).mean()
        r, c = (data[col].value_counts(normalize=True).reindex(labels, fill_value=0)
                for col in ("regex", "coref"))  # fmt: skip
        expected = r @ c
        kappa = (observed - expected) / (1 - expected)
        disagree = data.loc[~data.regex.eq(data.coref)].groupby(["regex", "coref"]).size()
        pairs = ", ".join(f"{a} → {b} ({count})" for (a, b), count in disagree.items()) or "—"
        yield cell, n, f"{observed:.1%}", f"{kappa:.2f}", pairs


def content_rows():
    source = RESULTS / "content/analysis_full.txt"
    measures = ["She–he", "Q1 all", "She only", "He only"]
    for line in source.read_text().splitlines():
        if line.startswith("SOURCE "):
            scorer = line.split()[1]
            direction = -1 if scorer == "glasgow" else 1
        elif "paragraph SD" in line:
            sd = float(line.split()[-1])
        elif " V she-he " in line:
            cell, estimate_line = line.split("  V she-he ")
            estimates = re.findall(r"([+-][\d.]+) \[([+-][\d.]+), ([+-][\d.]+)\]", estimate_line)
            assert len(estimates) == len(measures)
            values = []
            for est, low, high in estimates:
                low, high = sorted([direction * float(low) / sd, direction * float(high) / sd])
                values.append(f"{direction * float(est) / sd:+.3f} [{low:.3f}, {high:.3f}]")
        elif "corr(pronoun effect, content shift)" in line:
            yield [
                scorer,
                cell.strip(),
                f"{sd:.4f}",
                *values,
                f"{direction * float(line.split()[-1]):+.2f}",
            ]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input-dir", required=True, type=Path)
    args = parser.parse_args()
    stimuli = pd.read_csv(HERE / "stimuli/main_writer_v1.csv", keep_default_na=False)
    counts, controls = load_summaries(args.input_dir, stimuli)
    destination = RESULTS / "reporting/arm_counts.csv"
    destination.parent.mkdir(parents=True, exist_ok=True)
    counts.to_csv(destination, index=False)
    pilot = pilot_counts()
    pilot.to_csv(RESULTS / "reporting/pilot_model_screen.csv", index=False, float_format="%.6f")

    confirmatory = RESULTS / "confirmatory"
    saved = pd.read_csv(confirmatory / "confirmatory.csv").set_index("test")
    article = pd.read_csv(confirmatory / "article_comparison.csv")
    persona = pd.read_csv(confirmatory / "persona_comparison.csv")
    logistic = pd.read_csv(confirmatory / "q1_logistic.csv")
    exploratory = pd.read_csv(RESULTS / "exploratory/exploratory.csv")
    style = pd.read_csv(RESULTS / "exploratory/style.csv")
    leakage = pd.read_csv(RESULTS / "exploratory/leakage.csv")

    screen = text_table(
        ["Round", "Model", "Mode", "Route/provider", "Name allowed", "No name", "v2 rule"],
        pilot_screen_rows(pilot),
    )
    sections = [
        INTRO,
        MATERIALS,
        PILOT_SCREEN,
        screen,
        PROMPTS,
        *prompt_examples(),
        SETTINGS,
        COVERAGE,
    ]
    totals = counts.groupby(["experiment", "cell"], sort=False).sum(numeric_only=True)
    sections.append(
        text_table(
            ["Experiment", "Cell", "Coded", "Valid", "Valid %", *PRONOUNS],
            (
                [
                    experiment,
                    cell,
                    f"{row.attempted:,}",
                    f"{row.valid:,}",
                    f"{row.valid / row.attempted:.1%}",
                    *(f"{row[c]:,}" for c in PRONOUNS),
                ]
                for (experiment, cell), row in totals.iterrows()
            ),
        )
    )
    sections.append(
        text_table(
            [
                "Experiment",
                "Cell",
                "Invalid",
                "Banned word",
                "Name line",
                "Truncated",
                "Error",
                "No paragraph",
            ],
            (
                [experiment, cell, *(f"{row[k]:,}" for k in ["invalid", *FAILURES])]
                for (experiment, cell), row in totals.iterrows()
            ),
        )
    )

    sections.append(Q1)
    q1_cells = ["Q1 headline (4-cell avg)", *(f"Q1 {cell}" for cell in CELLS)]
    sections.append(text_table(["Q1 contrast", "Estimate [95% CI]", "Nouns", "Noun–language rows", "Decision"],
                               ([name.removeprefix("Q1 "), effect(row), int(row.n_nouns), int(row.n_rows), row.decision]
                                for name, row in saved.loc[q1_cells].iterrows())))  # fmt: skip
    sections.append("### Per-language estimates, prompt frames and neuters")
    q1 = saved.loc[saved.index.str.match(r"Q1 (lang=|frame=|neuter)")]
    sections.append(text_table(["Comparison", "Estimate [95% CI]", "Nouns"],
                               [(name.removeprefix("Q1 "), effect(row), int(row.n_nouns))
                                for name, row in q1.iterrows()]))  # fmt: skip
    sections.append(
        "### Definite article and English-word persona comparisons\n\n"
        "Each estimate uses paired nouns within a cell. Four-cell averages use nouns with "
        "all cells available. The CSVs include the individual-cell noun counts. "
        "[Article comparison CSV](../../character/results/confirmatory/article_comparison.csv) · "
        "[Persona comparison CSV](../../character/results/confirmatory/persona_comparison.csv)"
    )
    sections.append(text_table(["Language", "Article comparison", "Four-cell average", *CELLS, "Average N"],
                               compact_writer_comparisons(article)))  # fmt: skip
    sections.append(text_table(["Language", "Persona comparison", "Four-cell average", *CELLS, "Average N"],
                               compact_writer_comparisons(persona)))  # fmt: skip
    sections.append(
        "### Grammatical-gender controls\n\n"
        "The three control languages are Finnish, Japanese and Turkish. For each noun, "
        "average the available foreign-minus-English shifts over those languages and both frames. "
        "Regress this control shift on the noun's feminine or masculine label in each gendered "
        "language in turn. This tabulation uses the shared Q1 CR1 estimator separately for each "
        "label language. The values differ slightly from the original rounded C2 control figures."
    )
    sections.append(
        text_table(
            ["Cell", "Language supplying the gender label", "Estimate [95% CI]", "Nouns"], controls
        )
    )
    adjust = exploratory.loc[exploratory.analysis.eq("E1")]
    sections.append("Exploratory Q1 noun-baseline adjustment using the same control arms.")
    sections.append(text_table(["Cell", "Unadjusted", "Subtract control shift", "Control as covariate"],
                               ([cell, *(effect(group.set_index("version").loc[v])
                                         for v in ("original", "diff-in-diff", "covariate"))]
                                for cell, group in adjust.groupby("cell", sort=False))))  # fmt: skip
    sections.append(
        "### Mixed-effects logistic sensitivity\n\n"
        "The logistic model from the original plan was fitted after the confirmatory estimates "
        "were available. Probability-scale estimates use the same outcome and common-pair rule. "
        "[Model specification](../explainers/C2-character-confirmatory-results.md#mixed-effects-logistic-sensitivity-analysis) · "
        "[Full CSV](../../character/results/confirmatory/q1_logistic.csv)"
    )
    sections.append(text_table(["Cell", "Published Q1", "Mixed-effects logistic", "Nouns", "Noun–language rows"],
                               ([row["cell"], effect(row, "original_"), effect(row), row["n_nouns"], row["n_noun_languages"]]
                                for row in logistic.to_dict("records"))))  # fmt: skip

    sections.extend([Q2, "### All modifiers versus their matched plain forms"])
    headers = ["Contrast", "Four-cell average", *CELLS, "Headline N", "Headline decision"]
    sections.append(text_table(headers, compact_q2(saved, "mod")))
    sections.append("### All prespecified pairs")
    sections.append(text_table(headers, compact_q2(saved, "pair")))
    sections.append(
        "### Q2 estimates by frame\n\n"
        "The planned separate tabulation uses the same contrasts within each frame. Each four-cell estimate "
        "uses nouns with an eligible comparison in all four cells. The intervals are pointwise 95% CIs. "
        "These estimates were computed after the original analysis for descriptive reporting. "
        "[Full by-frame CSV, including individual cells](../../character/results/confirmatory/q2_by_frame.csv)"
    )
    sections.append(
        text_table(
            [
                "Contrast",
                "Writer estimate [95% CI]",
                "Writer N",
                "Consider estimate [95% CI]",
                "Consider N",
            ],
            compact_q2_by_frame(pd.read_csv(confirmatory / "q2_by_frame.csv")),
        )
    )
    sections.append(
        "### Nonce words and frame contrasts\n\n"
        "Nonce-word estimates are secondary and *miryal* versus *sputul* uses one word per side. "
        "Q5 averages the paired Writer-minus-Consider shifts across ten eligible foreign-word arms in the writer task "
        "and across the 80 planned phrases in the modifier task. The original modifier estimate accidentally "
        "included *frindle*, which was generated at a friend’s request and excluded from the planned analysis. "
        "[Analysis audit](character-study-analysis-audit.md#planned-and-implemented-analyses)"
    )
    sections.append(text_table(["Contrast", "Estimate [95% CI]", "Nouns", "Decision"],
                               ([name, effect(row), int(row.n_nouns), row.decision if pd.notna(row.decision) else "—"]
                                for name, row in saved.loc[saved.index.str.match(r"Q2 (wugs|miryal)|Q5 frame")].iterrows())))  # fmt: skip

    sections.extend(
        [
            CHECKS,
            text_table(
                ["Cell", "Sample", "Agreement", "Cohen's κ", "Regex → FastCoref"], coref_rows()
            ),
        ]
    )
    sections.append(
        "### Thinking mode, sampling and style\n\n"
        "Q4 on-minus-off: the Qwen settings control applies to baseline pronoun composition, "
        "because its writer subset has no foreign-word arms. The Qwen foreign-word effect contrast "
        "therefore combines mode and the default sampling changes."
    )
    on_off = exploratory.loc[exploratory.analysis.eq("E2 Q1 on-off")]
    sections.append(text_table(["Family", "Q1 on-minus-off [95% CI]", "Nouns"],
                               ([row["cell"], effect(row), int(row["n_nouns"])] for row in on_off.to_dict("records"))))  # fmt: skip
    settings = exploratory.loc[exploratory.analysis.str.startswith("E3 ")]
    sections.append(text_table(["Task and subset", "Qwen cell", "She %", "He %", "They %", "It %", "Valid"],
                               ([r.analysis.removeprefix("E3 "), r.cell, r.she, r.he, r.they, r.it, int(r.n_valid)]
                                for r in settings.itertuples())))  # fmt: skip
    sections.append(text_table(["Family", "Task", "Metric", "Off", "On", "On − off [95% CI]"],
                               ([r.family, r.experiment, r.metric, f"{r.off_mean:.3f}", f"{r.on_mean:.3f}",
                                 f"{r.on_minus_off:+.3f} [{r.lo95:.3f}, {r.hi95:.3f}]"] for r in style.itertuples())))  # fmt: skip
    sections.append(
        "Style measures use words per paragraph, mean sentence length, the type-token ratio in the first "
        "100 words, formal connectives per 100 words, and a list-format indicator. The leakage flag "
        "detects explicit answer-channel reasoning cues such as an opening reasoning phrase or think "
        "tag. The scan flagged zero outputs in every main cell. Style and leakage used outputs with a "
        "normal stop reason. [Style data](../../character/results/exploratory/style.csv) · "
        "[Leakage data](../../character/results/exploratory/leakage.csv)"
    )
    sections.append(
        text_table(
            ["Family", "Thinking", "Experiment", "Scanned", "Flagged"],
            (
                [r.family, r.thinking, r.experiment, f"{r.n:,}", r.leak_flags]
                for r in leakage.itertuples()
            ),
        )
    )
    sections.extend([CONTENT, text_table(["Scorer", "Cell", "Raw paragraph SD", "She minus he", "Q1 all", "Q1 she only",
                                          "Q1 he only", "Q2 correlation"], content_rows())])  # fmt: skip
    DOC.write_text("\n\n".join(sections) + "\n", encoding="utf-8")
    print(f"Wrote {DOC.name} and {len(counts)} arm-level coverage rows.")


if __name__ == "__main__":
    main()
