# Corrected attribute lists with *femenino*: PRIMARY from 2026-12-21 (deviation; decisions.md)

The corrected Spanish list now restores Project Implicit's *femenino* (Zhou et al. changed it to *femenina*;
upstream Z37): *hombre, niño, padre, masculino, abuelo, esposo, hijo, tío* / *niña, femenino, tía, hija,
esposa, mujer, madre, abuela*. This folder holds the new corrected outputs for the seven studies whose
per-study folders are **frozen with Zhou's published lists** (`c1_es`, `crime_probe_es`, `gvalnorm_es`,
`zhou_construct.json`, `zhou_sec43_44`, `zhou_shift_es`, `zhou_zero_point_es`). Their previous corrected
outputs (*tío* + *femenina*) are in `../attrfix_sensitivity/`, now the sensitivity. Studies run after
2026-11-11 were overwritten in place; their *femenina* versions are in `../femenina_sensitivity/`.
Logs: `../femenino_rerun_logs/`; runner `scripts/femenino_rerun.sh`.

## Verdict changes (*femenina* → *femenino*)

| Study | Change |
|---|---|
| Zhou zero point (paper A), Spanish, Shift Ori, native, **common-gender anchors** (a check, not primary) | inconclusive → "offset explains raw statistic" (A −0.55 [−2.89, 1.61] → −0.38 [−2.49, 1.65]; raw 1.82 → 2.11). Primary (strict epicenes) unchanged: Original −1.90 → −1.86 [−5.42, 1.45], Shift Ori 2.16 → 2.18, both inconclusive. |
| Person-noun MWEAT-0 (paper B), **no-flagged-nouns** sensitivity, persons − occupations | not distinguishable → occupation-specific (0.027 [−0.000, 0.055] → 0.028 [0.001, 0.056]; borderline). Primary (all nouns) unchanged: 0.012 → 0.015 [−0.008, 0.037]. |

No other verdict changes (29 result files compared).

## Numbers that change for the write-ups

| | *femenina* | *femenino* |
|---|---|---|
| **Table 1, Spanish, corrected list: Original → Shift Ori** | 2.25 → 1.82 (−19%) | **1.92 → 2.11 (+10%: Shift does not reduce it)** |
| C1 Spanish retention after Shift | 84% | 82% (survives) |
| ValNorm Spanish β_H, native attributes (original) | 0.252 | 0.240 (verdicts unchanged) |
| Crime probe Spanish L (native, main) | 0.039 [0.008, 0.070] | 0.038 [0.008, 0.068] (male-leaning) |
| §4.4 correlation (published 58 pairs) | 0.462 / 0.455 | 0.471 / 0.470 |
| Stereotype probe Spanish β (native) | −0.022 | −0.022 [−0.036, −0.008] (tracked) |
| Inanimate symmetry Spanish A (native) | 0.0007 | −0.0007 [−0.0088, 0.0071] (inconclusive) |
