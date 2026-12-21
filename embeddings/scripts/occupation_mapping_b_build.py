"""Paper B workforce-composition test: map each rule-built occupation (ES/FR/IT person-noun lists,
group occupation) to a US BLS CPS Table 11 row, by rule, for PI review
(docs/paperB-labour-plan-2026-12.md). Nothing is scored here.

Rule, applied to the English gloss g (single word) and its plural p (English Wiktionary):
  1. exact    a detailed BLS title equals p or g ("Photographers").
  2. v1       the frozen paper-A mapping (occupation_mapping_v1.csv, PI-checked) has the same English
              word: its row is reused (generic words such as worker map to the whole workforce there).
  3. head     p is a word of exactly one title ("Music directors and composers" for composer).
  4. several  p is a word of more than one title: the one with the most employed people is proposed
              (the typical referent of a generic word), the others listed.
  5. none     no title contains the word. Claude proposes a row or "leave unmapped" (SUGGEST below,
              claude-unverified); unmapped occupations are left out of the test and counted, not forced.
Where the BLS table suppresses a detailed row's share ("–", fewer than 50,000 employed), the share of
the nearest broader group above it is used and flagged (share_from).

Output data/occupation_mapping_b_v0.csv (and data/occupation_mapping_b_review_v0.csv, one row per gloss, for review): one row per (lang, masc, fem, en) with bls_row, bls_pct_women,
match, candidates, claude_suggest_unverified, pi_ok (blank = accept).

    uv run --no-project --python 3.12 --with pandas,openpyxl python embeddings/scripts/occupation_mapping_b_build.py
"""

import re
from pathlib import Path

import pandas as pd
from wp_plural_cues_build import forms

ROOT = Path(__file__).resolve().parents[1]
BLS = Path("/Volumes/Lexar/gbleed/shared/labor/cpsaat11.xlsx")


def bls_rows():
    x = pd.read_excel(BLS, header=None)
    rows = []
    for _, r in x.iloc[7:].iterrows():
        t, n, w = r[0], r[1], r[2]
        if not isinstance(t, str) or pd.isna(n):
            continue
        t = " ".join(t.split())
        rows.append({"title": t, "employed_k": pd.to_numeric(n, errors="coerce"), "pct_women": pd.to_numeric(w, errors="coerce"),
                     "group": t.endswith("occupations") or t.startswith("Total")})  # fmt: skip
    B = pd.DataFrame(rows)
    B["parent"], B["parent_pct"] = "", float("nan")
    last = ("", float("nan"))
    for i, r in B.iterrows():
        if r.group and pd.notna(r.pct_women):
            last = (r.title, r.pct_women)
        B.loc[i, ["parent", "parent_pct"]] = list(last)
    return B


# Claude's proposals for glosses no BLS title contains (claude-unverified; PI decides). None = leave unmapped.
SUGGEST = {
    "academician": "Postsecondary teachers", "presenter": "Broadcast announcers and radio disc jockeys",
    "archeologist": "Miscellaneous social scientists and related workers", "astrophysicist": "Astronomers and physicists",
    "biochemist": "Biological scientists", "biologist": "Biological scientists", "botanist": "Biological scientists",
    "banker": "Financial managers", "constructor": "Construction managers", "consultant": "Management analysts",
    "servant": "Maids and housekeeping cleaners", "critic": "Writers and authors",
    "comedian": "Entertainers and performers, sports and related workers, all other", "deputy": "Legislators",
    "doctor": "Other physicians", "playwright": "Writers and authors", "sculptor": "Artists and related workers",
    "governor": "Chief executives", "goalscorer": "Athletes and sports competitors",
    "magician": "Entertainers and performers, sports and related workers, all other",
    "historian": "Miscellaneous social scientists and related workers", "hotelier": "Lodging managers",
    "illustrator": "Artists and related workers", "printer": "Printing press operators",
    "player": "Athletes and sports competitors", "fighter": "Athletes and sports competitors",
    "miner": "Underground mining machine operators", "missionary": "Religious workers, all other",
    "swimmer": "Athletes and sports competitors", "narrator": "Broadcast announcers and radio disc jockeys",
    "parliamentarian": "Legislators", "shepherd": "Miscellaneous agricultural workers", "politician": "Legislators",
    "president": "Chief executives", "advertiser": "Advertising and promotions managers", "rapper": "Musicians and singers",
    "priest": "Clergy", "senator": "Legislators",
    # no workforce category (not an occupation, or too vague to place)
    "landlord": None, "coauthor": None, "dealer": None, "coordinator": None, "diplomat": None, "ambassador": None,
    "explorer": None, "philosopher": None, "logician": None, "master": None, "organizer": None, "theorist": None,
    "tactician": None, "freelancer": None,
}
# single-title word matches that are the wrong sense (claude-unverified)
OVERRIDE = {"official": None, "reader": None, "researcher": None}


