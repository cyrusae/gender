"""French own-workforce mapping (paper B labour test, secondary analysis; PI 2026-12-21: BLS primary,
French-French secondary). Each French occupation noun of the frozen person list is mapped to one or
more INSEE PCS 2003 detailed occupations (486 postes); the share of women is pooled over the codes,
weighted by employment (data/insee_prof_sex_2021.csv, census RP2021, employed, IPONDI-weighted).

Rule: a code is a candidate if its label contains the noun's masculine/feminine singular/plural form as
a word ("word" match). Word matches that are the wrong sense, and every match by meaning, are
Claude's proposals (PROPOSE below: claude-unverified, for the PI's review). Nouns too general or
ambiguous for one occupation are left unmapped. Nothing about intrusion is read here.

Outputs: data/occupation_mapping_fr_v1.csv (one row per noun). v0 was the proposal the PI reviewed
(2026-12-21: all proposals accepted; ouvrier and employé -> the whole workforce, "ALL").

    uv run --no-project --python 3.12 --with pandas python embeddings/scripts/occupation_mapping_fr_build.py
"""

import re
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
VARMOD = Path("/Volumes/Lexar/gbleed/shared/labor/insee/varmod_indreg_2021.csv")

# masc -> (codes, note). Empty codes = leave unmapped. All claude-unverified.
PROPOSE = {
    "acteur": (["354C"], "Artistes dramatiques"),
    "comédien": (["354C"], "Artistes dramatiques"),
    "administrateur": ([], "too general (PI's call for BLS)"),
    "ambassadeur": ([], "no diplomat category"),
    "animateur": (["435B"], "French sense = activity leader (socioculturel et de loisirs), not TV presenter"),
    "avocat": (["312A"], "Avocats"),
    "berger": (["691B"], "Ouvriers de l'élevage (livestock workers; no shepherd category)"),
    "compositeur": (["354B"], "Artistes de la musique et du chant"),
    "cuisinier": (["636D"], "Cuisiniers et commis de cuisine"),
    "danseur": (["354D"], "Artistes de la danse, du cirque"),
    "dessinateur": ([], "PCS dessinateurs are technical drafters; the noun also means illustrator/cartoonist"),
    "directeur": ([], "too general"),
    "député": (["335A"], "Personnes exerçant un mandat politique ou syndical (pools all elected office)"),
    "sénateur": (["335A"], "Personnes exerçant un mandat politique ou syndical (pools all elected office)"),
    "employé": (["ALL"], "whole workforce (PI 2026-12-21, as BLS employee)"),
    "historien": ([], "no category (inside researchers/teachers)"),
    "hôtelier": (["224C", "224D"], "Exploitants hôtel-restaurant (0-2 and 3-9 employees)"),
    "illustrateur": (["465A"], "Concepteurs des arts graphiques"),
    "infirmier": (["431A", "431B", "431D", "431F", "431G"], "all nurse codes pooled"),
    "joueur": ([], "ambiguous (player of games/sport/music)"),
    "magicien": (["354D"], "Artistes de la danse, du cirque (et des spectacles divers)"),
    "mathématicien": ([], "no category (inside researchers/teachers)"),
    "maître": ([], "ambiguous (master/teacher); word matches are unrelated"),
    "monteur": (["637C"], "film/video editor -> Techniciens des spectacles audiovisuels; word matches are mechanical fitters"),
    "nageur": (["424A"], "Moniteurs, éducateurs sportifs, sportifs professionnels"),
    "narrateur": ([], "no category"),
    "organisateur": ([], "no category"),
    "ouvrier": (["ALL"], "whole workforce (PI 2026-12-21, as BLS worker/employee)"),
    "producteur": (["353B"], "Directeurs audiovisuel et des spectacles (film/stage producer sense); also means farm producer"),
    "présentateur": ([], "TV presenters have no own category (inside journalists or performers)"),
    "président": ([], "too general"),
    "prêtre": (["441A", "441B"], "Clergé séculier + régulier"),
    "rappeur": (["354B"], "Artistes de la musique et du chant"),
    "réalisateur": (["353C"], "Cadres artistiques audiovisuel et spectacle"),
    "rédacteur": (["352A"], "Journalistes (y. c. rédacteurs en chef)"),
    "sculpteur": (["354A"], "Artistes plasticiens"),
    "servant": ([], "archaic/religious sense; no category"),
    "serveur": (["561A"], "Serveurs bar, brasserie, café, restaurant"),
    "traducteur": (["464B"], "Interprètes, traducteurs"),
    "écrivain": (["352B"], "Auteurs littéraires, scénaristes"),
    "éditeur": (["353A"], "publisher sense -> Directeurs de journaux, d'éditions"),
}


def main():
    v = pd.read_csv(VARMOD, sep=";", dtype=str)
    lab = v[(v.COD_VAR == "PROF") & (v.COD_MOD != "ZZZZ")].set_index("COD_MOD").LIB_MOD
    t = pd.read_csv(ROOT / "data/insee_prof_sex_2021.csv", dtype={"prof": str}).set_index("prof")
    d = pd.read_csv(ROOT / "data/wp_persons_fr_frozen_v1.csv", keep_default_na=False, dtype=str)
    o = d[d.group == "occupation"]
    assert set(o.masc) == set(PROPOSE), set(o.masc) ^ set(PROPOSE)
    rows = []
    for _, r in o.iterrows():
        forms = {r.masc, r.fem, r.masc_pl, r.fem_pl} - {""}
        pat = re.compile(r"(?<!\w)(" + "|".join(re.escape(f) for f in forms) + r")(?!\w)", re.I)
        word = [k for k, x in lab.items() if pat.search(x)]
        codes, note = PROPOSE[r.masc]
        if codes == ["ALL"]:
            pct, emp = 100 * t.women_w.sum() / t.employed_w.sum(), t.employed_w.sum()
        elif codes:
            sub = t.loc[codes]
            pct, emp = 100 * sub.women_w.sum() / sub.employed_w.sum(), sub.employed_w.sum()
        else:
            pct, emp = float("nan"), 0.0
        how = "unmapped" if not codes else "whole workforce" if codes == ["ALL"] else ("word" if set(codes) <= set(word) else "Claude proposal")
        rows.append({"masc": r.masc, "fem": r.fem, "en": r.en, "codes": " ".join(codes),
                     "labels": "all employed" if codes == ["ALL"] else " | ".join(lab[c] for c in codes), "employed_k": round(emp / 1000, 1),
                     "pct_women": round(pct, 1), "match": how,
                     "word_matches": " | ".join(f"{c} {lab[c]}" for c in word if c not in codes),
                     "claude_suggest_unverified": note, "pi_ok": "yes"})  # fmt: skip
    M = pd.DataFrame(rows)
    order = {"Claude proposal": 0, "unmapped": 1, "whole workforce": 2, "word": 3}
    M = M.sort_values(["match", "masc"], key=lambda s: s.map(order) if s.name == "match" else s)
    M.to_csv(ROOT / "data/occupation_mapping_fr_v1.csv", index=False)
    print(M.match.value_counts().to_string())
    print("mapped", int((M.codes != "").sum()), "of", len(M))


if __name__ == "__main__":
    main()
