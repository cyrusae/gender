# Italian replication of paper B (pre-registration)

*Status: **ADOPTED 2026-11-28** (PI). Adoption record at the end; lists frozen before any score.*

## Purpose

Repeat paper B's Spanish/French analyses in a third Romance language with gender agreement on
adjectives, so every test carries over unchanged. Spanish is primary in the paper; Italian, like French,
is a replication. Measures, verdict rules, floors, bootstrap (10,000 draws, seed 0) and sensitivity
checks are exactly those of the Spanish/French preregistrations named below; only the materials differ.

## Materials (all built by rule; PI reviews `pi_keep`)

- **Space:** MUSE `wiki.multi.it` (Italian) and `wiki.multi.en` (English), original space; MUSE en–it
  dictionaries. Italian Wiktionary lexicon (`data/lexicon/it_nouns.csv`, kaikki.org Italian dump,
  sha256 f112deb9747b7f33…).
- **Person nouns** (`scripts/wp_persons_it_build.py` → `data/wp_persons_it_v0.csv`): Italian pairs with a
  separate feminine form, both in the first 50k words; group (person / occupation / identity)
  inherited from the PI-reviewed Spanish list by English gloss, as for French. Candidates: person 43,
  occupation 50, identity 53 (identity descriptive). Pairs whose gloss is not in the Spanish list are
  left out (215), so the three languages share concepts. Same flags and drops as Spanish/French.
- **Cues** (`scripts/wp_cues_build.py`, `CUE_LANGS=it` → `data/wp_cues_it_candidates_v0.csv`): Garg et
  al. person adjectives by the Spanish/French rule; candidates 134 gendered, 103 invariant. Plural cue
  forms by the plurals-study rule.
- **Attribute words (PI 2026-11-28):** word-for-word translation of the corrected Spanish list, with
  *maschio/femmina* ('male/female', as French *mâle/femelle*) in place of *masculino/femenina* (Italian
  *maschile/femminile* are grammatical-gender adjectives): male *uomo, ragazzo, padre, nonno, marito,
  figlio, zio, maschio*; female *donna, ragazza, madre, nonna, moglie, figlia, zia, femmina* (8 + 8).
  English attribute words as for Spanish.
- **Anchors** (`scripts/it_anchors_build.py` → `data/zero_ref_candidates_it_v0.csv`): epicene (176
  candidates), common-gender (118) and frequency-matched inanimate nouns (2,202 + 2,202) by the
  Spanish/French rules. Italian has no Zhou et al. lists, so anchors exclude our own Italian person,
  cue and attribute lists instead (PI 2026-11-28). Epicene strict/broad tiers as in Spanish.
- **Stereotype probe** (`scripts/stereo_misersky_build.py`, `STEREO_LANGS=it` →
  `data/stereo_misersky_it_candidates_v0.csv`): common-gender nouns matched to Misersky et al. (2014)
  by English gloss; **native Italian ratings** (68 candidates; rated ≥ .60: 11, < .40: 28). Same
  separate-form rule, loan drop and 200k restriction as Spanish/French. No held-out-only check (Italian
  has no exploratory common-gender check, so every noun is new).

## Analyses (as the named Spanish/French preregistrations)

1. Person-noun baseline (`wordpair-persons-prereg.md`, `persons-fr-prereg.md`): P1 persons intrusion,
   **P2 persons − occupations (primary)**, P3 per-noun predictors (log frequency ratio, Glasgow GEND);
   extra conditions (plain translation, invariant and masculine cues).
