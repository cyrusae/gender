# MWEAT p-values: strict ">" versus "≥" (exploratory, 2026-12-26; B1, Z10)

`scripts/p_convention.py` (committed before running). WEAT's p-value as defined by Caliskan et al. (2017; the
formula is strict although their prose says "(or greater)") and implemented in Zhou et al.'s code counts
re-partitions with a statistic strictly greater than the observed one. Standard permutation practice
(Phipson & Smyth 2010; Hemerik & Goeman 2018) counts "≥", observed split included, so p is never 0.
1,000 re-partitions, random.seed(520) as the notebook; released centring, SVC direction; ties = within 1e-9.

| Language | Lists | Space | Statistic | p, strict | p, ≥ | Exact ties |
|---|---|---|---|---|---|---|
| ES | published | Original | 3.692 | 0.000 | 0.001 | 0.1% |
| ES | published | Shift Ori | 0.309 | 0.757 | 0.757 | 75.7% |
| ES | corrected (*tío*, *femenino*) | Original | 1.919 | 0.000 | **0.061** | 6.1% |
| ES | corrected | Shift Ori | 2.113 | 0.031 | 0.034 | 3.4% |
| FR | published | Original | 2.396 | 0.000 | 0.001 | 0.1% |
| FR | published | Shift Ori | 0.065 | **0.000** (rotated: 0.148) | **0.945** | 94.5% |
| FR | corrected | Original | 1.673 | 0.002 | 0.015 | 1.5% |
| FR | corrected | Shift Ori | 0.453 | 0.415 (rotated: 0.476) | 0.499 | 49.9% |

"Rotated" = the same space multiplied by a random orthogonal matrix, which leaves every dot product unchanged
up to floating-point rounding (as an orthogonal alignment does): under the strict rule it moves French Shift
Ori from 0.000 to 0.148, so the strict p-values among ties are rounding noise. Under "≥" they are stable.

**Why ties.** If a split's masculine and feminine totals have opposite signs, MWEAT = |Σ over all words|, the
same for every such split. Under "≥" the p-value is therefore the share of random splits whose totals have
opposite signs (plus any larger values, of which there are none when the observed totals themselves have
opposite signs).

**Reading.** (1) The strict rule is WEAT's own, not an error in Zhou et al.'s code. (2) Before mitigation the
guarantee (B1) is the statistic's; "≥" only turns the printed 0 into the smallest attainable value, except
that with the corrected Spanish list 6.1% of splits tie, so "≥" gives p = 0.061, not significant at 0.05.
(3) After Shift the rule decides the result: French Shift Ori is p = 0.000 strict but 0.945 under "≥"; the
notebook's saved 0.019 and Table 1's values are rounding among ties. Our own verdicts (MWEAT-0) use bootstrap
intervals and do not depend on this.