def words(t):
    return re.findall(r"[a-z]+", t.lower())


def main():
    occ = []
    for lang in ("es", "fr", "it"):
        p = pd.read_csv(ROOT / f"data/wp_persons_{lang}_frozen_v1.csv", keep_default_na=False, dtype=str)
        occ.append(p[p.group == "occupation"][["masc", "fem", "en"]].assign(lang=lang)[["lang", "masc", "fem", "en"]])
    occ = pd.concat(occ, ignore_index=True)
    B = bls_rows()
    D = B[~B.group].reset_index(drop=True)
    v1 = pd.read_csv(ROOT / "data/occupation_mapping_v1.csv", keep_default_na=False, dtype=str)
    v1 = v1[v1.pi_ok.str.lower().eq("yes") & (v1.bls_row != "")].drop_duplicates("en").set_index("en")
    pl = {g: f.get(("plural",), "") for g, f in forms("en", set(occ.en), "noun").items()}
    out = {}
    for g in sorted(set(occ.en)):
        p = pl.get(g, "") or g + "s"
        keys = {g.lower(), p.lower()}
        exact = D[D.title.str.lower().isin(keys)]
        hit = D[D.title.map(lambda t: bool(keys & set(words(t))))]
        row, cands = None, ""
        if len(exact):
            row, how = exact.iloc[0], "exact"
        elif g in v1.index:
            m = B[B.title == v1.loc[g, "bls_row"]]
            row, how = (m.iloc[0] if len(m) else None), "v1"
        elif g in OVERRIDE:
            how = "head (wrong sense)"
            cands = " | ".join(hit.title)
        elif len(hit) == 1:
            row, how = hit.iloc[0], "head"
        elif len(hit) > 1:
            h = hit.sort_values("employed_k", ascending=False)
            row, how, cands = h.iloc[0], "several", " | ".join(h.title.iloc[1:6])
        else:
            how = "none"
            t = SUGGEST.get(g)
            if t:
                row, how = B[B.title == t].iloc[0], "claude suggestion"
        share, src = (None, "")
        if row is not None:
            share, src = (row.pct_women, "row") if pd.notna(row.pct_women) else (row.get("parent_pct"), "parent: " + str(row.get("parent")))
        out[g] = {"bls_row": "" if row is None else row["title"], "bls_pct_women": "" if share is None else share,
                  "share_from": src, "match": how, "candidates": cands}  # fmt: skip
    keys = ("bls_row", "bls_pct_women", "share_from", "match", "candidates")
    M = occ.assign(**{k: occ.en.map(lambda g, k=k: out[g][k]) for k in keys})
    sug = {"exact": "", "v1": "", "head": "check: matched as one word of the title",
           "several": "check: several titles contain the word; the largest is proposed",
           "claude suggestion": "check: proposed by Claude (no title contains the word)",
           "head (wrong sense)": "leave unmapped: the only matching title is another sense",
           "none": "leave unmapped: no workforce category (Claude)"}  # fmt: skip
    M["claude_suggest_unverified"] = M.match.map(sug)
    M.loc[M.share_from.str.startswith("parent"), "claude_suggest_unverified"] += " [share from the broader group: detailed row suppressed]"
    M["pi_ok"] = ""
    M.to_csv(ROOT / "data/occupation_mapping_b_v0.csv", index=False)
    # review sheet: one row per English gloss (the mapping is per gloss), with the words it covers
    R = M.groupby("en", sort=False).agg(words=("masc", lambda x: "; ".join(f"{l}: {m}/{f}" for l, m, f in zip(
        M.loc[x.index, "lang"], x, M.loc[x.index, "fem"]))), **{k: (k, "first") for k in keys + ("claude_suggest_unverified",)})
    R["pi_ok"] = ""
    order = {"none": 0, "head (wrong sense)": 1, "claude suggestion": 2, "several": 3, "head": 4, "v1": 5, "exact": 6}
    R.reset_index().sort_values("match", key=lambda c: c.map(order)).to_csv(ROOT / "data/occupation_mapping_b_review_v0.csv", index=False)
    u = M.drop_duplicates("en")
    print("occupations", len(M), "| glosses", len(u), "| by match", u.match.value_counts().to_dict(),
          "| mapped", int((u.bls_row != "").sum()), "| share from parent", int(u.share_from.str.startswith("parent").sum()))  # fmt: skip


if __name__ == "__main__":
    main()
