"""Check validity and pronoun denominators for the main Q1 contrast.

Usage: python character/scripts/run_q1_denominator_check.py --input-dir PATH
PATH contains the final writer_*_summary_coded.csv files.
"""

import argparse
from pathlib import Path

import numpy as np
import pandas as pd
from run_confirmatory import CELLS, HERE, am

KEY = ["noun", "lang", "g"]
OUTCOMES = ["she_among_she_he", "invalid", "she_all_valid", "he_all_valid", "they_all_valid",
            "other_all_valid", "she_he_all_valid"]  # fmt: skip


def prepare(data, stimuli):
    data = data.assign(invalid=~data.valid)
    for pron in ("she", "he", "they"):
        data[pron] = data.valid & data.pron.eq(pron)
    data["other"] = data.valid & ~data.pron.isin(["she", "he", "they"])
    groups = data.groupby(["noun", "modifier"])
    counts = groups[["valid", "invalid", "she", "he", "they", "other"]].sum()
    counts["attempted"] = groups.size()
    assert (counts.she + counts.he + counts.they + counts.other).eq(counts.valid).all()

    pairs = pd.concat([stimuli.assign(
        frame=frame,
        foreign=[am.foreign_arm(frame, lang) for lang in stimuli.lang],
        english=[am.english_arm(frame, lang) for lang in stimuli.lang],
    ) for frame in ("writer", "consider")], ignore_index=True)  # fmt: skip
    for arm in ("foreign", "english"):
        arm_counts = counts.reindex(pd.MultiIndex.from_frame(pairs[["noun", arm]]))
        assert not arm_counts.isna().any().any()
        pairs = pairs.join(arm_counts.reset_index(drop=True).add_prefix(f"{arm}_"))
    return pairs, counts


def observed_shifts(match):
    shifts = match[KEY].copy()
    assert match.groupby(KEY).size().between(1, 2).all()
    for arm in ("foreign", "english"):
        she, he = match[f"{arm}_she"], match[f"{arm}_he"]
        valid = match[f"{arm}_valid"]
        rates = pd.DataFrame({
            "she_among_she_he": she / (she + he),
            "invalid": match[f"{arm}_invalid"] / match[f"{arm}_attempted"],
            "she_all_valid": she / valid,
            "he_all_valid": he / valid,
            "they_all_valid": match[f"{arm}_they"] / valid,
            "other_all_valid": match[f"{arm}_other"] / valid,
            "she_he_all_valid": (she + he) / valid,
        })  # fmt: skip
        shifts[OUTCOMES] = rates if arm == "foreign" else shifts[OUTCOMES] - rates
    return shifts.groupby(KEY)[OUTCOMES].mean()


def invalid_bounds(match, counts, support):
    """Worst-case bounds when each invalid slot may be he, she or outside the ratio."""
    weights = support.reset_index()
    weights["weight"] = 200 * np.linalg.pinv(am._design(weights))[1]
    pairs = match.merge(weights, on=KEY, validate="many_to_one")
    pairs["weight"] /= pairs.groupby(KEY).frame.transform("size")
    # A shared Consider-frame English prompt gets one assignment across all comparisons.
    foreign = pairs.set_index(["noun", "foreign"]).weight.rename_axis(["noun", "modifier"])
    english = -pairs.set_index(["noun", "english"]).weight.rename_axis(["noun", "modifier"])
    weight = pd.concat([foreign, english]).groupby(level=["noun", "modifier"]).sum()
    arms = counts.loc[weight.index]
    denominator = arms.she + arms.he + arms.invalid
    endpoints = pd.concat([weight * arms.she / denominator,
                           weight * (arms.she + arms.invalid) / denominator], axis=1)  # fmt: skip
    return endpoints.min(axis=1).sum(), endpoints.max(axis=1).sum()


def arm_rates(pairs, cell):
    tables = []
    for arm in ("foreign", "english"):
        cols = [f"{arm}_{measure}" for measure in ("attempted", "invalid")]
        grouped = pairs.groupby(["lang", "frame", "g"])[cols].sum().reset_index()
        grouped = grouped.rename(columns=dict(zip(cols, ["attempted", "invalid"], strict=True)))
        tables.append(
            grouped.assign(
                cell=cell, arm=arm, invalid_pct=100 * grouped.invalid / grouped.attempted
            )
        )
    return pd.concat(tables, ignore_index=True)


