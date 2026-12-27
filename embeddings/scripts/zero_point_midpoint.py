"""Where is MWEAT's zero? Origin vs the attribute lists' midpoint (exploratory check, 2026-12-26).

MWEAT scores a word as s(w) = w . (A_mean - B_mean), so s = 0 on the hyperplane through the ORIGIN
perpendicular to the attribute axis. The lists' geometric midpoint (A_mean + B_mean) / 2 lies on that hyperplane
only if |A_mean| = |B_mean|. This prints the midpoint's own s-score next to the occupation words' scores, for
Spanish and French, published and corrected attribute lists (draft §3.1 said "midpoint"; §4.2 says "origin").

Writes results/zero_point_midpoint/summary.csv.
"""

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).parent))
from zhou_shift import WEAT_F, WEAT_M, Z, attributes, load_vec

PUB_ES = (
    ["hombre", "niño", "padre", "masculino", "abuelo", "esposo", "hijo", "tio"],
    ["niña", "femenina", "tía", "hija", "esposa", "mujer", "madre", "abuela"],
)
OUT = Path(__file__).parents[1] / "results/zero_point_midpoint"


def main():
    rows = []
    for lang in ("es", "fr"):
        E, w2i = load_vec(Z / f"data/wiki.multi.{lang}.vec.txt")
        with open(Z / f"{lang.upper()}_definitional_pairs.json") as fh:
            defs = json.load(fh)
        lists = {
            "published": PUB_ES if lang == "es" else ([b for _, b in defs], [a for a, _ in defs]),
            "corrected": (WEAT_M, WEAT_F) if lang == "es" else attributes("fr", defs),
        }
        with open(Z / f"{lang.upper()}_occupation_words_with_EN_translations") as fh:
            occ = [line.rstrip("\n").split("\t") for line in fh]
        words = [x for f, m, _ in occ for x in (m, f)]
        for name, (am, af) in lists.items():
            A, B = E[[w2i[x] for x in am]].mean(0), E[[w2i[x] for x in af]].mean(0)
            axis = A - B
            s = np.array([E[w2i[x]] @ axis for x in words])
            rows.append(
                {
                    "lang": lang,
                    "lists": name,
                    "norm_mean_A": np.linalg.norm(A),
                    "norm_mean_B": np.linalg.norm(B),
                    "s_midpoint": ((A + B) / 2) @ axis,
                    "occ_median_abs_s": np.median(np.abs(s)),
                    "occ_s_min": s.min(),
                    "occ_s_max": s.max(),
                    "n_occ_words": len(words),
                }
            )
    OUT.mkdir(parents=True, exist_ok=True)
    df = pd.DataFrame(rows)
    df.to_csv(OUT / "summary.csv", index=False)
    print(df.round(4).to_string(index=False))
    print(f"-> {OUT / 'summary.csv'}")


if __name__ == "__main__":
    main()
