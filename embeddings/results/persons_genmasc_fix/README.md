# Generic masculine (Spanish), corrected forms *jefas*/*secretarias* (2026-12-21)

The frozen plural list repeated the masculine plural as the feminine plural for *jefe* and
*secretario* (see `../persons_genmasc_excl/README.md`). This run keeps both pairs with the feminine
headword's own plural (`GENMASC_FIX=1`), i.e. the frozen rule correctly applied. Proposed as the
primary result for paper B (PI to confirm), with the original and the dropped-pairs run as
sensitivities. **No verdict changes** (`readings.json` identical to the original).

| Set | Measure | Original | Forms fixed | Pairs dropped |
|---|---|---|---|---|
| all | occupation Δρ | 0.462 [0.050, 1.175] | 0.493 [0.087, 1.203] | 0.506 [0.110, 1.210] |
| all | persons − occupations Δρ | −0.172 [−0.488, 0.016] | −0.203 [−0.511, −0.029] | −0.216 [−0.528, −0.043] |
| no flagged | occupation Δρ | 0.497 [0.093, 1.329] | 0.547 [0.163, 1.367] | 0.574 [0.178, 1.372] |
| no flagged | persons − occupations Δρ | −0.283 [−0.746, −0.041] | −0.333 [−0.786, −0.123] | −0.359 [−0.797, −0.146] |
