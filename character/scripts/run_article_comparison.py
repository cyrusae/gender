"""Estimate the preregistered Q1 definite-article comparison for German and Spanish.

Usage: python character/scripts/run_article_comparison.py --input-dir PATH
PATH contains the final writer_*_summary_coded.csv files.

Estimates are feminine-minus-masculine differences in shifts of valid she/(she+he),
in percentage points, with pointwise 95% CIs from the Q1 estimator. Each four-cell
average uses nouns available in all four cells.
"""

import argparse
from pathlib import Path

import pandas as pd
from run_confirmatory import CELLS, HERE, am


def matched_shifts(shares: pd.DataFrame, genders: pd.Series, language: str) -> pd.DataFrame:
    """Average over frames with all three arms available for that noun and cell."""
    frame_shifts = []
    for frame in ("writer", "consider"):
        citation = am.foreign_arm(frame, language)
        bare = f"{frame}|{language}:foreign"
        english = am.english_arm(frame, language)
        matched = shares[[citation, bare, english]].dropna()
        frame_shifts.append(
            pd.DataFrame(
                {
                    "citation_vs_english": matched[citation] - matched[english],
                    "bare_vs_english": matched[bare] - matched[english],
                    "citation_vs_bare": matched[citation] - matched[bare],
                }
            )
        )
    return pd.concat(frame_shifts).groupby(level="noun").mean().join(genders, how="inner")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input-dir", type=Path, required=True)
    parser.add_argument(
        "--output",
        type=Path,
        default=HERE / "results/confirmatory/article_comparison.csv",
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
        shares[cell] = am.she_table(data[data.thinking.astype(str) == str(thinking)]).unstack()

    rows = []
    for language in ("de", "es"):
        genders = stimuli.loc[stimuli.lang.eq(language) & stimuli.gender.isin(["f", "m"])]
        genders = genders.set_index("en").gender.rename("g")
        cells = {cell: matched_shifts(table, genders, language) for cell, table in shares.items()}
        for contrast in ("citation_vs_english", "bare_vs_english", "citation_vs_bare"):
            shifts = pd.concat({cell: table[contrast] for cell, table in cells.items()}, axis=1)
            shifts.insert(0, "4-cell average", shifts.dropna().mean(axis=1))
            for cell in shifts:
                data = shifts[cell].dropna().rename("shift").to_frame().join(genders)
                result = am.q1_fit(data.assign(lang=language).reset_index(names="noun"))
                rows.append(
                    {
                        "language": language,
                        "cell": cell,
                        "contrast": contrast,
                        **{key: result[key] for key in ("est", "lo95", "hi95", "n_nouns")},
                    }
                )

    results = pd.DataFrame(rows)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    results.to_csv(args.output, index=False, float_format="%.6f")
    print(results.to_string(index=False, float_format=lambda value: f"{value:.2f}"))


if __name__ == "__main__":
    main()
