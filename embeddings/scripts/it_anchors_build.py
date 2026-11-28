"""Italian anchor candidates for paper B's Italian arm (docs/persons-it-prereg.md, DRAFT 2026-11-28).
Built by rule before any score, for PI review (pi_keep). Same rules as the Spanish/French lists
(zero_ref_lists.build for epicene and common; c1_nouns.py + 0.25-Zipf frequency matching for
inanimate), except the exclusion set: Italian has no Zhou et al. lists, so every anchor excludes our own
Italian lists instead (PI, 2026-11-28): the person-noun candidates (all groups, both forms), the cue
candidates, and the attribute words (both proposed sets: the 7 + 7 translation of the corrected Spanish
list, plus maschio/femmina).
  epicene   one grammatical gender, used for anyone (la persona, la vittima)
  common    one form for both sexes (il/la giornalista)
  inanimate single gender, inanimate, lemma, no other part of speech, frequency-matched m vs f
Output data/zero_ref_candidates_it_v0.csv (sets epicene / common / inanimate), with pi_keep empty.

    uv run python embeddings/scripts/it_anchors_build.py
"""

import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(Path(__file__).parent))
from gbleed.lexicon import _wordnet  # noqa: E402
from zero_ref_lists import SEXED, person_share  # noqa: E402

D = ROOT / "embeddings/data"
MUSE = Path("/Volumes/Lexar/gbleed/shared/embeddings/muse/wiki.multi.it.vec")
ATTR_IT = {"uomo", "ragazzo", "padre", "nonno", "marito", "figlio", "zio", "maschio",
           "donna", "ragazza", "madre", "nonna", "moglie", "figlia", "zia", "femmina"}  # fmt: skip


def ranks(n=200_000):
    r = {}
    with open(MUSE, encoding="utf-8", errors="ignore") as f:
        next(f)
        for i, line in enumerate(f):
            if i >= n:
                break
            r.setdefault(line.split(" ", 1)[0], i)
    return r


def main():
    rank = ranks()
    p = pd.read_csv(D / "wp_persons_it_candidates_v0.csv", keep_default_na=False, dtype=str)
    c = pd.read_csv(D / "wp_cues_it_candidates_v0.csv", keep_default_na=False, dtype=str)
    excl = set(p.masc) | set(p.fem) | set(p.masc_pl) | set(p.fem_pl) | set(c.masc) | set(c.fem) | ATTR_IT
    d = pd.read_csv(ROOT / "data/lexicon/it_nouns.csv", low_memory=False)
    wn = _wordnet()
    d["person_share"] = d["concept_en"].map(lambda x: person_share(wn, x))
    personish = (d.person_share > 0.5) | (d.person_share.isna() & d.animacy_reason.astype(str).str.contains("gloss"))
    reason = d.animacy_reason.astype(str)
    base = (d.zipf >= 3) & d.marked.isna() & d.also_pos.isna() & ~d.lemma.isin(excl)
    gloss_ok = ~d.gloss.astype(str).str.contains(SEXED)
    epi = d[base & gloss_ok & personish & d.gender.isin(["m", "f"]) & (d.animacy == "animate")
            & ~reason.str.contains("animal") & (reason.str.contains("noun.person")
            | reason.str.contains("gloss|people-category"))
            & ~reason.str.contains("counterpart|personal-gender")].assign(set="epicene")  # fmt: skip
    com = d[base & gloss_ok & personish & (d.gender == "multi") & (d.animacy == "animate")
            & reason.str.contains("by-personal-gender") & (d.multi_type == "free_variation")].assign(set="common")  # fmt: skip
    ina = d[d.gender.isin(["m", "f"]) & (d.animacy == "inanimate") & d.multi_type.isna() & d.also_form.isna()
            & d.also_pos.isna() & d.lemma.isin(rank) & ~d.lemma.isin(excl)].copy()  # fmt: skip
    ina = ina[ina.lemma.map(rank) < 50_000].drop_duplicates("lemma")
    rng = np.random.default_rng(0)
    ina["bin"] = (ina.zipf / 0.25).round()
    keep = []
    for _, g in ina.groupby("bin"):
        k = min((g.gender == "m").sum(), (g.gender == "f").sum())
        for sex in "mf":
            sub = g[g.gender == sex]
            keep += list(sub.iloc[rng.permutation(len(sub))[:k]].index)
    ina = ina.loc[keep].assign(set="inanimate")
    for x in (epi, com):
        x["in_200k"] = x.lemma.isin(rank)
        x["pi_keep"] = ""
    cols = ["set", "lemma", "gender", "concept_en", "gloss", "zipf", "animacy_reason", "person_share", "in_200k", "pi_keep"]
    out = pd.concat([epi.sort_values("zipf", ascending=False).reindex(columns=cols),
                     com.sort_values("zipf", ascending=False).reindex(columns=cols), ina.reindex(columns=cols)])  # fmt: skip
    out.to_csv(D / "zero_ref_candidates_it_v0.csv", index=False)
    print(out.groupby(["set", "gender"]).size().to_dict())


if __name__ == "__main__":
    main()
