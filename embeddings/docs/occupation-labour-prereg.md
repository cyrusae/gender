# Does occupational intrusion track workforce gender composition? (pre-registration)

*Status: **ADOPTED 2026-12-21** (adoption record at the end). Nothing has been scored for this question: the per-noun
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
  English gloss maps to (2025 annual averages; *note added 2026-12-29:* the 2025 averages cover 11 months, without October, which BLS did not collect because of the government shutdown, and BLS calls them not strictly comparable with other years (from the table's own note, as read on 2026-12-27; not re-checked here). Of the 169 mapped words, 31 use a broader group's share and 1 pools rows (`data/occupation_mapping_b_v1.csv`, `share_from`)). Mapping: `data/occupation_mapping_b_v0.csv`, built by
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

## PI decisions so far (2026-12-21)

- Prereg accepted otherwise ("looks good"); floor 25 stands.
- **BLS primary; French own-workforce (INSEE) secondary**: do it. INSEE regional files downloaded and
  aggregated (`scripts/insee_prof_sex_table.py` → `data/insee_prof_sex_2021.csv`: 486 codes, 27.96 M
  employed, 48.4% women; all regions except Mayotte, which the census individual files do not cover).
  Mapping proposal `data/occupation_mapping_fr_v0.csv` (`scripts/occupation_mapping_fr_build.py`):
  26 of 41 French occupations mapped (7 by word, 19 Claude proposals by meaning), 15 unmapped; awaits
  PI review. With 26 the French secondary is just above the floor of 20 stated above.
- BLS mapping: PI comments on coauthor, hotelier, deputy, governor, académico, presenter, executive,
  administrator, painter, worker, psychologist, designer; Claude's proposals in reply (pooling
  coauthor with author; designer pooled over the designer rows with published shares; deputy,
  governor, presenter, administrator, painter, worker unmapped; French *dessinateur* unmapped for BLS).
  Not applied until the PI confirms.

## Adoption record (2026-12-21)

- PI adopted the prereg; BLS primary, French own-workforce (INSEE) secondary; floor 25 (primary),
  20 (French secondary).
- BLS mapping `data/occupation_mapping_b_v1.csv` (sha256 9ec9a30f50dda6a5…; `scripts/occupation_mapping_b_pi.py`
  applies the PI's decisions to v0): coauthor → Writers and authors; worker → whole workforce, as
  employee; designer pooled over graphic, interior and other designers (54.6%); deputy, governor,
  presenter, administrator, painter and French *dessinateur* unmapped; all other rows as proposed.
  Mapped: Spanish 94 of 115, French 34 of 41, Italian 41 of 50.
- French mapping `data/occupation_mapping_fr_v1.csv` (sha256 2ad6f8b371229c47…): all proposals accepted;
  *ouvrier* and *employé* → the whole French workforce (48.4%), as for BLS. Mapped 28 of 41.
  Shares from `data/insee_prof_sex_2021.csv` (sha256 a02d84e098bd9710…).
- Scoring script to be committed before any score.

## Results (2026-12-21; `results/occupation_labour/`, script 1023ab5, reporting fix 2nd commit)

Standardised β (95% bootstrap interval), $I \sim R + H + S$:

| | n | $S$ (share of men) | $R$ (frequency ratio) | $H$ | Verdict |
|---|---|---|---|---|---|
| **Spanish, BLS (primary)** | 94 | 0.157 [−0.040, 0.339] | 0.432 [0.240, 0.589] | 0.057 [−0.147, 0.255] | **not shown** |
| French, BLS (replication) | 34 | 0.508 [0.169, 0.768] | 0.389 [0.048, 0.700] | −0.087 [−0.346, 0.187] | tracks workforce composition |
| Italian, BLS (replication) | 41 | 0.058 [−0.213, 0.331] | 0.564 [0.378, 0.743] | 0.284 [0.014, 0.563] | not shown |
| French, INSEE (secondary) | 28 | 0.347 [−0.039, 0.647] | 0.409 [−0.032, 0.764] | −0.010 [−0.406, 0.370] | not shown (dropping *director*, *lawyer* or *swimmer* would make it "tracks") |
| Pooled summary (gloss clusters) | 169 | 0.212 [0.031, 0.371] | 0.496 [0.326, 0.632] | 0.079 [−0.085, 0.244] | (no verdict) |

**Reading.** The primary Spanish test does not show that intrusion tracks the US workforce share
(same sign as before, smaller: 0.16 vs ≈ 0.30 on Zhou's 54 occupations). French does; Italian does not.
The pooled estimate is positive (0.21) with an interval just above 0, which the prereg says to report
alongside the Spanish verdict since they disagree. In every language the frequency ratio $R$ (how much
rarer the feminine form is) is the strongest predictor. Robustness: without parent-group shares, Spanish
0.128 [−0.094, 0.328], French BLS 0.612 [0.276, 0.898]; adding Glasgow GEND (rated subsets, 16–48
occupations) leaves neither term clear. Female-dominated occupations (≥ 60% women) still show intrusion
in Spanish, 0.270 [0.093, 0.440] (18 occupations), against the prediction of "near 0"; Italian 0.231
[−0.042, 0.484] (9), French −0.059 (8).

Predictions: Spanish β ≈ 0.3 with interval above 0 — **wrong**; French/Italian same sign — held (both
positive); female-dominated near 0 — wrong for Spanish.

Reporting fix after the first run: the "without parent-group shares" robustness was also applied to
the INSEE analysis, where the flag (a BLS property) does not apply; restricted to BLS and rerun (no
other number changed).
