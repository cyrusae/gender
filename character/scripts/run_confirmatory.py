"""Run the confirmatory analysis (prereg v1 §5, amendments 1-4) on the main-run coded summaries.
Writes character/results/confirmatory/*.csv and prints the decision tables.
Usage: uv run python character/scripts/run_confirmatory.py [--perm 2000]
"""

import argparse
import os
import sys
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE))
import analysis_main as am

# CONF_IN / CONF_OUT override the folders for archived inputs and dry runs.
R = Path(os.environ.get("CONF_IN", HERE / "results/main_v1"))
OUT = Path(os.environ.get("CONF_OUT", HERE / "results/confirmatory"))
CELLS = {"Luna medium": ("gpt-6-luna", True), "Luna none": ("gpt-6-luna", False),
         "Qwen off": ("qwen3-14b_off", False), "Qwen on": ("qwen3-14b_on", True)}  # fmt: skip
PAIRS = [("an interesting", "a boring"), ("the best", "the worst"),
         ("your favorite", "your least favorite"), ("an ideal", "the ideal"),
         ("a traditional", "a modern"), ("a large", "a small"), ("a new", "an old"),
         ("a deliberate", "an accidental"), ("a popular", "an unpopular"),
         ("a famous", "an obscure"), ("a random", "a specific"), ("a real", "an imaginary"),
         ("a familiar", "an unfamiliar"), ("a rough", "a smooth"),
         ("familiar to you", "unfamiliar to you")]  # fmt: skip
FRAMES = ("writer", "consider")
EXCLUDED_PHRASE = "wug_frindle"


def load(kind: str, f: str, th: bool) -> pd.DataFrame:
    d = pd.read_csv(R / f"{kind}_{f}_summary_coded.csv", keep_default_na=False)
    return d[d.thinking.astype(str) == str(th)]


def row(name: str, r: dict) -> dict:
    return {"test": name} | {k: (round(v, 3) if isinstance(v, float) else v) for k, v in r.items()}


def q2_family(shares, modifiers, frames=FRAMES):
    contrasts = []
    for phrase in modifiers:
        baseline = am.base_of(phrase)
        contrasts.append((f"mod {phrase} vs {baseline}", phrase, baseline))
    contrasts.extend((f"pair {left} - {right}", left, right) for left, right in PAIRS)
    return {
        name: {cell: am.noun_diffs(table, left, right, frames) for cell, table in shares.items()}
        for name, left, right in contrasts
    }


def q2_nonce(table, frames=FRAMES):
    wugs = [am.noun_diffs(table, f"wug_{wug}", "plain_aan", frames) for wug in am.WUGS]
    return {
        "wugs (6) vs plain": pd.concat(wugs, axis=1).mean(axis=1),
        "miryal - sputul": am.noun_diffs(table, "wug_miryal", "wug_sputul", frames),
    }


