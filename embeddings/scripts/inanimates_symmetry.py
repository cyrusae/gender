"""Paper C: do masculine and feminine inanimate nouns sit symmetrically around neutral?
(docs/inanimates-symmetry-prereg.md, ADOPTED 2026-12-21). Committed before any score.

lean(w) = mean_x w.x (male attribute words) - mean_y w.y (female attribute words), raw dot products as
zhou_zero_point.Setup. Zero point c = 0.5 (mean lean of masculine strict epicene anchors + mean lean of
feminine ones) (MWEAT-0). Nouns: masculine and feminine nouns paired by nearest Zipf without replacement
(greedy, smaller gender in descending Zipf order). A = mean |lean(m) - c| - mean |lean(f) - c| over pairs
(MWEAT-0 sign: negative = feminine further; the prereg's formula had the two terms swapped, its stated
convention is followed). Margin m = 0.10 * Delta, Delta = mean lean(m) - mean lean(f), same draw: symmetric if the 97.5th
percentile of A - |m| is below 0 and the 2.5th of A + |m| above 0.
Bootstrap 10,000 (seed 0): matched pairs, and epicene anchors within gender.
Readings: interval excludes 0 -> feminine/masculine further; interval within +-m -> symmetric;
otherwise inconclusive. Spanish primary; French, Italian replications.
Robustness: inanimate anchors as zero point (anchors removed from the test nouns: the anchors were
sampled from the test lists in every language, so removing test nouns from the anchors would leave
none); Italian S7 anchors; 200k vocabulary; without loans (Italian identical_en; ES/FR have no loan flag).
Attributes: native (zhou_shift.attributes, corrected) primary; English definitional words secondary.

    uv run --no-project --python 3.12 --with numpy,pandas,scikit-learn python embeddings/scripts/inanimates_symmetry.py
"""

import json
from pathlib import Path

import numpy as np
import pandas as pd
from c1_run import EN_F, EN_M
from zhou_shift import Z, attributes, load_vec, zhou_defs
from zhou_zero_point import anchors

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "results/inanimates_symmetry"
N_BOOT, SEED, MARGIN = 10_000, 0, 0.10
LIST = {"es": "data/c1_nouns_es_v1.csv", "fr": "data/c1_nouns_fr_v1.csv", "it": "data/inanimates_it_frozen_v1.csv"}


def match(d):
    """Greedy nearest-Zipf pairing without replacement; returns (masc lemmas, fem lemmas)."""
    m, f = d[d.gender == "m"], d[d.gender == "f"]
    small, big = (m, f) if len(m) <= len(f) else (f, m)
    avail = big[["lemma", "zipf"]].copy()
    pairs = []
    for _, r in small.sort_values("zipf", ascending=False).iterrows():
        j = (avail.zipf - r.zipf).abs().idxmin()
        pairs.append((r.lemma, avail.loc[j, "lemma"]))
        avail = avail.drop(j)
    if small is m:
        return [a for a, _ in pairs], [b for _, b in pairs]
    return [b for _, b in pairs], [a for a, _ in pairs]


def leans(E, w2i, words, AM, AF):
    V = np.array([E[w2i[w]] for w in words])
    return (V @ AM.T).mean(1) - (V @ AF.T).mean(1)


