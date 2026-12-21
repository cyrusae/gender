# Does occupational intrusion track workforce gender composition? (pre-registration)

*Status: **DRAFT 2026-12-21**, for PI review. Nothing has been scored for this question: the per-noun
intrusion values it uses already exist (paper B person-noun studies), but they have never been joined to
labour statistics. Plan: `docs/paperB-labour-plan-2026-12.md`.*

## Question

Across paper B's rule-built occupations, is an occupation's feminine-cue intrusion larger the more
male its workforce is? The only earlier test (Zhou et al.'s 54 Spanish occupations,
`wordpair-mechanism-prereg.md`, `wordpair-cues-prereg.md` Q4) gave β ≈ 0.30 for the US share of men,
interval above 0 with Zhou's 3 cues and just touching 0 with 87 cues.

## Materials

- **Occupations:** the `occupation` group of the frozen person-noun lists (`data/wp_persons_{es,fr,it}_frozen_v1.csv`;
  ES 115, FR 41, IT 50; 110 distinct English glosses).
- **Outcome:** per-occupation intrusion, as already computed and frozen
  (`results/wordpair_persons{,_fr,_it}/per_noun.csv`, column `intrusion`): mean over the frozen feminine cues
  of 1/rank(masculine form) − 1/rank(feminine form), original space, 50k vocabulary. Nothing is rescored.
- **Workforce composition:** $S_{BLS}$ = 100 − % women in the US BLS CPS Table 11 row the occupation's
  English gloss maps to (2025 annual averages). Mapping: `data/occupation_mapping_b_v0.csv`, built by
  rule (`scripts/occupation_mapping_b_build.py`) and reviewed by the PI; unmapped occupations are left out
  and counted. Where BLS suppresses a detailed row's share, the broader group's share is used and flagged.
- **French, own workforce (secondary):** $S_{INSEE}$ = 100 − % women in the French census 2021 detailed
  profession (PCS 2003, 486 categories; `RP2021_indreg`, weighted by `IPONDI`), for French occupations
  that map to a PCS profession (separate mapping, PI-reviewed). Reported only if at least 20 French
  occupations map.
- **Covariates** (as the mechanism study): $R = \log(rank_f/rank_m)$ in MUSE frequency order; $H$ = 1 if the
  feminine form has its own non-person sense (`fem_also_noun`).

## Model and readings

$I \sim R + H + S$, standardised, OLS.

1. **Spanish (primary):** 95% bootstrap over occupations (10,000, seed 0). **"Tracks workforce
   composition"** if $S_{BLS}$'s interval is above 0; "not shown" otherwise.
2. **French, Italian (replications):** the same model and rule, each language separately.
3. **Pooled (summary, no separate verdict):** all three languages, with language indicators; bootstrap
   resampling English glosses (all occupations sharing a gloss enter or leave together, since they share
   the BLS value). If it disagrees with the Spanish verdict, both are reported.
4. **Floor:** a language with fewer than 25 mapped occupations is reported as "too few".

Robustness (reported, no verdict): without occupations whose share comes from a broader group; leave one
gloss out (a verdict counts only if no single gloss flips it); adding Glasgow GEND of the gloss
(stereotype vs composition, where rated); female-dominated subset (≥ 60% women) mean intrusion.

## Predictions (written before any join)

Spanish $S_{BLS}$ β ≈ 0.3 with the interval above 0 (115 occupations, twice the earlier 54). French and
Italian same sign; their intervals may include 0 (41 and 50 occupations). Female-dominated occupations:
mean intrusion near 0, as in the mechanism study.

## Open for the PI

1. Review the BLS mapping (`data/occupation_mapping_b_review_v0.csv`, one row per English gloss; blank
   `pi_ok` = accept).
2. French own-workforce mapping: only ~12 of 41 French occupations match a PCS title by word; the rest
   would need proposals reviewed against French titles (glossed). Do it, or BLS only for French?
3. Floor 25 per language (proposed).
