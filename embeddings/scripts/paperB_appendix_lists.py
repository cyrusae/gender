"""Paper B Appendix C (word lists) as markdown, from the frozen lists only (nothing hand-typed).

Writes drafts/paperB-appendix-C.md (git-ignored drafts folder), pasted into the paper draft.

    uv run --no-project --python 3.12 --with pandas python embeddings/scripts/paperB_appendix_lists.py
"""

import json
from pathlib import Path

import pandas as pd
from zhou_shift import IT_F, IT_M, WEAT_F, WEAT_M, Z, attributes

ROOT = Path(__file__).resolve().parents[1]
D = ROOT / "data"
LANGS = {"es": "Spanish", "fr": "French", "it": "Italian"}


def rd(name):
    return pd.read_csv(D / name, keep_default_na=False, dtype=str)


def it(w):
    return f"*{w}*"


def true(col):
    return col.astype(str).str.lower().eq("true")


def attribute_section():
    fr_m, fr_f = attributes("fr", json.load(open(Z / "FR_definitional_pairs.json")))
    en = json.load(open(Z / "EN_definitional_pairs.json"))
    ex = rd("en_attr_frozen_v1.csv")
    rows = [("Spanish", WEAT_M, WEAT_F), ("French", fr_m, fr_f), ("Italian", IT_M, IT_F),
            ("English (main)", [m for _, m in en], [f for f, _ in en])]  # fmt: skip
    out = ["#### C.1 Attribute words", "",
           "Male and female attribute words defining the attribute axis $\\overrightarrow{a}$. Spanish and French are "
           "Zhou et al.'s lists with the corrections of deviation D1; Italian is a translation of the corrected "
           "Spanish list, with *maschio/femmina* in place of *masculino/femenina*.", "",
           "| Language | Male | Female |", "| --- | --- | --- |"]  # fmt: skip
    out += [f"| {n} | {', '.join(map(it, m))} | {', '.join(map(it, f))} |" for n, m, f in rows]
    out += ["", f"English-default addendum A: {len(ex)} male/female pairs, "
            + "; ".join(f"*{a}/{b}*" for a, b in zip(ex.male, ex.female)) + "."]
    return out


def person_section():
    out = ["#### C.2 Person nouns", "",
           "Masculine/feminine form and English gloss. Marks: † the feminine form has its own non-person sense; "
           "‡ the masculine form is spelled like its gloss; § a form is also a place or language name. "
           "Flagged nouns are kept in the primary analyses and dropped in a robustness check.", ""]  # fmt: skip
    for lang, name in LANGS.items():
        p = rd(f"wp_persons_{lang}_frozen_v1.csv")
        out.append(f"**{name}** ({len(p)} nouns)")
        out.append("")
        for g in ("person", "occupation", "identity"):
            s = p[p.group == g].sort_values("masc")
            marks = [("†" if a else "") + ("‡" if b else "") + ("§" if c else "")
                     for a, b, c in zip(true(s.fem_also_noun), true(s.masc_identical_en),
                                        true(s.place_name) | true(s.language_name))]  # fmt: skip
            items = [f"*{m}/{f}*{k} '{e}'" for m, f, e, k in zip(s.masc, s.fem, s.en, marks)]
            out += [f"- *{g.capitalize()}* ({len(s)}): " + "; ".join(items), ""]
    return out


def cue_section():
    c = pd.concat([rd("wp_cues_frozen_v1.csv"), rd("wp_cues_it_frozen_v1.csv")])
    c = c[c.subset == "primary"]
    out = ["#### C.3 Cue adjectives", "",
           "Counts of frozen cues, with the first ten gendered and invariant cues of each list "
           "alphabetically; the full lists are in the repository (`data/wp_cues_frozen_v1.csv`, "
           "`data/wp_cues_it_frozen_v1.csv`).", "",
           "| Language | Gendered | Invariant | Examples (gendered) | Examples (invariant) |",
           "| --- | --- | --- | --- | --- |"]  # fmt: skip
    for lang, name in LANGS.items():
        x = c[c.lang == lang]
        g, i = x[x.type == "gendered"].sort_values("masc"), x[x.type == "invariant"].sort_values("masc")
        eg = ", ".join(f"*{m}/{f}*" for m, f in zip(g.masc[:10], g.fem[:10]))
        ei = ", ".join(map(it, i.masc[:10]))
        out.append(f"| {name} | {len(g)} | {len(i)} | {eg} | {ei} |")
    return out