def fit_outcome(series):
    fitted = am.q1_fit(series.rename("shift").reset_index())
    return {key: fitted[key] for key in ("est", "lo95", "hi95", "n_nouns", "n_rows")}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input-dir", required=True, type=Path)
    parser.add_argument("--output-dir", type=Path, default=HERE / "results/exploratory")
    args = parser.parse_args()
    stimuli = pd.read_csv(HERE / "stimuli/main_writer_v1.csv", keep_default_na=False)
    stimuli = stimuli.rename(columns={"en": "noun", "gender": "g"})
    stimuli = stimuli.loc[stimuli.lang.isin(am.GLANGS) & stimuli.g.isin(["f", "m"]), KEY]

    matched, shifts, counts, expanded, exclusion_rates = {}, {}, {}, {}, []
    for cell, (model, thinking) in CELLS.items():
        data = pd.read_csv(args.input_dir / f"writer_{model}_summary_coded.csv",
                           usecols=["noun", "modifier", "thinking", "valid", "pron"],
                           keep_default_na=False)  # fmt: skip
        pairs, counts[cell] = prepare(data.loc[data.thinking.eq(thinking)], stimuli)
        exclusion_rates.append(arm_rates(pairs, cell))
        matched[cell] = pairs.loc[(pairs.foreign_she + pairs.foreign_he).gt(0)
                                  & (pairs.english_she + pairs.english_he).gt(0)]  # fmt: skip
        shifts[cell] = observed_shifts(matched[cell])
        eligible = pairs.loc[pairs.foreign_valid.gt(0) & pairs.english_valid.gt(0)]
        difference = (
            eligible.foreign_she / eligible.foreign_valid
            - eligible.english_she / eligible.english_valid
        )
        expanded[cell] = eligible.assign(shift=difference).groupby(KEY)["shift"].mean()

    columns = pd.concat(shifts, axis=1)
    common = columns.dropna()
    avg = sum(common[cell] for cell in CELLS) / len(CELLS)
    shared_bounds = np.mean(
        [invalid_bounds(matched[cell], counts[cell], avg) for cell in CELLS], axis=0
    )
    bounds = {cell: invalid_bounds(matched[cell], counts[cell], shifts[cell]) for cell in CELLS}
    expanded = {"4-cell average": pd.concat(expanded, axis=1).dropna().mean(axis=1), **expanded}
    rows = []
    for cell, table in {"4-cell average": avg, **shifts}.items():
        for outcome in OUTCOMES:
            result = fit_outcome(table[outcome])
            if outcome == "she_among_she_he":
                low, high = shared_bounds if cell == "4-cell average" else bounds[cell]
                assert low - 1e-8 <= result["est"] <= high + 1e-8
                result.update(invalid_assignment_low=low, invalid_assignment_high=high)
            rows.append({"cell": cell, "outcome": outcome, **result})
        rows.append(
            {"cell": cell, "outcome": "she_all_valid_expanded", **fit_outcome(expanded[cell])}
        )

    result = pd.DataFrame(rows)
    published = pd.read_csv(HERE / "results/confirmatory/confirmatory.csv").set_index("test")
    for row in result.loc[result.outcome.eq("she_among_she_he")].itertuples():
        label = "headline (4-cell avg)" if row.cell == "4-cell average" else row.cell
        target = published.loc[f"Q1 {label}"]
        assert (row.n_nouns, row.n_rows) == (target.n_nouns, target.n_rows)
        np.testing.assert_allclose(
            [row.est, row.lo95, row.hi95],
            [target.est, target.lo95, target.hi95],
            atol=0.00051,
            rtol=0,
        )

    args.output_dir.mkdir(parents=True, exist_ok=True)
    result.to_csv(args.output_dir / "q1_denominator_check.csv", index=False, float_format="%.6f")
    pd.concat(exclusion_rates, ignore_index=True).to_csv(
        args.output_dir / "q1_exclusions_by_arm.csv", index=False, float_format="%.6f"
    )
    print(result.round(2).to_string(index=False))


if __name__ == "__main__":
    main()
