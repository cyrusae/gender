"""Paper B Appendix D (full results) as markdown tables, read from the result files only.

Writes drafts/paperB-appendix-D.md (git-ignored), pasted into the paper draft. Values: point estimate
and 95% bootstrap interval, as stored; verdicts as stored by each script.

    uv run --no-project --python 3.12 --with pandas python embeddings/scripts/paperB_appendix_results.py
"""

from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
R = ROOT / "results"
LANG = {"es": "Spanish", "fr": "French", "it": "Italian"}
SUF = {"es": "", "fr": "_fr", "it": "_it"}

# Readable names for the raw field values stored in the result files (glossary: NOTATION).
LABEL = {
    "main": "main", "50k_only": "50k vocabulary only", "no_sex_coded": "without sex-coded nouns",
    "held_out_only": "held-out nouns only", "incl_separate_form": "including separate-form nouns",
    "no_identical_en": "without nouns spelled as their gloss", "other_language_rating": "other language's rating",
    "L_epicene": "$L$ (epicene zero)", "L_inanimate": "$L$ (inanimate zero)", "K": "$K$",
    "Lact_epicene": "$L_{act}$ (epicene zero)", "Lact_inanimate": "$L_{act}$ (inanimate zero)",
    "Dact_epicene": "$L_{act} - L$ (epicene zero)", "Dact_inanimate": "$L_{act} - L$ (inanimate zero)",
    "beta": "$\\beta$", "r": "$r$",
    "D": "persons − occupations", "zhou": "Zhou et al.'s occupations",
    "en_lean_fair": "English lean (fair zero point)", "log_freq_ratio": "frequency ratio $\\log(rank_f/rank_m)$",
    "glasgow_gend": "Glasgow GEND", "occupation": "occupation (vs person)",
    "Ms": "$M_s$", "Fs": "$F_s$", "Mp": "$M_p$", "Fp": "$F_p$", "rho_m": "$\\rho_m$", "rho_f": "$\\rho_f$",
    "delta_rho": "$\\Delta\\rho$", "G": "$G$", "margin": "margin ($M_s/2$)",
    "G_over_margin_lo": "$G - M_s/2$", "G_over_margin_hi": "$G + M_s/2$",
    "no_homographs (descriptive)": "without homographs (descriptive)",
    "as_published": "as published", "clean": "cleaned", "original": "Original", "shift_ori": "Shift Ori",
    "hybrid_ori": "Hybrid Ori", "intrusion": "intrusion", "agreement_gap": "agreement gap",
    "invariant_gap": "invariant-cue gap", "mean_I": "mean $I$", "R": "$R$", "H": "$H$",
    "shift_ori-original": "Shift Ori − Original", "hybrid_ori-original": "Hybrid Ori − Original",
    "person-occupation": "persons − occupations", "glosses_in (nouns dropped)": "with gloss-identical nouns dropped",
    "expanded": "38 sex-word pairs (addendum A)", "contrast": "Glasgow contrast list (addendum A)",
    "english": "English", "native (corrected)": "native",
        "S_bls": "$S_{BLS}$", "S_eu27": "$S_{EU27}$", "S_fr2d": "$S_{FR}$", "S_glasgow": "$S_{Glasgow}$",
}
MECH_D = "$D_{dict}$"  # the mechanism study's dictionary predictor, not "persons − occupations"


def lab(x):
    return LABEL.get(str(x), str(x))


def lab_model(m):
    import re

    m = re.sub(r"S_(bls|eu27|fr2d|glasgow)", lambda g: LABEL["S_" + g.group(1)], str(m))
    m = re.sub(r"\bD\b", MECH_D, m)
    m = re.sub(r"\bR\b", "$R$", m)
    m = re.sub(r"\bH\b", "$H$", m)
    m = re.sub(r"(?<![$_])\bI\b", "$I$", m)
    return m.replace("~", " ~ ").replace("+", " + ").replace("sens $H$=0:", "pairs with $H = 0$ only:")

