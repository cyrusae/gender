# What we learned about inanimate nouns (paper C)

*Plain-language summary for the PI, written by Claude. First version 2026-11-10 (Spanish, French);
**refreshed 2026-12-27** with the Italian arm, the symmetry test and the *femenino* attribute list. Static
embeddings: MUSE for Zhou et al.'s methods, Common Crawl fastText for Omrani Sabbaghi & Caliskan's. Numbers
point to the preregs and result folders named in each section. Plan: `paperC-plan-2026-12.md`; outline:
`../drafts/paperC-inanimates-skeleton.md`.*

## The claim

Skeleton, 2026-11-19: *Debiasing aimed at social gender leaves the grammatical gender of objects intact
(Zhou et al.) or reduces it (Omrani Sabbaghi & Caliskan), and in the original spaces objects' human gender
ratings show up in their vectors beyond grammatical gender.* Working title: *Grammatical gender survives,
social gender leaks.* (The skeleton says Omrani's erasure "removes" grammatical gender; see §2 for why
"reduces" is the safer word now.)

## The short version

An inanimate noun's vector carries two kinds of "gender" at once:

1. **Grammatical gender**: *la mesa* is feminine, *el libro* masculine. This is large, and it is
   not just spelling.
2. **Social gender**: how people judge the thing (lipstick feels female, a hammer male). This is
   smaller, but it's really there, beyond grammatical gender, in all three languages.

The two mitigations each go after one of these and leave the other:

| | grammatical gender | social gender (stereotype) |
|---|---|---|
| **Zhou's Shift** | survives (C1) | removed, but only as measured by Spanish/French gender words, and partly by construction |
| **Zhou's Hybrid** | survives (C1) | removed with English gender words, via Bolukbasi's English debiasing |
| **Omrani's erasure** | much reduced (raw gap ES −72%, FR −95%; IT β_G −60 to −71%), not fully removed | untouched in raw size; survives in Italian |

So "debiasing" means different things in the two papers: Zhou removes stereotype and keeps
grammar, Omrani removes (most of) grammar and keeps stereotype. Zhou et al. never measured objects' grammatical
gender after mitigation (b_w is defined and never reported, Z6). Omrani Sabbaghi & Caliskan *do* measure
social gender after removal, three ways, so don't say they skipped it; what they lack is an across-noun measure
of objects' stereotyped gender, and any test of grammatical gender as something to keep. (Corrected 2026-12-28
after the library-reading digest, point 5: the earlier wording, "neither paper measured the half it wasn't
aiming at", fails for Omrani as worded.)

**Narrow the novelty claim too** (digest point 6): Morote Martínez et al. 2025 (Spanish), Malik et al. 2022
(Hindi, 18 inanimates) and Zmigrod et al. 2019 (person nouns) scored grammar after debiasing, and Gonen et al.
2019 showed Bolukbasi-style debiasing leaving most grammatical clustering of Italian inanimates (pairwise
similarity survived; lean on the gender direction went to zero). What none did: test agreement after debiasing
word vectors, or on inanimate nouns.

And **masculine and feminine objects sit about equally far from neutral** as far as we can tell: no
asymmetry in any language, though the data can only rule out one bigger than about a third of the
masculine–feminine gap (§5).

## What changed since the November version

