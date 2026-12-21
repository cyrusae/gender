# Paper B: does intrusion track workforce gender composition? (plan, 2026-12-06)

*Plan, not adopted. PI asked for it 2026-12-06 ("I like data"). Gets its own prereg before any score.*

## Why

The only labour-share test so far is on Zhou et al.'s 54 cleaned Spanish occupations
(`wordpair-mechanism-prereg.md`, `wordpair-cues-prereg.md` Q4): US BLS share of men β ≈ 0.30 in both
runs, interval above 0 with Zhou's 3 cues ([0.012, 0.508]) and touching 0 with the 87 expanded cues
([−0.007, 0.524]); EU-27 2-digit categories null; female-dominated jobs show no intrusion. Paper B's
own occupations (rule-built: ES 115, FR 41, IT 50) were never mapped to labour statistics. Pooled
(~200 occupations) this test has far more power than 54. Until it runs, the paper B abstract should
not say intrusion "correlates with real-world gender demographics" without qualification.

## Steps

1. **Mapping, by rule** (`data/occupation_mapping_b_v0.csv`): each rule-built occupation's English
   gloss → BLS CPS Table 11 detailed occupation (file in the store, `shared/labor/cpsaat11.xlsx`,
   2025 annual averages), using the frozen v1 mapping's rules (`occupation_mapping_v1.csv`: generic
   forms → workforce share; broad roles → the parent category). Occupations with no defensible BLS
   match are left unmapped and counted, not forced. PI reviews the mapping in English (glosses only,
   so all three languages are reviewable).
2. **Local statistics where public at the occupation level**: check ISTAT (Italy), INE/EPA (Spain),
   INSEE (France) for detailed-occupation sex shares. Earlier finding: Eurostat and INE public tables
   stop at 2-digit ISCO; 3-digit needs a paid/research request. If no local source is detailed enough,
   BLS is the primary predictor for all three languages and that is stated as a limit (US workforce
   used as a proxy for occupational gender composition).
3. **Prereg** (`docs/occupation-labour-prereg.md`): per-occupation intrusion (87/86/99 feminine cues,
   original space) ~ frequency ratio R + homograph H + S_BLS, per language and pooled with language
   fixed effects; standardised β, bootstrap over occupations and cues; "tracks workforce composition"
   if pooled S_BLS's interval is above 0. Also: the Glasgow and Misersky ratings in the same model
   (stereotype vs composition, where both exist), the female-dominated subset mean, leave-one-out.
   Predictions written first (β ≈ 0.3 from the Zhou-list runs).
4. **Run** (minutes, Mac), record, add to paper B (body + Appendices A and D).

## PI decisions when you start

1. Which local sources to try (all three, or BLS only)?
2. Pooled analysis primary, or per-language primary with pooling as a summary?
3. Map persons too (non-occupation person nouns have no labour share; proposal: occupations only)?

## PI decisions (2026-12-21)

1. Local sources: try all three (ISTAT, INE/EPA, INSEE) and report what is available at the
   occupation level.
2. Occupations only (no labour share exists for non-occupation person nouns).
3. Pooled vs per-language: under discussion (Claude's recommendation: per-language with Spanish
   primary, as every paper B prereg; pooled as a pre-registered summary with language fixed effects
   and a bootstrap clustered by English gloss).