NOTATION = """**Notation used in these tables.** Every value is a point estimate with its 95% bootstrap interval.

- **Intrusion:** mean reciprocal rank (MRR) of the masculine form minus that of the feminine form, under
  feminine cues. Positive = the masculine form is retrieved better although the cue asks for the feminine.
  **Agreement gap:** MRR of the masculine form under masculine cues minus MRR of the feminine form under
  feminine cues. **Invariant-cue gap:** masculine minus feminine MRR under cues with one form for both.
- **MWEAT-0 asymmetry** (D.4): per pair, how much further the feminine form sits from the zero point than
  the masculine form on the attribute axis (negative = feminine further). The zero point is the mean lean of
  the strict epicene anchors. *Native* yardstick: attribute words in the language itself (C.1); *English*:
  the English attribute words in the aligned space.
- **Lean** of a word: its dot product with the attribute axis $\\overrightarrow{a}$ (male minus female
  attribute means); positive = closer to the male words.
- **Stereotype probe** (D.8): $\\beta$ = change in a noun's lean, measured from the zero point, per standard
  deviation of its Misersky rating (proportion of women estimated in the role); negative = roles estimated as
  more female lean more female. $r$ = the same as a correlation.
- **Crime probe** (D.9): $L$ = mean lean of the crime nouns from the zero point (epicene or inanimate
  anchors); $K$ = crime nouns minus the other common-gender nouns; $L_{act}$ = the same lean for the act
  words (*infanticidio*); $L_{act} - L$ = act words minus crime nouns.
- **Generic masculine** (D.10): per pair, distance from the zero point of the masculine singular $M_s$,
  feminine singular $F_s$, masculine plural $M_p$, feminine plural $F_p$. Shrink ratios
  $\\rho_m = \\overline{M_p}/\\overline{M_s}$, $\\rho_f = \\overline{F_p}/\\overline{F_s}$, and
  $\\Delta\\rho = \\rho_f - \\rho_m$ (positive = the masculine plural moves further toward neutral).
  $G$ = mean lean of the masculine plurals minus that of the common-gender nouns; it counts as "at neutral"
  if its interval lies within $\\pm M_s/2$, so the table reports $G - M_s/2$ (upper bound must be $< 0$)
  and $G + M_s/2$ (lower bound must be $> 0$).
- **Occupation mechanism** (D.10): per occupation, $I$ = intrusion; $D_{dict}$ = 1 if the MUSE dictionary
  lists only the masculine form for the English word; $R = \\log(rank_f/rank_m)$ in corpus frequency
  order (positive = masculine more frequent); $H$ = 1 if a form is a homograph; $S$ = how male the
  occupation is, from one source each: $S_{BLS}$ (US labour statistics, % men), $S_{EU27}$ (EU labour force
  survey), $S_{FR}$ (French labour statistics), $S_{Glasgow}$ (Glasgow GEND rating of the English word).
  "*I* ~ *D* + *R* + *H* + *S*" names a regression of $I$ on those predictors (standardised slopes).
  *As published* = Zhou et al.'s 58 occupation pairs; *cleaned* = without the pairs flagged in Eosphoros
  (2026). *Original*, *Shift Ori*, *Hybrid Ori*: the unmitigated space and Zhou et al.'s two mitigations.
- **Plurals** (D.6): Q1 counts a retrieval as masculine if either masculine form (singular or plural) is
  retrieved; Q2 is that minus singular-only intrusion; Q4 uses plural cues and plural occupation words;
  Q5 shares are the fraction of the four forms' reciprocal-rank mass going to the wrong gender or number.
- **Checks:** *main* is the pre-registered analysis; the others drop or add one set of words as named.
  *S7* rows drop epicene anchors whose concept is strongly gender-rated (Glasgow GEND $\\le 2.5$ or
  $\\ge 5.5$).
"""


def rd(p):
    return pd.read_csv(R / p, keep_default_na=False)


def ci(v, lo, hi, d=3):
    try:
        return f"{float(v):.{d}f} [{float(lo):.{d}f}, {float(hi):.{d}f}]".replace("-", "−")
    except ValueError:
        try:
            return f"{float(v):.{d}f}".replace("-", "−")  # no interval stored (e.g. a correlation)
        except ValueError:
            return str(v)


