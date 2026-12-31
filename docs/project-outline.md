# What we've done, in order (an outline)

*A chronological outline of the project so far, for orienting yourself or as the skeleton of a
blog post. Dates are 2026. Details live in `docs/decisions.md` (every decision, dated),
`docs/explainers/` (methods, per phase), `docs/screening/` and `docs/reports/` (word lists and
review sheets) and `docs/methods-summary.md` (one page). "PI" = the researcher; "side agent" = a
second Claude session that read along and flagged problems.*

## 0. The question (Oct 5)

- In German *die Brücke* ("bridge") is feminine; in Spanish *el puente* is masculine. For objects
  this is pure grammar.
- The famous (and contested) human claim: grammar shapes thought, so German speakers call bridges
  "elegant" and Spanish speakers "strong" (Boroditsky). Replications largely failed.
- **Our version:** inside a language model, does the representation of *grammatical* gender
  (learned from objects) overlap with *social* gender (men/women)?
- Design: five gated phases, each producing a usable result even if the next never runs.

## 1. Ground rules before any data (Oct 5–6)

- Gold labels come from a dictionary (Wiktionary), never from a language model.
- Drop anything that would need a manual check; small clean sets beat big messy ones.
- Pre-register every test (write down what counts as a result) before running it; log every
  decision with its reason.
- Held-out test sets are frozen and never trained on.
- Base models only, one device and precision per model, never compare activations across hardware.

## 2. Phase 0: does the model even know the genders? (Oct 5–6)

- Score sentences with each article (*Aquí hay **un**/**una** mesa*) and see which the model
  prefers; "known" = clear preference in two different frames.
- Lessons: score the noun *given* the article, not the article itself; avoid frames where an
  article has another meaning (*la* = "her"); Qwen3 adds no start token, so never put the tested
  word first.
- Model choice: **Qwen3 base models** (Gemma breaks in the Mac's half precision); 0.6B/1.7B/4B on
  the laptop know ~90% of the test nouns. EuroLLM-1.7B as a second model family for checks.

## 3. Phase 1: can we erase spelling? (Oct 6)

- Problem: Spanish *-a* is usually feminine, *-o* masculine, so a "gender direction" might just
  detect spelling.
- Built an eraser (LEACE) on verbs, where *-o/-a* marks person, not gender (*hablo/habla*), and
  tested it on invented words (*flitra/flitro*).
- Result: the eraser doesn't generalise; new words' endings stay readable. (Also caught a circular
  test of our own and fixed it.)
- Consequence: control spelling by *design* instead of erasure.

## 4. Phase 2: a Spanish gender direction (Oct 6–7)

- Train on nouns whose spelling doesn't give gender away; test where spelling and gender disagree:
  *el día* (masculine despite *-a*), *la mano*, Greek *-ma* nouns, clippings (*la foto*).
- Noun/verb homographs (*camino* "path" / "I walk") in a noun frame vs a verb frame. First verb
  frame used *yo*/*usted*, which gave away the person and thus the gender; replaced with
  *siempre ___* and checked on two model families.
- Bug caught: single-token words sat on an "attention sink" position with one giant number, which
  dominated everything; fixed by a neutral prefix.
- Readout position: the word's own last token (LAST) vs the next token (AFTER); LAST primary, and a
  result counts as robust only if it holds at both.
- Power problem → **stratified design**: compare genders only *within* spelling cells (same
  ending), using every noun.

## 5. Phase 3: German, three genders (Oct 7)

- Building clean German lists was the hardest part: compounds take their last part's gender,
  suffixes predict gender, neuter is more often borrowed, place names are all neuter, agent nouns
  (*Bohrer* "drill/driller") are masculine by rule, and the animacy tags missed quail, sable and
  "army". The PI's review caught four of these; each fix became a rule.
- Tests: do **compounds** follow their head's gender (*das Herrenhaus* from *das Haus*, even
  though *der Herr*)? Is masculine the "unmarked" default (a shorter vector)?

## 6. First results, and an estimator trap (Oct 7–8, exploratory, 1.7B/4B)

