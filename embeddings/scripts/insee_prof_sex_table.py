"""French workforce shares by detailed occupation (PCS 2003, 486 postes) from the INSEE census RP2021
individual files by region zone (RP2021_indregz{a..e}.zip; the national Parquet would not download).
Employed persons only (PROF != ZZZZ), weighted by IPONDI. No person-noun data is read here.

Output: data/insee_prof_sex_2021.csv (prof, label, men_w, women_w, employed_w, pct_women)

    uv run --no-project --python 3.12 --with pandas python embeddings/scripts/insee_prof_sex_table.py
"""

import zipfile
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
D = Path("/Volumes/Lexar/gbleed/shared/labor/insee")


def main():
    parts, regions = [], set()
    for z in "abcde":
        with zipfile.ZipFile(D / f"RP2021_indregz{z}.zip") as zf:
            name = [n for n in zf.namelist() if n.endswith(".csv")][0]
            with zf.open(name) as f:
                for ch in pd.read_csv(f, sep=";", usecols=["PROF", "SEXE", "IPONDI", "REGION"], dtype=str, chunksize=2_000_000):
                    regions |= set(ch.REGION)
                    ch = ch[ch.PROF != "ZZZZ"]
                    ch["w"] = pd.to_numeric(ch.IPONDI.str.replace(",", "."))
                    parts.append(ch.groupby(["PROF", "SEXE"]).w.sum())
        print("zone", z, "done", flush=True)
    t = pd.concat(parts).groupby(level=[0, 1]).sum().unstack(fill_value=0.0)
    t.columns = [{"1": "men_w", "2": "women_w"}[c] for c in t.columns]
    v = pd.read_csv(D / "varmod_indreg_2021.csv", sep=";", dtype=str)
    lab = v[v.COD_VAR == "PROF"].set_index("COD_MOD").LIB_MOD
    t["employed_w"] = t.men_w + t.women_w
    t["pct_women"] = 100 * t.women_w / t.employed_w
    t.insert(0, "label", lab.reindex(t.index))
    t.index.name = "prof"
    t.to_csv(ROOT / "data/insee_prof_sex_2021.csv")
    print("regions", sorted(regions))
    print("codes", len(t), "| employed", round(t.employed_w.sum() / 1e6, 2), "M | women", round(100 * t.women_w.sum() / t.employed_w.sum(), 1), "%")
    print("=== INSEE TABLE done")


if __name__ == "__main__":
    main()