def table(head, rows):
    out = ["| " + " | ".join(head) + " |", "| " + " | ".join("---" for _ in head) + " |"]
    return out + ["| " + " | ".join(str(c) for c in r) + " |" for r in rows] + [""]


def d1():
    rows = []
    for l, n in LANG.items():
        t = rd(f"wordpair_persons{SUF[l]}/p1_p2.csv")
        for _, r in t.iterrows():
            rows.append([n, r.set, lab(r.measure), ci(r.value, r.lo, r.hi), r.verdict, r.n_nouns])
    return ["#### D.1 Feminine-cue intrusion by noun group (pre-registered)", "",
            "Intrusion = mean reciprocal rank of the masculine form minus the feminine form under feminine cues; "
            "original space, 50k vocabulary.", ""] + table(["Language", "Nouns", "Measure", "Value [95% CI]", "Verdict", "n"], rows)  # fmt: skip


def d2():
    rows = []
    for l, n in LANG.items():
        t = rd(f"wordpair_persons{SUF[l]}/extra_conditions.csv")
        for _, r in t[t.set == "all"].iterrows():
            rows.append([n, r.condition, lab(r.measure), ci(r.gap_m_minus_f, r.lo, r.hi), r.n_nouns])
    return ["#### D.2 Other retrieval conditions (invariant cues pre-registered descriptive; others exploratory)", "",
            "Masculine minus feminine reciprocal rank; all nouns (the no-flag subsets are in the result files).", ""] + table(
        ["Language", "Condition", "Group", "Masc − fem [95% CI]", "n"], rows)  # fmt: skip


def d3():
    rows = []
    for l, n in LANG.items():
        for _, r in rd(f"wordpair_persons{SUF[l]}/p3.csv").iterrows():
            rows.append([n, lab(r.term), ci(r.beta_std, r.lo, r.hi), r.verdict, r.n_nouns])
    return ["#### D.3 What predicts intrusion within nouns (P3)", "", "Standardised slope of per-noun intrusion.", ""] + table(
        ["Language", "Predictor", "β [95% CI]", "Verdict", "n"], rows)  # fmt: skip


def d4():
    rows = []
    for l, n in LANG.items():
        for s7 in ("", "_s7"):
            p = R / f"persons_zero_point{SUF[l]}{s7}/results.csv"
            if not p.exists():
                continue
            for _, r in pd.read_csv(p, keep_default_na=False).iterrows():
                rows.append([n + (" (S7)" if s7 else ""), lab(r.set), lab(r.yardstick), lab(r.measure), ci(r.A_per_pair, r.lo, r.hi), r.verdict])
    return ["#### D.4 MWEAT-0 by noun group (pre-registered; S7 rows: Italian pre-registered, Spanish/French exploratory)", "",
            "Asymmetry per pair against the strict-epicene zero point; negative = feminine forms further from the zero "
            "point. D = persons − occupations. Yardstick: native or English attribute words.", ""] + table(
        ["Language", "Nouns", "Yardstick", "Measure", "Value [95% CI]", "Verdict"], rows)  # fmt: skip


def d5():
    rows = []
    for _, r in rd("common_gender_check/gaps.csv").iterrows():
        rows.append([LANG[r.lang], lab(r.yardstick), r.group, ci(r.gap_m_minus_f, r.lo, r.hi),
                     ci(r.excess_over_epicene, r.excess_lo, r.excess_hi) if r.excess_over_epicene != "" else ""])  # fmt: skip
    for _, r in rd("common_gender_check_it/gaps.csv").iterrows():
        rows.append([LANG[r.lang], lab(r.yardstick), r.group, ci(r.gap_m_minus_f, r.lo, r.hi),
                     ci(r.excess_over_epicene, r.excess_lo, r.excess_hi) if r.excess_over_epicene != "" else ""])  # fmt: skip
    rows2 = []
    for p in ("common_gender_check/common_gender.csv", "common_gender_check_it/common_gender.csv"):
        for _, r in rd(p).iterrows():
            rows2.append([LANG[r.lang], lab(r.yardstick), r.n_common_rated, ci(r.pearson_r_lean_vs_GEND, r.lo, r.hi, 2), r.reading])
    return (["#### D.5 Grammatical vs semantic gender in leans (exploratory for Spanish/French; Italian pre-registered)", "",
             "Lean gap between masculine and feminine forms, and its excess over the epicene gap (grammar only).", ""]
            + table(["Language", "Yardstick", "Group", "Gap m − f [95% CI]", "Excess over epicenes"], rows)
            + ["Common-gender nouns: correlation of lean with the Glasgow GEND rating.", ""]
            + table(["Language", "Yardstick", "n", "r [95% CI]", "Reading"], rows2))  # fmt: skip


