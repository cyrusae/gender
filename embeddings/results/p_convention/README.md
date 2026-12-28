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

## 10,000 re-splits and a within-pair swap null (exploratory, 2026-12-28)

`PCONV_N=10000 PCONV_PAIRED=1` (script change committed before running, 8def46f) → `p_convention_n10000_paired.csv`.
Re-partition = the released test (masculine and feminine forms shuffled across pairs). **Within-pair** = each
occupation's two forms swap places with probability 1/2, the exchangeable unit for paired forms (Phipson & Smyth's
condition). Both nulls are bounded by the same maximum, so under "≥" each p is the share of draws whose totals
have opposite signs. Monte Carlo standard error at p ≈ 0.05 with 10,000 draws: about 0.002.

| Lang | Lists | Space | MWEAT | Re-partition, ">" | Re-partition, "≥" | Within-pair, ">" | Within-pair, "≥" |
|---|---|---|---|---|---|---|---|
| ES | published | Original | 3.692 | 0.000 | 0.0007 | 0.000 | 0.005 |
| ES | published | Shift Ori | 0.309 | 0.751 | 0.751 | 0.820 | 0.820 |
| ES | corrected | Original | 1.919 | 0.0002 | **0.053** | 0.000 | **0.152** |
| ES | corrected | Shift Ori | 2.113 | 0.024 | 0.025 | 0.109 | 0.116 |
| FR | published | Original | 2.396 | 0.0002 | 0.0004 | 0.004 | 0.009 |
| FR | published | Shift Ori | 0.065 | 0.0005 (rotated 0.134) | 0.940 | 0.0007 (rotated 0.034) | 0.944 |
| FR | corrected | Original | 1.673 | 0.005 | 0.015 | 0.019 | **0.068** |
| FR | corrected | Shift Ori | 0.453 | 0.415 (rotated 0.480) | 0.501 | 0.511 (rotated 0.608) | 0.623 |

**Reading.**
1. Spanish corrected Original under the released re-partition with "≥" is 0.053 (1,000 draws gave 0.061):
   just above 0.05, borderline rather than clearly significant.
2. Under the within-pair null, **with the corrected lists, neither language's Original MWEAT is significant**
   (ES 0.152, FR 0.068). With Zhou et al.'s published lists both are (0.005, 0.009). Consistent with MWEAT-0's
   "not established" verdict, by a different route.
3. The reversal holds under both nulls: with the corrected Spanish list, Shift Ori comes out with a smaller p
   than Original (0.025 vs 0.053; within-pair 0.116 vs 0.152), because Shift raises the statistic (1.92 → 2.11).
4. The strict ">" values after Shift remain rounding noise under both nulls (French published Shift Ori: 0.0005
   vs 0.134 after a rotation that changes nothing; within-pair 0.0007 vs 0.034).
Our verdicts (MWEAT-0) use bootstrap intervals and don't depend on any of this.
