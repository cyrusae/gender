# Paper C: Italian arm and symmetry analysis (plan, 2026-12-06)

*Plan for the PI, written before anything is built. Nothing here is adopted; each part gets a
pre-registration (draft → PI review → adoption) before any score, as for paper B's Italian arm
(`persons-it-prereg.md`). PI decisions so far (2026-12-06): add Italian where feasible; do the
symmetry analysis; papers B and C each get their own released repository.*

## Where to start (in order)

0. Also queued for after finals: paper B's workforce-composition test, `docs/paperB-labour-plan-2026-12.md`.

1. Read this page and answer the **decisions** at the end (≈10 minutes).
2. Review the Italian inanimate noun list (step A1), the one list that needs your eyes.
3. Adopt the two preregs (A and S); Claude runs everything (minutes, on the Mac).
4. Paper C writing: skeleton `drafts/paperC-inanimates-skeleton.md`, findings
   `docs/inanimates-summary.md`.

## Part A: Italian where feasible

| Study | Italian? | Why |
|---|---|---|
| Gender ValNorm (objects' human gender ratings in their vectors) | **yes**, original space | needs only an Italian inanimate list, glosses and Glasgow: same pipeline as ES/FR |
| Omrani Sabbaghi & Caliskan erasure (held-out and bug-fixed reruns) | **yes** | their code supports Italian (`"fr", "es", "it", "de", "pl"`); fastText `cc.it` already in the store |
| ValNorm under the Omrani erasure (their arm of ValNorm) | **yes** | follows from the two above |
| C1 / ValNorm under Zhou et al.'s mitigations | **no** | Zhou never did Italian; we would have to invent the method's Italian inputs (definitional pairs, noun lists), testing our version, not theirs |

Steps:
- **A1. Italian inanimate list** by the C1 rule (`docs/c1-prereg.md`, Materials): Wiktionary
  inanimate nouns, single gender, not another part of speech, in the vocabulary, not in any attribute
  or definitional list; frequency-matched masculine/feminine. Script: adapt `scripts/c1_nouns.py`.
  Review load: similar to the Italian anchor review (PI checks a sample flagged by Claude, e.g.
  person or animal senses that slipped through, loans; blank = keep).
- **A2. Prereg** `docs/inanimates-it-prereg.md`: ValNorm original space (Italian and English
  attribute words; β_H primary, same reading rules), Omrani erasure held-out and bug-fixed reruns,
  ValNorm under the erasure. Predictions written first (ES/FR: β_H 0.18–0.34; erasure removes
  grammatical gender).
- **A3. Run, record, sync** to the paper C repository when it is cut.

## Part S: symmetry analysis (new, all three languages)

**Question.** Measured from the fair zero point (MWEAT-0's epicene anchor), do grammatically masculine
and feminine *objects* sit symmetrically around neutral, or is one gender's grammar further from it?
This is the inanimate version of Zhou et al.'s asymmetry claim, and a direct test of grammatical
markedness in the vectors (feminine as the "marked" gender would predict feminine further).

**Design (to be fixed in `docs/inanimates-symmetry-prereg.md`).**
- Nouns: the frozen C1 lists (ES, FR) and the new Italian list. They are disjoint from the zero-point
  anchors by construction; a check asserts it.
- Measure: $A = \overline{|lean(f) - c|} - \overline{|lean(m) - c|}$, the mean distance of feminine
  nouns from the zero point $c$ minus that of masculine nouns, frequency-matched; per attribute set
  (native, English). Negative = feminine further, as in MWEAT-0.
- Interval: joint bootstrap over nouns and anchor words (10,000, seed 0), as in the zero-point study.
- Readings fixed before data: "feminine further" / "masculine further" if the CI excludes 0;
  "symmetric" if the CI lies within a pre-set equivalence margin (proposal: ±10% of the
  masculine–feminine gap Δ); otherwise "inconclusive".
- Robustness: inanimate-free anchor sets only (epicene strict; common-gender as a second zero
  point), the S7 anchor drop, 200k vocabulary, and the mitigated spaces for ES/FR (descriptive).
- Caveat to state: the zero point is a *person* neutral; whether "neutral" means the same thing for
  objects is part of what the analysis asks, so the result is descriptive of the space, not of speakers.

## The zero point in C's existing results (answer to the PI's question)

C1 (a gap between masculine and feminine nouns) and ValNorm (a regression slope) do not change when the
zero point moves: both nouns' leans shift by the same amount, so the gap is the same, and only the
regression's intercept changes. So MWEAT-0 is *not applicable* to their verdicts, and rerunning them
would change nothing.

It *is* applicable wherever C reports a **level** rather than a difference: figures that place nouns on
the lean axis, per-noun tables, "masculine nouns lean male" sentences. Recommendation for consistency
across A–C: in those places, measure leans from the epicene zero point and say so, and state once in
Methods that the C1 gap and ValNorm slope are invariant to the choice. This costs a recomputation of
the plotted values only, not a new analysis.

## Decisions for the PI

1. Equivalence margin for "symmetric": ±10% of Δ (proposed), or another value?
2. Symmetry in the mitigated spaces: descriptive only (proposed), or pre-registered verdicts too?
3. Italian inanimate review: sample-based (Claude flags, PI reviews flags only; proposed) or full list?
4. One prereg for Italian + symmetry, or two (proposed: two; symmetry spans all three languages)?