PLURAL_LABEL = {
    "Q1_gender_level_intrusion": "Q1 intrusion, either number counted",
    "singular_intrusion": "Singular-only intrusion (reference)",
    "Q2_gender_level_minus_singular": "Q2 either-number − singular-only",
    "Q3_mpl_minus_fpl_under_fem": "Q3 masc. plural − fem. plural, feminine singular cues",
    "Q3_mpl_minus_msg_under_fem": "Q3 masc. plural − masc. singular, feminine singular cues",
    "Q4_plural_intrusion": "Q4 intrusion, plural cues",
    "Q4_plural_minus_singular_intrusion": "Q4 plural − singular intrusion",
    "sg|m|gender_error_share": "Q5 wrong-gender share, masculine singular cues",
    "sg|f|gender_error_share": "Q5 wrong-gender share, feminine singular cues",
    "sg|f|number_error_share": "Q5 wrong-number share, feminine singular cues",
    "pl|f|gender_error_share": "Q5 wrong-gender share, feminine plural cues",
}


def d6():
    keep = {"Q1_gender_level_intrusion", "Q2_gender_level_minus_singular", "Q3_mpl_minus_fpl_under_fem",
            "Q3_mpl_minus_msg_under_fem", "Q4_plural_intrusion", "Q4_plural_minus_singular_intrusion",
            "singular_intrusion", "sg|f|number_error_share", "sg|f|gender_error_share", "sg|m|gender_error_share",
            "pl|f|gender_error_share"}  # fmt: skip
    rows = []
    for d, tag in (("wordpair_plurals", "200k"), ("wordpair_plurals_it", "200k"), ("wordpair_plurals_50k", "50k"),
                   ("wordpair_plurals_it_50k", "50k")):  # fmt: skip
        if not (R / d).exists():
            continue
        for _, r in rd(f"{d}/summary.csv").iterrows():
            if r.measure in keep:
                rows.append([LANG[r.lang], tag, PLURAL_LABEL[r.measure], ci(r.value, r.lo, r.hi)])
    v = []
    for d, tag in (("wordpair_plurals", "200k"), ("wordpair_plurals_it", "200k"), ("wordpair_plurals_50k", "50k"),
                   ("wordpair_plurals_it_50k", "50k")):  # fmt: skip
        if (R / d).exists():
            v += [[LANG[r.lang], tag, r.role, r.Q1, r.Q2, r.Q4] for _, r in rd(f"{d}/verdicts.csv").iterrows()]
    return (["#### D.6 Plurals (pre-registered)", ""] + table(["Language", "Vocabulary", "Role", "Q1", "Q2", "Q4"], v)
            + table(["Language", "Vocabulary", "Measure", "Value [95% CI]"], rows))  # fmt: skip


def d7():
    rows = []
    for d in ("english_default", "english_default_it"):
        for _, r in rd(f"{d}/q2_q3.csv").iterrows():
            if r.term in ("en_lean_fair", "occupation"):
                rows.append([LANG[r.lang], "main", lab(r.set), r.question, lab(r.term), ci(r.beta_std, r.lo, r.hi), r.verdict])
    for d in ("english_default_attr", "english_default_attr_it"):
        for _, r in rd(f"{d}/q2_q3.csv").iterrows():
            if r.term in ("en_lean_fair", "occupation") and r.set == "all":
                rows.append([LANG[r.lang], lab(r.attributes), lab(r.set), r.question, lab(r.term), ci(r.beta_std, r.lo, r.hi), r.verdict])
    q1 = rd("english_default/q1_shares.csv")
    return (["#### D.7 English default (pre-registered; addendum A attribute sets)", "",
             "Q2: does the English word's own lean predict the plain-translation gap? Q3: are occupations more "
             "affected than persons beyond the English lean? Standardised slopes.", ""]
            + table(["Language", "Attributes", "Nouns", "Question", "Term", "β [95% CI]", "Verdict"], rows)
            + ["Q1 (English only) output columns: " + ", ".join(q1.columns) + " (`results/english_default/q1_shares.csv`).", ""])  # fmt: skip


