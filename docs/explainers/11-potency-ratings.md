# 11. Potency ratings: asking a model to rate nouns the way people did

Status: **design only** (2026-12-31). Nothing has been run. Pre-registration draft:
`docs/design/followups/potency-ratings-prereg.md`.

## Where this came from

A planning study asked which human experiments on grammatical gender a language model could take
fairly. It started from the systematic review by Samuel, Cole & Eacott (2019): 43 studies sorted
into eight kinds of task. 34 of the 41 papers named in the review's data sheet were read in full.

What the review found, in one line: people show a gender effect in about half the samples when
the task brings up sex (give this object a man's or a woman's voice), and in about 2% when it
does not.

Which tasks carry over to a text model:

| task | carries over? | why |
|---|---|---|
| choose a man's or woman's voice; say if a thing is male or female | yes, with the object named | already run here as the character study |
| write adjectives for a noun | yes | already run on models by others, and here in next-word form (P20) |
| **rate a noun on scales** | **yes, unchanged** | not yet run on a model |
| reason about sex-specific properties (Imai et al. 2014) | yes | runner-up; in people the effect needs the article |
| similarity of pictures; priming with pictures | only with words for pictures | the point of the original was that no word appeared |
| response-key interference; memory for name pairs; children | no | they need reaction times, forgetting or development |

## The method

**Semantic differential.** A noun is rated on several 7-point scales, each between two opposite
words: weak–strong, small–big, bad–good, calm–lively. Decades of work on such ratings find three
recurring groups of scales: *evaluation* (good or bad), *potency* (strong and large, or weak and
small) and *activity* (lively or calm).

**Why potency.** In human ratings *man* usually scores higher on potency than *woman*. Konishi
(1993) used that as a way to ask about masculinity without ever mentioning it: if a table is
grammatically masculine in German and feminine in Spanish, do German speakers rate it a little
stronger than Spanish speakers do?

**Why it is built on pairs.** A hammer is stronger than a feather in any language. So nouns are
never compared with other nouns. Each concept appears twice, once in the language where its noun
is masculine and once where it is feminine, and the comparison is inside the concept. Half the
concepts are masculine in German and half in Spanish, so "German speakers rate everything
higher" cannot fake an effect either.

**How a model answers.** A base model is shown the scale and the noun, and the rating is read
from how likely it makes each of the digits 1 to 7. A chat model simply writes the digits. Each
scale is asked both ways round (1 = weak and 1 = strong) so that a liking for some digit cancels.

## How to read the numbers

- **The effect** is "masculine minus feminine" in scale points on the 1–7 scale. In people it is
  0.10 points (Konishi), a small standardised effect of .17 in a second study (Sedlmeier et
  al. 2016), or nothing (Mahajan & Durgin's 2025 pre-registered replication).
- **0.10 is the line.** An interval that sits wholly inside ±0.10 is read as "no effect of the
  size people were said to show". An interval that excludes 0 and sits above 0.10 is an effect.
  Anything else is inconclusive and is called that.
- **Gates come first.** Before the gender contrast is looked at, a model must (a) rate things
  roughly as people do, (b) rate *man* above *woman* on potency, and (c) actually use the scale.
  A model that fails is reported as uninformative; its gender number means nothing.
- **Nouns are the sample.** Intervals come from resampling concepts, not individual ratings. One
  of the human studies counted every rating as independent and got far too much certainty.

## The controls and what each rules out

- **Made-up Spanish nouns ending in -o and -a.** If these differ as much as real nouns do, the
  model is reacting to the word's shape.
- **Spanish nouns whose ending does not show their gender, and German nouns.** Same question,
  from the other side.
- **German neuter nouns with male or female associations.** If "male-sounding" neuter nouns are
  rated stronger too, associations are enough and grammar is not needed. This is what people
  showed (Bender et al. 2018).
- **Pleasantness-type scales.** People show no gender effect there, so one in a model is a
  warning sign.
- **English words for the same concepts.** These must not differ by the German gender of the
  concept; if they do, the item set is lopsided in meaning.

## Limits worth stating in a write-up

- A text model always sees the word, so this can never show that a *concept* is gendered apart
  from its noun.
- Potency is a stand-in for masculinity, not a measure of it.
- The human evidence is itself split, so a model result on either side matches some human study.
- One multilingual model answering in German and in Spanish is not two groups of speakers. The
  language of the prompt replaces the native language of the person.
- German and Spanish are read separately. In people they do not behave alike on related tasks.
