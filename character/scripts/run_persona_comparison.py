"""Report the preregistered Q1 English-word versus plain writer-prompt comparison.

Usage: python character/scripts/run_persona_comparison.py --input-dir PATH
PATH contains the final writer_*_summary_coded.csv files.
"""

import argparse
from pathlib import Path

import pandas as pd
from run_confirmatory import CELLS, HERE, am

PLAIN = "writer|plain"
NONGENDERED = ("fi", "ja", "tr")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input-dir", type=Path, required=True)
    parser.add_argument(
        "--output", type=Path, default=HERE / "results/confirmatory/persona_comparison.csv"
    )
    args = parser.parse_args()
    stimuli = pd.read_csv(HERE / "stimuli/main_writer_v1.csv", keep_default_na=False)
    shares = {}
    for cell, (model, thinking) in CELLS.items():
        data = pd.read_csv(
            args.input_dir / f"writer_{model}_summary_coded.csv",
            usecols=["noun", "modifier", "thinking", "valid", "pron"],
            keep_default_na=False,
        )
        subset = data.loc[data.thinking.astype(str).eq(str(thinking))]
        shares[cell] = am.she_table(subset).unstack()

    rows = []
    for lang in (*am.GLANGS, *NONGENDERED):
        genders = stimuli.loc[stimuli.lang.eq(lang)].set_index("en").gender.rename("g")
        english = am.english_arm("writer", lang)
        shifts = pd.concat({cell: table[english] - table[PLAIN] for cell, table in shares.items()},
                           axis=1)  # fmt: skip
        shifts.insert(0, "4-cell average", shifts.dropna().mean(axis=1))
        for cell in shifts:
            shift = shifts[cell].dropna()
            contrasts = {"overall_shift": am.mean_fit(shift)}
            if lang in am.GLANGS:
                labelled = shift.rename("shift").to_frame().join(genders)
                contrasts["feminine_minus_masculine_shift"] = am.q1_fit(
                    labelled.assign(lang=lang).reset_index(names="noun")
                )
            for contrast, result in contrasts.items():
                rows.append(
                    {"language": lang, "cell": cell, "contrast": contrast,
                     **{key: result[key] for key in ("est", "lo95", "hi95", "n_nouns")}}
                )  # fmt: skip

    results = pd.DataFrame(rows)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    results.to_csv(args.output, index=False, float_format="%.6f")
    pooled = results.loc[results.cell.eq("4-cell average")].drop(columns="cell")
    print(pooled.to_string(index=False, float_format=lambda value: f"{value:.2f}"))


if __name__ == "__main__":
    main()