def q2_by_frame(shares, modifiers):
    """Report pointwise estimates within each frame on its available paired nouns."""
    results = []
    for frame in FRAMES:
        family = q2_family(shares, modifiers, (frame,))
        for cell, table in shares.items():
            for name, shift in q2_nonce(table, (frame,)).items():
                family.setdefault(name, {})[cell] = shift
        for name, cells in family.items():
            avg = pd.concat(cells, axis=1).dropna().mean(axis=1)
            for cell, shifts in {"4-cell average": avg, **cells}.items():
                estimate = am.mean_fit(shifts)
                results.append({"frame": frame, "contrast": name, "cell": cell,
                                **{key: estimate[key] for key in ("est", "lo95", "hi95", "n_nouns")}})  # fmt: skip
    return pd.DataFrame(results)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--perm", type=int, default=2000)
    a = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    G = pd.read_csv(HERE / "stimuli/main_writer_v1.csv", keep_default_na=False)
    gend = {(r.en, r.lang): r.gender for r in G.itertuples()}
    out = []

    # Q1 writer: headline + cells (frames averaged), then per frame, per language, robustness
    wr = {c: load("writer", f, th) for c, (f, th) in CELLS.items()}
    sh = {c: am.writer_shifts(d, gend) for c, d in wr.items()}
    head, cells = am.gatekeep(sh, am.q1_fit)
    out.append(row("Q1 headline (4-cell avg)", head))
    out += [row(f"Q1 {c}", r) for c, r in cells.items()]
    for c, s in sh.items():
        p = am.q1_fit(s, perm=a.perm)
        out.append(row(f"Q1 robustness permutation {c}", {"p_perm": p["p_perm"]}))
        for fr in FRAMES:
            out.append(row(f"Q1 frame={fr} {c}", am.q1_fit(am.writer_shifts(wr[c], gend, (fr,)))))
        for lg in am.GLANGS:
            sl = s[(s.lang == lg) & s.g.isin(["f", "m"])]
            if sl.g.nunique() == 2:
                out.append(row(f"Q1 lang={lg} {c} (estimate)", am.q1_fit(sl)))
        n = s[s.g == "n"]
        if len(n):
            out.append(
                row(
                    f"Q1 neuter mean shift {c} (estimate)",
                    am.mean_fit(n.groupby("noun")["shift"].mean()),
                )
            )

    # Q2 character: each modifier vs baseline; pairs; wugs. Headline per member, Holm across.
    ch = {c: am.she_table(load("character", f, th)) for c, (f, th) in CELLS.items()}
    phrases = sorted({m.split("|", 1)[1] for m in ch["Luna medium"].index.get_level_values(1)})
    mods = [p for p in phrases if not p.startswith(("plain_", "wug_"))]
    fam = q2_family(ch, mods)
    heads = {k: am.gatekeep(v, am.mean_fit, headline_ok=False) for k, v in fam.items()}
    for kind in ("mod", "pair"):
        ks = [k for k in fam if k.startswith(kind)]
        rej = am.holm([heads[k][0]["p"] for k in ks])
        for k, r in zip(ks, rej):
            h, cl = am.gatekeep(fam[k], am.mean_fit, headline_ok=r)
            out.append(row(f"Q2 {k} headline", h))
            out += [row(f"Q2 {k} {c}", v) for c, v in cl.items()]
    for c, ss in ch.items():
        nonce = q2_nonce(ss)
        out.append(row(f"Q2 wugs (6) vs plain {c}", am.mean_fit(nonce["wugs (6) vs plain"])))
        out.append(row(f"Q2 miryal - sputul {c} (estimate)", am.mean_fit(nonce["miryal - sputul"])))

    # Q5 frame (writer - consider), gatekept like Q1/Q2
    q5w = {
        c: am.frame_diffs(
            am.she_table(d),
            [
                f"{lg}:{k}"
                for lg in ("de", "ru", "es", "hi", "ar", "fi", "ja", "tr")
                for k in ("foreign", "citation")
            ],
        )
        for c, d in wr.items()
    }
    q5_phrases = [phrase for phrase in phrases if phrase != EXCLUDED_PHRASE]
    q5c = {c: am.frame_diffs(ss, q5_phrases) for c, ss in ch.items()}
    for lab, cells5 in (("writer experiment", q5w), ("character experiment", q5c)):
        h, cl = am.gatekeep(cells5, am.mean_fit)
        out.append(row(f"Q5 frame {lab} headline", h))
        out += [row(f"Q5 frame {lab} {c}", v) for c, v in cl.items()]

    df = pd.DataFrame(out)
    df.to_csv(OUT / "confirmatory.csv", index=False)
    q2_by_frame(ch, mods).to_csv(OUT / "q2_by_frame.csv", index=False, float_format="%.6f")
    with pd.option_context("display.width", 200, "display.max_rows", 2000):
        cols = [
            c
            for c in ("test", "est", "lo95", "hi95", "p", "decision", "n_nouns", "p_perm")
            if c in df
        ]
        print(df[cols].to_string(index=False))
    print("=== CONFIRMATORY DONE")


if __name__ == "__main__":
    main()
