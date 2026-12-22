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

## Results (2026-12-21/22; `results/gvalnorm_it/`, `results/gg_heldout_it/`, `results/gg_minfix_it/`, `results/gg_dump_it/`)

**1. ValNorm, original MUSE space** (scripts c431ad2): **tracks human ratings**, β_H 0.316 [0.258, 0.368] with
English attributes (1,495 nouns, 50k; English anchor r 0.51); Italian attributes 0.168 [0.124, 0.209]. Same at
200k (0.304), without loans (0.295) and on regular endings only (0.318). β_G 0.44 (English), 1.32 (Italian).

**2. Omrani held-out check** (their single-category GG-WEAT, masculine minus feminine noun scores):

| Run | Iterations | Training nouns gap | Held-out nouns gap | Held-out accuracy after |
|---|---|---|---|---|
| as released | 19 (notebook default) | 1.783 → 0.021 | 1.609 → −0.035 | 0.518 |
| as released | 30 (matches their Table 2) | 1.783 → 0.003 | 1.609 → −0.024 | 0.522 |
| bugs fixed | 19 | 1.783 → 0.048 | 1.613 → 0.005 | 0.542 |
| bugs fixed | 30 | 1.783 → 0.032 | 1.613 → 0.016 | 0.563 |

The erasure removes the grammatical-gender gap on held-out nouns as well as on the training nouns (as in
Spanish); both noun groups drift the same way (to about +0.2 to +0.4).

**3. ValNorm under the erasure** (bugs-fixed run, their 8 + 8 Italian attribute words, 745 nouns in the CC
vocabulary and not in their training pairs, 50k):

| Iterations | β_G before → after | Verdict | β_H before → after | Verdict |
|---|---|---|---|---|
| 19 | 1.817 → 0.725 [0.604, 0.845] | **reduced** | 0.106 → 0.291 [0.222, 0.359] | **survives** |
| 30 | 1.817 → 0.524 [0.393, 0.649] | **reduced** | 0.106 → 0.309 [0.238, 0.380] | **survives** |

Predictions: β_H > 0 (held, within the Spanish/French range); erasure removes β_G — **wrong**, it is reduced
(60–71%) but its interval stays above 0; β_H reduced or surviving — held (it grows, as the grammatical
component that competed with it shrinks).

Note (upstream, O20): the notebook's Italian man/woman words are 8 + 8 (*uomo, padre, maschio, nonno, marito,
zio, figlio, ragazzo* / *femmina, zia, moglie, donna, madre, nonna, ragazza, figlia*), while the paper's
Appendix A.4 prints Project Implicit's 6 + 6 (no *figlio/figlia*, *ragazzo/ragazza*). These runs use the
notebook's lists, as for Spanish.
