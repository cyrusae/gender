"""How much do Zhou et al.'s MWEAT p-values depend on the comparison rule? (exploratory, 2026-12-26; B1/Z10)

WEAT's p-value (Caliskan et al. 2017, and Zhou et al.'s released code) counts permutations whose statistic is
strictly greater than the observed one; standard practice counts "greater than or equal" (the observed split
included), so p can never be 0. For Original and Shift Ori (released centring, SVC direction, as
`zhou_shift.py`), Spanish and French, published and corrected attribute lists: the strict p, the >= p (ties
within 1e-9 of the observed statistic count as equal), the exact-tie share, and the strict p after a random
orthogonal rotation of the space (dot products are unchanged up to rounding, as under Hybrid's alignment), to
show how far rounding alone moves the strict p. 1,000 re-partitions, random.seed(520), as the notebook.

2026-12-28 addition (exploratory, PI go; committed before running): PCONV_N sets the number of re-partitions
(default 1,000; output p_convention_n{N}.csv when N != 1000), to pin down p-values near 0.05 (Spanish corrected
Original, 0.061 at 1,000). Also a **within-pair swap** null (PCONV_PAIRED=1): each occupation's masculine and
feminine forms swap places with probability 1/2, the exchangeable unit for paired data (Phipson & Smyth's
condition); the masculine/feminine re-partition null above shuffles words across pairs. Same seed, same tie rule.

    uv run --no-project --python 3.12 --with numpy,scikit-learn,pandas python embeddings/scripts/p_convention.py
"""

import json
import os
import random
from itertools import filterfalse
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.svm import LinearSVC
from zhou_shift import WEAT_F, WEAT_M, Z, attributes, load_vec, mweat, nouns, pca_dir, shift

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "results/p_convention"
PUB_ES = (["hombre", "niño", "padre", "masculino", "abuelo", "esposo", "hijo", "tio"],
          ["niña", "femenina", "tía", "hija", "esposa", "mujer", "madre", "abuela"])  # fmt: skip


def perm(E, w2i, pairs, am, af, n=1000, seed=520):
    random.seed(seed)
    stat = mweat(E, w2i, pairs, am, af)
    tw1 = [m for m, _ in pairs]
    allw = tw1 + [f for _, f in pairs]
    vals = []
    for _ in range(n):
        c = random.sample(allw, len(tw1))
        rest = list(filterfalse(lambda x, c=c: x in c, allw))
        vals.append(mweat(E, w2i, list(zip(c, rest)), am, af))
    v = np.array(vals)
    tol = 1e-9 * max(1.0, abs(stat))
    return {"stat": stat, "p_strict": float(np.mean(v > stat)), "p_geq": float(np.mean(v >= stat - tol)),
            "p_geq_incl_observed": float((np.sum(v >= stat - tol) + 1) / (n + 1)),
            "tie_share": float(np.mean(np.abs(v - stat) <= tol))}  # fmt: skip


def perm_paired(E, w2i, pairs, am, af, n=1000, seed=520):
    rng = np.random.default_rng(seed)
    stat = mweat(E, w2i, pairs, am, af)
    vals = []
    for _ in range(n):
        sw = rng.random(len(pairs)) < 0.5
        vals.append(mweat(E, w2i, [(f, m) if k else (m, f) for (m, f), k in zip(pairs, sw)], am, af))
    v = np.array(vals)
    tol = 1e-9 * max(1.0, abs(stat))
    return {"pair_p_strict": float(np.mean(v > stat)), "pair_p_geq": float(np.mean(v >= stat - tol)),
            "pair_tie_share": float(np.mean(np.abs(v - stat) <= tol))}  # fmt: skip


N = int(os.environ.get("PCONV_N", "1000"))
PAIRED = os.environ.get("PCONV_PAIRED") == "1"


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    rows = []
    rng = np.random.default_rng(0)
    Q, _ = np.linalg.qr(rng.standard_normal((300, 300)))
    for lang in ("es", "fr"):
        E, w2i = load_vec(Z / f"data/wiki.multi.{lang}.vec.txt")
        occ = [line.rstrip("\n").split("\t") for line in open(Z / f"{lang.upper()}_occupation_words_with_EN_translations")]
        pairs = [(m, f) for f, m, _ in occ]
        defs = json.load(open(Z / f"{lang.upper()}_definitional_pairs.json"))
        lists = {"published": PUB_ES if lang == "es" else ([b for _, b in defs], [a for a, _ in defs]),
                 "corrected": (WEAT_M, WEAT_F) if lang == "es" else attributes("fr", defs)}  # fmt: skip
        d_pca = pca_dir(defs, E, w2i)
        m_n, f_n = nouns(f"masculine_nouns_{lang}", w2i), nouns(f"feminine_nouns_{lang}", w2i)
        gp = list(zip(f_n, m_n))[:3000]
        g = LinearSVC().fit(np.array([E[w2i[w]] for p in gp for w in p]), np.tile([1, 2], len(gp))).coef_.reshape(-1)
        ds = d_pca - (d_pca @ g) * g / (g @ g)
        S = shift(E, w2i, pairs, ds)
        for lname, (am, af) in lists.items():
            for space, M in (("original", E), ("shift_ori", S), ("shift_ori, rotated", S @ Q)):
                row = {"lang": lang, "attributes": lname, "space": space, "n": N, **perm(M, w2i, pairs, am, af, n=N)}
                if PAIRED:
                    row.update(perm_paired(M, w2i, pairs, am, af, n=N))
                rows.append(row)
                print(rows[-1], flush=True)
    name = "p_convention.csv" if N == 1000 and not PAIRED else f"p_convention_n{N}{'_paired' if PAIRED else ''}.csv"
    pd.DataFrame(rows).to_csv(OUT / name, index=False)
    print("=== PCONV done")


if __name__ == "__main__":
    main()
