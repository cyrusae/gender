"""Does occupational intrusion track workforce gender composition? (docs/occupation-labour-prereg.md,
ADOPTED 2026-12-21). Committed before any join of intrusion with labour statistics.

Per language: I ~ R + H + S, all standardised, OLS; I = frozen per-occupation feminine-cue intrusion
(results/wordpair_persons{,_fr,_it}/per_noun.csv), R = log(rank_f / rank_m), H = fem_also_noun,
S = 100 - % women. S_BLS from data/occupation_mapping_b_v1.csv (primary); for French also S_INSEE
from data/occupation_mapping_fr_v1.csv (secondary). 10,000 bootstrap draws over occupations, seed 0.
Pooled summary: all languages with language indicators, bootstrap over English glosses (clusters).
Robustness: without parent-group shares; leave one gloss out (each with its own bootstrap);
+ Glasgow GEND of the gloss (rated subset); female-dominated (>= 60% women) mean intrusion.

    uv run --no-project --python 3.12 --with numpy,pandas python embeddings/scripts/occupation_labour.py
"""

import json
from pathlib import Path

import numpy as np
import pandas as pd
from wordpair_mechanism import glasgow

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "results/occupation_labour"
N_BOOT, SEED = 10_000, 0
FLOOR = {"bls": 25, "insee": 20}
SUF = {"es": "", "fr": "_fr", "it": "_it"}


def z(x):
    x = np.asarray(x, float)
    return (x - x.mean()) / x.std() if x.std() > 0 else x * 0


def fit(d, xs):
    X = np.column_stack([np.ones(len(d))] + [z(d[c]) for c in xs])
    return np.linalg.lstsq(X, z(d["I"]), rcond=None)[0][1:]


def boot(d, xs, clusters=None, n=N_BOOT):
    rng = np.random.default_rng(SEED)
    pt = fit(d, xs)
    if clusters is None:
        B = np.array([fit(d.iloc[rng.integers(0, len(d), len(d))], xs) for _ in range(n)])
    else:
        groups = [np.flatnonzero(d[clusters].to_numpy() == g) for g in d[clusters].unique()]
        B = np.array([fit(d.iloc[np.concatenate([groups[i] for i in rng.integers(0, len(groups), len(groups))])], xs)
                      for _ in range(n)])  # fmt: skip
    lo, hi = np.nanpercentile(B, [2.5, 97.5], axis=0)
    return {c: (b, a, h) for c, b, a, h in zip(xs, pt, lo, hi)}


def verdict(lo, hi):
    return "tracks workforce composition" if lo > 0 else "not shown"


