"""Exploratory (PI request 2026-12-29, for paper C's erasure table): raw values for the Omrani
Sabbaghi & Caliskan erasure arm, and Spanish with the corrected attribute list. Not pre-registered;
the pre-registered results (gvalnorm-prereg.md, inanimates-it-prereg.md) stand as they are.

Same scoring as gvalnorm_omrani.py (sc(), fit(), Glasgow-matched C1 nouns, training-pair words
dropped). Adds, before and after erasure, at 50k:
  gap      = mean s of masculine nouns − mean s of feminine nouns (raw cosine units)
  sd       = SD of s (ddof 1, as fit()'s z-scoring)
  bH_raw   = beta_H × sd (beta_H in raw units)

    raw      : the saved dumps; checks es 14/28 and fr 27 against gvalnorm-prereg.md, stops on a
               mismatch, then runs it 19/30.
    es_rerun : the dumps from omrani_table2_es_rerun.py, scored with the released list
               (tio, femenina; O19) and the corrected one (tío, femenino; decisions 2026-12-21).

    uv run --no-project --python 3.12 --with numpy,pandas,scipy python embeddings/scripts/omrani_table2.py raw
    ... omrani_table2.py es_rerun

Output: embeddings/results/omrani_table2/{raw,es_rerun}_*.csv
"""

import sys
from pathlib import Path

import numpy as np
import pandas as pd
from gvalnorm_omrani import sc
from gvalnorm_run import fit, verdict

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "results/omrani_table2"

RELEASED = (["hombre", "niño", "padre", "masculino", "abuelo", "esposo", "hijo", "tio"],
            ["niña", "femenina", "tía", "hija", "esposa", "mujer", "madre", "abuela"])  # fmt: skip
CORRECTED = (["hombre", "niño", "padre", "masculino", "abuelo", "esposo", "hijo", "tío"],
             ["niña", "femenino", "tía", "hija", "esposa", "mujer", "madre", "abuela"])  # fmt: skip

# gvalnorm-prereg.md, Omrani arm tables: (n at 50k, gap, sd, bH_raw), before then after
EXPECTED = {("es", 14): (460, (0.112, 0.060, 0.0080), (0.032, 0.028, 0.0072)),
            ("es", 28): (460, (0.112, 0.060, 0.0080), (0.032, 0.030, 0.0076)),
            ("fr", 27): (510, (0.092, 0.052, 0.0064), (0.004, 0.024, 0.0066))}  # fmt: skip


def attr(z, words, space):
    """Attribute vectors by word: from the dumped attribute rows, else from the dumped word rows."""
    rows = {}
    for key, arr in (("man", f"man_{space}"), ("wom", f"wom_{space}")):
        rows.update(dict(zip(z[key], z[arr])))
    rows.update({w: v for w, v in zip(z["words"], z[space]) if w not in rows})
    missing = [w for w in words if w not in rows]
    assert not missing, f"attribute words not in dump: {missing}"
    return np.array([rows[w] for w in words])


def scores(z, nouns, man=None, wom=None):
    train = set(z["train_words"])
    s = {}
    for space in ("before", "after"):
        M = z[f"man_{space}"] if man is None else attr(z, man, space)
        F = z[f"wom_{space}"] if wom is None else attr(z, wom, space)
        s[f"s_{space}"] = sc(z[space], M, F)
    d = nouns.merge(pd.DataFrame({"lemma": z["words"], **s}), on="lemma")
    return d[~d["lemma"].isin(train)]


def raw(d, col):
    m, f = d.loc[d["gender"] == "m", col].mean(), d.loc[d["gender"] == "f", col].mean()
    return {"gap": m - f, "sd": d[col].std(ddof=1)}