- Spanish: the stratified direction reads gender, not spelling, in most layers (at LAST only).
- German: compounds follow their head in every layer.
- **Markedness: the naive length comparison confirmed it in almost every layer, and it was
  noise bias** (smaller groups' vectors look longer). A split-half estimator removed the bias and
  the effect vanished. The cleanest methods result of the project.
- A sparse-autoencoder feature exposed a filter artifact: dropping *el agua*-type nouns had left
  word-initial *a-* as a perfect masculine cue; fixed by an amendment before the big run.

## 7. The confirmatory cloud run (Oct 8–9)

- Rented one A100 GPU; all six models (0.6B–14B plus a 30B mixture-of-experts) extracted in ~1.1
  hours for **$1.80**. Hiccups: the 30B model took 25 min to load; a disk filled up.
- The precision check narrowly missed its pre-registered bar (98.6% vs 99%): noise at a hard
  threshold; reported as a miss.
- The real bottleneck was the laptop analysis (~60 h estimated): sped up several-fold, finding two
  bugs on the way (a crash on a degenerate layer; a bootstrap that let copies of a word share
  noise).
- **Confirmed at 8B and 14B (LAST):** Spanish reads gender in 28/35 and 26/39 layers; German
  compounds follow their head in 35/35 and 39/39; markedness not supported. A spelling-erased
  direction reads *more* gender on homographs used as nouns than as verbs. At the next token
  (AFTER) the Spanish result vanishes: the gender lives on the word itself.
- **All sizes analysed (Oct 9):** every dense model from 0.6B to 14B shows the same picture at
  LAST, and none at AFTER. The 30B mixture-of-experts model (exploratory) is the only one where
  the Spanish result also holds at the next token. The laptop analysis briefly filled the swap
  with eight parallel jobs (memory, not cores, is the limit; a memory-guarded job queue followed).

## 8. Designing what comes next (Oct 8)

- **Phase 4 (shared across languages?):** train on Spanish, test on German; the decisive test is
  flipped pairs (*Brücke*/*puente*), scored by one language's direction. Russian added as a third
  language (only its *-ь* nouns are spelling-neutral; small models default those to feminine).
- **Phase 5 (does it bleed into social gender?):** push a noun along the gender direction and
  measure English adjectives rated for gender by humans (*"The bridge is very ___"*), regressed
  on the rating with pleasantness controlled (gender and pleasantness correlate at −0.47); plus
  personification ("would it be a man or a woman?"), nonsense words, random and social-gender
  control pushes.
- Word-list audits: the flipped pairs went 519 → 389 (sense mismatches caught in review; a
  training-set leak; English-identical words; people and groups), with one over-eager drop
  reversed after a devil's-advocate review.
- **Suffix puzzle:** feminine-suffix nouns (*-ung*, *-heit*) sit only a third of the way toward
  feminine. First look: partly a shared "derived noun" offset; whether gender is ranked inside it
  differs between models. Confirmation waits for the next cloud run.

## 9. More design, a tangent, and speed (Oct 8–9)

- Phase 5 additions: three wordings per main readout plus an "Everyone says" vs "I think"
  contrast (P18); an in-language *El puente es muy ___* / *Die Brücke ist sehr ___* comparison
  on the flipped pairs (P20); a record of what the models actually say, beyond the shortlist
  (P21); the model's own woman/man axis checked against human ratings (P22).
- **Tangent: the gender wug test (P19).** Linguists test children with invented words ("this is
  a *wug*; now there are two ___"). We gave the models invented Spanish nouns and asked which
  article fits. Every model, even 0.6B, gives invented *-a* words feminine and *-o* words
  masculine articles (~80% vs ~5%), with *-e* and *-iz* in between, as real Spanish nouns are. No
  model was too small to pass. It reassures us that the invented words used later in Phase 5
  carry a gender cue the models actually use.
- Closest prior work found: Flint & Ivanova (2024), same question in older embedding models.
- Efficiency pass before the next cloud run: a steering engine 8–30× faster than the plain
  method, verified identical; faster scoring and extraction; the next model downloads while the
  current one runs.

## 10. Laptop dry run of Phases 4–5 (Oct 9, development numbers, Mac fp16)

- Phase 4 on 1.7B/4B:
  - Flipped pairs (*la luna* / *der Mond*): a direction trained on one language scores each pair
    by its own language's gender in every layer (4B: mean AUC 0.93 with the Spanish direction,
    0.88 with the German one; same without English cognates). At AFTER, much weaker.
  - Strict transfer (Spanish direction sorting German nouns within matched endings, and the
    reverse): above chance in only a minority of layers (mean AUC ~0.70–0.74). Fails the
    majority rule.
  - Russian *-ь* nouns (one shared ending, so spelling can't help): both directions sort them by
    gender in almost every 4B layer.
  - Geometry: split-half cosine ~0.44 (4B), at first with no layer above the shuffle null (that
    test turned out to be broken; see §12).
- Phase 5 gate on 4B (does pushing a noun along the direction flip agreement?): Spanish flips at
  a small dose at all four depths, random directions flip nothing; German passes at 25%, 40% and
  55% depth and fails at 70%.
- **Steering plan (PI):** steer at every layer that passes the gate ("more data"), push the same
  absolute amount everywhere, decide by the majority of passing layers and report every layer.
  Random-direction dose curves on a seeded 25% of nouns to keep the cost down.

## 11. A costly pause, then a measured budget (Oct 9)

- Benchmarking chips for the second cloud session: a permission prompt blocked a step while two
  rented GPUs sat idle for ~55 minutes (~$4 of a $7 balance). New rule: shut idle machines down
  *before* stopping to ask.
- Measured throughput on an L40S GPU: the full second session (every passing layer, both
  languages, 8B and 14B) comes to **~$14**; faster chips cost more per hour than they save.

## 12. Overnight build, confirmatory leftovers, a test that couldn't fail (Oct 9–10)

- Phase 1 confirmatory (cloud data, all six models): outcome (b) everywhere; the spelling eraser
  leaves invented-word endings readable in every layer of every size.
- Known-only sensitivity (8B/14B, only nouns each model knows): the Spanish result holds; German
  compounds still follow the head; markedness still 0.
- English base case (P23/P24, laptop 1.7B/4B): the woman/man direction lines up with human gender
  ratings of things (rho ~0.2, also beyond pleasantness); the Spanish/German directions sort
  English sex-specific person words above chance. A bug in my first cosine (averaging ratios that
  explode near zero) was caught and fixed.
- P22: the model's own woman/man axis in its vocabulary agrees weakly with human ratings in
  English (rho 0.10–0.14), barely in Spanish/German.
- Phase 5 code complete (vectors, readouts, damage, analysis, session-2 driver).
- **PI decisions (Oct 10):** verdict by majority of layers; frame checks enforced (no steering for a
  language whose test sentence fails; failing wordings excluded); a damage-matched comparison
  with random pushes; the Spanish adjective list reviewed against the RAE dictionary (unfamiliar
  words and English loanwords dropped).
- **A test that couldn't fail.** The shuffle test for "do two directions overlap?" could never
  reject: under shuffled labels a direction has almost no length, so the null cosine blew up
  (above 1, impossible for a cosine). Switched (PI) to the split-half *cross term*, which needs no
  division. Reruns (LAST): Spanish × German overlap beyond chance in 22/27 (1.7B) and 25/35 (4B)
  layers, none at AFTER; social × Spanish in 23/27 and 29/35; social × German 6/27 and 24/35.
  Cosines ≈ 0.3 (Spanish), 0.12–0.22 (German), vs ≈ 0.01–0.03 for the plural−singular direction.
- **Speed review** (from a separate conversation the PI had): fewer GPU↔CPU syncs, damage scored in
  batches (checked identical to 1e-5), one model load for all Phase 5 steps, GPU utilization
  logged on the pod.
- **End-to-end test of the cloud script** on 0.6B in a small mode: caught a missing Russian
  word list in the bundle and a crash saving one summary; both fixed; the script can now resume at
  a named step. Full pass on Oct 10.

## 13. Curating the English person words (Oct 10–12)

- **Lists keep getting better, and smaller.** The person-word test (P24) asks whether the Spanish
  or German direction puts *bride*, *nun*, *lady* on one side and *groom*, *monk*, *prince* on the
  other. Steps:
  - v2: words whose spelling gives sex away (*waitress*, *salesman*, *ballerina*) moved out of the
    main set; GN-GloVe's gendered word lists (Zhao et al. 2018) added as a second source.
  - v3: the PI dropped *whore*, *jackass*, *prostitute* (WordNet has no register label for them).
  - v4: *miss*, *stud*, *groom* dropped because their verb uses dominate (the PI spotted *miss*;
    the rule existed but I had not applied it to the new source); *fiancé/fiancée* dropped (PI:
    swapped and merged in real use). Main set: 12 women's words, 10 men's.
- **First names (P24b):** 1,738 US first names (≥ 95% one sex), compared only with names ending in
  the same letter so *-a* can't do the work. Unisex names (*Jordan*, *Taylor*) are excluded by
  rule, not tagged.
- **Pairs (P24c):** female/male equivalents (*widow/widower*, *nun/monk*) from Wiktionary, WordNet
  and Bolukbasi et al. (2016), checked automatically and reviewed by the PI: 16 woman-vs-man pairs
  and 6 woman-vs-generic ones (*actress/actor*, *heroine/hero*: the base word is now used for
  anyone). The first review sheet had bugs (a dialect *da* "dad" matched to "district attorney";
  plurals that defeated the sex check); rebuilt by code.
- Results so far (laptop, Spanish direction): main set AUC ~0.82 (1.7B) / 0.76 (4B), names 0.78 /
  0.72; German weaker. Three small, complementary tests that agree, rather than one big one.

## 14. Tangents that became checks (Oct 12)

- **La muerte (PI).** Is the Spanish direction carried by nouns the culture personifies (Death as
  a woman, as in *La Catrina*)? Segel & Boroditsky (2011) showed artists personify by
  grammatical gender. Personified concepts taken from Iconclass (an art-subject catalogue,
  including Ripa's *Iconologia*); dropping the 7 Spanish training nouns it flags changes the
  direction no more than dropping 7 random nouns. *Muerte* isn't special.
- **Cross-language steering (P26, PI).** Push the *German* direction into a Spanish sentence
  (*Mi puente es muy ___*): does it move adjectives as the Spanish one does? Added to the cloud
  run for ~$1. (The social-gender push on the same sentence was already in.)
- **Grammar and sex pulled apart (P27).** A multilingual "social" direction was rejected (in
  Spanish/German, words for women are also grammatically feminine, so the two can't be
  separated). Instead: German diminutives are always neuter (*das Schwesterchen*, *das
  Brüderchen*). Does the German direction still sort them by sex? Side-agent flags shaped the
  design: the stem (*Schwester*) is itself feminine, so the effect is compared with neuter
  object diminutives of feminine vs masculine stems; the cleanest cases (*Dienstmädchen*, built
  on neuter *Mädchen*) are compared with sex-neutral person words (*Kindchen*, *Frühchen*) to
  rule out "person vs thing"; uncertainty is computed by word family. Suggestive only (one clean
  family, no clean male words).

## 15. The second cloud session: 8B and 14B (Oct 12–13)

- **The run.** One L40S, about 10 hours of work: Phases 4 and 5 (confirmatory), the suffix
  follow-up, the English and German side tests, and wug tests for the small models. German's
  failed gate cut the planned runs, so 14B finished early.
- **German: no valid test.** The pre-registered German steering frame failed on both sizes: on
  8B the model misread feminine nouns in it unsteered; on 14B the push didn't swap genders, it
  pushed both toward neutral. A backup frame passed, but switching to it after seeing the first
  one fail would be choosing on results, so the PI decided not to. Every Phase 5 verdict is
  Spanish-only.
- **The headline: steering works on 8B, not on 14B.** On 8B, pushing *el puente* toward feminine
  moves English adjective choices toward feminine-rated words, about a third as much as a
  woman–man push, and a plural–singular push doesn't. On 14B the same push still flips the
  article but moves the adjectives not at all, while the woman–man push still does. No growth
  with size; if anything, the link fades. Caveat (a side agent's catch): 8B's effect was largest at 70% depth, and
  14B's layer at that depth failed the gate, so the comparison holds only for the middle of the model.
- **Phase 4 holds at both sizes.** Pairs follow each language's gender everywhere, Russian *-ь*
  nouns are sorted by both directions, the overlap beats chance, and the strict within-ending
  transfer test fails (on 14B one direction passes, German → Spanish).
- **English person words: still sorted, but less overlap.** The Spanish direction sorts English
  person words and names by sex on both sizes, but on 14B its overlap with the woman–man
  direction halves. That fits the steering null, but it's an observation on two sizes, not a test.
- **German neuter diminutives:** the null replicates; the grammatical directions don't read the
  sex of *das Schwesterchen*, the social direction does.
- **A bug found on real data:** 8 Spanish nouns sat in two word lists, so their sentences were
  scored twice; the analysis crashed until each copy was compared with its own baseline.
- **An expensive slip.** The script that should have told me the run had ended matched its own
  process, so the machine sat idle for 16.5 hours after finishing: $28.67 instead of about
  $11.50. Fixed by waiting for the log's "done" line and checking in on a timer.

## 16. Housekeeping, and a check that sank a result (Oct 16–17)

- **Bulky data moved to an external drive** (~121 GB: activations, raw steering arrays,
  Wiktionary dumps, pod archives), each file checksum-verified before its original was deleted.
  The code finds it through environment variables (`src/gbleed/paths.py`).
- **P29, the pooling check.** R3-POOL had found that the grammatical push makes Spanish
  adjective choice more "feminine", even on 14B where English didn't move. That reading assumed
  that counting *blanco* + *blanca* as one word removes agreement. Test: made-up nouns, only the
  article changed (*El/La siante es muy ___*). Result: the article alone moves the score as much
  as steering did (14B) or more (8B). **R3-POOL doesn't survive.** Part of the article's pull
  shows even on adjectives without gendered forms: the feminine article itself nudges toward
  feminine-rated words (possibly by suggesting the unknown noun is a woman).
- **The same flaw reaches P20-POOL.** Its 8B "robust positive" (+0.10) is all Spanish, and is
  the size the bare article flip produces on nonsense nouns (+0.096). So it no longer counts as
  evidence about concepts either. (Spotted by a side agent, then checked.)
- **P30: is the article's pull just the model guessing "a woman"? No.** With the made-up noun
  placed where only a thing fits (*La siante que compré ayer es muy ___*, "The siante I bought
  yesterday is very ___"), Qwen3 8B and 14B still lean toward feminine-rated adjectives after
  *La*, even more than in the plain sentence. EuroLLM-1.7B shows nothing.
  - **Reading:** feminine grammar on a *thing* pulls toward feminine-rated words in the two
    larger models. That's the closest thing yet to a direct, in-language yes to the project's
    question.
  - **Caveat:** whether it's about *social* gender or about how feminine nouns are described in
    Spanish text isn't settled. Pod cost $0.12.
  - **Size curve (Mac):** Qwen3 1.7B and 4B show it too (+0.038, +0.026). So it's a Qwen trait
    across sizes, absent in EuroLLM-1.7B.
- **Cost $0.51** (L40S, 28 min). The pod couldn't be made to stop itself (its built-in key is
  refused), so the Mac watched it; a copy loop briefly stopped early when its "done" check matched
  the wrong line, which was caught and fixed mid-run.

## 17. Character study begins (Oct 25; instruct models; branch `character`, first named `instruct`)

- New study in `character/` with its own scoped rules (draft): what chat models *say* when asked
  to turn a thing into a character. Pilot 0 is a workflow test only: 7 burned nouns, the PI's
  prompt × 5 modifiers, Qwen3-8B (thinking on/off) and Gemma-3-12B-it; pronouns coded by regex.
  `character/docs/design.md`.
- Pilot 0 v2–v5 (Oct 25, Gemma-3-12B-it via OpenRouter, bf16, $0.16 total): the workflow works
  (≈100% valid). The name instruction drives the answer: left alone, Gemma opens with a stock
  name (Silas/Elara) and the pronoun follows it; writing the name last produces "they"; a
  "plan the name" sentence broke the format. `free_noted` adopted as primary (provisional).
  Pilot-iteration and serving-precision rules added. Explainer `C0-character-pilot0.md`.

- **Oct 25–27 (character study, continued; folder renamed `instruct/` → `character/` on Oct 27).** Fishing round over ~12 chat models; balance rule v2
  (she among he+she 25–75%; mostly-*they* models kept as cases of interest). Feasibility pipeline:
  191 nouns whose translations round-trip in eight languages (de, ru, es, hi, ar, fi, ja, tr),
  inanimate, no groups of people, confound-trimmed; 24 mass nouns drop "a/an". PI modifier list v2
  (70) + plain a/an/the/my/your + 6 wugs. Pod session (RTX PRO 6000, ~$5.50): Qwen3-8B/14B
  (thinking on/off), Gemma-3-12B/Gemma-4-31B, EuroLLM-9B/22B; thinking moves Qwen3-8B toward
  *she*, 14B toward *they*; API and pod outputs differ for Gemma-3-12B → one route per model.
  Writer + Casey/Riley pilot on 4 API models ($2.04): foreign word moves *she* toward the word's
  grammatical gender in every model (pilot only); gpt-oss and Qwen-Flash override assigned *they*.
  Content measures built (Glasgow word average + six embedders, masked pronouns, shuffle null).
  Power simulation → precision stopping, cap 30 draws, ±2.5-point target. Main run: GPT-6-Luna +
  Qwen3-14B. Explainer `C1-character-design-and-measures.md`; draft pre-registration
  `character/docs/prereg_DRAFT.md` (awaiting PI sign-off).

- **Oct 28 – Nov 11 (character study main run).** Pre-registration v1 signed off, plus four
  amendments before any estimate (de/es citation-form arms; gatekeeping across four model ×
  thinking cells; thinking-mode details incl. a settings control; stop after batch 1). Batch 1
  (final): GPT-6-Luna via OpenRouter, reasoning medium + none (244,480 completions, $14.54) and
  Qwen3-14B on one RunPod pod, thinking off/on + control (267,400, ~$16.50). Confirmatory results
  (explainer C2): **the foreign word's grammatical gender moves the character's pronoun** (headline
  +26 points, all four cells); 57/70 modifiers and 13/15 antonym pairs change it (negative words
  pull toward *he*); writer persona lowers *she* for Qwen. Exploratory (C3): Qwen's effect survives
  a noun-baseline control (−2–3 points); reasoning halves the effect in both families; Qwen's
  sampling settings don't matter, its mode does; sentences get longer with thinking; no leakage;
  FastCoref agrees with the regex coder (kappa ≥ 0.95).

## 18. German objects, confidence, and a frequency lean (Oct 17–22)

- **P31 (German version of P30):** the object pull replicates on EuroLLM-1.7B and Qwen3 1.7B/4B,
  not on Qwen3-8B; 14B had no valid test. Which models show it depends on the language.
- **Confidence control** (after Buttigieg et al.): no steering or article result is an artefact
  of the model simply flattening its predictions.
- **German frequency lean:** in Qwen3 8B/14B the German feminine−masculine direction points
  toward rarer words (cos −0.3 to −0.7; Spanish clean). It survives a flexible frequency
  control, frequency-matched pairs, dropping 12 complex masculine nouns found on the way, and an
  age-of-acquisition ("register") control. Phase 4 verdicts don't depend on it (test B). An
  apparent transfer gain after removing it was a sample-composition effect, retracted.
- **SAE look (G2, Qwen3-8B):** no valid test. The held-out compound nouns didn't show the lean
  in the first place (cos +0.11 to +0.26), so there was nothing for the SAE features to remove.
- Explainer 07; preregs `confidence-ctl-`, `frequency-axis-`, `register-axis-prereg.md`.

## 19. A second model family: Gemma 3 (Oct 22–25)

- **Slim replication** (`gemma-slim-prereg.md`): Gemma 3 4B and 12B base, frozen Qwen-built lists
  filtered only to nouns Gemma knows (≤ 12% lost per gender). Pods: two hung on a storage volume
  before one came up (gotcha in CLAUDE.md); runs cost ~$3 (4B) and ~$7 (12B).
- **Replicates:** compounds follow the head, no markedness, partial (not full) Spanish↔German
  sharing, effects live at the noun's own token.
- **Doesn't:** no Spanish steering effect on either size (Qwen3-8B is now the only one of four);
  **no German frequency lean**, so the lean is a Qwen3 property, not a property of the lists.
  German steering again had no valid test.
- **Measurement surprise:** one hidden dimension carries 59–92% of Gemma's variation across nouns
  and produced impossible cosines (e.g. −3.97). Diagnosed without looking at results, then a
  pre-registered fix (drop dimensions with > 10% of variance: one in Gemma, none in Qwen) plus a
  validity gate. `gemma-outlier-dimension.md`.
- Side work: CC0-safe EDA export (`eda/`), word-level steering tables (`results/word_level/`),
  a Spanish-months stimulus flaw logged (lists not edited), `lang-audit` semantic-class check.

## 20. Held-out rarity, Russian, and closing phase 1 (Oct 25–27)

- **Rarity held-out** (`rarity-lean-heldout-prereg.md`, 888 fresh simple German nouns, pod
  ~$0.15): 8B "mixed", 14B "no valid test". The lean doesn't generalise beyond the training
  nouns.
- **Russian direction** (`russian-direction-prereg.md`, 174 reviewed -ь nouns): sharing with
  Spanish/German is one-way on both Qwen3 sizes; no frequency overlap (German-only). A
  concreteness-matched subset looked weaker, but random subsets of the same size show that's
  just its smaller size.
- **A reproducibility bug:** cosines varied by up to 0.03 between identical runs, because
  permutation strata were built from an unordered Python set. Fixed with `sorted(...)`
  (c4b0fd1); all verdicts held.
- **Gemma-12B one-token-later check** (pod, ~$0.10): as 4B and Qwen.
- **Internal review reconciled** (e87906b): wording tightened (Qwen3-8B steering is
  "language-specific", not "bleed"; 14B "no positive effect by the rule"), T2 reported by the
  adopted null, scope of the Gemma replication stated.
- **Phase 1 closed Oct 26; analysis cutoff Oct 27.**

## 21. Instruct replication, stage A pilot (Oct 26–27)

- **Question:** do the base-model representation results hold in the chat-tuned siblings, and
  does the chat format matter? Prereg `instruct-replication-prereg.md` (adopted Oct 26).
- **Gemma-3-4B-it pilot** (pod ~$0.15, five input formats: raw; an English instruction "Say one
  word." / "Say something."; an in-language instruction; the noun as the user's turn): every
  Phase 3–4 verdict is the same as the base model's in every format.
- **Exploratory:** after an English instruction the cross-language measures collapse (German→
  Spanish transfer 25 → 2 layers), while within-language gender stays intact. Instruct tuning
  also loses more rare and many-token words on the known-check (21% vs ≤ 11%).
- Waiting on the PI: stage A on Gemma-12B-it and Qwen3-8B/14B (~$1 each).

## 22. Planning study: human tasks for models (Dec 29–31)

- Question: which human experiments on grammatical gender could be run fairly on a language
  model? Start: the systematic review by Samuel, Cole & Eacott (2019), 43 studies in 8 task types.
- Read 34 of the 41 papers in the review's data sheet in full. Seven originals disagree with the
  review's coding in some respect; none moves its main finding (support mostly where the task
  asks about sex).
- Verdicts: voice choice, sex assignment, adjective writing and scale ratings carry over to text;
  picture-similarity and picture-priming only by replacing pictures with words; response-key
  interference, memory and child studies do not.
- Chosen first task: potency ratings (Konishi 1993). Human record: two small positives, one
  pre-registered null. Runner-up: the reasoning task of Imai et al. (2014).
- A warning for voice-choice work, from five papers: people who do not know a language still
  "follow" its gender from what the objects are like. Only the same object with opposite genders
  in two languages is evidence.
- Output: draft pre-registration `docs/design/followups/potency-ratings-prereg.md` (not adopted,
  nothing run), explainer 11. No model was queried and nothing was spent.

## Where things stand (Nov 7)

- **Phase 1 is closed; experiments paused** (PI usage budget). No pods running.
- **Next:** write-up (abstract, introduction, discussion, citation checks, supplement table);
  instruct stage A on the other three siblings (PI's call); phase 2 languages (French → Dutch;
  Russian next steps). Restart briefing: `docs/handoff.md`.

## Where things stand (Oct 26): phase 1 closed

- **Done:** every pre-registered base-model test has a verdict (Qwen3 0.6B–14B, EuroLLM-1.7B, Gemma 3 4B/12B). Headlines: grammatical gender is read at the noun's own token, tracks grammar not spelling (Qwen; Phase 2 not run on Gemma), compounds follow the head, no support for markedness, partly shared across Spanish/German/Russian (Spanish–Russian strongest); a language-specific Spanish steering effect only on Qwen3-8B (no positive effect on 14B or Gemma; German steering never had a valid test); the German frequency lean is a Qwen3 training-sample property.
- **Next:** the write-up (`docs/writeups/`). **Phase 2 (later):** French, then Dutch; Russian next steps (masculine *-а* person nouns, common-gender nouns, animacy). The character study runs separately (`character/`).

## Where things stand (Oct 17)

- **Done:** Phases 0–4 confirmed on the target sizes; Phase 5 confirmatory for Spanish (8B:
  language-specific effect; 14B: none); German Phase 5 has no valid test; side tests replicated
  on 8B/14B.
- **R3-POOL and P20 analysed; R3-POOL then failed its pooling check (P29).** So the 14B
  "inside Spanish but not English" pattern has no surviving evidence.
- **Unsteered, in-language:** a feminine article on a thing-noun pulls toward feminine-rated
  adjectives on Qwen3 8B/14B (P30). Not on EuroLLM-1.7B; mechanism (social vs distributional)
  open.
- **P31 (German version of P30, Oct 21/22):** the object pull replicates on EuroLLM-1.7B and
  Qwen3 1.7B/4B. Qwen3-8B shows none; 14B had no valid test. Which models show it differs by
  language (large Qwen3: Spanish only; EuroLLM: German only).
- **Confidence control (Oct 21/22; after Buttigieg et al. 2026):** no steering or article result
  is a flattening artefact. The German gender direction aligns with low word frequency
  (cos −0.3 to −0.7; Spanish clean). That survives a flexible frequency control, frequency-matched
  pairs and dropping complex nouns. Phase 4 doesn't depend on it (test B: verdicts unchanged). An apparent transfer gain after removing it turned out to be a sample-composition effect (threads 1–2). Found on the
  way: 12 compound/derived masculine nouns in German training (none feminine). Explainer 07.
- **Open threads:** threads 1–2 done (the transfer gain is sample composition, not cleaner
  gender); thread 3 noun list done; the register reading of it was then tested by rule (AoA of the
  English gloss, `register-axis-prereg.md`) and not supported: the overlap stays unexplained (SAEs a
  possible next step); thread 4 (steering with
  the cleaned direction) deprioritised. `frequency-axis-prereg.md`.
- **Next:** write-up. Candidates: steered text generation (what the model *says* under a push), Gemma 3
  replication (full vs slim pass, PI to decide), an instruct-model follow-up.

## Threads a blog post could pull on

- How many ways a "gender direction" can secretly be a spelling detector, and how each was ruled
  out.
- A noise bias that would have handed us a false confirmation; a shuffle test that could never
  fail.
- Mistakes caught and logged: the circular eraser test, the attention-sink bug, the pronoun
  confound in the verb frame, the training leak, the bootstrap duplicates, applying a filter
  without sign-off, a rule I forgot to apply to a new source, idle cloud machines (twice; the second time a watcher that matched itself).
- What curating a word list really involves: slurs, verbs hiding in nouns, words people misuse,
  and dictionaries written from one sex's point of view (*boyfriend* is "the lover of a girl").
- Tangents worth following: wug tests, Santa Muerte, and German's neuter girls.
- A pre-registered effect that shows up at 8B and is gone at 14B: what a null at the larger size
  does and doesn't mean.
- Doing serious interpretability research on a laptop plus a few dollars of cloud time.
