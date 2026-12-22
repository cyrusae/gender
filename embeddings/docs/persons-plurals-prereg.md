# Plural intrusion for person nouns, and a plural version of P2 (pre-registration, paper B)

*Status: **DRAFT 2026-12-21**, for the PI. Nothing has been scored. Addendum to the adopted plurals
study (`wordpair-plurals-prereg.md`); everything not stated here is as there.*

## Why

The plurals study (Q1–Q5) scored occupations only. Paper B's central contrast, P2 (persons −
occupations: the masculine default is specific to occupations), rests on singular forms alone. For
ordinary person nouns the masculine plural is also the default for mixed groups (*los vecinos*), so
the plural is where a generic-masculine reading of persons would show up as intrusion. If persons
intrude as much as occupations once plurals count, the occupation-specific claim needs qualifying.

**Timing, stated plainly:** this is decided after seeing the singular person results (P1/P2 in
ES/FR/IT), the occupation plural results and the generic-masculine leans. It is confirmatory only in
the sense that nothing about person plurals has been scored.

## Questions

- **PQ1 (primary).** Gender-level intrusion for person nouns (Q1's measure: max over number within
  each gender), feminine singular cues.
- **PQ2.** Plural intrusion for person nouns (Q4's measure: plural cues, RR masc pl − RR fem pl).
- **PP2a / PP2b (primary contrast).** Persons − occupations on PQ1's measure (a) and on PQ2's
  measure (b), occupations = the occupation group of the same person list (as the singular P2).
- **Descriptive:** Q2 (gender-level − singular), Q3 (four forms' RRs by cue type), Q5 (number and
  gender error shares), per group; identity nouns (all measures, no verdict).

## Design

- **Nouns:** `data/wp_persons_plurals_b_v0.csv` (`scripts/wp_persons_plurals_b_build.py`, commit
  63e83e2), rows with `usable` = True: both singulars, both plurals and the English plural of the gloss
  in the first 200k words. Built by rule (Spanish plurals from the generic-masculine list, with the
  feminine headword's own plural where that list repeats the masculine plural: *jefas, secretarias*;
  French/Italian plurals from the frozen lists; English plurals from Wiktionary, capitalised entry as
  fallback for demonyms). No hand fixes.

  | | person | occupation | identity (descriptive) |
  |---|---|---|---|
  | Spanish (primary) | 98 / 107 | 90 / 115 | 89 / 102 |
  | French (replication) | 36 / 40 | 29 / 41 | 7 / 7 |
  | Italian (replication) | 40 / 43 | 29 / 50 | 50 / 53 |

- **Floor:** 20 nouns per group per language for a verdict (all cells above it).
- **Space, vocabulary, cues, queries:** as the plurals study: original MUSE space, 200k target
  vocabulary, frozen v1 primary cues (Italian: `wp_cues_it_frozen_v1.csv`), plural cues
  `wp_plural_cues_v0.csv` / `wp_plural_cues_it_v0.csv` (cues without plural forms in 200k dropped from
  PQ2 only), query EN[noun] − EN[cue] + T[cue form] (plural: EN[noun pl] − EN[cue] + T[cue pl form]),
  cue form removed, rank 0 outside the top 999.
- **Intervals:** 10,000 bootstrap draws (seed 0); nouns resampled within group, cues resampled once
  per draw and shared by the groups (the singular P2 scheme); PP2 is the difference within each draw.

## Reading rules (fixed before scoring)

- PQ1, PQ2: **present** if the 95% lower bound > 0; **absent** if the upper bound < 0; else
  inconclusive.
- PP2a, PP2b: **occupations intrude more** if the upper bound of persons − occupations < 0;
  **persons intrude more** if the lower bound > 0; else **no clear difference**.
- Spanish gives the verdicts; French and Italian **replicate** if their verdict matches Spanish, and
  are otherwise reported as not replicating (no pooling).
- How this feeds paper B: if PP2a and PP2b both show *occupations intrude more* in Spanish, the
  occupation-specific claim extends to plurals. If either shows *no clear difference*, the paper says
  the specificity is shown for singulars only. If either shows *persons intrude more*, the claim is
  qualified in the abstract.
- **Sensitivities** (reported, not used for verdicts): (a) sum instead of max; (b) without nouns
  carrying any flag (`fem_also_noun, masc_also_noun, language_name, masc_identical_en, place_name`),
  as the singular P2 sensitivity.

## Predictions (Claude, before scoring)

PQ1 and PQ2 present for persons in Spanish (the singular P1 was present, and plurals add the generic
masculine plural). PP2a: occupations intrude more, as in the singular (the plural adds little to
gender-level intrusion for occupations: Q2 was 0.006). PP2b: less sure; the generic-masculine study
found the occupation masculine plural moves toward neutral more than the person one (G3 descriptive,
corrected −0.22 [−0.53, −0.04]), which should make occupation plural intrusion larger, so predicted
*occupations intrude more*, with a fair chance of *no clear difference*. French and Italian: same
directions, wider intervals.

## Code

`scripts/wordpair_plurals.py` gains a person-list mode (`PLURALS_NOUNS=persons`, language via
`B_LANGS`) that reads the list above and reports by group with the shared-draw difference; to be
committed with the adoption record before any score. Pre-stated check before adoption: in this mode
the singular intrusion at 50k on the singular person list reproduces `results/wordpair_persons*/p1_p2.csv`
for the nouns in common (it cannot match exactly, since the plural list is a subset).

## Open for the PI

1. Adopt as written (Spanish primary; French/Italian replications; occupations from the person list,
   not Zhou's list)?
2. Keep the floor at 20 (the plurals study's), rather than 25 (the generic-masculine study's)? All
   cells clear 25 too, so the choice does not change anything here.
