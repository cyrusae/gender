"""Candidates for the stereotype-strata probe (paper B; docs/stereotype-strata-prereg.md, DRAFT 2026-11-26).
Built before any score.

Common-gender person nouns (one form for both sexes: el/la periodista), by the same rule as the frozen
zero-point "common" set (zero_ref_lists.build: animate, person-dominant English gloss, gender "multi"
by personal gender, free variation, unmarked, not also another part of speech, gloss not sex-denoting),
except the frequency floor is Zipf >= 2 (the frozen set used >= 3). Held out: every word in the frozen
zero-point lists (epicene, common, inanimate), the crime-probe lists, Zhou et al.'s lists and the
attribute words, so no test word was seen by the exploratory common-gender check or anchors the zero
point. Kept: English gloss has a Glasgow GEND rating; noun in the first 200k MUSE words.
Strata by GEND (1 feminine - 7 masculine): female <= 3.0, neutral 3.5-4.5, male >= 5.0; others dropped.
Output data/stereo_strata_{es,fr}_candidates_v0.csv with claude_suggest_unverified and an empty pi_keep.

    uv run --no-project --python 3.12 --with pandas,nltk python embeddings/scripts/stereo_strata_build.py
"""

import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(Path(__file__).parent))
from gbleed.lexicon import _wordnet  # noqa: E402
from wordpair_mechanism import glasgow  # noqa: E402
from zero_ref_lists import SEXED, excluded, person_share  # noqa: E402
from zhou_shift import Z  # noqa: E402

OUT = ROOT / "embeddings/data"


def vocab(lang, n=200_000):
    out = set()
    with open(Z / f"data/wiki.multi.{lang}.vec.txt", encoding="utf-8", errors="ignore") as f:
        next(f)
        for i, line in enumerate(f):
            if i >= n:
                break
            out.add(line.split(" ", 1)[0])
    return out


def stratum(g):
    return "female" if g <= 3.0 else "male" if g >= 5.0 else "neutral" if 3.5 <= g <= 4.5 else ""


def main():
    wn = _wordnet()
    gl = glasgow()
    for lang in ("es", "fr"):
        d = pd.read_csv(ROOT / f"data/lexicon/{lang}_nouns.csv", low_memory=False)
        d["person_share"] = d["concept_en"].map(lambda c: person_share(wn, c))
        personish = (d["person_share"] > 0.5) | (d["person_share"].isna() & d["animacy_reason"].astype(str).str.contains("gloss"))
        reason = d["animacy_reason"].astype(str)
        held = set(excluded(lang))
        zr = pd.read_csv(OUT / f"zero_ref_{lang}_frozen_v1.csv", keep_default_na=False, dtype=str)
        held |= set(zr.lemma)
        cr = OUT / f"crime_candidates_{lang}_v0.csv"
        if cr.exists():
            held |= set(pd.read_csv(cr, keep_default_na=False, dtype=str).iloc[:, 0])
        base = (d["zipf"] >= 2) & d["marked"].isna() & d["also_pos"].isna() & ~d["lemma"].isin(held)
        gloss_ok = ~d["gloss"].astype(str).str.contains(SEXED)
        com = d[base & gloss_ok & personish & (d["gender"] == "multi") & (d["animacy"] == "animate")
                & reason.str.contains("by-personal-gender") & (d["multi_type"] == "free_variation")].copy()  # fmt: skip
        V = vocab(lang)
        com = com[com.lemma.isin(V)].copy()
        com["glasgow_gend"] = com.concept_en.astype(str).str.lower().map(gl)
        com = com[com.glasgow_gend.notna()].copy()
        com["stratum"] = com.glasgow_gend.map(stratum)
        com = com[com.stratum != ""].drop_duplicates("lemma")
        com["claude_suggest_unverified"] = ""
        com["pi_keep"] = ""
        cols = ["lemma", "concept_en", "gloss", "zipf", "glasgow_gend", "stratum", "claude_suggest_unverified", "pi_keep"]
        com.sort_values(["stratum", "glasgow_gend"])[cols].to_csv(OUT / f"stereo_strata_{lang}_candidates_v0.csv", index=False)
        print(lang, com.stratum.value_counts().to_dict(), flush=True)


if __name__ == "__main__":
    main()
