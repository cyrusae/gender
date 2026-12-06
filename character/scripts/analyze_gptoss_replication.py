"""Code and analyze the completed gpt-oss-120b run as a separate model replication."""

import argparse
import subprocess
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from run_article_comparison import matched_shifts
from run_confirmatory import FRAMES, am, q2_family, q2_nonce
from run_exploratory import NOGEN, genderless_shift, q1_with_cov
from run_gptoss_replication import DEFAULT_DIR, EXCLUDED_PHRASE, HERE, MODEL, digest, read
from run_q1_logistic import KEY, NounLogistic, derivative, interval, prepare, probability_effect


def estimates(writer, character, stimuli, phrases, permutations):
    results = []

    def add(name, fit, *, sig=None, descriptive=False):
        decision = (
            {}
            if descriptive
            else {"decision": am.decide(fit, fit["p"] < 0.05 if sig is None else sig)}
        )
        results.append({"test": name, **fit, **decision})

    genders = {(r.en, r.lang): r.gender for r in stimuli.itertuples()}
    shifts = am.writer_shifts(writer, genders)
    add("Q1 pooled", am.q1_fit(shifts, perm=permutations))
    for frame in FRAMES:
        fit = am.q1_fit(am.writer_shifts(writer, genders, (frame,)))
        add(f"Q1 frame={frame}", fit, descriptive=True)
    for language in am.GLANGS:
        fit = am.q1_fit(shifts.loc[shifts.lang.eq(language)])
        add(f"Q1 language={language}", fit, descriptive=True)
    neuter = shifts.loc[shifts.g.eq("n")].groupby("noun")["shift"].mean()
    add("Q1 neuter mean shift", am.mean_fit(neuter), descriptive=True)

    ws = am.she_table(writer)
    table = ws.unstack()
    for language in (*am.GLANGS, *NOGEN):
        labels = stimuli.loc[stimuli.lang.eq(language)].set_index("en").gender.rename("g")
        persona = table[am.english_arm("writer", language)] - table["writer|plain"]
        add(f"Q1 persona shift {language}", am.mean_fit(persona), descriptive=True)
        if language in am.GLANGS:
            labelled = persona.dropna().rename("shift").to_frame().join(labels)
            fit = am.q1_fit(labelled.assign(lang=language).reset_index(names="noun"))
            add(f"Q1 persona gender contrast {language}", fit, descriptive=True)
        if language in ("de", "es"):
            articles = matched_shifts(table, labels[labels.isin(["f", "m"])], language)
            for contrast in ("citation_vs_english", "bare_vs_english", "citation_vs_bare"):
                data = articles[[contrast, "g"]].rename(columns={contrast: "shift"})
                fit = am.q1_fit(data.assign(lang=language).reset_index(names="noun"))
                add(f"Q1 article {language} {contrast}", fit, descriptive=True)

    control = genderless_shift(writer)
    add("Q1 genderless foreign-word shift", am.mean_fit(control), descriptive=True)
    add("Q1 genderless baseline covariate", q1_with_cov(shifts, control), descriptive=True)

    cs = am.she_table(character)
    modifiers = [p for p in phrases if not p.startswith(("plain_", "wug_"))]
    family = q2_family({MODEL: cs}, modifiers)
    for prefix, size in (("mod ", 70), ("pair ", 15)):
        fits = {
            name: am.mean_fit(values[MODEL])
            for name, values in family.items()
            if name.startswith(prefix)
        }
        if len(fits) != size:
            raise ValueError(f"Expected {size} planned {prefix.strip()} contrasts")
        for (name, fit), sig in zip(fits.items(), am.holm([r["p"] for r in fits.values()])):
            add(f"Q2 {name}", fit, sig=sig)
    for name, delta in q2_nonce(cs).items():
        add(f"Q2 {name}", am.mean_fit(delta), descriptive=True)

    by_frame = []
    for frame in FRAMES:
        rows = {
            name: shifts[MODEL]
            for name, shifts in q2_family({MODEL: cs}, modifiers, (frame,)).items()
        }
        rows.update(q2_nonce(cs, (frame,)))
        for name, delta in rows.items():
            by_frame.append({"frame": frame, "contrast": name, **am.mean_fit(delta)})

    words = [
        f"{lg}:{form}"
        for lg in (*am.GLANGS, *NOGEN)
        for form in ("foreign", "citation")
        if form == "foreign" or lg in ("de", "es")
    ]
    add("Q5 frame writer experiment", am.mean_fit(am.frame_diffs(ws, words)))
    add("Q5 frame character experiment", am.mean_fit(am.frame_diffs(cs, phrases)))
    return pd.DataFrame(results), pd.DataFrame(by_frame)