- **Italian arm added** (`inanimates-it-prereg.md`): ValNorm tracks human ratings; Omrani's erasure reduces
  grammatical gender and the social part survives. Zhou's methods aren't run on Italian (Zhou et al. had
  no Italian inputs; we'd be testing our own invention).
- **Symmetry test added** (`inanimates-symmetry-prereg.md`): inconclusive in all three languages.
- **Spanish attribute list now *tío* + *femenino*** (2026-12-21; paper A deviation D3). No paper C verdict
  changed. Small number shifts: C1 Spanish retention 84% → 82%; ValNorm Spanish β_H 0.25 → 0.24; symmetry
  Spanish A 0.0007 → −0.0007. *femenina* outputs are kept in `results/femenina_sensitivity/`.
- **Omrani's Spanish results with corrected attribute words** (`results/gg_attrfix_es/`, exploratory): no
  conclusion changes.

## 1. Grammatical gender in the vectors is real and not only spelling

- Both papers' grammatical directions classify exception nouns correctly: *el problema*,
  *el mapa* (masculine in -a), *la mano* (feminine in -o), 93–100%. A pure spelling detector
  would get these wrong. (Label audit, `upstream-issues.md` O17, Z9.)
- The gap is bigger for regular *-o/-a* nouns but present for every ending (Spanish 0.038 vs
  0.021; French suffixed 0.027 vs unsuffixed 0.026). (C1 spelling control.) Italian ValNorm on regular
  endings only gives the same human-rating slope as on all nouns (0.318 vs 0.316).

## 2. What each mitigation does to grammatical gender

**Zhou (C1, `c1-prereg.md`; Spanish and French only).** Zhou et al. say Shift should remove stereotype from
occupations while preserving inanimate nouns' grammatical gender, but never measure inanimate nouns (Z6),
and the projection step for them (Eq. 2) is in no released cell (Z15). C1 measured it on 2,459 Spanish and
3,505 French Wiktionary-labelled nouns that are in none of Zhou's lists.

- **The gap survives every version of the mitigation, 16 of 16 verdicts.** With Spanish gender words,
  Spanish keeps 82% of it in every arm (`results/attrfix_femenino/c1_es/`); French keeps all of it
  (1.09–1.13×).
- **Hybrid makes the gap bigger when measured with English gender words** (Spanish 1.4–1.8×,
  French 2.5–2.9×). Aligning to debiased English moves Spanish things toward the English gender
  words that hard debiasing deliberately leaves gendered (*woman, mother*).
- Inanimate nouns also sit near zero on Zhou's *semantic* axis (masc −0.011, fem −0.012), so
  Zhou's Figure 1 claim that things aren't socially gendered *on that axis* holds.

**Omrani (held-out and bug-fixed reruns; `results/gg_heldout_{es,it}/`, `gg_minfix_{es,it}/`).**

- On their own single-category test (masculine minus feminine noun scores), the erasure collapses the gap
  on nouns the direction never saw, as on its training nouns: Spanish 1.52 → −0.03; Italian 1.61 → −0.04
  (as released) or 0.01 (bugs fixed). Their result generalises. (O1.)
- But by other measures grammatical gender is **reduced, not removed**: raw C1-style gap −72% (ES), −95% (FR);
  Italian ValNorm β_G 1.82 → 0.72 / 0.52 (19 / 30 iterations), interval still above 0, which falsified our
  prediction that it would be removed; Spanish GG-WEAT still significant after erasure under every
  attribute list (d ≈ 1.12–1.33).

## 3. Things also carry social gender beyond grammar (gender ValNorm)

Question: does a noun's lean track how people rate the thing (Glasgow GEND of its English
translation), after accounting for grammatical gender and frequency? (`gvalnorm-prereg.md`,
`inanimates-it-prereg.md`)

| Language | β_H, native gender words | β_H, English gender words | Verdict |
|---|---|---|---|
| Spanish | 0.24 | 0.34 | tracks human ratings |
| French | 0.18 | 0.28 | tracks |
| Italian | 0.17 [0.12, 0.21] | 0.32 [0.26, 0.37] | tracks |

All intervals are above 0. Grammatical gender is much bigger (β_G ≈ 1 in Spanish). English vectors track the
same ratings more strongly (r 0.58). Italian holds at 200k (0.30), without loanwords (0.30) and on regular
endings (0.32). Using Italian's 6 + 6 Project Implicit attribute list instead of the notebook's 8 + 8 changes
nothing for paper C (`results/it_attr6_sensitivity/`).

**Where it lives depends on the yardstick.** With Spanish gender words, the stereotype signal sits entirely
along Zhou's semantic axis; with French gender words about a third lies off it (detectable only with the
corrected word list, Z19). With English gender words, about half (ES) to three quarters (FR) lies off it.
(Addendum B.)

## 4. What each mitigation does to the social part

- **Shift (Zhou):** removes it as measured by Spanish/French gender words (Spanish β_H 0.24 → −0.02), but
  that is close to built in, because those words lie mostly along the axis Shift edits (cos 0.82 / 0.88;
  the same reason as the Table 1 identity, Z14). With English gender words, the off-axis part is
  untouched, as the method implies.
- **Hybrid (Zhou):** removes the off-axis part too, and it stays removed when we swap back to
  the original, un-debiased English yardstick (Addendum C). Since Hybrid only rotates Spanish,
  the change is in how Spanish things relate to English, not inside Spanish. The work is done by
  Bolukbasi's English debiasing; Table 1 can't see it (Z11).