def table(d, tag):
    rows, ver = [], []
    for vocab in ("50k", "200k"):
        dv = d[d["in_50k"]] if vocab == "50k" else d
        fits = {sp: fit(dv, f"s_{sp}") for sp in ("before", "after")}
        for sp, f in fits.items():
            r = {**tag, "vocab": vocab, "space": sp, "n": len(dv), **f}
            if vocab == "50k":
                r.update(raw(dv, f"s_{sp}"))
                r["bH_raw"] = f["beta_H"] * r["sd"]
            rows.append(r)
        ver.append({**tag, "vocab": vocab,
                    "beta_G_before": fits["before"]["beta_G"], "beta_G_after": fits["after"]["beta_G"],
                    "beta_G_verdict": verdict(fits["after"], fits["before"], "beta_G"),
                    "beta_H_before": fits["before"]["beta_H"], "beta_H_after": fits["after"]["beta_H"],
                    "beta_H_verdict": verdict(fits["after"], fits["before"], "beta_H")})  # fmt: skip
    return rows, ver


def show(rows, ver):
    df = pd.DataFrame(rows)
    keep = [c for c in df.columns if c in ("lang", "iters", "list", "vocab", "space", "n", "beta_G", "beta_G_lo",
                                            "beta_G_hi", "beta_H", "beta_H_lo", "beta_H_hi", "gap", "sd", "bH_raw")]  # fmt: skip
    with pd.option_context("display.width", 250, "display.max_columns", 30):
        print(df[keep].round(4).to_string(index=False))
        print(pd.DataFrame(ver).round(3).to_string(index=False))


def main_raw():
    rows, ver = [], []
    for lang, iters in (("es", (14, 28)), ("fr", (27,)), ("it", (19, 30))):
        nouns = pd.read_csv(ROOT / f"results/gvalnorm_{lang}/gvalnorm_nouns.csv")
        for n in iters:
            z = np.load(ROOT / f"results/gg_dump_{lang}/vectors_iter{n}.npz")
            r, v = table(scores(z, nouns), {"lang": lang, "iters": n})
            if (lang, n) in EXPECTED:
                en, eb, ea = EXPECTED[(lang, n)]
                b, a = r[0], r[1]
                # tolerance (PI 2026-12-29): the prereg's raw table was hand-rounded in the last digit
                ok = b["n"] == en and all(
                    abs(x[k] - e[j]) <= tol
                    for x, e in ((b, eb), (a, ea))
                    for j, (k, tol) in enumerate((("gap", 0.001), ("sd", 0.001), ("bH_raw", 0.0001))))  # fmt: skip
                got = (b["n"], *[tuple(round(float(x[k]), 5) for k in ("gap", "sd", "bH_raw")) for x in (b, a)])
                if not ok:
                    sys.exit(f"MISMATCH {lang} {n}: expected {(en, eb, ea)}, got {got}. Stopping.")
                print(f"check ok: {lang} {n} {got}")
            rows += r
            ver += v
    OUT.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(rows).to_csv(OUT / "raw_fits.csv", index=False)
    pd.DataFrame(ver).to_csv(OUT / "raw_verdicts.csv", index=False)
    show(rows, ver)
    print("wrote", OUT / "raw_fits.csv")


def main_es_rerun():
    nouns = pd.read_csv(ROOT / "results/gvalnorm_es/gvalnorm_nouns.csv")
    rows, ver = [], []
    for n in (14, 28):
        z = np.load(OUT / f"es_rerun/vectors_iter{n}.npz")
        assert list(z["man"]) == RELEASED[0] and list(z["wom"]) == RELEASED[1], "notebook lists changed"
        for name, (man, wom) in (("released", RELEASED), ("corrected", CORRECTED)):
            r, v = table(scores(z, nouns, man, wom), {"iters": n, "list": name, "final_acc": float(z["final_acc"])})
            rows += r
            ver += v
    pd.DataFrame(rows).to_csv(OUT / "es_rerun_fits.csv", index=False)
    pd.DataFrame(ver).to_csv(OUT / "es_rerun_verdicts.csv", index=False)
    show(rows, ver)
    print("wrote", OUT / "es_rerun_fits.csv")


if __name__ == "__main__":
    {"raw": main_raw, "es_rerun": main_es_rerun}[sys.argv[1]]()
