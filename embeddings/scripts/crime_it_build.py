"""Italian crime-noun candidates for the Italian arm of paper B (docs/persons-it-prereg.md, analysis 8;
same design as docs/crime-noun-probe-prereg.md). Built by rule before any score, for PI review.

Spanish/French were built by the same criteria (no builder script was committed then); this script
writes them down: Italian lexicon nouns, animate, unmarked (no register tag; another part of speech is allowed and shown in
`also_pos`, as in the Spanish list, where criminal is also an adjective), Zipf >= 2.5, in the first 200k MUSE Italian words, whose English gloss names a criminal role
(CRIME regex below). `kind`:
  common     one form for both sexes (il/la delinquente)            -> crime set
  epicene_m/f one grammatical gender, no counterpart               -> crime set
  pair_m/f   has a separate gendered counterpart (assassino/assassina) -> not analysed (as Spanish/French)
  act        inanimate noun naming the crime itself (-cidio)        -> act set (sensitivity)
Act candidates are those whose gloss is a "-cide" killing word.
Output data/crime_candidates_it_v0.csv with claude_suggest_unverified and pi_keep empty.

    uv run --no-project --python 3.12 --with pandas python embeddings/scripts/crime_it_build.py
"""

import re
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
MUSE = Path("/Volumes/Lexar/gbleed/shared/embeddings/muse/wiki.multi.it.vec")
CRIME = re.compile(
    r"\b(criminals?|terrorists?|delinquents?|thie(f|ves)|murderers?|killers?|pirates?|accomplices?|smugglers?|"
    r"traffickers?|gangsters?|bandits?|outlaws?|robbers?|raiders?|kidnappers?|rapists?|swindlers?|conm[ae]n|"
    r"fraudsters?|hitm[ae]n|assassins?|recidivists?|fugitives?|poachers?|vandals?|perpetrators?|convicts?|"
    r"offenders?|felons?|burglars?|pickpockets?|mobsters?|mafios[oi]|racketeers?|extortionists?|forgers?|"
    r"counterfeiters?|arsonists?|drug dealers?|pimps?|brigands?|criminal)\b|cide\b", re.IGNORECASE)
CIDE = re.compile(r"\w+cide\b", re.IGNORECASE)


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
    d = pd.read_csv(ROOT / "data/lexicon/it_nouns.csv", low_memory=False)
    g = d.gloss.astype(str) + " " + d.concept_en.astype(str)
    base = (d.zipf >= 2.5) & d.marked.isna() & d.lemma.isin(rank) & g.str.contains(CRIME)
    out = []
    for _, r in d[base].iterrows():
        rs = str(r.animacy_reason)
        if r.animacy == "animate":
            if r.gender == "multi":
                kind = "common"
            elif "counterpart" in rs or "personal-gender" in rs:
                kind = f"pair_{r.gender}"
            else:
                kind = f"epicene_{r.gender}"
        elif r.animacy == "inanimate" and CIDE.search(str(r.concept_en)):
            kind = "act"
        else:
            continue
        out.append({"kind": kind, "lemma": r.lemma, "gender": r.gender, "concept_en": r.concept_en, "gloss": r.gloss,
                    "zipf": r.zipf, "also_pos": "" if pd.isna(r.also_pos) else r.also_pos, "muse_rank": rank[r.lemma], "in_50k": rank[r.lemma] < 50_000,
                    "identical_en": r.lemma.lower() == str(r.concept_en).lower(),
                    "claude_suggest_unverified": "", "pi_keep": ""})  # fmt: skip
    o = pd.DataFrame(out).sort_values(["kind", "muse_rank"])
    o.to_csv(ROOT / "embeddings/data/crime_candidates_it_v0.csv", index=False)
    print(o.kind.value_counts().to_dict())
    for k in ("common", "epicene_m", "epicene_f", "act", "pair_m", "pair_f"):
        s = o[o.kind == k]
        if len(s):
            print(k, ", ".join(f"{a}({b})" for a, b in zip(s.lemma, s.concept_en)))


if __name__ == "__main__":
    main()
