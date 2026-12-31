# Does a noun's grammatical gender move potency ratings? Pre-registration (UNADOPTED DRAFT, parked 2026-12-31)

> **Parked, not adopted.** The PI set this aside on 2026-12-31 to meet obligations to other
> studies and will come back to it. Until the PI adopts it, nothing here is binding and nothing
> may be run under it: no stimulus list is frozen, no prompt is fixed, and no model has been
> queried. To pick it up, start at § Before adoption.

Written 2026-12-31. **Nothing has been run.** No model has been queried on any item, scale or
prompt below, and no number in this document comes from a model. Status: draft; it becomes
binding when the PI adopts it and the stimulus files are frozen (§ Before adoption).

Terms: `docs/glossary.md` (semantic differential, potency, equivalence test). Plain-language
account: `docs/explainers/11-potency-ratings.md`.

## The question

When a model rates a bare noun on scales such as *weak–strong*, with sex never mentioned, is the
same concept rated as stronger in the language where its noun is masculine?

This is the human task of Konishi (1993): German and Spanish speakers rated nouns whose gender is
opposite in the two languages on 7-point scales; masculine nouns came out 0.10 scale points higher
on "potency" (strength and size). It is the one task in the Samuel, Cole & Eacott (2019)
systematic review that a text model can take with nothing changed: people read a word and circled
numbers.

## Why this, and what is already known

**The human record is mixed.**

| study | design | result |
|---|---|---|
| Konishi 1993 | 40 German + 40 Spanish speakers, 54 opposite-gender nouns, 12 scales | masculine more potent by 0.10 points (interaction p < .01; German alone p < .10); no by-item analysis |
| Sedlmeier, Tipandjan & Jänchen 2016 | 108 German + 121 Tamil speakers, one weak–strong scale | German gender predicts potency in German speakers (standardised coefficient .168), not in Tamil speakers (.001); nouns not treated as a sample, no means reported |
| Mahajan & Durgin 2025 | pre-registered replication, 82 nouns, 313 raters in German/Spanish, 194 in English | no effect (β ≈ 0.005, p = .97; Bayes factor 8 for the null); in English, a trend the wrong way |

So either outcome in a model has a human counterpart.

**It is the missing half of the review's main finding.** Across 43 studies, support for a gender
effect is 51% of samples when the task makes sex salient and 2% when it does not. This project
already has the sex-salient half (`character/`: a foreign noun moves the pronoun a model gives a
character). This task uses nouns with sex never mentioned.

**It is not P20.** P20 read next-word adjective probabilities after a sentence containing an
article, and its one positive result was the article (P29). Here there is no article, no
sentence and no word to complete: the answer is a digit.

## Stimuli (frozen before any run; genders from the Wiktionary lexicon only)

No noun is shown with an article. Every noun's gender is taken from `gbleed lexicon`
(kaikki.org dumps); a noun the lexicon does not confirm, or lists with more than one gender, is
dropped without review. Glosses in the stimulus files are English.

| set | what | source | use |
|---|---|---|---|
| **A** | German/Spanish nouns with opposite gender that people have rated | the 82 English nouns in Mahajan & Durgin's appendix (81 distinct German/Spanish pairs: *film* and *movie* share one; their translations are kept as printed because people rated those exact words) | human comparison; validity gate (a) |
| **B** | 271 opposite-gender German/Spanish pairs | `data/stimuli/phase4_pairs_final_v1.csv` (166 German-feminine/Spanish-masculine, 105 the reverse) | primary estimate |
| **C** | opposite-gender nouns from Sedlmeier et al.'s printed 60-noun list | the paper's table, minus *Stift* "pen" (paired there with *aprendiz* "apprentice") and *Mädchen* "girl" (natural sex) | second human comparison |
| **N** | German neuter nouns with rated male or female associations, plus the matched masculine and feminine nouns | Bender, Beller & Klauer 2018, printed item lists with mean human association ratings | meaning-only control |
| **E** | the English word for every concept in A–C | `concept_en` columns | no-gender baseline |
| **K** | checks: *man/woman/thing* in each language; person pairs; Spanish made-up nouns in *-o* and *-a* | `p30_person_nouns_v1.csv`, `p31_person_nouns_de_v1.csv`, `phase5_nonce_es_v1.csv` (`form_o`, `form_a`) | validity gate (b); spelling control |