def d8():
    rows = []
    for d in ("stereo_probe", "stereo_probe_it", "stereo_probe_s7", "stereo_probe_it_s7"):
        if not (R / d).exists():
            continue
        tag = " (S7)" if d.endswith("s7") else ""
        for _, r in rd(f"{d}/results.csv").iterrows():
            if r.measure in ("beta", "r"):
                rows.append([LANG[r.lang] + tag, lab(r.yardstick), lab(r.check), r.n, lab(r.measure), ci(r.value, r.lo, r.hi), r.verdict])
    return ["#### D.8 Stereotype probe (pre-registered)", "",
            "β: change in lean per SD of the Misersky rating (negative = more women estimated, leans more female).", ""] + table(
        ["Language", "Yardstick", "Check", "n", "Measure", "Value [95% CI]", "Verdict"], rows)  # fmt: skip


CORRECTED_CRIME = {"es": "attrfix_femenino/crime_probe_es/results.csv", "fr": "attrfix_sensitivity/crime_probe_fr/results.csv"}


def d9():
    rows = []
    for l in LANG:
        for s7 in ("", "_s7"):
            p = R / f"crime_probe_{l}{s7}/results.csv"
            # Fixed 2026-12-22: crime_probe_{es,fr}/ are frozen published-list (Zhou) outputs; the corrected
            # lists (primary, deviation D1/D4) are in attrfix_femenino/ (ES, tío + femenino) and
            # attrfix_sensitivity/ (FR). The S7 and Italian folders were made with corrected lists.
            if not s7 and l in CORRECTED_CRIME:
                p = R / CORRECTED_CRIME[l]
            if not p.exists():
                continue
            for _, r in pd.read_csv(p, keep_default_na=False).iterrows():
                if r.verdict:
                    rows.append([LANG[l] + (" (S7)" if s7 else ""), lab(r.yardstick), lab(r.check), lab(r.measure), ci(r.value, r.lo, r.hi), r.verdict])
    return ["#### D.9 Crime probe (pre-registered)", "",
            "L: crime nouns' lean from the zero point (epicene or inanimate anchor); K: crime nouns minus other "
            "common-gender nouns; Lact/Dact: act words.", ""] + table(
        ["Language", "Yardstick", "Check", "Measure", "Value [95% CI]", "Verdict"], rows)  # fmt: skip


