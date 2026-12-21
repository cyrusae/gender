"""Italian inanimate test nouns for paper C (docs/paperC-plan-2026-12.md), by the C1 rule
(`c1_nouns.py`, docs/c1-prereg.md), before any score. Candidates (v0) for flag-only PI review.

Rule as C1: Italian Wiktionary lexicon nouns with a single gender (m/f), animacy inanimate, no
multi_type, no also_form, no also_pos, unmarked (no register tag), in the first 200,000 MUSE
wiki.multi.it words. Italian has no Zhou et al. lists; instead excluded: the Italian attribute words
and every word of the frozen Italian person anchors (epicene, common-gender), person-noun, stereotype and
crime lists. The Italian *inanimate* anchors are not excluded: they were drawn (frequency-matched, 2,202 +
2,202) from this same pool and excluding them would leave 70 masculine nouns in the first 50k. So the
symmetry analysis's inanimate-anchor robustness check must drop test nouns from the anchor set (flag
`in_inanimate_anchor`). `in_50k` marks the primary set.

Flags for review, primary (50k) set only (claude_suggest_unverified; PI reviews flagged rows only, blank
pi_keep = keep):
  identical_en   spelled like its English gloss (loan or cognate): recorded, not flagged; kept and
                 dropped in a sensitivity check, the anchors' rule (416 in the primary set)
  wordnet_any    the gloss has a person or animal WordNet sense somewhere (recorded, not flagged: too
                 loose, e.g. "star", and Spanish/French C1 had no such check)
  short          one or two letters

    uv run --no-project --python 3.12 --with pandas,nltk python embeddings/scripts/it_inanimates_build.py
"""

import hashlib
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(Path(__file__).parent))
from gbleed.lexicon import _wordnet  # noqa: E402
from zhou_shift import IT_F, IT_M, Z  # noqa: E402

D = ROOT / "embeddings/data"
OUT = D / "inanimates_it_candidates_v0.csv"


def main():
    rank = {}
    with open(Z / "data/wiki.multi.it.vec.txt", encoding="utf-8", errors="ignore") as f:
        next(f)
        for i, line in enumerate(f):
            if i >= 200_000:
                break
            rank.setdefault(line.split(" ", 1)[0], i)
    excl = set(IT_M) | set(IT_F)
    for name, cols in (("zero_ref_it_frozen_v1.csv", ["lemma"]), ("wp_persons_it_frozen_v1.csv", ["masc", "fem"]),
                       ("stereo_misersky_it_frozen_v1.csv", ["lemma"]), ("crime_it_frozen_v1.csv", ["lemma"])):  # fmt: skip
        t = pd.read_csv(D / name, keep_default_na=False, dtype=str)
        if name.startswith("zero_ref"):
            anchors_inan = set(t[t.set == "inanimate"].lemma)
            t = t[t.set != "inanimate"]
        excl |= {w for c in cols for w in t[c]}
    lx = pd.read_csv(ROOT / "data/lexicon/it_nouns.csv", keep_default_na=False, dtype=str)
    k = lx[lx.gender.isin(["m", "f"]) & lx.animacy.eq("inanimate") & lx.multi_type.eq("") & lx.also_form.eq("")
           & lx.also_pos.eq("") & lx.marked.eq("") & lx.lemma.isin(rank) & ~lx.lemma.isin(excl)].copy()  # fmt: skip
    k["muse_rank"] = k.lemma.map(rank)
    k["in_50k"] = k.muse_rank < 50_000
    k["in_inanimate_anchor"] = k.lemma.isin(anchors_inan)
    wn = _wordnet()
    lex = {"noun.person", "noun.animal"}

    def any_animate(g):
        return any(s.lexname() in lex for s in wn.synsets(str(g).replace(" ", "_"), pos="n"))

    k["identical_en"] = k.lemma.str.lower() == k.concept_en.str.lower()
    k["wordnet_any"] = k.concept_en.map(any_animate)
    k["short"] = k.lemma.str.len() <= 2
    flag = []
    for _, r in k.iterrows():
        f = [n for n in ("short",) if r[n]] if r.in_50k else []
        flag.append("check: " + ", ".join(f) if f else "")
    k["claude_suggest_unverified"] = flag
    k["pi_keep"] = ""
    cols = ["lemma", "gender", "it_ending", "it_regular", "concept_en", "gloss", "zipf", "muse_rank", "in_50k",
            "in_inanimate_anchor", "identical_en", "wordnet_any", "short", "claude_suggest_unverified", "pi_keep"]  # fmt: skip
    k = k[cols].sort_values("muse_rank")
    k.to_csv(OUT, index=False)
    p = k[k.in_50k]
    print(len(k), "nouns (200k);", len(p), "in 50k:", (p.gender == "m").sum(), "m /", (p.gender == "f").sum(), "f;",
          "flagged in 50k:", (p.claude_suggest_unverified != "").sum())  # fmt: skip
    print("sha256", hashlib.sha256(OUT.read_bytes()).hexdigest())


if __name__ == "__main__":
    main()
