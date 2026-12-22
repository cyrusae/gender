# Plural intrusion for person nouns, and a plural version of P2 (pre-registration, paper B)

*Status: **ADOPTED 2026-12-21** (adoption record at the end). Nothing has been scored. Addendum to the adopted plurals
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

PQ1 inconclusive for persons in Spanish (the singular P1 was inconclusive, −0.005 [−0.077, 0.070], and
for occupations plurals added little: Q2 0.006). PQ2 present for persons: under plural cues the
masculine plural is also the generic form, which is where a person-noun masculine default would show.
*(Corrected before adoption and before any score: the first draft wrongly said the singular P1 was
present.)* PP2a: occupations intrude more, as in the singular (the plural adds little to
gender-level intrusion for occupations: Q2 was 0.006). PP2b: less sure; the generic-masculine study
found the occupation masculine plural moves toward neutral more than the person one (G3 descriptive,
corrected −0.22 [−0.53, −0.04]), which should make occupation plural intrusion larger, so predicted
*occupations intrude more*, with a fair chance of *no clear difference*. French and Italian: same
directions, wider intervals.

## Code

`scripts/wordpair_persons_plurals.py` (a separate script, not a mode of `wordpair_plurals.py`, which
stays as adopted; it reuses that script's ranking and measures), committed with the adoption record
before any score.

## Adoption record (2026-12-21)

- PI adopted the addendum as written, floor 20, occupations from the person list.
- One prediction corrected before adoption and before any score (PQ1; marked above).
- Inputs: `data/wp_persons_plurals_b_v0.csv` (sha256 117cd73633355154…), `data/wp_plural_cues_v0.csv`
  (da03bffa5009ef4e…), `data/wp_plural_cues_it_v0.csv` (b179ad36c777d5f0…), cues
  `data/wp_cues_frozen_v1.csv` (4617e638fdb570c3…) and `data/wp_cues_it_frozen_v1.csv` (8c516f19f5cd7d0b…).
- Pre-stated check run before adoption (`PLURALS_CHECK=1`): singular intrusion at 50k on the
  singular person lists reproduces `results/wordpair_persons{,_fr,_it}/p1_p2.csv` exactly for all nine
  language × group cells. The first attempt missed by up to 0.0115 per noun on four Spanish nouns and
  one French one: the plurals study's ranking scored a target identical to the cue form (*lógica*,
  *bruta*, *curiosa*, *sospechosa*) by the cue's own rank, whereas the cue is removed from the ranking.
  Fixed in the new script (such a target gets RR 0, as in the singular study). The adopted plurals
  study is unaffected (no occupation equals a cue form: it reproduced the cue study exactly).

## Results (2026-12-21; `results/wordpair_persons_plurals/`)

| | PQ1 person (either number) | PQ2 person (plural cues) | PP2a (PQ1 measure, persons − occ.) | PP2b (PQ2 measure, persons − occ.) |
|---|---|---|---|---|
| Spanish (98 / 90) | 0.042 [−0.033, 0.117] inconclusive | **0.178 [0.098, 0.258] present** | −0.262 [−0.362, −0.159] **occupations intrude more** | −0.178 [−0.284, −0.070] **occupations intrude more** |
| French (36 / 29) | 0.110 [−0.031, 0.250] inconclusive | 0.132 [−0.023, 0.280] inconclusive | −0.200 [−0.419, 0.026] no clear difference | −0.088 [−0.316, 0.143] no clear difference |
| Italian (40 / 29) | 0.065 [−0.046, 0.180] inconclusive | **0.214 [0.092, 0.337] present** | −0.208 [−0.396, −0.019] **occupations intrude more** | −0.027 [−0.218, 0.168] no clear difference |

Occupations (same run): PQ1 present and PQ2 present in all three languages (ES 0.304 / 0.356; FR
0.310 / 0.220; IT 0.273 / 0.241).

**Reading by the pre-stated rules.** Spanish: both contrasts *occupations intrude more*, so the
occupation-specific claim extends to plurals. French replicates neither contrast (same sign, wide
intervals); Italian replicates PP2a but not PP2b. All four Spanish predictions held. The new finding
is PQ2: under plural cues, ordinary person nouns *do* show masculine intrusion (Spanish, Italian),
which the singular test did not (P1 inconclusive). That is the generic masculine plural surfacing in
retrieval; occupations still carry more in Spanish, but in Italian (and French) the plural-cue gap
between persons and occupations is not distinguishable from zero.

Sensitivities: the sum version gives the same Spanish verdicts (PP2a −0.257 [−0.372, −0.139]); without
flagged nouns Spanish is unchanged (PP2a −0.315, PP2b −0.264, both intervals below 0), and the French
and Italian flagged-free occupation sets fall below the floor (13, 10). Q2 for persons (gender-level −
singular) is small and positive in all three languages (ES 0.043 [0.022, 0.069]): counting plurals adds
a little masculine intrusion for persons, almost none for occupations (0.003).