def stereo_section():
    out = ["#### C.4 Stereotype-probe nouns", "",
           "Common-gender nouns with their Misersky et al. (2014) rating (estimated proportion of women in the "
           "role; own-language rating, English for Spanish), sorted by rating. Set-aside nouns with a separate "
           "feminine form are listed after each language.", ""]  # fmt: skip
    for lang, name in LANGS.items():
        s = rd(f"stereo_misersky_{lang}_frozen_v1.csv")
        p = s[s.set == "primary"].assign(r=lambda d: d.rating.astype(float)).sort_values("r")
        a = s[s.set == "alt_form"]
        items = "; ".join(f"*{w}* '{e}' {float(r):.2f}" for w, e, r in zip(p.lemma, p.concept_en, p.rating))
        alt = ", ".join(f"*{w}* (*{f}*)" for w, f in zip(a.lemma, a.alt_form_of))
        out += [f"- **{name}** ({len(p)}): {items}.", f"  Set aside: {alt or 'none'}.", ""]
    return out


def crime_section():
    out = ["#### C.5 Crime-probe nouns", "", "Crime nouns (common-gender and epicene) and act words. ⁂ sex-coded by "
           "convention (dropped in a robustness check).", ""]  # fmt: skip
    for lang, name in LANGS.items():
        k = rd(f"crime_{lang}_frozen_v1.csv")
        cr = k[k.set == "crime"]
        items = "; ".join(f"*{w}*{'⁂' if s.lower() == 'true' else ''} '{e}'"
                          for w, e, s in zip(cr.lemma, cr.concept_en, cr.sens_sex_coded))  # fmt: skip
        act = ", ".join(f"*{w}* '{e}'" for w, e in zip(k[k.set == "act"].lemma, k[k.set == "act"].concept_en))
        out += [f"- **{name}**: crime ({len(cr)}) {items}. Act words: {act}.", ""]
    return out


def anchor_section():
    out = ["#### C.6 Zero-point anchors", "",
           "Epicene anchors in full (masculine / feminine grammatical gender; the strict tier is primary). "
           "Common-gender and inanimate anchors as counts with examples; full lists in the repository "
           "(`data/zero_ref_{es,fr,it}_frozen_v1.csv`). ◊ Italian robustness check S7 drops these "
           "(concept rated strongly gendered in the Glasgow norms).", "",
           "| Language | Epicene strict (m / f) | Epicene broad | Common-gender | Inanimate (m / f) |",
           "| --- | --- | --- | --- | --- |"]  # fmt: skip
    lists = []
    for lang, name in LANGS.items():
        z = rd(f"zero_ref_{lang}_frozen_v1.csv")
        e = z[z.set.isin(["epicene", "collective"])]
        st = e[e.tier == "strict"]
        com, ina = z[z.set == "common"], z[z.set == "inanimate"]
        out.append(f"| {name} | {(st.gender == 'm').sum()} / {(st.gender == 'f').sum()} | {len(e) - len(st)} | "
                   f"{len(com)} | {(ina.gender == 'm').sum()} / {(ina.gender == 'f').sum()} |")  # fmt: skip
        s7 = true(e["s7_glasgow_conflict"]) if "s7_glasgow_conflict" in e else pd.Series(False, index=e.index)
        for g, lab in (("m", "masculine"), ("f", "feminine")):
            x = e[(e.gender == g) & (e.tier == "strict")].sort_values("lemma")
            lists.append(f"- **{name}, {lab}** ({len(x)}): "
                         + "; ".join(f"*{w}*{'◊' if s7[i] else ''} '{c}'" for i, w, c in zip(x.index, x.lemma, x.concept_en)))
        b = e[e.tier != "strict"]
        if len(b):
            lists.append(f"- **{name}, broad tier only** ({len(b)}): " + "; ".join(f"*{w}* '{c}'" for w, c in zip(b.lemma, b.concept_en)))
        lists.append(f"- **{name}, common-gender, examples**: " + ", ".join(map(it, com.sort_values("lemma").lemma[:15])))
        lists.append("")
    return out + [""] + lists


def main():
    parts = [["### Appendix C: Word lists", "",
              "All lists are the frozen versions used for scoring (sha256 hashes in the adoption records, "
              "Appendix A). Glosses are Wiktionary's first English gloss, which is the gloss used for matching "
              "and is not always the most natural translation.", ""],
             attribute_section(), [""], person_section(), cue_section(), [""], stereo_section(),
             crime_section(), anchor_section()]  # fmt: skip
    md = "\n".join(line for p in parts for line in p) + "\n"
    out = ROOT / "drafts/paperB-appendix-C.md"
    out.write_text(md)
    print(out, len(md.splitlines()), "lines", len(md), "chars")


if __name__ == "__main__":
    main()
