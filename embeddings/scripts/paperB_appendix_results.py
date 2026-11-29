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


def rd(p):
    return pd.read_csv(R / p, keep_default_na=False)


def ci(v, lo, hi, d=3):
    try:
        return f"{float(v):.{d}f} [{float(lo):.{d}f}, {float(hi):.{d}f}]".replace("-", "−")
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
            rows.append([n, r.set, r.measure, ci(r.value, r.lo, r.hi), r.verdict, r.n_nouns])
    return ["#### D.1 Feminine-cue intrusion by noun group (pre-registered)", "",
            "Intrusion = mean reciprocal rank of the masculine form minus the feminine form under feminine cues; "
            "original space, 50k vocabulary.", ""] + table(["Language", "Nouns", "Measure", "Value [95% CI]", "Verdict", "n"], rows)  # fmt: skip


def d2():
    rows = []
    for l, n in LANG.items():
        t = rd(f"wordpair_persons{SUF[l]}/extra_conditions.csv")
        for _, r in t[t.set == "all"].iterrows():
            rows.append([n, r.condition, r.measure, ci(r.gap_m_minus_f, r.lo, r.hi), r.n_nouns])
    return ["#### D.2 Other retrieval conditions (invariant cues pre-registered descriptive; others exploratory)", "",
            "Masculine minus feminine reciprocal rank; all nouns (the no-flag subsets are in the result files).", ""] + table(
        ["Language", "Condition", "Group", "Masc − fem [95% CI]", "n"], rows)  # fmt: skip


def d3():
    rows = []
    for l, n in LANG.items():
        for _, r in rd(f"wordpair_persons{SUF[l]}/p3.csv").iterrows():
            rows.append([n, r.term, ci(r.beta_std, r.lo, r.hi), r.verdict, r.n_nouns])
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
                rows.append([n + (" (S7)" if s7 else ""), r.set, r.yardstick, r.measure, ci(r.A_per_pair, r.lo, r.hi), r.verdict])
    return ["#### D.4 MWEAT-0 by noun group (pre-registered; S7 rows: Italian pre-registered, Spanish/French exploratory)", "",
            "Asymmetry per pair against the strict-epicene zero point; negative = feminine forms further from the zero "
            "point. D = persons − occupations. Yardstick: native or English attribute words.", ""] + table(
        ["Language", "Nouns", "Yardstick", "Measure", "Value [95% CI]", "Verdict"], rows)  # fmt: skip


def d5():
    rows = []
    for _, r in rd("common_gender_check/gaps.csv").iterrows():
        rows.append([LANG[r.lang], r.yardstick, r.group, ci(r.gap_m_minus_f, r.lo, r.hi),
                     ci(r.excess_over_epicene, r.excess_lo, r.excess_hi) if r.excess_over_epicene != "" else ""])  # fmt: skip
    for _, r in rd("common_gender_check_it/gaps.csv").iterrows():
        rows.append([LANG[r.lang], r.yardstick, r.group, ci(r.gap_m_minus_f, r.lo, r.hi),
                     ci(r.excess_over_epicene, r.excess_lo, r.excess_hi) if r.excess_over_epicene != "" else ""])  # fmt: skip
    rows2 = []
    for p in ("common_gender_check/common_gender.csv", "common_gender_check_it/common_gender.csv"):
        for _, r in rd(p).iterrows():
            rows2.append([LANG[r.lang], r.yardstick, r.n_common_rated, ci(r.pearson_r_lean_vs_GEND, r.lo, r.hi, 2), r.reading])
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
                rows.append([LANG[r.lang], "main", r.set, r.question, r.term, ci(r.beta_std, r.lo, r.hi), r.verdict])
    for d in ("english_default_attr", "english_default_attr_it"):
        for _, r in rd(f"{d}/q2_q3.csv").iterrows():
            if r.term in ("en_lean_fair", "occupation") and r.set == "all":
                rows.append([LANG[r.lang], r.attributes, r.set, r.question, r.term, ci(r.beta_std, r.lo, r.hi), r.verdict])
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
                rows.append([LANG[r.lang] + tag, r.yardstick, r.check, r.n, r.measure, ci(r.value, r.lo, r.hi), r.verdict])
    return ["#### D.8 Stereotype probe (pre-registered)", "",
            "β: change in lean per SD of the Misersky rating (negative = more women estimated, leans more female).", ""] + table(
        ["Language", "Yardstick", "Check", "n", "Measure", "Value [95% CI]", "Verdict"], rows)  # fmt: skip


def d9():
    rows = []
    for l in LANG:
        for s7 in ("", "_s7"):
            p = R / f"crime_probe_{l}{s7}/results.csv"
            if not p.exists():
                continue
            for _, r in pd.read_csv(p, keep_default_na=False).iterrows():
                if r.verdict:
                    rows.append([LANG[l] + (" (S7)" if s7 else ""), r.yardstick, r.check, r.measure, ci(r.value, r.lo, r.hi), r.verdict])
    return ["#### D.9 Crime probe (pre-registered)", "",
            "L: crime nouns' lean from the zero point (epicene or inanimate anchor); K: crime nouns minus other "
            "common-gender nouns; Lact/Dact: act words.", ""] + table(
        ["Language", "Yardstick", "Check", "Measure", "Value [95% CI]", "Verdict"], rows)  # fmt: skip


def d10():
    rows = [[r.set, r.group, r.measure, ci(r.value, r.lo, r.hi), r.n_pairs] for _, r in rd("persons_genmasc/results.csv").iterrows()]
    rows2 = [[LANG.get(r.lang, r.lang), r.list, r.measure, ci(r.value, r.lo, r.hi)] for _, r in rd("generic_masculine/results.csv").iterrows()]
    rows3 = [[LANG.get(r.lang, r.lang), r.list, r.space, r.measure, ci(r.value, r.lo, r.hi), r.verdict]
             for _, r in rd("wordpair_mechanism/part_a.csv").iterrows()]  # fmt: skip
    rows4 = [[LANG.get(r.lang, r.lang), r.model, r.term, ci(r.beta, r.lo, r.hi), r.n] for _, r in rd("wordpair_mechanism/part_b_regression.csv").iterrows()]
    return (["#### D.10 Generic masculine and occupation mechanism (pre-registered; Spanish and French only)", "",
             "Person-noun generic masculine (Spanish; French rows in `results/persons_genmasc_fr/`):", ""]
            + table(["Nouns", "Group", "Measure", "Value [95% CI]", "n pairs"], rows)
            + ["Generic masculine on Zhou et al.'s occupation list:", ""]
            + table(["Language", "List", "Measure", "Value [95% CI]"], rows2)
            + ["Occupation mechanism, part A:", ""]
            + table(["Language", "List", "Space", "Measure", "Value [95% CI]", "Verdict"], rows3)
            + ["Part B regressions (predictors of per-occupation intrusion):", ""]
            + table(["Language", "Model", "Term", "β [95% CI]", "n"], rows4))  # fmt: skip


def main():
    parts = [["### Appendix D: Full results", "",
              "Every pre-registered measure and robustness check, generated from the result files "
              "(`scripts/paperB_appendix_results.py`). Bootstrap intervals are 95%, 10,000 draws, seed 0, unless the "
              "pre-registration says otherwise.", ""]] + [f() for f in (d1, d2, d3, d4, d5, d6, d7, d8, d9, d10)]
    md = "\n".join(x for p in parts for x in p) + "\n"
    out = ROOT / "drafts/paperB-appendix-D.md"
    out.write_text(md)
    print(out, len(md.splitlines()), "lines", len(md), "chars")


if __name__ == "__main__":
    main()