def run(lm, lf, ref_l, ref_g):
    """lm, lf: leans of matched pairs; ref_l, ref_g: anchor leans and genders ('m'/'f'/'multi')."""

    def stat(pi, ri):
        g, s = ref_g[ri], ref_l[ri]
        c = s.mean() if (g == "multi").all() else 0.5 * (s[g == "m"].mean() + s[g == "f"].mean())
        a = np.abs(lm[pi] - c).mean() - np.abs(lf[pi] - c).mean()
        return a, MARGIN * (lm[pi].mean() - lf[pi].mean()), c

    rng = np.random.default_rng(SEED)
    n = len(lm)
    a0, m0, c0 = stat(np.arange(n), np.arange(len(ref_l)))
    B = []
    for _ in range(N_BOOT):
        ri = np.concatenate([rng.choice(np.flatnonzero(ref_g == x), (ref_g == x).sum()) for x in np.unique(ref_g)])
        B.append(stat(rng.integers(0, n, n), ri))
    B = np.array(B)
    lo, hi = np.percentile(B[:, 0], [2.5, 97.5])
    # within +-m, m from the same draw (as the generic-masculine G +- Ms/2): A - |m| < 0 and A + |m| > 0
    up = np.percentile(B[:, 0] - np.abs(B[:, 1]), 97.5)
    dn = np.percentile(B[:, 0] + np.abs(B[:, 1]), 2.5)
    if lo > 0 or hi < 0:
        v = "masculine further" if a0 > 0 else "feminine further"
    elif up < 0 and dn > 0:
        v = "symmetric"
    else:
        v = "inconclusive"
    return {"A": a0, "lo": lo, "hi": hi, "margin": abs(m0), "A_minus_m_hi": up, "A_plus_m_lo": dn, "c": c0,
            "n_pairs": n, "verdict": v}


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    rows, info = [], {}
    en, en_w2i = load_vec(Z / "data/wiki.multi.en.vec.txt", nmax=200000)
    for lang in ("es", "fr", "it"):
        E, w2i = load_vec(Z / f"data/wiki.multi.{lang}.vec.txt", nmax=200000)
        nl = pd.read_csv(ROOT / LIST[lang], keep_default_na=False)
        nl = nl[nl.lemma.isin(w2i)].copy()
        nl["in_50k"] = nl.in_50k.astype(str).eq("True")
        nl["zipf"] = nl.zipf.astype(float)
        ref = pd.read_csv(ROOT / f"data/zero_ref_{lang}_frozen_v1.csv", keep_default_na=False)
        ref = ref[ref.lemma.isin(w2i)]
        A = anchors(ref)
        person = set(A["epicene_broad"].lemma) | set(A["common"].lemma)
        both = set(nl.lemma) & person  # ES eminencia (strict epicene anchor and C1 noun): left out of the test set
        assert both <= {"eminencia"}, both
        nl = nl[~nl.lemma.isin(both)]
        am, af = attributes(lang, zhou_defs(lang))
        atts = {"native": (np.array([E[w2i[w]] for w in am]), np.array([E[w2i[w]] for w in af]), E, w2i),
                "english": (np.array([en[en_w2i[w]] for w in EN_M]), np.array([en[en_w2i[w]] for w in EN_F]), E, w2i)}  # fmt: skip
        inan = set(A["inanimate"].lemma)
        loans = nl.identical_en.astype(str).eq("True") if "identical_en" in nl else pd.Series(False, index=nl.index)
        cases = [("primary", "50k", nl[nl.in_50k], "epicene_strict"),
                 ("200k vocabulary", "200k", nl, "epicene_strict"),
                 ("inanimate anchors (anchors removed from test nouns)", "50k", nl[nl.in_50k & ~nl.lemma.isin(inan)], "inanimate")]  # fmt: skip
        if lang == "it":
            cases.append(("without loans", "50k", nl[nl.in_50k & ~loans], "epicene_strict"))
            cases.append(("S7 anchors", "50k", nl[nl.in_50k], "epicene_s7"))
        info[lang] = {}
        for att, (AM, AF, EE, ww) in atts.items():
            for case, vocab, d, refset in cases:
                if refset == "epicene_s7":
                    r = A["epicene_strict"][~A["epicene_strict"].s7_glasgow_conflict.astype(str).eq("True")]
                else:
                    r = A[refset]
                mm, ff = match(d)
                ref_l = leans(EE, ww, list(r.lemma), AM, AF)
                ref_g = r.gender.to_numpy()
                res = run(leans(EE, ww, mm, AM, AF), leans(EE, ww, ff, AM, AF), ref_l, ref_g)
                rows.append({"lang": lang, "attributes": att, "case": case, "vocab": vocab,
                             "role": ("primary" if lang == "es" else "replication") if case == "primary" and att == "native"
                             else "secondary" if case == "primary" else "robustness", **res})  # fmt: skip
                info[lang][f"{att}|{case}"] = {"n_m": int((d.gender == "m").sum()), "n_f": int((d.gender == "f").sum()),
                                               "pairs": len(mm), "anchors": len(r)}  # fmt: skip
        print("done", lang, flush=True)
    res = pd.DataFrame(rows)
    res.to_csv(OUT / "results.csv", index=False)
    json.dump(info, open(OUT / "info.json", "w"), indent=1)
    with pd.option_context("display.width", 230, "display.max_colwidth", 50):
        print(res.round(4).to_string(index=False))
    print("=== SYMMETRY done")


if __name__ == "__main__":
    main()
