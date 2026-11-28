# Italian replication of paper B (pre-registration)

*Status: **DRAFT 2026-11-28**, for PI review. Nothing has been scored. Lists are candidates (v0)
awaiting PI review.*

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
- **Attribute words (PI 2026-11-28):** word-for-word translation of the corrected Spanish list, without
  the *masculino/femenina* pair (Italian *maschile/femminile* are grammatical-gender adjectives):
  male *uomo, ragazzo, padre, nonno, marito, figlio, zio*; female *donna, ragazza, madre, nonna, moglie,
  figlia, zia* (7 + 7). English attribute words as for Spanish.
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
