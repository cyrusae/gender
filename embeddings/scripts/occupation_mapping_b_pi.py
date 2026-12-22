"""Apply the PI's review (2026-12-21) to the BLS mapping proposal: data/occupation_mapping_b_v0.csv ->
data/occupation_mapping_b_v1.csv (the mapping the labour test uses). Rows the PI did not comment on
are accepted as proposed (flag-only review). Nothing is scored here.

PI decisions (on Claude's proposals in chat, 2026-12-21):
- coauthor -> Writers and authors (pooled with author).
- worker -> the whole workforce ("Total, 16 years and over"), as employee.
- designer -> pooled over the designer rows with a published share (graphic, interior, other;
  employment-weighted); French dessinateur (drafter/illustrator, not designer) left unmapped.
- deputy, governor, presenter, administrator, painter -> unmapped (ambiguous or no fitting row).
- kept as proposed: hotelier (Lodging managers), academician (Postsecondary teachers), executive
  (Chief executives), psychologist (Other psychologists: the clinical and school rows are suppressed and
  Table 11 has no psychologist total).

    uv run --no-project --python 3.12 --with pandas,openpyxl python embeddings/scripts/occupation_mapping_b_pi.py
"""

from pathlib import Path

import pandas as pd
from occupation_mapping_b_build import bls_rows

ROOT = Path(__file__).resolve().parents[1]
UNMAP = {"deputy", "governor", "presenter", "administrator", "painter"}
POOL = {"designer": ["Graphic designers", "Interior designers", "Other designers"]}
ROW = {"coauthor": "Writers and authors", "worker": "Total, 16 years and over"}
UNMAP_WORD = {("fr", "dessinateur")}


def main():
    M = pd.read_csv(ROOT / "data/occupation_mapping_b_v0.csv", keep_default_na=False, dtype=str)
    B = bls_rows().set_index("title")
    M["pi_decision"] = ""
    for i, r in M.iterrows():
        g = r.en
        if (r.lang, r.masc) in UNMAP_WORD or g in UNMAP:
            M.loc[i, ["bls_row", "bls_pct_women", "share_from"]] = ["", "", ""]
            M.loc[i, "pi_decision"] = "unmapped (PI)"
        elif g in ROW:
            t = ROW[g]
            M.loc[i, ["bls_row", "bls_pct_women", "share_from"]] = [t, str(B.loc[t, "pct_women"]), "row"]
            M.loc[i, "pi_decision"] = f"-> {t} (PI)"
        elif g in POOL:
            rows = B.loc[POOL[g]]
            assert rows.pct_women.notna().all()
            pct = (rows.pct_women * rows.employed_k).sum() / rows.employed_k.sum()
            M.loc[i, ["bls_row", "bls_pct_women", "share_from"]] = [" + ".join(POOL[g]), f"{pct:.1f}", "pooled rows"]
            M.loc[i, "pi_decision"] = "pooled (PI)"
        else:
            M.loc[i, "pi_decision"] = "accepted"
    M["pi_ok"] = "yes"
    M.to_csv(ROOT / "data/occupation_mapping_b_v1.csv", index=False)
    m = M[M.bls_row != ""]
    print("mapped", len(m), "of", len(M), "| by language", m.lang.value_counts().to_dict())
    print(M[M.pi_decision != "accepted"][["lang", "masc", "en", "bls_row", "bls_pct_women", "pi_decision"]].to_string(index=False))


if __name__ == "__main__":
    main()
