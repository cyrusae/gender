# Omrani Sabbaghi & Caliskan (2022), Spanish, with the attribute-word corrections (exploratory, 2026-12-22)

PI request (and `citation-audit/TODO.md`). Their notebook as released (`scripts/gg_attrfix.py`, committed
before running), Spanish, 14 iterations (notebook default) and 28 (the iteration their tables match, O6).
The erasure is fitted on noun pairs only, so it is the same for every variant; GG-WEAT and GenS are then
recomputed with their own `perform_weat` (10,000 permutations; p one-sided as in their code) for each
attribute variant. The "released" rows reproduce the notebook's own in-loop values exactly.

| Variant | Words | GG-WEAT d, before → after (14 / 28 iter.) | GenS d, before → after (14 / 28) |
|---|---|---|---|
| released | *tio*, *femenina* (Zhou et al.'s list; O19) | 1.831 → 1.325 / 1.275 (p 0.002 / 0.004) | −0.320 (p 0.83) → −0.035 / −0.005 |
| tio_fix | *tío*, *femenina* | 1.834 → 1.362 / 1.313 | −0.305 → 0.006 / 0.042 |
| fem_fix | *tio*, *femenino* (Project Implicit's form, Z37) | 1.810 → 1.130 / 1.116 (p 0.008 / 0.009) | −0.294 → 0.073 / 0.077 |
| both | *tío*, *femenino* | 1.816 → 1.169 / 1.156 (p 0.007) | −0.274 → 0.122 / 0.131 (p 0.36 / 0.34) |
| pair_dropped | *tío*, without *masculino/femenina* (7 + 7) | 1.825 → 1.231 / 1.199 | −0.299 → 0.040 / 0.065 |

**Reading.** No conclusion changes. GG-WEAT stays significant after erasure under every list (grammatical
gender is reduced, not removed), and is lowest with *femenino* (≈ 1.12–1.17 against 1.28–1.33 as released),
so the source-faithful list makes the erasure look somewhat more effective. GenS is not significant before
erasure under any list (p ≈ 0.8) and is near 0 after; with both corrections it ends slightly positive (0.13),
far from significance. Their Spanish "reversed, then neutral" description holds under every variant.
(Their tables' iteration-28 GG value is 1.235; this rerun gives 1.275, the run-to-run variation already noted
in O6.)