def load(lang):
    p = pd.read_csv(ROOT / f"results/wordpair_persons{SUF[lang]}/per_noun.csv", keep_default_na=False)
    p = p[p.group == "occupation"].copy()
    p["lang"] = lang
    p["I"] = p.intrusion.astype(float)
    p["R"] = np.log(p.rank_f.astype(float) / p.rank_m.astype(float))
    p["H"] = p.fem_also_noun.astype(str).eq("True").astype(float)
    b = pd.read_csv(ROOT / "data/occupation_mapping_b_v1.csv", keep_default_na=False, dtype=str)
    b = b[b.lang == lang][["masc", "fem", "bls_row", "bls_pct_women", "share_from"]]
    p = p.merge(b, on=["masc", "fem"], how="left", validate="1:1")
    p["S_BLS"] = 100 - pd.to_numeric(p.bls_pct_women, errors="coerce")
    p["parent_share"] = p.share_from.fillna("").str.startswith("parent")
    if lang == "fr":
        f = pd.read_csv(ROOT / "data/occupation_mapping_fr_v1.csv", keep_default_na=False, dtype=str)
        p = p.merge(f[["masc", "fem", "pct_women"]], on=["masc", "fem"], how="left", validate="1:1")
        p["S_INSEE"] = 100 - pd.to_numeric(p.pct_women, errors="coerce")
    G = glasgow()
    p["GEND"] = p.en.map(lambda e: G.get(str(e).lower(), np.nan))
    return p


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    rows, verdicts, info = [], [], {}

    def add(lang, analysis, src, d, res, n):
        for term, (b, lo, hi) in res.items():
            rows.append({"lang": lang, "analysis": analysis, "source": src, "term": term, "beta": b, "lo": lo, "hi": hi, "n": n})

    data = {lang: load(lang) for lang in ("es", "fr", "it")}
    for lang, p in data.items():
        for src, col in (("bls", "S_BLS"),) + ((("insee", "S_INSEE"),) if lang == "fr" else ()):
            d = p[p[col].notna()].reset_index(drop=True).rename(columns={col: "S"})
            info[f"{lang}_{src}"] = {"occupations": len(p), "mapped": len(d), "unmapped": sorted(p[p[col].isna()].masc)}
            role = ("primary" if lang == "es" else "replication") if src == "bls" else "secondary"
            if len(d) < FLOOR[src]:
                verdicts.append({"lang": lang, "source": src, "role": role, "n": len(d), "verdict": "too few"})
                continue
            res = boot(d, ["R", "H", "S"])
            add(lang, "main", src, d, res, len(d))
            b, lo, hi = res["S"]
            # robustness: leave one gloss out (verdict must survive every drop)
            flips = []
            for g in sorted(d.en.unique()):
                rb = boot(d[d.en != g].reset_index(drop=True), ["R", "H", "S"], n=2_000)
                if verdict(*rb["S"][1:]) != verdict(lo, hi):
                    flips.append(g)
            v = verdict(lo, hi)
            verdicts.append({"lang": lang, "source": src, "role": role, "n": len(d), "beta_S": b, "lo": lo, "hi": hi,
                             "verdict": v if not flips else f"{v} (not robust: flips without {', '.join(flips)})",
                             "loo_flips": len(flips)})  # fmt: skip
            if src == "bls" and d.parent_share.any():  # fixed after the first run: the flag is BLS-only
                dd = d[~d.parent_share].reset_index(drop=True)
                add(lang, "without parent-group shares", src, dd, boot(dd, ["R", "H", "S"]), len(dd))
            dg = d[d.GEND.notna()].reset_index(drop=True)
            if len(dg) >= 15:
                add(lang, "+ Glasgow GEND (rated subset)", src, dg, boot(dg, ["R", "H", "S", "GEND"]), len(dg))
            fd = d[100 - d.S >= 60]
            if len(fd):
                rng = np.random.default_rng(SEED)
                m = [fd.I.to_numpy()[rng.integers(0, len(fd), len(fd))].mean() for _ in range(N_BOOT)]
                rows.append({"lang": lang, "analysis": "female-dominated (>= 60% women) mean intrusion", "source": src,
                             "term": "mean I", "beta": fd.I.mean(), "lo": np.percentile(m, 2.5), "hi": np.percentile(m, 97.5),
                             "n": len(fd)})  # fmt: skip
    # pooled summary (BLS), clusters = English glosses
    P = pd.concat([data[lang][data[lang].S_BLS.notna()] for lang in data], ignore_index=True).rename(columns={"S_BLS": "S"})
    P["is_fr"], P["is_it"] = (P.lang == "fr").astype(float), (P.lang == "it").astype(float)
    add("pooled", "pooled (language indicators; gloss clusters)", "bls", P, boot(P, ["R", "H", "S", "is_fr", "is_it"], clusters="en"), len(P))
    pd.DataFrame(rows).to_csv(OUT / "results.csv", index=False)
    pd.DataFrame(verdicts).to_csv(OUT / "verdicts.csv", index=False)
    json.dump(info, open(OUT / "info.json", "w"), indent=1, ensure_ascii=False)
    cols = ["masc", "fem", "en", "I", "R", "H", "S_BLS", "bls_row", "parent_share", "GEND"]
    pd.concat([data[lang].assign(lang=lang)[["lang"] + cols + (["S_INSEE"] if lang == "fr" else [])] for lang in data]).to_csv(
        OUT / "per_occupation.csv", index=False)
    with pd.option_context("display.width", 220, "display.max_colwidth", 90):
        print(pd.DataFrame(verdicts).round(3).to_string(index=False))
        r = pd.DataFrame(rows)
        print(r[r.term.isin(["S", "mean I", "GEND"])].round(3).to_string(index=False))
    print("=== LABOUR done")


if __name__ == "__main__":
    main()
