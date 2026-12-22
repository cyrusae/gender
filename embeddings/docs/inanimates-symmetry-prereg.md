# Paper C: do masculine and feminine objects sit symmetrically around neutral? (pre-registration)

*Status: **ADOPTED 2026-12-21** (adoption record at the end). Nothing scored. Plan: `docs/paperC-plan-2026-12.md`
(PI 2026-12-06: do the symmetry analysis).*

## Question

Measured from the fair zero point $c$ of MWEAT-0 (the mean lean of the strict epicene person anchors),
are grammatically masculine and feminine inanimate nouns equally far from neutral, or is one gender
further? This is the inanimate counterpart of Zhou et al.'s asymmetry claim and a test of grammatical
markedness in the vectors: if feminine is the marked gender, feminine nouns should sit further out.

## Materials

- **Nouns:** the frozen C1 lists (`data/c1_nouns_{es,fr}_v1.csv`) and the Italian list
  (`inanimates-it-prereg.md`), first 50k words (primary). A check asserts no test noun is an epicene or
  common-gender anchor.
- **Zero point:** strict epicene anchors from `data/zero_ref_{es,fr,it}_frozen_v1.csv`, computed within
  each bootstrap draw (as the zero-point study).
- **Lean:** dot product with the attribute axis (male minus female attribute means); native attribute
  words (primary) and English attribute words (secondary).

## Measure

$A = \overline{|lean(f) - c|} - \overline{|lean(m) - c|}$ over feminine and masculine nouns, after
frequency matching (masculine and feminine nouns paired by nearest Zipf, without replacement).
Negative = feminine further from neutral (the sign convention of MWEAT-0).
Joint bootstrap (10,000, seed 0) over nouns and epicene anchors within gender.

## Readings (fixed before data)

- **Feminine further / masculine further:** the interval excludes 0.
- **Symmetric:** the interval lies within $\pm m$, with $m$ = 10% of the masculine–feminine gap
  $\Delta = \overline{lean(m)} - \overline{lean(f)}$ in the same draw (proposed; PI decides).
- Otherwise **inconclusive**.
Per language; Spanish primary, French and Italian replications.

## Robustness and description

Inanimate anchors as the zero point (Italian: test nouns removed from the anchor set first, since the
two were drawn from one pool); the Italian S7 anchor drop; 200k vocabulary; without loans. Mitigated
spaces (Spanish/French Shift and Hybrid; Omrani erasure for all three): descriptive only (proposed).

## Caveat

$c$ is a *person* neutral. Whether it is the right neutral for objects is part of what this measures, so
the result describes the space, not speakers.

## Open for the PI

1. Equivalence margin $m$: 10% of $\Delta$ (proposed)?
2. Mitigated spaces descriptive only (proposed)?
3. Adopt.

## Adoption record (2026-12-21)

- PI: adopted as written, with the two proposals: equivalence margin $m$ = 10% of $\Delta$; mitigated
  spaces descriptive only (reasons given to the PI: mitigation is C1's question, not symmetry's; verdicts
  on three more spaces per language would multiply tests without a hypothesis; Shift/Hybrid exist only
  for Spanish and French, so the replication structure would not hold).
- Italian nouns: `data/inanimates_it_frozen_v1.csv` (sha256 7a289d3d62fe1500…).
- Scoring script to be committed before any score.

## Implementation notes (2026-12-21, before any score; `scripts/inanimates_symmetry.py`)

1. **Sign.** The formula above has its two terms swapped relative to the stated convention (negative =
   feminine further, as MWEAT-0). The convention is followed: $A = \overline{|lean(m) - c|} -
   \overline{|lean(f) - c|}$. Verdicts do not depend on this (labels follow the sign).
2. **Symmetric** = the 97.5th percentile of $A - |m|$ below 0 and the 2.5th percentile of $A + |m|$ above
   0, $m$ from the same draw (the rule used for G ± M_s/2 in the generic-masculine study).
3. **Inanimate-anchor robustness.** In every language the inanimate anchors were sampled from the test
   lists (ES 1,000 + 999, FR 2,904, IT 4,404), so removing test nouns from the anchors leaves none. The
   check removes the anchors from the test nouns instead (zero point from the anchors; test = the rest).
4. **Lean** as MWEAT-0: raw dot products (`zhou_zero_point.Setup`). Frequency matching: greedy nearest
   Zipf without replacement, the smaller gender in descending Zipf order.
5. **Mitigated spaces (descriptive)** are not in this script; to follow.
6. **Overlap check.** The check that no test noun is a person anchor found one: Spanish *eminencia*
   (strict epicene anchor, "Your Eminence"; C1 noun, "prominence"). It is left out of the test set for this
   analysis (frozen lists unchanged); flagged for the PI.
