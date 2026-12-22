"""Paper C, Italian arm: gender ValNorm on Italian inanimate nouns, original MUSE space
(docs/inanimates-it-prereg.md, ADOPTED 2026-12-21, analysis 1). Committed before any score.

s(w) = mean cos(w, male words) - mean cos(w, female words) (c1_run.scores), for the frozen Italian
nouns (data/inanimates_it_frozen_v1.csv); attributes: Italian 8 + 8 (zhou_shift IT_M/IT_F) and the
English definitional words in English MUSE (as C1). Nouns matched to Glasgow GEND by English gloss
(homonym senses averaged). Model and bootstrap: gvalnorm_run.fit (s_z ~ masc + GEND_z + zipf_z,
2,000 resamples, seed 0). Reading: "tracks human ratings" if beta_H's interval is above 0 with English
attributes (Italian attributes reported alongside); "no valid test" if the English anchor's r < 0.2.
Robustness: 200k vocabulary; without loans (identical_en); without irregular endings (it_regular = no).

Outputs: results/c1_it/c1_per_noun.csv, results/gvalnorm_it/ (gvalnorm_nouns.csv is the word list for
the Omrani dump, scripts/it_gg.py).

    uv run --no-project --python 3.12 --with numpy,pandas,scipy,scikit-learn python embeddings/scripts/it_valnorm.py
"""

import json
from pathlib import Path

import numpy as np
import pandas as pd
from c1_run import EN_F, EN_M, scores
from gvalnorm_en import A, B, glasgow, load
from gvalnorm_run import MUSE_EN, fit
from scipy.stats import pearsonr
from zhou_shift import IT_F, IT_M, Z, load_vec

ROOT = Path(__file__).resolve().parents[1]


def main():
    nl = pd.read_csv(ROOT / "data/inanimates_it_frozen_v1.csv", keep_default_na=False)
    T, w2i = load_vec(Z / "data/wiki.multi.it.vec.txt", nmax=200000)
    en, en_w2i = load_vec(Z / "data/wiki.multi.en.vec.txt", nmax=200000)
    nl = nl[nl.lemma.isin(w2i)].reset_index(drop=True)
    idx = nl.lemma.map(w2i).to_numpy()
    pn = nl[["lemma", "gender", "it_ending", "it_regular", "concept_en", "zipf", "in_50k", "identical_en"]].copy()
    pn["1_original|it"] = scores(T, idx, T[[w2i[w] for w in IT_M]], T[[w2i[w] for w in IT_F]])
    pn["1_original|en"] = scores(T, idx, en[[en_w2i[w] for w in EN_M]], en[[en_w2i[w] for w in EN_F]])
    (ROOT / "results/c1_it").mkdir(parents=True, exist_ok=True)
    pn.to_csv(ROOT / "results/c1_it/c1_per_noun.csv", index=False)

    out = ROOT / "results/gvalnorm_it"
    out.mkdir(parents=True, exist_ok=True)
    pn["concept_l"] = pn.concept_en.astype(str).str.lower()
    d = pn.merge(glasgow().rename(columns={"word": "concept_l"}), on="concept_l", how="inner")
    V = load(MUSE_EN, set(d.concept_l) | set(A) | set(B), nmax=200000)
    un = lambda v: v / np.linalg.norm(v)  # noqa: E731
    Am, Bm = np.array([un(V[w]) for w in A]), np.array([un(V[w]) for w in B])
    d["s_en_anchor"] = [(un(V[w]) @ Bm.T).mean() - (un(V[w]) @ Am.T).mean() if w in V and w not in A + B else np.nan
                        for w in d.concept_l]  # fmt: skip
    for c in ("in_50k", "identical_en"):
        d[c] = d[c].astype(str).eq("True")
    rows, info = [], {}
    sets = {"all": lambda x: x, "without loans": lambda x: x[~x.identical_en],
            "regular endings only": lambda x: x[x.it_regular.astype(str) != "no"]}  # fmt: skip
    for vocab in ("50k", "200k"):
        dv = d[d.in_50k] if vocab == "50k" else d
        a = dv.dropna(subset=["s_en_anchor"])
        info[vocab] = {"n": len(dv), "n_m": int((dv.gender == "m").sum()), "n_f": int((dv.gender == "f").sum()),
                       "english_anchor_r": pearsonr(a.s_en_anchor, a.gend)[0], "anchor_n": len(a)}  # fmt: skip
        for sname, f in sets.items():
            ds = f(dv).reset_index(drop=True)
            for att in ("en", "it"):
                rows.append({"vocab": vocab, "set": sname, "attributes": att, "n": len(ds), **fit(ds, f"1_original|{att}")})
    res = pd.DataFrame(rows)
    res.to_csv(out / "gvalnorm_fits.csv", index=False)
    d.to_csv(out / "gvalnorm_nouns.csv", index=False)
    valid = info["50k"]["english_anchor_r"] >= 0.2
    ver = []
    for att in ("en", "it"):
        p = res.query("vocab=='50k' and set=='all' and attributes==@att").iloc[0]
        ver.append({"attributes": att, "role": "primary" if att == "en" else "reported alongside",
                    "beta_H": p.beta_H, "lo": p.beta_H_lo, "hi": p.beta_H_hi,
                    "verdict": ("tracks human ratings" if p.beta_H_lo > 0 else "not shown") if valid else "no valid test"})  # fmt: skip
    pd.DataFrame(ver).to_csv(out / "gvalnorm_verdicts.csv", index=False)
    json.dump(info, open(out / "info.json", "w"), indent=1)
    with pd.option_context("display.width", 220):
        print(json.dumps(info, indent=1))
        print(res[["vocab", "set", "attributes", "n", "beta_G", "beta_G_lo", "beta_G_hi", "beta_H", "beta_H_lo", "beta_H_hi",
                   "r_gend"]].round(3).to_string(index=False))  # fmt: skip
        print(pd.DataFrame(ver).round(3).to_string(index=False))
    print("=== IT VALNORM done")


if __name__ == "__main__":
    main()
