# Italian analyses with Project Implicit Italy's 6 + 6 attribute words (exploratory, 2026-12-22)

PI request. Our pre-registered Italian attribute words are an 8 + 8 translation of the corrected Spanish list
(*uomo, ragazzo, padre, nonno, marito, figlio, zio, maschio* / *donna, ragazza, madre, nonna, moglie, figlia,
zia, femmina*). Project Implicit Italy's Gender-Science list is 6 + 6 (*Uomo, Padre, Maschio, Nonno, Marito,
Zio* / *Femmina, Zia, Moglie, Donna, Madre, Nonna*; no boy/girl, no son/daughter;
`citation-audit/FOLLOW-UPS.md` §1). Omrani & Caliskan's paper prints the 6 + 6, their notebook uses an 8 + 8
(O20). Every Italian native-attribute analysis was rerun with the 6 + 6 in a sandbox copy
(`scripts/it_attr6_sensitivity.sh`); outputs here, logs `*.log`. (`gvalnorm_it/` also contains the unchanged
Omrani-arm files copied with the folder; only `gvalnorm_fits.csv`/`gvalnorm_verdicts.csv` are 6 + 6.)

**One pre-registered verdict changes:** MWEAT-0 for Italian occupations, −0.059 [−0.112, −0.005] "feminine
further" → −0.050 [−0.114, 0.016] inconclusive. The point estimate barely moves; the interval widens because
the bootstrap resamples fewer attribute words. Same in the S7 and no-flagged subsets (no-flagged D:
occupation-specific → not distinguishable). Unchanged: persons (inconclusive), persons − occupations (not
distinguishable), stereotype probe (not shown, β −0.009 → −0.008), crime lean (inconclusive, 0.023 → 0.024),
common-gender check, ValNorm Italian-attribute arm (0.168, tracks), symmetry (inconclusive), epicene gap
(0.063 → 0.062).

Reading: the Italian "occupations sit feminine-further" verdict depends on the attribute list (on including
*ragazzo/ragazza* and *figlio/figlia*), so it should be reported as not robust to the list.
