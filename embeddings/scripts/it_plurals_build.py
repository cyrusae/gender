"""Plural forms for the Italian arm's plurals study (docs/persons-it-prereg.md analysis 4; rules of
docs/wordpair-plurals-prereg.md). Built by rule from the frozen Italian lists before any score.

- Cues: data/wp_cues_it_frozen_v1.csv, plural forms from the Italian dump exactly as
  wp_plural_cues_build.py does for Spanish/French -> data/wp_plural_cues_it_v0.csv (same columns).
- Occupations: Italian has no Zhou list, so the occupation set is the rule-built occupation group of
  data/wp_persons_it_frozen_v1.csv (masc_pl/fem_pl from that builder) with the English gloss's plural
  -> data/wp_plural_occ_it_v0.csv (lang, masc, fem, en, masc_pl, fem_pl, en_pl, en_pl_in_200k).

    uv run --no-project --python 3.12 --with pandas python embeddings/scripts/it_plurals_build.py
"""

from pathlib import Path

import pandas as pd
from wp_plural_cues_build import DUMP, forms, vocab

ROOT = Path(__file__).resolve().parents[1]
DUMP["it"] = "Italian"


def main():
    c = pd.read_csv(ROOT / "data/wp_cues_it_frozen_v1.csv", keep_default_na=False, dtype=str)
    F = forms("it", set(c.masc) | set(c.fem), "adj")
    V = vocab("it")
    rows = []
    for _, r in c.iterrows():
        fm, ff = F.get(r.masc, {}), F.get(r.fem, {})
        if r.type == "gendered":
            mp = fm.get(("masculine", "plural")) or fm.get(("plural",), "")
            fp = fm.get(("feminine", "plural")) or ff.get(("plural",), "")
        else:
            mp = fp = fm.get(("plural",)) or fm.get(("feminine", "masculine", "plural"), "")
        rows.append({"lang": "it", "type": r.type, "en": r.en, "masc": r.masc, "fem": r.fem,
                     "masc_pl": mp, "fem_pl": fp, "pl_in_200k": bool(mp) and mp in V and fp in V})  # fmt: skip
    P = pd.DataFrame(rows)
    P.to_csv(ROOT / "data/wp_plural_cues_it_v0.csv", index=False)
    p = pd.read_csv(ROOT / "data/wp_persons_it_frozen_v1.csv", keep_default_na=False, dtype=str)
    o = p[p.group == "occupation"][["lang", "masc", "fem", "en", "masc_pl", "fem_pl"]].copy()
    FE, VE = forms("en", set(o.en), "noun"), vocab("en")
    o["en_pl"] = [FE.get(e, {}).get(("plural",), "") for e in o.en]
    o["en_pl_in_200k"] = [bool(x) and x in VE for x in o.en_pl]
    o.to_csv(ROOT / "data/wp_plural_occ_it_v0.csv", index=False)
    print(P.groupby("type").agg(n=("en", "size"), in_200k=("pl_in_200k", "sum")).to_string())
    print("occupations", len(o), "| en plural in 200k", int(o.en_pl_in_200k.sum()),
          "| all four Italian forms present", int(((o.masc_pl != "") & (o.fem_pl != "")).sum()))  # fmt: skip


if __name__ == "__main__":
    main()
