# Paper C, Italian arm: object gender ratings and the Omrani erasure in Italian (pre-registration)

*Status: **ADOPTED 2026-12-21** (adoption record at the end). Nothing scored. Plan: `docs/paperC-plan-2026-12.md`
(PI 2026-12-06: Italian where feasible; flag-only list review). Replicates, for Italian, the Gender
ValNorm study (`gvalnorm-prereg.md`) and the Omrani Sabbaghi & Caliskan reruns; Zhou et al.'s
mitigations are not run for Italian (they never built Italian inputs; we would be testing our own
version).*

## Materials

- **Nouns:** `data/inanimates_it_candidates_v0.csv` (`scripts/it_inanimates_build.py`, the C1 rule):
  4,997 in the first 50k MUSE words (2,219 m / 2,778 f; primary), 11,335 in 200k. Four rows flagged for
  PI review (one or two letters: *go, aa, tè, bu*). English loans (416 in 50k, spelled as their gloss)
  kept and dropped in a sensitivity check, the anchors' rule. Frozen as `inanimates_it_frozen_v1.csv`
  at adoption.
- **Human rating:** Glasgow GEND of the English gloss: 1,495 nouns in 50k (687 m / 808 f), 2,160 in 200k.
- **Embedding score:** as ValNorm, s(w) = mean cos(w, male words) − mean cos(w, female words); Italian
  attribute words 8 + 8 (paper B's corrected list with *maschio/femmina*) and English attribute words in
  the aligned space.
- **Omrani arm:** their Italian inputs as released (`data/nouns/it-{masc,fem}-v2.txt`, `data/eval/it-test.txt`,
  `data/valnorm/my_it.csv`, fastText `cc.it.300.vec`), run as released and with the bug fixes already
  applied to Spanish (`scripts/gg_heldout.py --minfix`: deduplicated lists, two-gender words dropped,
  held-out scoring on real rows, NFC attribute words).

## Analyses and readings (as the Spanish/French studies)

1. **ValNorm, original MUSE space:** $s_z = \beta_G \cdot masc + \beta_H \cdot GEND_z + \beta_F \cdot zipf_z$;
   **"tracks human ratings"** if $\beta_H$'s 95% bootstrap interval (2,000 resamples over nouns, seed 0)
   excludes 0 and $\beta_H > 0$ with English attributes; same test reported with Italian attributes.
   "No valid test" if the English anchor's r on these concepts is < 0.2.
2. **Omrani held-out check:** their single-category GG-WEAT on the training nouns and on 1,000 + 1,000
   held-out pairs, before and after erasure, iterations as their notebook default for Italian and as
   the iteration their released tables match (found as for Spanish).
3. **ValNorm under the erasure:** $\beta_G$ and $\beta_H$ after erasure; **removed** if the interval
   includes 0 and $|\beta| < 0.25\times$ original, **survives** if it excludes 0 and $\beta \ge 0.5\times$
   original, otherwise **reduced** (separately for $\beta_G$ and $\beta_H$).

Robustness: 200k vocabulary; without loans; without nouns whose ending contradicts their gender
(*it_regular* = no).

## Predictions

$\beta_H$ > 0 (Spanish/French 0.18–0.34). The erasure removes $\beta_G$ (by design) and leaves
$\beta_H$ reduced or surviving, as in Spanish.

## Open for the PI

1. Review the 4 flagged nouns (blank = keep).
2. Adopt.

## Adoption record (2026-12-21)

- PI: prereg adopted as written; flagged nouns: drop *go*, *aa*, *bu* (junk or loans), keep *tè* (tea).
- Frozen list `data/inanimates_it_frozen_v1.csv` (sha256 7a289d3d62fe1500…; `scripts/it_inanimates_freeze.py`):
  11,332 nouns, 4,994 in the first 50k (2,217 m / 2,777 f).
- Scoring scripts to be committed before any score.
