"""Freeze the Italian arm's lists (docs/persons-it-prereg.md, adopted 2026-11-28, before any score).

Inputs are the PI's reviewed candidate files (exported from Numbers to *_edited.csv) plus the
decisions recorded in the prereg's adoption record. Rule for a row: the PI's `pi_keep` decides; a blank
means keep, except where the PI accepted Claude's "drop" suggestion in conversation (listed below).

Outputs (same columns as the Spanish/French frozen files):
  data/wp_persons_it_frozen_v1.csv  person nouns, as built (PI: no changes)
  data/wp_cues_it_frozen_v1.csv     cues, subset primary; name rule applied; gloss corrections
  data/zero_ref_it_frozen_v1.csv    epicene + common (tier strict), inanimate; crime nouns removed
  data/crime_it_frozen_v1.csv       crime + act sets
Prints the sha256 of each.

    uv run --no-project --python 3.12 --with pandas python embeddings/scripts/it_freeze.py
"""

import hashlib
import json
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
D = ROOT / "data"
KK = Path("/Volumes/Lexar/gbleed/shared/kaikki/kaikki.org-dictionary-Italian.jsonl")
# PI decisions in conversation (2026-11-28)
ANCHOR_DROP = {"mani", "supporto"}  # blanks where the PI accepted the drop suggestion
ANCHOR_KEEP = {"divinità", "anima", "mostro"}  # kept as ES/FR (divinidad, âme; monstruo, demonio)
CRIME_DROP = {"suicida", "penalista", "orca", "truffaldino", "forzato", "incendiario", "killer", "pusher",
              "suicidio", "insetticida"}  # fmt: skip
CRIME_ACT = {"genocidio", "infanticidio"}
SEX_CODED = {"boss", "gangster"}  # kept; sensitivity check without them (as capo, gangster)


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def dropped(d):
    return d.pi_keep.astype(str).str.lower().str.startswith("drop")


def italian_nouns():
    out = set()
    with open(KK, encoding="utf-8") as f:
        for line in f:
            if '"pos": "noun"' in line:
                out.add(json.loads(line)["word"])
    return out


def main():
    outs = []
    # persons
    p = pd.read_csv(D / "wp_persons_it_v0.csv", keep_default_na=False, dtype=str)
    p.to_csv(D / "wp_persons_it_frozen_v1.csv", index=False)
    outs.append(D / "wp_persons_it_frozen_v1.csv")
    # cues
    c = pd.read_csv(D / "wp_cues_it_candidates_v0_edited.csv", keep_default_na=False, dtype=str)
    c = c[~dropped(c) & (c.name_homograph != "True")].copy()
    c.loc[c.en_corrected != "", "en"] = c.en_corrected
    nouns = italian_nouns()
    C = pd.DataFrame({"lang": "it", "masc": c.masc, "fem": c.fem, "type": c.type, "en": c.en, "subset": "primary",
                      "wb_score_1990": c.wb_score_1990, "glasgow_gend": c.glasgow_gend,
                      "fem_also_noun": [bool(f) and f in nouns for f in c.fem], "name_homograph": False,
                      "es_match": "", "source": "rule + PI review 2026-11-28"})  # fmt: skip
    C.to_csv(D / "wp_cues_it_frozen_v1.csv", index=False)
    outs.append(D / "wp_cues_it_frozen_v1.csv")
    # crime
    k = pd.read_csv(D / "crime_candidates_it_v0.csv", keep_default_na=False, dtype=str)
    k = k[~k.kind.str.startswith("pair") & ~k.lemma.isin(CRIME_DROP)].copy()
    k["set"] = ["act" if w in CRIME_ACT else "crime" for w in k.lemma]
    k["sens_sex_coded"] = k.lemma.isin(SEX_CODED)
    K = k[["set", "kind", "lemma", "gender", "concept_en", "muse_rank", "in_50k", "sens_sex_coded"]]
    K.to_csv(D / "crime_it_frozen_v1.csv", index=False)
    outs.append(D / "crime_it_frozen_v1.csv")
    # anchors
    z = pd.read_csv(D / "zero_ref_candidates_it_v0_edited.csv", keep_default_na=False, dtype=str)
    pers = z.set.isin(["epicene", "common"])
    keep = ~pers | ((~dropped(z) | z.lemma.isin(ANCHOR_KEEP)) & ~z.lemma.isin(ANCHOR_DROP))
    removed = sorted(z.lemma[keep & pers & z.lemma.isin(set(K.lemma))])
    z = z[keep & ~(pers & z.lemma.isin(set(K.lemma)))].copy()
    pers = z.set.isin(["epicene", "common"])
    Z = pd.DataFrame({"set": z.set, "tier": "strict", "lemma": z.lemma, "gender": z.gender, "concept_en": z.concept_en,
                      "zipf": z.zipf, "zipf_en": "", "s1_identical_to_gloss": z.identical_en.eq("True") & pers,
                      "s2_en_more_frequent": False, "s3_pi_loan_flag": False, "s5_in_zhou_lists": False,
                      "s6_pi_borderline": z.lemma.isin(ANCHOR_KEEP), "pi_comment": z.get("note13", "")})  # fmt: skip
    Z.to_csv(D / "zero_ref_it_frozen_v1.csv", index=False)
    outs.append(D / "zero_ref_it_frozen_v1.csv")
    print("cues", C.type.value_counts().to_dict(), "| crime", K.set.value_counts().to_dict(),
          "| anchors", Z.groupby(["set", "gender"]).size().to_dict())  # fmt: skip
    print("crime nouns removed from anchors:", removed)
    for o in outs + [D / "stereo_misersky_it_frozen_v1.csv"]:
        print(o.name, sha(o))


if __name__ == "__main__":
    main()
