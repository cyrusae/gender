# Generic masculine (Spanish), correction rerun without *jefe* and *secretario* (2026-12-21)

The frozen plural list `data/wp_persons_es_plurals_v0.csv` has *jefe → jefes/jefes* and
*secretario → secretarios/secretarios*: the feminine-plural slot holds the masculine plural (a tag
lookup slip in `wp_persons_plurals.py`, found while building the person plurals for the plurals
intrusion test). Both pairs were in the occupation group. Rerun with
`GENMASC_EXCLUDE=jefe,secretario` (same script, same seed; the list itself is not edited).

**No verdict changes** (`readings.json` identical except n: occupations 91 → 89, no flagged 49 → 47).

| Set | Measure | Original | Corrected |
|---|---|---|---|
| all | occupation Δρ (G1) | 0.462 [0.050, 1.175] | 0.506 [0.110, 1.210] |
| all | occupation G2 margin interval | −0.040 … 0.057 | −0.041 … 0.055 |
| all | persons − occupations Δρ (G3, descriptive) | −0.172 [−0.488, 0.016] | −0.216 [−0.528, −0.043] |
| no flagged | occupation Δρ | 0.497 [0.093, 1.329] | 0.574 [0.178, 1.372] |
| no flagged | persons − occupations Δρ | −0.283 [−0.746, −0.041] | −0.359 [−0.797, −0.146] |

Person rows are unchanged. The broken pairs had F_p = M_p, which pulled the occupation ρ_f down; removing
them strengthens the occupation generic-masculine reading slightly, and the descriptive
persons − occupations difference (all nouns) now has an interval excluding 0. The 50k-vocabulary
sensitivity was not rerun.