- **Omrani's erasure:** leaves the social part unchanged in raw size (Spanish 0.0080 → 0.0074,
  French 0.0064 → 0.0066) while removing most of the grammatical gap. In Italian the standardised β_H
  *grows* (0.11 → 0.29 / 0.31, "survives"), but as in Spanish and French that is because the grammatical
  component beside it shrank, not because stereotype was added.

## 5. Are masculine and feminine objects equally far from neutral? (symmetry)

Question: measured from the fair zero point (the epicene anchor of paper A's MWEAT-0), is one grammatical
gender's set of objects further from neutral? This is the inanimate version of Zhou et al.'s asymmetry
claim and a direct test of grammatical markedness (feminine as the "marked" gender would predict
feminine further). (`inanimates-symmetry-prereg.md`, `results/inanimates_symmetry/`)

| | Pairs | A [95% CI] (negative = feminine further) | Margin (10% of Δ) | Verdict |
|---|---|---|---|---|
| Spanish (primary) | 1,002 | −0.0007 [−0.0088, 0.0071] | 0.0026 | inconclusive |
| French | 1,483 | −0.0012 [−0.0073, 0.0052] | 0.0024 | inconclusive |
| Italian | 2,217 | 0.0029 [−0.0048, 0.0113] | 0.0035 | inconclusive |

- **No asymmetry is shown** in any language, and the point estimates are tiny next to the gap Δ.
- **Symmetry isn't shown either:** the pre-registered margin (10% of Δ) is narrower than the intervals, so
  the equivalence test can't pass at this precision. The PI judged the margin too slim in retrospect; it
  can't be changed now.
- **Post hoc, descriptive:** the intervals rule out an asymmetry larger than about a third of Δ in each
  language, either direction (Spanish 34%, French 30%, Italian 32%).
- English attribute words, 200k vocabulary, Italian without loans, Italian S7 anchors: all inconclusive.
- Don't report the inanimate-anchor check: removing anchors sampled from the test nouns leaves 3–70 pairs.
- *eminencia* is left out of the Spanish test set (PI, 2026-12-21). The mitigated spaces were skipped (PI).

## 6. Side findings about the noun lists

- **Zhou's "inanimate" list** is not really a list of inanimate singular nouns: about 40% of
  entries aren't singular nouns, about 9% are animate (*mujer*), 430 words are under both
  genders, and 18 *el agua*-type feminines are labelled masculine (tagger-derived labels; Z5, Z9).
  12 of the 16 Spanish gender attribute words are in it (Z12), so applying Eq. 2 to their list
  also edits the yardstick. (These audit findings belong to paper A; C uses both methods as tools.)
- **Omrani's lists** are 99.8% right where the entry is a real noun, but also ~40% plurals and
  adjectives, with duplicates (O2, O3, O17). None of this changed a conclusion. Their Spanish attribute
  lists match Zhou et al.'s, *femenina* included (O19); their Italian notebook uses 8 + 8 words while the
  paper prints 6 + 6 (O20), below the eight-word minimum they themselves state.
- **Our lists** (C1 and the Italian list, frozen) come from Wiktionary by rule; a few person or group nouns
  slipped into the frozen inanimate sets (*eminencia*, *voyer*, *philharmonie*), logged, not edited.

## Caveats

- Social gender ratings are British judgments of English translations (Glasgow), not Spanish, French or
  Italian speakers' ratings of the words themselves.
- Hybrid is our rebuild (Procrustes onto hard-debiased English); Zhou didn't release it.
- English gender words in an aligned space may import English stereotype; Addendum C rules out
  the yardstick moving, not that.
- The symmetry test's zero point is a *person* neutral; whether "neutral" means the same thing for objects
  is part of the question, so the result describes the space, not speakers.
- C1 gaps and ValNorm slopes don't depend on where the zero point is (both genders shift equally); only
  *levels* do (figures placing nouns on the lean axis, "masculine nouns lean male" sentences). Measure those
  from the epicene zero point and say so once in Methods (`paperC-plan-2026-12.md`).
- Effects are small in cosine terms (Spanish gap ≈ 0.03) but consistent across thousands of nouns.

## Where this connects to the main LLM project

The same split appears there: grammatical gender is strong and robust, and the question is how
much social gender rides along with it. In static embeddings the answer is "a small but real
amount, separable by method", which is a useful baseline for the transformer results.
