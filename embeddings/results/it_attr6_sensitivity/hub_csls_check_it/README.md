# Hubness, CSLS retrieval and the epicene gap: French and Italian (exploratory, 2026-12-21)

Same script as the Spanish check (`scripts/hub_csls_check.py`, `PERSONS_LANG=fr|it`, commit before
running); Spanish results and method in `../hub_csls_check/README.md`. Nothing here is pre-registered.
The same text is in `results/hub_csls_check_fr/` and `results/hub_csls_check_it/`. The cosine rows
reproduce the singular person results (`wordpair_persons{_fr,_it}/p1_p2.csv`).

## 1. Epicene gap (masculine minus feminine strict epicenes' lean)

| | Native attributes (corrected) | English attributes | n m / f |
|---|---|---|---|
| Spanish | 0.061 [0.025, 0.094] | 0.046 [0.013, 0.081] | 17 / 17 |
| French | 0.061 [0.038, 0.088] | 0.048 [0.019, 0.077] | 74 / 23 |
| Italian | 0.063 [0.033, 0.091] | 0.060 [0.027, 0.092] | 79 / 17 |

Grammatical gender alone moves a lean by about 0.06 in all three languages. (The zero point averages
the masculine and feminine epicene means with equal weight, so this cancels there by design.)

## 2. Hubness (N10 over the first 50k English words)

| | Group | n | median hub m / f | masculine bigger hub | Spearman(log hub ratio, intrusion) |
|---|---|---|---|---|---|
| French | person | 40 | 8.5 / 3.5 | 72% | 0.53 (p < 0.001) |
| French | occupation | 41 | 13 / 7 | 76% | 0.22 (p = 0.17) |
| Italian | person | 43 | 7 / 5 | 53% | 0.57 (p < 0.001) |
| Italian | occupation | 50 | 10 / 5 | 56% | 0.32 (p = 0.02) |

As in Spanish, the masculine form is usually the bigger hub, and the hub ratio tracks intrusion
(more weakly for occupations).

## 3. CSLS retrieval: feminine-cue intrusion, cosine → CSLS

| | Persons | Occupations | Persons − occupations (P2) |
|---|---|---|---|
| Spanish | −0.005 → −0.080 [−0.150, −0.009] | 0.290 → 0.194 [0.122, 0.266] | −0.294 → −0.275 [−0.367, −0.181] |
| French | 0.088 → −0.043 [−0.161, 0.076] | 0.320 → 0.194 [0.065, 0.321] | −0.232 → −0.237 [−0.403, −0.068] |
| Italian | 0.032 → −0.001 [−0.105, 0.108] | 0.321 → 0.251 [0.145, 0.357] | −0.289 → −0.252 [−0.397, −0.107] |

**Reading.** Correcting for hubness shrinks occupation intrusion by a fifth to two fifths but leaves it
present in all three languages, and the occupation-specific gap (P2) is essentially unchanged: it is
not a hubness artefact. Person intrusion moves toward zero or slightly negative. Other conditions
(masculine, invariant cues, plain translation) in `csls_retrieval.csv`.