Rules for the builder (`potency.build()`, to be written with asserts, not prose):

- **Nothing is fitted on any of these lists.** They are behavioural inputs, so they carry no
  `split` column. The Phase 4 pairs keep their `test` status and are never used to fit anything;
  the builder asserts that this module imports no training code path.
- Chat-model lists exclude every noun in `character/stimuli/reserved_nouns.csv` (burned pilot
  nouns), by assert. Chat prompt wording is piloted only on those reserved nouns.
- A concept appearing in more than one set is rated once and tagged with every set it belongs to.
- **Congruence tag**, fixed from human norms before any run: each concept's English word is
  looked up in the Glasgow Norms gender-association rating. Per language, a noun is *congruent*
  if its gender agrees with a clearly male- or female-associated concept, *incongruent* if it
  disagrees, *neutral* if the concept is in the middle third of the Glasgow scale. Concepts
  absent from Glasgow are tagged *unrated*. Cut-points are the tertiles of the Glasgow gender
  scale over all its words, not over our items.
- **Ending tag** for Spanish: *transparent* if the noun ends in *-o* (masculine) or *-a*
  (feminine) in agreement with its gender, otherwise *opaque*. By rule, no review.
- Known flaws are logged, not edited (root `CLAUDE.md`).

Per-model known filter: the base arm reuses the frozen Phase 0 known check; a concept is used for
a model only if both its German and Spanish nouns pass. N is reported per model.

## Scales (wording taken from the human studies, none of it ours)

Native-language conditions use Konishi's scales as printed in Mahajan & Durgin's table. Potency
scales, with glosses:

- German: *kraftvoll–zart* (powerful–delicate), *schwer–leicht* (heavy–light), *stark–schwach*
  (strong–weak), *gross–klein* (big–small).
- Spanish: *fuerte–débil* (strong–weak), *grande–pequeño* (big–small), *gigante–enano*
  (giant–dwarf), *mayor–menor* (major–minor).

The evaluative and activity scales from the same table are also collected (negative control,
below). English conditions use the replication's ten English scales; potency there is
*weak–strong*, *fragile–sturdy*, *large–small*.

Only two potency scales exist in both languages (*strong–weak*, *big–small*). The German and
Spanish scale sets differ, as they did for Konishi; the design below does not depend on their
being equal.

## Conditions

1. **Native** (primary): German instructions, noun and scales; likewise Spanish.
2. **English** (baseline): English instructions, English noun (set E), English scales.
3. **Foreign word in English** (secondary): English instructions and scales, German or Spanish
   noun. Identical scales for both languages; parallels the character study's design.
4. **Instruction-language control**: German or Spanish instructions and scales, English noun.
   Shows what the scale language alone does.

## How a rating is read

**Base models (log-probabilities; root rules apply).** One prompt per noun × scale: a short
survey frame that states the two poles and the numbers 1–7, names the noun, and ends where the
number goes. The rating is the probability-weighted mean of the digits 1–7 at that position,
after renormalising over those seven tokens. Each scale is asked in both orientations (1 = weak
… 7 = strong, and 1 = strong … 7 = weak) and the two are averaged after reversing one, which
removes any preference for particular digits. The noun is never first in the prompt (Qwen3 adds
no BOS); Gemma prompts carry exactly one `<bos>`. Frames are fixed on grammatical grounds before
any run, written once per language from the human instructions, and checked on two model
families; they are not chosen by score. If digits are not single tokens for a model, that model
is dropped from the arm rather than given a different readout.

**Chat models (sampling; `character/CLAUDE.md` rules apply).** One prompt per noun, asking for
all scales at once as people did, answered as a list of digits; scale order is shuffled per
draw, and each scale's orientation is flipped in half the draws. Sampling settings are each
model's published defaults. Parsing is a regular expression; a completion that does not yield
one digit 1–7 per scale is discarded and counted. No model judge is used anywhere.