def logistic(writer, stimuli):
    labels = stimuli.loc[
        stimuli.lang.isin(am.GLANGS) & stimuli.gender.isin(["f", "m"]), ["en", "lang", "gender"]
    ]
    pairs, arms = prepare(writer, labels)
    support = pairs[KEY].drop_duplicates()
    initial = NounLogistic(arms, 48).fit()
    model = NounLogistic(arms, 96)
    params = model.fit(initial)
    effect = probability_effect(model, pairs, arms, support)
    value = effect(params)
    if abs(value - effect(initial)) > 0.05:
        raise RuntimeError("Q1 logistic quadrature checks differ by more than 0.05 points")
    influence = model.influence(params) @ derivative(effect, params)
    return {
        **interval(value, influence),
        "n_nouns": support.noun.nunique(),
        "n_noun_languages": len(support),
        "writer_ratio_of_odds_ratios": np.exp(params[7]),
        "consider_ratio_of_odds_ratios": np.exp(params[-2]),
        "noun_intercept_sd": np.exp(params[-1]),
    }


def coverage(data):
    pronouns = ("she", "he", "they", "neo", "mixed", "it", "none")
    data = data.assign(**{p: data.valid & data.pron.eq(p) for p in pronouns})
    keys = ["experiment", "modifier"]
    groups = data.groupby(keys)
    counts = groups[["valid", "error", "truncated", *pronouns]].sum()
    counts.insert(0, "n", groups.size())
    counts["n_she_he"] = counts.she + counts.he
    counts["she_share"] = counts.she / counts.n_she_he
    return counts.reset_index()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run-dir", type=Path, default=DEFAULT_DIR)
    args = parser.parse_args()
    directory = args.run_dir
    manifest = read(directory / "manifest.json")
    collection = read(directory / "collection.json")
    for name, sha in manifest["input_hashes"].items():
        if digest(HERE / name) != sha:
            raise ValueError(f"Replication input changed since preparation: {name}")

    out = directory / "analysis"
    out.mkdir(exist_ok=True)
    coded = {}
    for kind, expected in collection["requested"].items():
        raw = directory / f"{kind}.jsonl"
        if digest(raw) != collection["sha256"][kind]:
            raise ValueError(f"Unexpected raw-file digest for {kind}")
        summary = out / f"{kind}_summary.csv"
        with (out / f"{kind}_coding.log").open("w") as log:
            subprocess.run(
                [sys.executable, str(HERE / "code_outputs.py"), str(raw), "--out", str(summary)],
                check=True,
                stdout=log,
            )
        table = pd.read_csv(out / f"{kind}_summary_coded.csv", keep_default_na=False)
        if len(table) != expected or set(table.model) != {MODEL}:
            raise ValueError(f"Unexpected coded rows for {kind}")
        coded[kind] = table

    writer, character = coded["writer"], coded["character"]
    if character.modifier.str.endswith(f"|{EXCLUDED_PHRASE}").any():
        raise ValueError("Unexpected excluded modifier in the coded character data")
    phrases = sorted({arm.split("|", 1)[1] for arm in character.modifier})
    stimuli = pd.read_csv(HERE / "stimuli/main_writer_v1.csv", keep_default_na=False)
    arm_counts = coverage(
        pd.concat(
            [table.assign(experiment=kind) for kind, table in coded.items()], ignore_index=True
        )
    )
    arm_counts.to_csv(out / "arm_counts.csv", index=False, float_format="%.6f")
    primary, by_frame = estimates(writer, character, stimuli, phrases, 2000)
    primary.to_csv(out / "replication.csv", index=False, float_format="%.6f")
    by_frame.to_csv(out / "q2_by_frame.csv", index=False, float_format="%.6f")
    pd.DataFrame([logistic(writer, stimuli)]).to_csv(
        out / "q1_logistic.csv", index=False, float_format="%.6f"
    )
    print(f"Replication estimates and coverage written to {out}")


if __name__ == "__main__":
    main()
