"""Summarize Q1 baseline and foreign-word pronoun shares by language and noun.

Usage: python character/scripts/build_q1_language_tables.py --input-dir PATH
PATH contains the final writer_*_summary_coded.csv files.
"""

import argparse
from itertools import combinations
from pathlib import Path

import pandas as pd
from run_confirmatory import CELLS, FRAMES, HERE, am

LANGUAGES = ("de", "es", "ru", "hi", "ar")
GENDER = {"f": "feminine", "m": "masculine", "n": "neuter"}


def paired_rates(shares, labels, frames=FRAMES):
    rates = []
    for frame in frames:
        for lang in LANGUAGES:
            english = shares[am.english_arm(frame, lang)]
            foreign = shares[am.foreign_arm(frame, lang)]
            paired = pd.DataFrame({"english_she": english, "foreign_she": foreign}).dropna()
            rates.append(paired.assign(lang=lang))
    return pd.concat(rates).groupby(["noun", "lang"]).mean().reindex(labels.index)


def noun_table(labels, pooled):
    g = labels.g.unstack()
    output = pd.DataFrame(index=g.index)
    output["any_gender_disagreement"] = g.nunique(axis=1).gt(1)
    output["feminine_masculine_disagreement"] = g.eq("f").any(axis=1) & g.eq("m").any(axis=1)
    for label, gender in GENDER.items():
        output[f"{gender}_languages"] = [", ".join(lang for lang in LANGUAGES if row[lang] == label)
                                         for _, row in g.iterrows()]  # fmt: skip
    for lang in LANGUAGES:
        stimuli = labels.xs(lang, level="lang")
        rates = pooled.xs(lang, level="lang")
        output[f"{lang}_word"] = stimuli.word
        output[f"{lang}_gender"] = stimuli.g.map(GENDER)
        output[f"{lang}_english_she_pct"] = 100 * rates.english_she
        output[f"{lang}_foreign_she_pct"] = 100 * rates.foreign_she
        output[f"{lang}_shift_pp"] = 100 * rates["shift"]
    return output


def language_table(labels, pooled):
    rows = []
    for lang in LANGUAGES:
        sample = pooled.xs(lang, level="lang").join(labels.xs(lang, level="lang")["g"])
        selected = labels.xs(lang, level="lang")
        for label, gender in GENDER.items():
            rows_in_group = sample.loc[sample.g.eq(label)]
            n_stimuli = int(selected.g.eq(label).sum())
            if n_stimuli:
                effect = am.mean_fit(rows_in_group["shift"])
                rows.append({"language": lang, "gender": gender, "n_stimuli": n_stimuli,
                             "n_paired_nouns": len(rows_in_group),
                             "english_she_pct": 100 * rows_in_group.english_she.mean(),
                             "foreign_she_pct": 100 * rows_in_group.foreign_she.mean(),
                             **{f"shift_{key}": effect[key] for key in ("est", "lo95", "hi95")}})  # fmt: skip
    return pd.DataFrame(rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input-dir", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, default=HERE / "results/reporting")
    args = parser.parse_args()
    stimuli = pd.read_csv(HERE / "stimuli/main_writer_v1.csv", keep_default_na=False)
    labels = stimuli.loc[stimuli.lang.isin(LANGUAGES)].rename(columns={"en": "noun", "gender": "g"})
    labels = labels.set_index(["noun", "lang"]).sort_index()
    rates = {}
    for cell, (model, thinking) in CELLS.items():
        data = pd.read_csv(args.input_dir / f"writer_{model}_summary_coded.csv",
                           usecols=["noun", "modifier", "valid", "pron", "thinking"],
                           keep_default_na=False)  # fmt: skip
        rates[cell] = paired_rates(
            am.she_table(data.loc[data.thinking.eq(thinking)]).unstack(), labels
        )
    common = pd.concat(rates, axis=1).dropna()
    pooled = sum(common[cell] for cell in CELLS) / len(CELLS)
    pooled["shift"] = pooled.foreign_she - pooled.english_she

    headline = am.q1_fit(pooled.join(labels.g).reset_index())
    published = pd.read_csv(HERE / "results/confirmatory/confirmatory.csv").iloc[0]
    assert (headline["n_nouns"], headline["n_rows"]) == (published.n_nouns, published.n_rows)
    assert abs(headline["est"] - published.est) < 0.00051

    nouns = noun_table(labels, pooled)
    summary = language_table(labels, pooled)
    g = labels.g.unstack()
    pairs = []
    for left, right in combinations(LANGUAGES, 2):
        fm = g[[left, right]].isin(["f", "m"]).all(axis=1)
        pairs.append({"language_a": left, "language_b": right, "n_total": len(g),
                      "n_different_gender_labels": int(g[left].ne(g[right]).sum()),
                      "n_both_feminine_or_masculine": int(fm.sum()),
                      "n_feminine_masculine_disagreements": int((fm & g[left].ne(g[right])).sum())})  # fmt: skip

    args.output_dir.mkdir(parents=True, exist_ok=True)
    summary.to_csv(
        args.output_dir / "q1_language_gender_summary.csv", index=False, float_format="%.6f"
    )
    nouns.to_csv(args.output_dir / "q1_noun_language_patterns.csv", float_format="%.6f")
    pd.DataFrame(pairs).to_csv(
        args.output_dir / "q1_language_gender_disagreement_counts.csv", index=False
    )
    print(summary.round(2).to_string(index=False))
    print(nouns[["any_gender_disagreement", "feminine_masculine_disagreement"]].sum().to_string())


if __name__ == "__main__":
    main()
