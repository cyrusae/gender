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

## Added 2026-12-29: the zero-point sensitivity cells (appendix H.9, H.10)

The *femenino* rerun did not include the sandbox variants of the Spanish zero point (`results/list_audit/`,
`results/epicene_check/`), so paper A's H.9 and H.10 still showed *tío*-only values. They were rerun the same way:
a sandbox copy of `scripts/` and `data/`, `scripts/zhou_zero_point.py es` unchanged, one input edited per variant.
Each sandbox was first run with `ZHOU_ATTR=corrected_femenina` and reproduced the published *tío*-only cell exactly
(−1.22 [−4.05, 1.29]; −2.22 [−5.86, 1.10]; V2 −2.00 epicene / −1.74 inanimate), then with the final list.
Outputs in `variants_zero_point_es/`.

| Variant (input edit) | *tío* only | ***tío* + *femenino*** |
|---|---|---|
| `clean42_occupations`: Spanish occupation file filtered to the 42 kept (`clean_keep` in `data/occupation_mapping_v1.csv`, minus the 12 masculine-side flags: *director, editor, constructor, trabajador, conductor, autor, consejero, bailarín, animador, cazador, maestro, secretario*) | −1.22 [−4.05, 1.29] | **−1.24 [−4.05, 1.25]** inconclusive |
| `epicene_v1`: *cría*, *hada* removed from `data/zero_ref_es_frozen_v1.csv` | −2.22 [−5.86, 1.10] | **−2.21 [−5.86, 1.12]** inconclusive |
| `epicene_v2`: also *pauta*, *procuraduría*, *defensoría* (12 strict feminine epicenes, below the floor of 15, so the inanimate anchor is primary) | −1.74 [−5.96, 2.26] (epicene −2.00) | **−1.49 [−5.86, 2.74]** inconclusive (epicene −2.04) |

Native attributes, original space. English-attribute and French cells don't use the Spanish attribute list and
are unchanged. No verdict changes.