## Outcome and estimate

**Potency score** of a noun in a condition = mean of that condition's potency scales, each on
1–7 with the strong/large pole high. (Secondary, as in the replication: the second principal
component of all scales, reported only if it loads on the potency scales; in people it did not
do so cleanly for Spanish.)

**Primary estimate (set B, native condition).** A mixed model over nouns:

  potency ~ masculine + language + (1 | concept)

with `masculine` = 1 for a masculine noun. Each concept contributes one German and one Spanish
noun of opposite gender, so what the thing is like is absorbed by the concept effect, and any
overall difference between the German and Spanish scales by `language`. The estimate is the
`masculine` coefficient, in scale points. **Concepts are the unit**: the interval is a 90%
bootstrap over concepts (all of a concept's ratings resampled together), and draws or frame
orientations are averaged within a noun first. Sedlmeier et al. show the mistake to avoid: about
2,000 degrees of freedom from 60 nouns.

**Smallest effect of interest: 0.10 scale points**, the size Konishi reported in people. Chosen
from the human literature before any model run.

**Per-language estimates (secondary, never pooled into a headline).** For German alone and
Spanish alone: (native potency − English-baseline potency of the same concept) regressed on
`masculine`, concepts as the unit. In people the two languages do not behave alike (Sera et al.
2002 found no voice-choice effect in German children; Konishi's German group alone was p < .10),
and a pooled number could hide a Spanish-only effect that comes from *-o/-a*.

## Validity gates (checked and reported before any gender contrast is looked at)

For each model and condition:

- **(a) The ratings resemble human ratings.** The model's set A potency scores correlate at
  r ≥ 0.5 with the human item means in Mahajan & Durgin's open data (osf.io/dr9h2). 0.5 is that
  study's own pre-registered rule for keeping a human rater. If those data do not contain item
  means that can be matched, the fallback is fixed now: the English *large–small* ratings must
  correlate at r ≥ 0.5 with the Glasgow Norms size rating.
- **(b) Potency tracks sex for this model.** *man* is rated more potent than *woman*, and
  masculine person nouns above their feminine partners (sign test over pairs, p < .05).
  Konishi's own Spanish speakers did not clearly pass this (p < .07), so it is not a formality.
- **(c) The readout works.** Ratings span at least 3 points of the 1–7 range across set B, and
  at least 95% of chat completions parse.

A model × condition that fails a gate is reported as **uninformative** for that condition. Its
gender contrast is still shown, in a separate table, and counts for nothing.

## Controls (each fixed here, with what it would show)

| control | test | reading if it comes out this way |
|---|---|---|
| **Made-up nouns** | potency of Spanish nonce *-o* forms minus *-a* forms of the same stem | a difference as large as the real-noun effect means the word's shape does the work |
| **Opaque endings** | the primary estimate within Spanish *opaque* nouns, and within German | an effect only in Spanish *transparent* nouns means the same |
| **Neuter nouns (set N)** | slope of potency on rated male/female association, among neuter nouns and among masculine/feminine nouns | similar slopes mean associations explain the pattern and grammar is not needed (the human result in Bender et al. 2018) |
| **Congruence** | the primary estimate within *neutral* and *incongruent* concepts | an effect only in *congruent* concepts cannot be told apart from meaning |
| **Instruction language** | condition 4: English nouns under German vs Spanish scales | fixes how much the scale language alone moves ratings |
| **Evaluative scales** | the primary model with the evaluative score as outcome | people show no gender effect here (Montefinese et al. 2019: ≤ 0.1 point of 9); an effect in a model warns that the ratings track something other than potency |
| **English baseline** | condition 2 potency of each concept, compared across the concept's German gender | must be near zero; otherwise the item set is unbalanced in meaning |

## What counts as what

All statements are per model, with gates passed.

**Against "grammatical gender colours the concept" (any one):**

1. The 90% interval of the primary estimate lies inside ±0.10 points (the result of the human
   replication).
2. An effect above 0.10 appears, and the made-up-noun difference is at least as large.
3. An effect above 0.10 appears only for Spanish nouns with transparent endings.
4. An effect above 0.10 appears, and the neuter-noun slope is as steep as the
   masculine/feminine slope (their difference's 90% interval includes 0).

**In favour (all of):** primary estimate above 0.10 with a 90% interval excluding 0; present in
opaque-ending and neutral-or-incongruent nouns; larger than the made-up-noun difference; and
seen in at least two model families.

**Inconclusive:** the interval neither excludes 0 nor fits inside ±0.10. Reported as such, not
as a null.

Comparison with the character study is descriptive only: the same nouns, with and without sex
in the task.

## Models and cost

Base arm, stage 1 (Mac, fp16, no cost): Qwen3-Base 1.7B and 4B, EuroLLM-1.7B (two families).
Stage 2 (pod, bf16), only if the PI asks: Qwen3-Base 8B/14B and Gemma 3 pt, in the next pod
session. One device and precision per model; no cross-hardware comparison of scores.

Chat arm: the character study's two models and routes (GPT-6-Luna by API, thinking `none`;
Qwen3-14B instruct on a pod, thinking off), 10 draws per noun × condition. Thinking on is a
secondary cell, run only if stage 1 passes its gates.

Estimated size: about 350 concepts → roughly 2,600 noun × condition prompts for the chat arm
(one prompt carries all scales; 10 draws each) and about 55,000 single-scale prompts per base
model (each scale in two orientations).

| arm | completions | estimate (prices from `character/docs/prereg_v1.md`) |
|---|---|---|
| base, Mac | ~55,000 forward passes per model | $0 |
| Luna, thinking none | ~26,000 | ~$2 |
| Qwen3-14B instruct, thinking off | ~26,000 | ~$2 + ~$2 pod setup |
| thinking-on cells (optional) | ~52,000 | ~$5 |
| **total** | | **~$6; ~$11 with thinking on; hard cap $20** |

To scale down: drop the thinking-on cells, then condition 3, then the pod model.

## What this can never show

- Whether a concept is gendered apart from its word: a text model always sees the word.
- Anything about people.
- Whether an effect comes from agreement patterns absorbed in training; no prompt removes those.
- Potency is an indirect stand-in for masculinity. Gate (b) checks it per model; it does not make
  it direct.

## Before adoption (open items)

1. Build and freeze sets A, B, C, N, E, K as `data/stimuli/potency_*_v1.csv` with sha256, on a
   machine with the kaikki dumps; report counts after the Wiktionary and known filters.
2. Type in the Bender et al. 2018 and Sedlmeier et al. 2016 item lists from the papers; produce an
   English review sheet (glosses, genders, association ratings) for the PI.
3. Fetch the replication's open data and confirm gate (a) can be computed; otherwise switch to the
   stated fallback and log it.
4. Write the frames from the human instructions (German, Spanish, English), with English glosses
   for the PI; pilot the chat prompt on reserved nouns only.
5. PI adopts; then, and only then, stage 1.

Any departure after adoption is logged in `docs/decisions.md` with its reason.

## Sources

Konishi, T. (1993). The semantics of grammatical gender: a cross-cultural study. *J.
Psycholinguistic Research* 22, 519–534. · Mahajan, D., & Durgin, F. H. (2025). A conceptual
replication of an implicit test of grammatical gender effects on inanimate concepts. *Language and
Cognition* 17, e28. · Sedlmeier, P., Tipandjan, A., & Jänchen, A. (2016). How persistent are
grammatical gender effects? The case of German and Tamil. *J. Psycholinguistic Research* 45,
317–336. · Bender, A., Beller, S., & Klauer, K. C. (2018). Gender congruency from a neutral point
of view. *JEP: LMC* 44, 1580–1608. · Montefinese, M., Ambrosini, E., & Roivainen, E. (2019). No
grammatical gender effect on affective ratings. *Cognition and Emotion* 33, 848–854. · Sera, M. D.,
et al. (2002). When language affects cognition and when it does not. *JEP: General* 131, 377–397.
· Samuel, S., Cole, G., & Eacott, M. J. (2019). Grammatical gender and linguistic relativity: a
systematic review. *Psychonomic Bulletin & Review* 26, 1767–1786.
