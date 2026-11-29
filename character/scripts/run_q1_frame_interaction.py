"""Compare Q1 grammatical-gender effects on matched Writer and Consider pairs.

Usage: python character/scripts/run_q1_frame_interaction.py --input-dir PATH
PATH contains the final writer_*_summary_coded.csv files.
"""

import argparse
from pathlib import Path

import pandas as pd
from build_q1_language_tables import paired_rates
from run_confirmatory import CELLS, FRAMES, HERE, am


def frame_contrasts(rates):
    writer = rates["writer"]
    consider = rates["consider"]
    contrasts = pd.DataFrame(index=writer.index)
    contrasts["writer_q1"] = writer.foreign_she - writer.english_she
    contrasts["consider_q1"] = consider.foreign_she - consider.english_she
    contrasts["writer_minus_consider_q1"] = contrasts.writer_q1 - contrasts.consider_q1
    contrasts["writer_minus_consider_foreign"] = writer.foreign_she - consider.foreign_she
    contrasts["writer_minus_consider_english"] = writer.english_she - consider.english_she
    return contrasts


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input-dir", required=True, type=Path)
    parser.add_argument(
        "--output", type=Path, default=HERE / "results/exploratory/q1_frame_interaction.csv"
    )
    args = parser.parse_args()
    stimuli = pd.read_csv(HERE / "stimuli/main_writer_v1.csv", keep_default_na=False)
    labels = stimuli.loc[stimuli.lang.isin(am.GLANGS) & stimuli.gender.isin(["f", "m"])]
    labels = labels.rename(columns={"en": "noun", "gender": "g"}).set_index(["noun", "lang"])
    cells = {}
    for cell, (model, thinking) in CELLS.items():
        data = pd.read_csv(args.input_dir / f"writer_{model}_summary_coded.csv",
                           usecols=["noun", "modifier", "thinking", "valid", "pron"],
                           keep_default_na=False)  # fmt: skip
        shares = am.she_table(data.loc[data.thinking.eq(thinking)]).unstack()
        rates = pd.concat(
            {frame: paired_rates(shares, labels, (frame,)) for frame in FRAMES}, axis=1
        )
        cells[cell] = frame_contrasts(rates.dropna())

    common = pd.concat(cells, axis=1).dropna()
    pooled = sum(common[cell] for cell in CELLS) / len(CELLS)
    rows = []
    for cell, contrasts in {"4-cell average": pooled, **cells}.items():
        for lang in ("pooled", *am.GLANGS):
            subset = (
                contrasts
                if lang == "pooled"
                else contrasts.xs(lang, level="lang", drop_level=False)
            )
            for contrast in subset.columns:
                fit = am.q1_fit(
                    subset[contrast].rename("shift").to_frame().join(labels.g).reset_index()
                )
                rows.append({"cell": cell, "language": lang, "contrast": contrast,
                             **{key: fit[key] for key in ("est", "lo95", "hi95", "n_nouns", "n_rows")}})  # fmt: skip

    results = pd.DataFrame(rows)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    results.to_csv(args.output, index=False, float_format="%.6f")
    print(
        results.loc[results.contrast.eq("writer_minus_consider_q1")].round(2).to_string(index=False)
    )


if __name__ == "__main__":
    main()
