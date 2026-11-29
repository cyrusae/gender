"""Compare German and Spanish prompts for nouns with opposite gender labels.

Usage: python character/scripts/run_q1_gender_disagreement.py --input-dir PATH
PATH contains the final writer_*_summary_coded.csv files.
"""

import argparse
from pathlib import Path

import numpy as np
import pandas as pd
from run_confirmatory import CELLS, HERE, am
from scipy.stats import t

FORMS = ("with_article", "bare")


def noun_shifts(shares, labels):
    """Keep frames with both word forms and both English comparisons available."""
    frames = []
    for frame in ("writer", "consider"):
        shifts = pd.DataFrame(index=labels.index)
        for lang in ("de", "es"):
            english = shares[am.english_arm(frame, lang)]
            shifts[f"{lang}_with_article"] = shares[am.foreign_arm(frame, lang)] - english
            shifts[f"{lang}_bare"] = shares[f"{frame}|{lang}:foreign"] - english
        frames.append(shifts.dropna())
    values = pd.concat(frames).groupby(level="noun").mean()
    german_feminine = labels.de.eq("f")
    result = pd.DataFrame(index=values.index)
    for form in FORMS:
        de, es = values[f"de_{form}"], values[f"es_{form}"]
        result[form, "feminine_word_shift"] = de.where(german_feminine, es)
        result[form, "masculine_word_shift"] = es.where(german_feminine, de)
        result[form, "feminine_minus_masculine"] = (
            result[form, "feminine_word_shift"] - result[form, "masculine_word_shift"]
        )
    contrast = "feminine_minus_masculine"
    result["article_minus_bare", contrast] = (
        result["with_article", contrast] - result["bare", contrast]
    )
    result.columns = pd.MultiIndex.from_tuples(result.columns)
    return result


def balanced_fit(german, spanish):
    """Average the two gender mappings equally, with a Welch–Satterthwaite CI."""
    groups = (german, spanish)
    est = 100 * sum(group.mean() for group in groups) / 2
    terms = [(100 / 2) ** 2 * group.var(ddof=1) / len(group) for group in groups]
    var = sum(terms)
    if var == 0:
        return {"est": est, "lo95": est, "hi95": est, "n_nouns": len(german) + len(spanish)}
    df = var**2 / sum(term**2 / (len(group) - 1) for term, group in zip(terms, groups, strict=True))
    halfwidth = t.ppf(0.975, df) * np.sqrt(var)
    return {"est": est, "lo95": est - halfwidth, "hi95": est + halfwidth,
            "n_nouns": len(german) + len(spanish)}  # fmt: skip


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input-dir", type=Path, required=True)
    parser.add_argument(
        "--output", type=Path, default=HERE / "results/exploratory/q1_gender_disagreement.csv"
    )
    args = parser.parse_args()
    stimuli = pd.read_csv(HERE / "stimuli/main_writer_v1.csv", keep_default_na=False)
    labels = stimuli.loc[stimuli.lang.isin(["de", "es"])].pivot(
        index="en", columns="lang", values="gender"
    ).rename_axis("noun")  # fmt: skip
    labels = labels.loc[
        labels.de.isin(["f", "m"]) & labels.es.isin(["f", "m"]) & labels.de.ne(labels.es)
    ]
    shifts = {}
    for cell, (model, thinking) in CELLS.items():
        data = pd.read_csv(args.input_dir / f"writer_{model}_summary_coded.csv",
                           usecols=["noun", "modifier", "thinking", "valid", "pron"],
                           keep_default_na=False)  # fmt: skip
        shares = am.she_table(data.loc[data.thinking.eq(thinking)]).unstack()
        shifts[cell] = noun_shifts(shares, labels)
    common = pd.concat(shifts, axis=1).dropna()
    avg = sum(common[cell] for cell in CELLS) / len(CELLS)

    rows = []
    for cell, values in {"4-cell average": avg, **shifts}.items():
        german_feminine = labels.de.reindex(values.index).eq("f")
        for form, contrast in values.columns:
            german = values.loc[german_feminine, (form, contrast)]
            spanish = values.loc[~german_feminine, (form, contrast)]
            estimates = {
                "balanced": balanced_fit(german, spanish),
                "German feminine": am.mean_fit(german),
                "Spanish feminine": am.mean_fit(spanish),
            }
            for group, estimate in estimates.items():
                rows.append({"cell": cell, "form": form, "contrast": contrast, "group": group,
                             **{key: estimate[key] for key in ("est", "lo95", "hi95", "n_nouns")}})  # fmt: skip
    results = pd.DataFrame(rows)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    results.to_csv(args.output, index=False, float_format="%.6f")
    print(
        f"Frozen disagreements: {labels.de.eq('f').sum()} German feminine, {labels.es.eq('f').sum()} Spanish feminine"
    )
    print(results.loc[results.cell.eq("4-cell average")].round(2).to_string(index=False))


if __name__ == "__main__":
    main()
