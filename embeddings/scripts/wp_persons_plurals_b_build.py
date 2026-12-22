"""Plural forms for ALL person-list nouns (person, occupation, identity groups; ES/FR/IT), for the
person-noun extension of the plurals study (paper B; addendum to docs/wordpair-plurals-prereg.md,
DRAFT). Built by rule before any score; nothing is scored here.

- Spanish masc_pl/fem_pl: data/wp_persons_es_plurals_v0.csv (generic-masculine study rule, accepted
  by the PI). French/Italian: the masc_pl/fem_pl columns already in the frozen lists (same rule).
- If the feminine plural equals the masculine plural (ES jefe, secretario: a tag-lookup slip in the
  generic-masculine builder), the feminine headword's own ["plural"] form is used.
- English plural of the gloss: English Wiktionary noun entry, form tagged exactly ["plural"] (the
  rule of data/wp_plural_occ_en_v0.csv / it_plurals_build.py); if the lowercase entry has none, the
  capitalised entry's plural, lowercased (demonyms: African -> africans; MUSE English is lowercase).
- Usable = all four target forms + English plural present, the two plurals distinct, all in the
  first 200k MUSE words. Nothing is hand-fixed; unusable rows are kept with a reason.

Output: data/wp_persons_plurals_b_v0.csv

    uv run --no-project --python 3.12 --with pandas python embeddings/scripts/wp_persons_plurals_b_build.py
"""

from pathlib import Path

import pandas as pd
from wp_plural_cues_build import DUMP, forms, vocab

ROOT = Path(__file__).resolve().parents[1]
DUMP["it"] = "Italian"
COLS = ["lang", "masc", "fem", "en", "group", "masc_pl", "fem_pl"]


def load():
    es = pd.read_csv(ROOT / "data/wp_persons_es_frozen_v1.csv", keep_default_na=False, dtype=str)
    esp = pd.read_csv(ROOT / "data/wp_persons_es_plurals_v0.csv", keep_default_na=False, dtype=str)
    es = es.merge(esp[["masc", "fem", "masc_pl", "fem_pl"]], on=["masc", "fem"], how="left", validate="1:1")
    es["lang"] = "es"
    out = [es[COLS]]
    for lang in ("fr", "it"):
        out.append(pd.read_csv(ROOT / f"data/wp_persons_{lang}_frozen_v1.csv", keep_default_na=False, dtype=str)[COLS])
    return pd.concat(out, ignore_index=True).fillna("")


def reason(r, V, VE):
    if not r.masc_pl or not r.fem_pl:
        return "no target plural in Wiktionary"
    if r.masc_pl == r.fem_pl:
        return "plurals identical"
    if not r.en_pl:
        return "no English plural in Wiktionary"
    miss = [w for w, ok in ((r.masc, r.masc in V), (r.fem, r.fem in V), (r.masc_pl, r.masc_pl in V),
                            (r.fem_pl, r.fem_pl in V)) if not ok]  # fmt: skip
    if miss:
        return "outside 200k: " + " ".join(miss)
    if r.en_pl not in VE:
        return "English plural outside 200k"
    return ""


def main():
    d = load()
    # Feminine plural equal to the masculine plural (ES jefe, secretario: the generic-masculine
    # builder's tag lookup) -> the feminine headword's own ["plural"] form, as for FR/IT.
    same = d.masc_pl == d.fem_pl
    FF = {lang: forms(lang, set(d[(d.lang == lang) & same].fem), "noun") for lang in ("es", "fr", "it")}
    d.loc[same, "fem_pl"] = [FF[r.lang].get(r.fem, {}).get(("plural",), r.fem_pl) for r in d[same].itertuples()]
    # English: demonyms etc. are capitalised in Wiktionary (African -> Africans); glosses and the
    # MUSE English vocabulary are lowercase, so fall back to the capitalised entry, lowercased.
    FE, VE = forms("en", set(d.en) | {e.capitalize() for e in d.en}, "noun"), vocab("en")
    d["en_pl"] = [(FE.get(e, {}).get(("plural",)) or FE.get(e.capitalize(), {}).get(("plural",), "")).lower() for e in d.en]
    V = {lang: vocab(lang) for lang in ("es", "fr", "it")}
    d["drop_reason"] = [reason(r, V[r.lang], VE) for r in d.itertuples()]
    d["usable"] = d.drop_reason == ""
    d.to_csv(ROOT / "data/wp_persons_plurals_b_v0.csv", index=False)
    t = d.groupby(["lang", "group"]).usable.agg(usable="sum", total="size")
    print(t.to_string())
    print(d[~d.usable].drop_reason.str.replace(r":.*", "", regex=True).value_counts().to_string())


if __name__ == "__main__":
    main()
