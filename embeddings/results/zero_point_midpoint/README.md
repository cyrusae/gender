# MWEAT's zero: origin vs the attribute lists' midpoint (exploratory, 2026-12-26)

`scripts/zero_point_midpoint.py` (11bb50a, committed before this run; the same computation was first run inline
on 2026-12-26 with identical numbers). Prompted by draft §3.1 ("midpoint") vs §4.2 ("origin").

MWEAT scores a word as s(w) = w · (Ā − B̄), so s = 0 on the hyperplane through the **origin** perpendicular to the
attribute axis. The lists' midpoint (Ā + B̄)/2 has s = (|Ā|² − |B̄|²)/2, which is zero only if the two mean vectors
have equal length. They don't: the female mean is longer in every case, so the midpoint sits on the female side.

| Lang | Lists | ‖Ā‖ (male) | ‖B̄‖ (female) | s(midpoint) | occupations: median \|s\| | occupations: range |
|---|---|---|---|---|---|---|
| ES | published | 0.696 | 0.782 | −0.063 | 0.063 | [−0.215, 0.096] |
| ES | corrected (*tío*, *femenino*) | 0.739 | 0.778 | −0.029 | 0.076 | [−0.188, 0.115] |
| FR | published | 0.672 | 0.752 | −0.057 | 0.063 | [−0.186, 0.081] |
| FR | corrected (de-duplicated, no names) | 0.702 | 0.751 | −0.035 | 0.074 | [−0.173, 0.101] |

**Reading.** §4.2's "origin" is correct; §3.1's "midpoint" is wrong. The two zeros are not close: the gap is about
the size of a typical occupation word's score (median |s|, 0.06–0.08), so with the published lists, measuring
from the midpoint instead of the origin would shift every word by roughly one typical score toward male.
Released centring is irrelevant here (no PCA direction is involved). Output: `summary.csv`.