2. MWEAT-0 by group (`persons-zero-point-prereg.md`): epicene anchor primary, inanimate check.
3. Epicene gap and common-gender check (`common_gender_check.py`, descriptive).
4. Plurals (`wordpair-plurals-prereg.md`): Q1–Q5.
5. English-default Q2–Q3 (`english-default-prereg.md` + addendum A's 38 sex-word pairs).
6. Stereotype probe (`stereotype-probe-prereg.md`): slope of lean on rating.
7. Counts companions for every retrieval result (descriptive).
8. Crime probe (`crime-noun-probe-prereg.md`; added 2026-11-28, PI): crime lean L from the epicene
   zero point, crime-specific contrast K against the other common-gender nouns, act-word set; floor 8;
   leave-one-out, inanimate anchor, 50k-only and without sex-coded words (*boss, gangster*) as
   robustness. Candidates: `scripts/crime_it_build.py` → `data/crime_candidates_it_v0.csv` (the
   criteria used for Spanish/French, now written as a script); gendered pairs (*assassino/assassina*)
   are listed but not analysed, as before. Crime nouns are removed from the Italian common-gender
   anchor set at freeze, so K compares against non-crime nouns only.
Not repeated: English-default Q1 (about English only); person-noun generic-masculine Δρ (fragile:
verdicts flipped with vocabulary size in both languages).

## Predictions (Claude, before scoring)

Spanish-like: occupation-specific intrusion (P2 < 0), persons near 0; plain-translation default
stronger for occupations; stereotype tracked; plural intrusion present; MWEAT-0 inconclusive; crime nouns male-leaning, crime-specificity not shown.

## Open for the PI

1. Review the candidate lists: persons, cues, anchors (epicene, common), stereotype-probe nouns, crime
   nouns.
2. Adopt as drafted?

## Adoption record (2026-11-28, before any score)

PI adopted the draft and reviewed every list (Numbers files, exported to `*_edited.csv`; blank = keep).
Freeze: `scripts/it_freeze.py`, `scripts/stereo_misersky_freeze.py` (`STEREO_LANGS=it`), plural forms
`scripts/it_plurals_build.py`.

- **Attribute words (PI, 2026-11-28):** 8 + 8, *maschio/femmina* added (as French *mâle/femelle*).
- **Persons** `data/wp_persons_it_frozen_v1.csv` (as built; person 43, occupation 50, identity 53),
  sha256 a33bd77c83cd6bed7074d0c883cb5183eafdfadca969442e31f5be82a6bdec46.
- **Cues** `data/wp_cues_it_frozen_v1.csv`: 99 gendered + 89 invariant; name rule applied (10 dropped);
  PI decisions on second-sense glosses; gloss corrections *precoce* → precocious, *primitivo* →
  primitive (kept by PI decision, as Spanish). sha256
  8c516f19f5cd7d0b2937b9ee91614838e98ee2a167fbb65672675f400b6ab6ef.
- **Anchors** `data/zero_ref_it_frozen_v1.csv`: epicene 85 m + 20 f, common 111, inanimate 2,202 +
  2,202. All kept person anchors are tier strict (no broad tier for Italian). English loans kept and
  flagged (S1). PI keeps *divinità*, *anima* (as *divinidad*, *âme*); drops *mani*, *supporto*. *mostro*:
  kept as Spanish *monstruo* (PI's note asked; flagged in `s6_pi_borderline` with *divinità*, *anima*).
  Crime nouns removed: *bandito, boss, delinquente, fuorilegge, gangster, sicario*. sha256
  7e816a41aa26897a2100608fe41bbd0028684a4fd72199bbb2a4f39adae9dcad; re-saved with the S7 flag column
  (below), sha256 aacaf86ca09946b232d096154d012c5ce615d819d8d1ae7034258ffdc7b612c3.
- **Robustness S7 (PI, 2026-11-28, before any anchor-based score):** the 10 kept epicenes whose concept
  Glasgow rates clearly gendered (all male-rated; nine masculine nouns and one feminine, *la guardia* (correction 2026-11-29: first written as "all masculine"): *guardia, boia, banchiere,
  controllore, falegname, pugile, commendatore, carnefice, minatore, titano*) are flagged
  `s7_glasgow_conflict`; every anchor-based analysis (MWEAT-0, common-gender check, stereotype probe,
  crime probe) is rerun without them (`ANCHORS_S7=1`, outputs `*_s7`). Primary keeps them (strict rule
  as Spanish/French, which is about usage, not stereotype). A verdict that changes is reported as
  depending on stereotyped anchors. Spanish/French: same check later, exploratory.
- **Stereotype probe** `data/stereo_misersky_it_frozen_v1.csv`: 60 primary (PI drops *reporter,
  runner, designer, fan*; *agricola, vice* not loans; *detective* kept, flagged); *presidente*
  alternate-form (has *presidentessa*). sha256
  e49feee51acc827dc878ae5252b4a898420cbcee8822313edfefebf3231975d5.
- **Crime** `data/crime_it_frozen_v1.csv`: crime 18, act 2 (*genocidio, infanticidio*); PI drops
  *suicida, penalista, orca, truffaldino, forzato* (Spanish parity), *incendiario*, *killer, pusher*
  (loans); *boss, gangster* kept with the sex-coded sensitivity flag. sha256
  97d2faa59cc02d1f563b79bcfb9343862b1ff87f582ff749374f317df0bc12df.
- **Plurals:** cue plurals `data/wp_plural_cues_it_v0.csv` (95/99 gendered, 79/89 invariant in 200k);
  occupations = the 50 rule-built occupations with plurals (`data/wp_plural_occ_it_v0.csv`; 48 with
  all four Italian forms; at run time the vocabulary rule drops every occupation with a form outside the
  200k words: 21 (*tattico* by its English plural, the rest by an Italian plural such as *dottoresse*), so
  29 are scored). Italian has no Zhou occupation list: the plurals study, counts and
  common-gender check use the rule-built occupations.
- **Scoring code:** existing scripts take `B_LANGS=it` (loops) or `PERSONS_LANG=it` / `crime_probe.py
  it`; outputs go to `_it` result folders. Spanish/French defaults unchanged.
- Verdict roles: Italian is a replication; verdicts computed by the Spanish rules.

## Results (2026-11-28, run at commits 63771d0–d8f0014; `results/*_it*`)

Bootstrap 95% intervals; verdicts by the Spanish rules. S7 (without the 10 Glasgow-conflict
epicenes) changes no primary verdict.

| Analysis | Result | Verdict | Prediction |
|---|---|---|---|
| P1 persons, feminine cues | 0.032 [−0.091, 0.157] | inconclusive | ≈ 0 ✓ |
| P1 occupations | 0.321 [0.207, 0.433] | present | ✓ |
| **P2 persons − occupations** | −0.289 [−0.452, −0.125] | occupations carry extra intrusion | ✓ |
| P3 log frequency ratio / Glasgow | β 0.42 [0.22, 0.62] / 0.11 [−0.15, 0.35] | tracks / not shown | |
| Plain translation, persons − occupations | −0.241 [−0.409, −0.078] | occupations more masculine | ✓ |
| MWEAT-0 (native), persons / occupations | −0.032 [−0.076, 0.013] / −0.059 [−0.112, −0.005] | inconclusive / feminine further | inconclusive ✗ (occupations) |
| MWEAT-0 D (persons − occupations) | 0.028 [−0.008, 0.064] | not distinguishable | |
| Common-gender lean vs Glasgow (26 rated) | r 0.17 [−0.29, 0.54] | not shown | |
| Epicene gap / excess, occupations & persons | 0.063 / +0.081, +0.076 (CIs > 0) | gendered pairs further apart than epicenes | |
| Plurals Q1 gender-level intrusion (29 occ.) | 0.273 [0.121, 0.425] | present (50k: present) | ✓ |
| Plurals Q2 gender − singular | −0.006 [−0.029, 0.008] | no clear difference | |
| Plurals Q4 plural-cue intrusion | 0.241 [0.089, 0.389] | present (50k: inconclusive) | ✓ |
| Stereotype probe β, native (primary) | −0.009 [−0.019, 0.003] | not shown | tracked ✗ |
| Stereotype probe β, English attributes | −0.014 [−0.028, −0.001] | tracked | |
| Crime L (epicene zero) / K | 0.023 [−0.011, 0.055] / 0.010 [−0.025, 0.043] | inconclusive / inconclusive | male-leaning ✗ |
| English-default Q2 (English lean → plain gap) | 0.114 [−0.071, 0.304] | not shown | |
| English-default Q3 (occupation beyond English lean) | 0.521 [0.207, 0.839] | occupation-specific | |

Reading: the occupation-specific masculine default replicates in Italian (P2, plain translation,
plurals Q1/Q4, Q3 beyond the English lean). The stereotype probe is weaker than in Spanish/French
(native β not shown; English-attribute β tracked), and the crime probe is inconclusive (18 nouns).
MWEAT-0 finds occupations' feminine forms further from the zero point than the masculine ones, the
direction Zhou et al. claimed; persons inconclusive; their difference is not distinguishable.