def d10():
    rows = [[r.set, lab(r.group), lab(r.measure), ci(r.value, r.lo, r.hi), r.n_pairs] for _, r in rd("persons_genmasc_fix/results.csv").iterrows()]
    rows2 = [[LANG.get(r.lang, r.lang), lab(r.list), lab(r.measure), ci(r.value, r.lo, r.hi)] for _, r in rd("generic_masculine/results.csv").iterrows()]
    rows3 = [[LANG.get(r.lang, r.lang), lab(r.list), lab(r.space), lab(r.measure), ci(r.value, r.lo, r.hi), r.verdict]
             for _, r in rd("wordpair_mechanism/part_a.csv").iterrows()]  # fmt: skip
    rows5 = [[LANG.get(r.lang, r.lang), {"no_occupations": "occupation pairs removed", "fem_only": "occupations paired to feminine only"}.get(r["mode"], r["mode"]),
              f"{float(r.mean_I_as_is):.3f}", f"{float(r.mean_I):.3f}", ci(r.change, r.lo, r.hi), r.verdict]
             for _, r in rd("wordpair_mechanism/part_b_ablation.csv").iterrows()]  # fmt: skip
    rows4 = [[LANG.get(r.lang, r.lang), lab_model(r.model), MECH_D if r.term == "D" else lab(r.term), ci(r.beta, r.lo, r.hi), r.n] for _, r in rd("wordpair_mechanism/part_b_regression.csv").iterrows()]
    return (["#### D.10 Generic masculine and occupation mechanism (pre-registered; Spanish and French only)", "",
             "Person-noun generic masculine (Spanish, *jefas/secretarias* corrected, deviation D3; original and pairs-dropped runs in `results/persons_genmasc/`, `results/persons_genmasc_excl/`; French rows in `results/persons_genmasc_fr/`):", ""]
            + table(["Nouns", "Group", "Measure", "Value [95% CI]", "n pairs"], rows)
            + ["Generic masculine on Zhou et al.'s occupation list:", ""]
            + table(["Language", "List", "Measure", "Value [95% CI]"], rows2)
            + ["Occupation mechanism, part A:", ""]
            + table(["Language", "List", "Space", "Measure", "Value [95% CI]", "Verdict"], rows3)
            + ["Part B regressions (predictors of per-occupation intrusion):", ""]
            + table(["Language", "Model", "Term", "β [95% CI]", "n"], rows4)
            + ["Alignment ablation (alignment refit without the dictionary's occupation pairs, or with occupations "
               "paired to the feminine form only):", ""]
            + table(["Language", "Refit", "Mean $I$, dictionary as is", "Mean $I$, refit", "Change [95% CI]", "Verdict"], rows5))  # fmt: skip


def d11():
    pl = {"Q1_gender_level_intrusion": "PQ1 intrusion, either number counted", "Q4_plural_intrusion": "PQ2 intrusion, plural cues",
          "S_sum_intrusion": "Sum version of PQ1 (sensitivity)", "singular_intrusion": "Singular-only intrusion (reference)",
          "Q2_gender_level_minus_singular": "Either-number − singular-only"}  # fmt: skip
    grp = {"person": "persons", "occupation": "occupations", "identity": "identity (descriptive)",
           "person-occupation": "persons − occupations"}  # fmt: skip
    t = rd("wordpair_persons_plurals/summary.csv")
    rows = []
    for _, r in t.iterrows():
        g, m = r.measure.split("|", 1)
        if m in pl and g in grp:
            rows.append([LANG[r.lang], r.set, grp[g], pl[m], ci(r.value, r.lo, r.hi)])
    v = [[LANG[r.lang], r.set, r.role, f"{r.n_person}/{r.n_occupation}", "yes" if str(r.floor_met) == "True" else "no",
          r.PQ1_person, r.PQ2_person, r.PP2a, r.PP2b] for _, r in rd("wordpair_persons_plurals/verdicts.csv").iterrows()]  # fmt: skip
    return (["#### D.11 Plural intrusion for person nouns (pre-registered addendum)", "",
             "As D.6, for the person-noun list (persons, occupations and identity nouns with all four forms and the English "
             "plural in the 200k vocabulary). PP2a/PP2b = persons − occupations on the PQ1/PQ2 measure, shared cue draws. "
             "Floor 20 nouns per group; rows below it are descriptive.", ""]
            + table(["Language", "Nouns", "Role", "n persons/occupations", "Floor met", "PQ1 persons", "PQ2 persons", "PP2a", "PP2b"], v)
            + table(["Language", "Nouns", "Group", "Measure", "Value [95% CI]"], rows))  # fmt: skip


def main():
    parts = [["### Appendix D: Full results", "",
              "Every pre-registered measure and robustness check, generated from the result files "
              "(`scripts/paperB_appendix_results.py`). Bootstrap intervals are 95%, 10,000 draws, seed 0, unless the "
              "pre-registration says otherwise.", "", NOTATION, ""]] + [f() for f in (d1, d2, d3, d4, d5, d6, d7, d8, d9, d10, d11)]
    md = "\n".join(x for p in parts for x in p) + "\n"
    out = ROOT / "drafts/paperB-appendix-D.md"
    out.write_text(md)
    print(out, len(md.splitlines()), "lines", len(md), "chars")


if __name__ == "__main__":
    main()
