# omrani_table2: raw values and corrected Spanish list for the Omrani erasure arm (exploratory)

PI request 2026-12-29, for paper C's erasure table. **Exploratory, not pre-registered.** The
pre-registered results and verdicts (`docs/gvalnorm-prereg.md`, `docs/inanimates-it-prereg.md`)
stand as they are.

Scripts (committed before running: 227dff5, bc8bf74):

- `scripts/omrani_table2.py raw`: the saved dumps (`results/gg_dump_{es,fr,it}/`), scored as
  `gvalnorm_omrani.py` does (same `sc()`, `fit()`, nouns at 50k and 200k, training-pair words
  dropped). It adds three values at 50k, before and after erasure:
  - **gap**: mean s of masculine nouns minus mean s of feminine nouns, in raw cosine units;
  - **sd**: the SD of s (ddof 1);
  - **bH_raw**: β_H × sd, i.e. β_H in raw units.
- `scripts/omrani_table2_es_rerun.py`: reruns `gg_dump.py`'s Spanish procedure (bugs-fixed inputs,
  14 and 28 iterations) with *tío* and *femenino* added to the dumped words. Output goes to
  `es_rerun/` (the `.npz` files are git-ignored; the executed notebooks are tracked).
  `omrani_table2.py es_rerun` then scores the **released** list (*tio*, *femenina*; O19) and the
  **corrected** list (*tío*, *femenino*; decisions 2026-12-21) from the same erasure. The erasure
  is fitted on noun pairs only, so the attribute list changes only the scoring.

## Check against the prereg (Spanish 14/28, French 27)

- **Exact matches:** n (460 and 510), every SD and every before-gap.
- **Last-digit differences:** raw β_H and one after-gap differ by up to 0.0001 in the last printed
  digit (Spanish 28 after: 0.00750 here vs 0.0076; French before: 0.00634 vs 0.0064; Spanish 14
  after-gap: 0.0315 vs 0.032).
- **Likely cause:** the prereg's raw table was computed by hand from rounded inputs and not
  saved. No alternative definition reproduces it better: SD at 200k, keeping the training-pair
  words, ddof 0 and a direct raw-unit regression were all tried.
- **Tolerance used (PI 2026-12-29):** gap and SD within ±0.001, raw β_H within ±0.0001, n exact.
  The values here are the exact ones; the prereg's table is left unedited.

## Raw values at 50k (`raw_fits.csv`)

| | n | gap before → after | SD before → after | raw β_H before → after |
|---|---|---|---|---|
| es 14 | 460 | 0.112 → 0.031 | 0.060 → 0.028 | 0.0081 → 0.0072 |
| es 28 | 460 | 0.112 → 0.032 | 0.060 → 0.030 | 0.0081 → 0.0075 |
| fr 27 | 510 | 0.092 → 0.004 | 0.052 → 0.024 | 0.0063 → 0.0066 |
| it 19 | 745 | 0.136 → 0.020 | 0.074 → 0.027 | 0.0079 → 0.0078 |
| it 30 | 745 | 0.136 → 0.015 | 0.074 → 0.027 | 0.0079 → 0.0083 |

- The Italian standardised verdicts reproduce the pre-registered ones: β_G is reduced
  (1.82 → 0.72 / 0.52) and β_H survives (0.11 → 0.29 / 0.31), at both 50k and 200k.
- The raw-gap reduction is −72% in Spanish, −95% in French and −86% / −89% in Italian.
- Raw β_H is unchanged in all three languages.

## Spanish, released vs corrected list (`es_rerun_*.csv`)

**The rerun reproduces the saved run exactly** on the released list: every value to four
decimals, and held-out accuracy 0.519 / 0.526. Run-to-run variation (O10) did not show up here.

At 50k (n = 460), each list's "after" is compared with that list's own "before":

| | released, 14 | released, 28 | corrected, 14 | corrected, 28 |
|---|---|---|---|---|
| β_G before | 1.826 [1.754, 1.907] | 1.826 | 1.792 [1.723, 1.869] | 1.792 |
| β_G after | 1.079 [0.950, 1.211] **survives** | 1.045 [0.915, 1.179] **survives** | 0.884 [0.736, 1.030] **reduced** | 0.865 [0.715, 1.012] **reduced** |
| β_H before | 0.133 [0.084, 0.178] | 0.133 | 0.137 [0.085, 0.185] | 0.137 |
| β_H after | 0.261 [0.170, 0.334] survives | 0.255 [0.163, 0.330] survives | 0.267 [0.170, 0.350] survives | 0.261 [0.164, 0.346] survives |
| gap | 0.112 → 0.031 | 0.112 → 0.032 | 0.095 → 0.023 | 0.095 → 0.024 |
| SD of s | 0.060 → 0.028 | 0.060 → 0.030 | 0.052 → 0.024 | 0.052 → 0.026 |
| raw β_H | 0.0081 → 0.0072 | 0.0081 → 0.0075 | 0.0071 → 0.0065 | 0.0071 → 0.0068 |

At 200k (n = 1,005), the verdicts agree with 50k:

- released: β_G 1.796 → 0.995 / 0.969 (survives), β_H 0.140 → 0.277 / 0.275 (survives);
- corrected: β_G 1.751 → 0.783 / 0.780 (reduced), β_H 0.154 → 0.300 / 0.300 (survives).

**One verdict changes.** Under the corrected list, Spanish β_G goes from "survives" to "reduced".
This is a threshold crossing, not a large change:

- "Survives" requires the after-value to be at least half the before-value (`gvalnorm_run.verdict`).
- After/before is 0.59 / 0.57 with the released list and 0.49 / 0.48 with the corrected one
  (200k: 0.55 / 0.54 vs 0.45 / 0.45).
- In raw units the two lists tell the same story: erasure removes 72% (released) or 75–76%
  (corrected) of the gap.
- β_H survives under both lists, and raw β_H is about unchanged under both.

## Reporting (PI 2026-12-30)

Paper C leads with the corrected list, labelled a deviation from the prereg and exploratory. The
pre-registered released-list result sits beside it in the same table, with after/before ratios and the raw gap
(`docs/decisions.md`, 2026-12-30).
