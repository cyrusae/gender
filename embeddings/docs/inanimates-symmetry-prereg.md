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

## Results (2026-12-21; `results/inanimates_symmetry/`)

Native attribute words, 50k, strict epicene zero point (primary); $A$ = masculine − feminine distance
from neutral, negative = feminine further.

*Spanish row made with the earlier corrected list (*tío* + *femenina*); the current value is in the update note
under "After the results" (verdict unchanged).*

| | Pairs | $A$ [95% CI] | Margin $m$ (10% of Δ) | Verdict |
|---|---|---|---|---|
| **Spanish (primary)** | 1,002 | 0.0007 [−0.0082, 0.0091] | 0.0029 | **inconclusive** |
| French (replication) | 1,483 | −0.0012 [−0.0073, 0.0052] | 0.0024 | inconclusive |
| Italian (replication) | 2,217 | 0.0029 [−0.0048, 0.0113] | 0.0035 | inconclusive |

**Precision (note added 2026-12-29).** The 95% intervals are 3.1 (Spanish, current list), 2.6 (French) and
2.3 (Italian) times as wide as the ±10%-of-Δ equivalence range, so no estimate, not even exactly zero, could
have met it. "Inconclusive" is the right verdict and reflects precision, not evidence of asymmetry.

**Reading.** No asymmetry is shown in any language: every interval includes 0, and the point estimates
are tiny next to the masculine–feminine gap (Δ ≈ 0.024–0.035). But symmetry is not shown either: the
pre-registered margin (10% of Δ, about ±0.003) is narrower than the intervals (about ±0.008), so the
equivalence test cannot pass at this precision. English attribute words, the 200k vocabulary, Italian
without loans and Italian S7 anchors: all inconclusive, same picture.

The inanimate-anchor check is degenerate: because the anchors were sampled from the 50k test nouns,
removing them leaves 3 Spanish, 31 French and 70 Italian pairs. Its verdicts ("feminine further" in
Spanish on 3 pairs; "masculine further" in French, native, on 31) are not interpretable and should not be
reported as findings.

The prereg stated no predictions for this analysis.

## After the results (2026-12-21; PI)

- PI accepted leaving *eminencia* out of the test set.
- PI, in retrospect: the 10% margin was too slim to be met at this precision; not changeable now.
  **Post hoc, descriptive only (not a verdict):** the largest asymmetry the 95% intervals still allow,
  as a share of the masculine–feminine gap Δ (native attributes): Spanish 31%, French 30%, Italian 32%.
  So the data rule out an asymmetry larger than about a third of Δ in each language, in either direction.
  (English attributes: 36%, 69%, 43%; Δ is much smaller with English words.)
- Mitigated spaces (descriptive): **not run** (PI, 2026-12-21: skip). Reasons: the primary test is already
  inconclusive and mitigation shrinks leans and the margin together; Shift/Hybrid exist only for ES/FR; the
  Omrani arm would need new notebook runs dumping the anchors. Reported as a planned analysis not carried out.
- **Update for the *femenino* list (2026-12-27; deviation D3 of paper A, adopted 2026-12-21).** The Results table
  above was made with the earlier corrected Spanish list (*tío* + *femenina*). With *tío* + *femenino*, now
  primary (`results/inanimates_symmetry/results.csv`, regenerated in the 2026-12-21 rerun): Spanish native
  A = −0.0007 [−0.0088, 0.0071], margin 0.0026, **inconclusive** (unchanged verdict); post hoc bound 34% of Δ
  (was 31%). French and Italian don't use the Spanish list and are unchanged. *femenina* outputs:
  `results/femenina_sensitivity/inanimates_symmetry/`.
