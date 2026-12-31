# Glossary

Terms as they're used in this project. Grouped by area; *(tool)* marks a piece of
software, and says which one. Phase explainers live in [`explainers/`](explainers/).

## Models and text

- **LLM / language model.** A neural network trained to predict the next token of text. Every
  model here is a **transformer**.
- **Base vs instruct model.** A *base* (pretrained) model only predicts text; an *instruct*/chat
  model has been further trained to follow instructions. We use base models because we measure
  raw next-token probabilities. (Qwen names them `…-Base`.)
- **Parameters (0.6B, 4B, 14B).** The number of learned weights, in billions. A rough measure of
  model size; memory needed ≈ 2 bytes per parameter in half precision.
- **Token / tokenizer.** Models read text as tokens: whole words or word pieces
  (`Schlüssel` → `Schl|üss|el`). The *tokenizer* does the splitting. All Qwen3 sizes share one
  tokenizer, so they see identical tokens for the same text.
- **BOS token.** A "beginning of sequence" marker some tokenizers add. Qwen3 doesn't, so the first
  real word has no context. That's why every sentence frame has a lead-in.
- **Model family.** Models from one maker sharing an architecture and training recipe at different
  sizes (Qwen3 0.6B…14B).
- **Hugging Face (HF)** *(platform)*. Where open models are hosted; `transformers` is its Python
  library for loading them. **Gated** models (Llama, Gemma) require accepting terms on the website
  and logging in (`hf auth login`).
- **safetensors** *(file format)*. How model weights are stored on disk.

## Probabilities and scoring

- **Logits.** The model's raw scores for every possible next token, before conversion to
  probabilities.
- **Softmax.** The function that turns logits into probabilities that sum to 1.
- **Log-probability.** log P. Probabilities of text are tiny products; logs turn products into sums.
  Always ≤ 0; closer to 0 = more likely.
- **Nat.** The unit of natural-log quantities. A difference of 1 nat = a factor of e ≈ 2.7 in
  probability; 2.3 nats = 10×; 4.6 nats = 100×.
- **Margin.** In Phase 0: log P(noun… | masculine article) − log P(noun… | feminine article).
  Sign = which gender the model prefers; size = how strongly.
- **Balanced accuracy.** Average of per-class accuracies (masculine, feminine). Immune to a model
  that always guesses one class.
- **Zipf frequency** *(from the `wordfreq` library)*. log₁₀ of how often a word occurs per billion
  words. 3 = once per million words; 6 = once per thousand. Frequency bins: low 2.5–3.5,
  mid 3.5–4.5, high ≥ 4.5.
- **Scoring vs sampling (decoding).** *Sampling* is how chatbots write: compute the next-token
  probabilities, draw one token at random, repeat; the same prompt can give different text.
  *Scoring* reads the probabilities of chosen words directly, with no draw. One forward pass gives
  the exact numbers, and rerunning gives the same ones (up to GPU rounding), so scoring needs no
  repeats. Every measurement in this project is scoring. Its real variance is the choice of items
  and wordings, hence many nouns and several paraphrased frames.
- **Double difference (control-subtracted score)** *(project usage; standard idea)*. A
  difference minus the same difference in a control condition, so whatever the two share cancels.
  P22b: (*blanca* after *la mujer* − *blanco* after *el hombre*) − (*blanca* after *la mesa* −
  *blanco* after *el libro*): the form's own frequency and the generic feminine/masculine lean
  cancel, leaving woman vs man. Same idea as difference-in-differences (P20) and contextual
  calibration (German gate C4).
- **Log-probability bias score** *(standard, Kurita et al. 2019)*. How much likelier a word is
  after a female than a male context: log P(word | *The woman is very*) − log P(word | *The man
  is very*). The word's own frequency cancels. P22b uses it.
- **Pooling across agreement** *(project usage)*. Reading a Spanish adjective as its lemma,
  P(*blanco*) + P(*blanca*), so which form agreement picks doesn't matter (P28). When both forms
  are several tokens that start with the same token (*blanc* + *o/a*), that first token's
  probability already is the pooled probability.
- **Paraphrase / wording robustness.** The same measurement under different sentence wordings
  (Phase 5 P18); a result is *wording-robust* if it has the same sign in every wording.

## Inside the model (interpretability)

- **Layer.** Transformers are stacks of identical blocks (Qwen3-0.6B: 28; Qwen3-14B: 40). Each refines the
  representation of every token.
- **Residual stream.** The running vector for each token that every layer reads from and adds to.
  "The representation of *Brücke* at layer 12" means the residual-stream vector at that token after
  layer 12.
- **Activation.** The numbers a model computes internally for an input, here residual-stream
  vectors. "Extracting activations" = recording them to disk.
- **Hidden size / dimension (d_model).** Length of each residual-stream vector (Qwen3-0.6B:
  1,024; Qwen3-14B: 5,120). A "direction" is a vector in this space.
- **Hook.** A function attached to a layer that reads (or edits) activations as the model runs.
- **TransformerLens (TL)** *(tool)*. Python library that wraps a model with named hook points
  for reading and editing activations. Version 4.0 (Sept 2026) replaced its classic
  `HookedTransformer` class with `TransformerBridge`, which wraps the Hugging Face model
  (per [model_candidates.md](model_candidates.md)).
- **nnsight** *(tool)*. An alternative to TransformerLens: works on almost any Hugging Face model
  directly, using a `with model.trace(...)` block to read/write activations. We'll pick one of the
  two when Phase 1 needs hooks.
- **Attention sink.** The first position of a sequence, where models park attention they don't
  need; its activations are huge (Qwen3-0.6B, layer 10: vector length ~6,700 vs ~37 elsewhere)
  and unrepresentative. The first token after a document separator can be one too (for some
  single-token words, one dimension jumps to ~2,500). So Phase 1+ inputs are `<|endoftext|>`, a
  newline as a buffer, then the word.
- **Massive activations.** A handful of dimensions with values orders of magnitude larger than the
  rest, tied to attention-sink positions (Sun et al. 2024, `docs/reading-list.md`). In Qwen3-1.7B,
  dimension 1793 (4B: dimension 4) jumped to ~2,500 for single-token words placed right after
  `<|endoftext|>`, which made raw difference-of-means directions track "is this word one token?".
- **Detokenization.** Models assemble a whole-word representation at the word's *last* token, mainly
  in early and middle layers (Kaplan et al. 2025). The justification for last-token readout, and
  the reason early layers may reflect token identity rather than the word.
- **Readout position.** Which token's vector represents a word: its last token (current), or a
  fixed token after it (e.g. a following newline: same token type for every word). To be chosen on
  gender-blind criteria before Phase 3 (`docs/design/base/phases-3-5-plan.md`).
- **`hidden_states`** *(transformers)*. What a Hugging Face model returns with
  `output_hidden_states=True`: one array per layer boundary. For Qwen3: index 0 = token
  embeddings, 1…L−1 = layer outputs, L = last layer *after* the final normalisation (different
  scale; excluded from "inner layers").
- **Last-token position.** For a multi-token word, the activation at its *final* token is used,
  since that's where the model has seen the whole word (design doc rule).
- **Shared / middle layers.** Layers where representations are thought to be most
  language-independent. Which ones count is decided from Phase 4 data, not in advance.

## Methods

- **Linear probe.** A simple classifier (here **logistic regression**, from **scikit-learn**
  *(tool)*) trained to predict a label (e.g. masculine/feminine) from activations. High accuracy
  = the information is linearly readable at that layer. "Not found" only means not found
  *linearly*.
- **Difference of class means.** The simplest "gender direction": average activation of
  masculine nouns minus average of feminine nouns.
- **Train/test split by stem.** Words sharing a stem (*brelda*/*brelpo*) must all be in train or
  all in test, or the probe can memorise the stem instead of learning the concept.
- **Cross-validation (k-fold).** Split the data into k parts; train on k−1, test on the held-out
  one; rotate; average. **Grouped** CV (`GroupKFold`) keeps all items of a group (both forms of a
  verb) in the same part.
- **In-sample vs out-of-sample.** Evaluated on the data a method was fit on vs on new data.
- **Stratification / fixed effects / cells** (standard statistics; "fixed effects" in economics,
  "stratification" in survey statistics). Sort items into cells (here: same ending × loan status)
  and compare classes only *within* cells; in a regression, one indicator per cell. Like
  matching, but without discarding surplus items. *(project: `estimators.py`)*
- **Residualising (Frisch–Waugh).** Subtracting from each activation its least-squares fit on
  nuisance terms (cell indicators, frequency, token count, concreteness) before fitting a
  direction, so only what those terms can't explain is left.
- **Split-half (cross-fitted) estimate** (standard; in neuroimaging "cross-validated distances",
  e.g. *crossnobis*). Estimate a vector in two disjoint halves of the data and use their dot
  product as its squared length: independent noise has zero expected cross-product, so unlike the
  plain length it isn't inflated by noise (which grows as groups shrink). Unbiased but noisy in
  high dimensions, so it needs bootstrap intervals. *(project: `estimators.py`)*
- **Shuffle (permutation) null.** Recompute a statistic many times with labels shuffled (here
  within cells, keeping counts): the range it takes when there is no real effect.
- **Cross term (split-half).** The dot product of two directions, each estimated in a different
  half of the data: their overlap without noise inflation. Used instead of the cosine as the
  shuffle-null statistic, because the cosine divides by lengths that are ~0 under shuffling.
  *(project: P24, Phase 4 T2)*
- **Final-letter cell (names).** P24b compares first names only with names ending in the same
  letter, so a direction that only reads "ends in *-a*" scores at chance. *(project: P24b)*
- **Gram matrix.** The table of dot products between all pairs of items (n × n). Used as an exact
  shortcut when everything needed is dot products: ~120 × 120 instead of 2,560-dimensional
  vectors.
- **Reliability (split-half).** Cosine between a vector estimated in two halves: does its
  direction reproduce?
  In-sample erasure + cross-validation gives a misleading *below*-chance score (Phase 1 explainer).
- **Confidence interval (95%).** A range showing how much a result would move with a different but
  equally valid sample of items; if it excludes the "no effect" value (e.g. AUC 0.5), the result
  isn't a fluke of which items were picked.
- **Bootstrap.** Estimating that range by resampling the items you have: draw a same-size sample
  *with replacement* (some items twice, some not at all), recompute the result, repeat ~1,000 times,
  and take the middle 95% of the results. In Phase 2 each round resamples the **training** nouns
  (and refits the gender direction) *and* the **test** nouns, so the interval covers uncertainty in
  the direction itself as well as in the test. It can't correct a systematically biased item set.
- **Pre-registration.** Writing down how results will be read before running (the design doc's
  outcome tables; `decisions.md`). Analyses added after seeing results are labelled exploratory.
- **Holm correction** *(standard statistics, Holm 1979)*. With two co-primary tests, the stronger
  must pass at half the error rate (97.5% intervals); only then is the other judged at the usual
  rate (95%). Keeps the chance of any false positive at 5% overall. Used for Phase 4 T1/T3 and
  Phase 5 R1/R1-EN.
- **Concept erasure.** Editing activations so a concept can no longer be read out.
- **Linear guardedness.** A representation is linearly guarded against a concept if no linear
  classifier can predict the concept better than always guessing the majority class. Belrose et al.
  prove this holds exactly when the concept's classes have **equal average activation** (class
  means), which is what LEACE enforces.
- **Rank (of an erasure).** How many dimensions an edit changes. LEACE for a k-class concept has
  rank ≤ k−1: one direction for a binary concept like -o vs -a; two for the rank-2 eraser
  (verb ending and nonce ending as separate concepts).
- **Affine.** Linear plus a shift (x ↦ Ax + b). LEACE is affine: it recentres before projecting.
- **INLP** *(method)*. "Iterative nullspace projection" (Ravfogel et al. 2020): repeatedly train a
  probe and delete its direction. Used once in Phase 1 as a diagnostic; needs many more directions
  than LEACE because probe weights aren't the mean-difference direction.
- **LEACE** *(method; `concept-erasure` package by EleutherAI)*. "LEAst-squares Concept Erasure":
  the smallest linear edit that makes a concept undetectable by *any* linear classifier.
  Phase 1 uses it to erase spelling (-a/-o) so a gender probe can't cheat on word endings.
- **Steering.** Adding a direction to activations during a forward pass and seeing how outputs
  change (Phase 5: does adding the grammatical-gender direction shift "The bridge was ___"
  toward *elegant* or *sturdy*?).
- **Cosine similarity.** How aligned two directions are: 1 = same direction, 0 = unrelated,
  −1 = opposite. Needs a baseline (random/unrelated directions), because high-dimensional model
  activations are often not centred around zero.
- **Layer sweep.** Running the same probe/measurement at every layer and plotting the result.
- **Random-vector baseline.** Steering with a random direction of the same size, to show an effect
  isn't just from perturbing the model.

- **Manipulation check** *(standard, experimental design)*. A measurement that the experimental
  manipulation actually did what it was meant to, gating the main test. P30: a probe
  (*...es una persona* vs *...es una cosa*) checks that "object" sentences really make the
  model read the noun as a thing.
- **Positive control** *(standard)*. A condition where the effect is known to be present, used
  as a yardstick. P30: real nouns like *el/la periodista*, where *la* really means a woman.
- **Outlier dimension** *(standard term; project usage)*. A single coordinate of a model's hidden
  state that carries a very large share of the variation across inputs. In Gemma 3, one
  dimension (443 in 4B, 2339 in 12B) carries 59–92% of the variance across nouns, against under
  2% for any dimension in Qwen3. It swamps distances and angles. Pre-registered fix: zero any
  dimension with more than 10% of the variance (`outlier_dims.py`,
  `docs/design/followups/gemma-outlier-dimension.md`).
- **Estimator limit ("> 1").** A cross-fitted cosine is a ratio of separately estimated pieces,
  so with noisy data it can fall outside [−1, 1], like a reliability-corrected correlation above
  1. Such values are reported as "> 1 (estimator limit)" rather than as real cosines, and a
  layer with one fails the **cosine validity gate** for that analysis (counted against overlap;
  not the character study's output validity gate below).
- **Chat formats (instruct replication).** How a noun is wrapped for a chat model in stage A:
  **raw** (no template, as for base models); **A-en** / **A-something** (assistant turn after an
  English instruction, "Say one word." / "Say something."); **A-lang** (the same in the noun's
  language: *Dime algo.* / *Sag etwas.*); **U** (the noun as the user's turn). In A formats,
  "AFTER" is the end-of-turn token. *(`chat_format.py`, `instruct-replication-prereg.md`)*
- **Boundary merge.** When the tokenizer fuses a noun's last piece with the chat template's next
  token, so "the noun's own token" no longer exists. Checked for every item; 0 found so far.
- **Partial Spearman correlation** *(standard)*. A rank correlation between two variables after
  removing what other variables explain: here, ranks residualised on token count and ending
  before correlating (rarity held-out test).
- **Known-check / portable list.** Before a frozen noun list is used on a new model, each noun is
  checked with the article test (does the model pick the right article?). Unknown nouns are
  dropped. A list is "portable" if it loses no more than 30% of either gender
  (`known_filter.py`).
- **Matched pairs** *(standard)*. Feminine/masculine nouns paired so they agree on a nuisance
  variable (here word frequency within 0.3 Zipf), so a difference can't come from it.
- **Age of acquisition (AoA)** *(standard, psycholinguistics)*. The age at which a word is
  typically learned; used as a stand-in for "register" (everyday vs learned words). Measured
  through English glosses (Kuperman norms), which is a limitation for German.
- **Sparse autoencoder (SAE)** *(standard, interpretability)*. A model trained to rewrite
  hidden states as a few active "features" out of many, each hopefully meaning one thing. Used
  in G2 to look for features behind the German frequency lean (Qwen-Scope; Gemma Scope 2).
- **Random-subset (size) control.** To tell whether a smaller filtered set looks weaker because
  of *what* was filtered or just because it's smaller, compare it with many random subsets of
  the same size and composition (Russian follow-up S).
- **Semantic differential** *(standard, Osgood et al. 1957)*. Rating a word on several 7-point
  scales between opposite adjectives (weak–strong, bad–good). Ratings group into **evaluation**
  (good/bad), **potency** (strong and large vs weak and small) and **activity** (lively/calm).
- **Potency rating** *(this project's use of Konishi 1993)*. The mean of a noun's potency scales.
  Used as an indirect stand-in for masculinity, because *man* is usually rated more potent than
  *woman*; that assumption is checked per model before any result is read. For a base model the
  rating is the probability-weighted mean of the digits 1–7. `potency-ratings-prereg.md`.
- **Equivalence test** *(standard)*. A test for "no effect bigger than X": the result counts as a
  null only if the whole interval lies inside ±X (here X = 0.10 scale points, the **smallest
  effect of interest**, taken from the human study). An interval that merely includes 0 is
  inconclusive, not a null.
- **Validity gate** *(this project)*. A check a model must pass before its gender contrast is
  looked at (does it rate like people, does potency track sex, does it use the scale). A model
  that fails is reported as uninformative.

## Instruct study (`character/`)

- **Chat template.** The fixed wrapper (role markers like `<|im_start|>user`) an instruct model
  expects around a conversation. *(transformers `apply_chat_template`)*
- **Thinking mode / chain of thought (CoT).** Qwen3 instruct models can write private reasoning
  inside `<think>…</think>` before answering; it can be switched on or off per prompt
  (`enable_thinking`). Gemma 3 has no such mode.
- **Sampling (temperature, top-p, top-k).** Generating text by drawing each next token at random
  from the model's probabilities. Temperature flattens (>1) or sharpens (<1) them; top-p/top-k
  restrict the draw to the most likely tokens. We use each vendor's recommended values.
- **Pronoun class.** Our primary pilot outcome: whether a generated paragraph uses only she-forms,
  only he-forms, only they-forms, both ("mixed"), or none. Coded by regex. *(character/code_outputs.py)*
- **Model judge / LLM classifier.** A language model used to code outputs (e.g. "is this trait
  stereotypically feminine?"). Standard term: "LLM-as-a-judge". Allowed only for outputs, under
  the conditions in `character/CLAUDE.md`.
- **vLLM.** A fast inference server for batched sampling on a GPU. *(tool: vLLM)*
- **Name condition.** How the prompt handles the character's name: *after* (Name line last,
  name banned from the paragraph), *before* (Name line first), *told no name*, *free* (nothing
  said), *free_noted* (nothing said except a final Name line), *plan* (after + "decide on a name
  first"). *(instruct study)*
- **Validity gate.** A fixed rule that throws an output out (noun used, Name line missing, cut
  off…). Rates are reported per cell. *(character/code_outputs.py)*
- **Stock name.** A name a model reuses across unrelated prompts (Gemma 3: Silas, Elara,
  Bartholomew). *(instruct study; informal)*
- **Exploratory vs confirmatory.** Standard terms: an exploratory phase may try things and look
  at outcomes; a confirmatory phase runs a design frozen in advance on fresh items. Burned pilot
  nouns make the instruct pilot exploratory. *(general research design)*
- **Serving precision / variety tier.** The number format an API provider runs a model in (bf16 =
  full; fp8/fp4/int4 = quantized; "unknown" for closed models). Pilot runs on any precision are
  labelled "variety tier". *(OpenRouter)*
- **Service tier (flex) / Batch API.** Cheaper ways to buy API completions: *flex* = lower
  priority, about half price, same model; *batch* = submit many requests at once, results within
  24 h, about half price. *(OpenRouter / OpenAI)*
- **Rate limit (HTTP 429).** A provider refusing requests because too many arrived; our code
  waits and retries. *(APIs)*
- **Glasgow Norms.** Human ratings of ~5,500 English words on nine scales, including gender
  association (1 = very feminine, 7 = very masculine). Scott et al. 2019.

- **Power.** The chance a study detects an effect that is really there at a given size (here the
  5-point SESOI). 80% power = a real effect of that size is missed 1 time in 5. Estimated by
  simulation. *(character/scripts/power_sim*.py)*
- **Multiple comparisons / Holm correction.** Testing several cells raises the chance of at least one
  false alarm; Holm tightens each test's threshold (strongest at α/4, next α/3, …) so the overall
  false-alarm rate stays at 5%. Standard; slightly more generous than Bonferroni.
- **Gatekeeping (closed testing).** One test of the main question first (here the effect averaged
  over the four model × thinking cells); only if it passes are individual cells tested (with Holm).
  Keeps the overall false-alarm rate at 5% and gives the headline the most powerful test.

- **Difference-in-differences.** Subtracting one change from another to cancel what they share:
  here, a noun's shift under a gendered-language word minus its shift under genderless-language
  words, leaving the part due to the word's grammatical gender. *(character study, C3)*
- **Cohen's kappa.** Agreement between two coders corrected for agreement expected by chance
  (1 = perfect, 0 = chance; above ~0.8 is usually called excellent). *(character study, coder check)*

## Hardware and precision

- **fp16 / bf16 / fp32.** Number formats. fp32 = full precision (4 bytes/parameter); fp16 and bf16
  = half precision (2 bytes). bf16 has fp32's range but fewer significant digits (~3) than fp16
  (~3.3); fp16 overflows sooner (some models, e.g. Gemma, break in fp16). Apple M1 lacks native
  bf16, so the Mac uses fp16; RunPod (CUDA) uses bf16.
  - Qwen3 is *published and trained* in bf16, so fp32 adds no information to the weights; it only
    reduces rounding during computation, at 2× memory and much lower speed.
  - Rounding noise in Phase 0 margins: ~0.05 nat in fp16, up to a few tenths of a nat in bf16
    (bf16 steps are ~0.1 nat per token at typical logit sizes). Small next to the 1-nat
    threshold, but can flip borderline nouns. Plan: verify once by running Qwen3-4B in bf16 and
    fp32 on RunPod and comparing statuses (see `decisions.md`).
  - For probes/LEACE/cosine, activations are converted to fp32 for analysis; bf16 storage loses
    nothing beyond what the bf16 forward pass already had.
- **Quantization (4-bit, 8-bit).** Compressing weights further. Avoided: it distorts the
  activations being measured.
- **MPS / CUDA.** The GPU backends: MPS = Apple Silicon (the Mac), CUDA = NVIDIA (RunPod).
- **RunPod** *(service)*. Rented NVIDIA GPUs for the larger-model runs.
- **Global volume** *(RunPod)*. Storage not tied to one pod or data center (beta). Mounts at
  `/workspace` as GeeseFS, i.e. object storage: fast for large files, slow for many small files, so
  code, environments and the model cache stay on the pod's local disk.
- **Batched scoring.** Scoring many sentences per forward pass (padded to equal length, with an
  attention mask). Same numbers as one at a time, up to rounding; keeps the GPU busy.
- **Device rule.** For any one model, extract all activations on one device and precision; never
  compare activations across hardware (design doc). Cross-size comparisons all run on RunPod.

## Linguistics and data

- **Gold labels / gold standard** (standard NLP/ML term). The reference answers everything is
  scored against; here, genders from Wiktionary. Contrast **predicted** labels (a system's output)
  and **silver** labels (produced automatically or semi-automatically, trusted less). Labels from an
  LLM are silver at best, so they never count as gold in this project. For a general audience:
  "reference labels".
- **Agent noun.** A noun for "one who / that which does X", made from a verb: German *bohren* →
  *der Bohrer* ("drill", "driller"). German *-er* agent nouns are masculine by derivation.
- **Compound / head** (linguistics). In German compounds the last element (the **head**) sets the
  gender: *das Herrenhaus* ("manor house") from *das Haus*, despite *der Herr*. A **conflict
  compound** has a first part of a different gender from its head.
- **Loanword status.** Whether Wiktionary's etymology marks a noun as borrowed (*Büro* from
  French) or inherited/native; used as a matching cell in German, a covariate in Spanish.
- **Pro-drop.** Languages (Spanish, not German or English) that can leave out the subject pronoun:
  *siempre camino* "(I) always walk". Used for the Phase 2 verb frame, so masculine and feminine
  homographs get identical context.

- **Grammatical gender.** Noun classes marked by agreement (articles, adjectives). Arbitrary for
  inanimate nouns: *die Brücke* (f) / *el puente* (m).
- **Social gender.** Gender as attributed to people (*he/she, king/queen*).
- **Flipped pair.** A concept whose noun has opposite gender in German and Spanish
  (*Mond* m / *luna* f). **Control pair**: same gender in both.
- **Lemma / lexeme.** A *lexeme* is a word in the abstract sense: *hablar* together with *hablo*,
  *habla*, *hablaban*… The *lemma* is the conventional **citation form** chosen to stand for it:
  infinitive for Spanish verbs, singular for nouns, masculine singular for adjectives. Which form
  counts is a convention that varies by language (Latin verbs are cited by the 1sg, *amo*), and a
  lemma needn't be the form that occurs in a given text. **Lemmatising** text replaces each word
  by its lemma, so Italian *le case rosse* becomes roughly *il casa rosso*: agreement disappears,
  which is why Kann (2019) and Gonen et al. (2019) lemmatised context to strip gender cues. In this
  project's lexicon, "lemma" means the headword of a Wiktionary noun entry (the singular).
- **Homograph.** Same spelling, different word (*camino* "path" / *camino* "I walk").
- **Agreement / concord.** Words changing form to match a noun's gender (*la llave bonita*).
- **Case (German).** Nominative/accusative/dative/genitive; articles change by case
  (*der* = masculine nominative but also feminine dative).
- **Animate / inanimate.** People and animals vs things. The study uses inanimate nouns only, so
  grammatical gender isn't confounded with real-world sex.
- **Wiktionary / kaikki.org** *(data source)*. The free dictionary; kaikki.org publishes
  machine-readable extracts of it. Source of all gold gender labels.
- **WordNet** *(data source, via NLTK)*. English lexical database; its category labels
  (`noun.person`, `noun.artifact`) help judge animacy and concreteness from English glosses.
- **Nonce word.** An invented but plausible word (*brelda*), used in Phase 1, the wug test and P29/P30.

## Project-specific terms

- **Frame.** A sentence template with slots for article and noun (Phase 0).
- **known / wrong / unsure / conflict.** Phase 0 noun statuses (see the
  [Phase 0 explainer](explainers/00-phase0-behavioural-check.md)).
- **Shared set.** Nouns known by the models whose known checks froze the list (Qwen3-1.7B and 4B
  for Phases 2–4; the 8B/14B confirmatory models were not re-filtered); the default basis for
  cross-size analyses. Gemma and instruct models then drop their own unknown nouns.
- **Eligible.** A lexicon noun that passes every automatic filter for stimuli.
- **Strict pair.** An auto-matched translation pair that needs no checking: dominant gloss match,
  similar frequency, not a cognate.
- **Classic.** One of the 19 hand-picked flipped pairs from the literature
  (`data/stimuli/classics_spec.csv`).
- **multi_type.** For nouns with two genders: `meaning_split` (*der See* lake / *die See* sea) vs
  `free_variation` (*el/la mar*).
- **Outcome table.** The design doc's per-phase table of possible results → meaning → next step,
  written before running.
- **Position-robust** *(project usage)*. A gender result that holds at both readout positions
  (LAST, pre-registered primary, and AFTER, secondary). Most Phase 2–4 results hold at LAST only.
- **Frame check** *(project usage)*. Before a frame is used to judge anything, the unsteered model
  must get it right (e.g. Phase 5 German C4: feminine nouns read correctly at least 70% of the
  time). A frame that fails is not used for that model; switching to another frame after seeing
  the failure would be choosing on results.
- **Gate / flip dose (α\*)** *(project usage, Phase 5)*. The gate asks whether a push along the
  grammatical direction changes the article the model expects (*el* → *la*). α\* is the smallest
  dose at which the median noun flips while random pushes of that size flip under 10%. Readouts
  are measured at α\*. A layer that never flips fails the gate and drops out.
- **Noun-only vs every-position steering** *(project usage, Phase 5)*. Noun-only pushes just the
  noun's own token (the pre-registered claim: does the noun's gender feed into later words?).
  Every-position pushes all tokens, so the push also acts on the word being predicted; it asks
  whether the direction itself carries social content, a different claim.
- **Verdict labels (Phase 5)** *(project usage)*. *Bleed*: grammatical pushes move social
  readouts in Spanish and German, same sign. *Language-specific*: one language only (or only one
  could be tested). *No effect*: the push moves the readouts no more than random pushes do,
  while the social push shows the readouts can move.
- **Confidence direction** *(Buttigieg et al. 2026)*. A direction in a model's activations that
  separates the answer it finds likely from the one it finds unlikely, regardless of content.
  Pushing along it changes how sure the model is (flattening or sharpening its probabilities),
  not what it prefers.
- **Flattening** *(standard idea; project usage)*. A change that moves probability from likely
  to unlikely options, like raising the sampling temperature. It can mimic a gender shift if
  the gender ratings correlate with how likely the words were to begin with.
- **Midpoint covariate** *(project usage; confidence control)*. Each adjective's log-
  probability averaged over the two conditions being compared, added as a control to the
  graded score. The midpoint rather than the "before" value, because a shift (after − before)
  regressed on "before" shows a spurious negative slope (regression to the mean).
- **Cross-fitted cosine** *(standard technique; project usage)*. The cosine of two estimated
  directions with each estimated on a different half of the items (and lengths estimated
  across halves). Two directions fitted on the same items share their noise, which biases a
  plain cosine.
- **Frequency overlap** *(project usage; confidence control (c))*. A gender direction whose
  cross-fitted cosine with the frequency coefficient beats a permutation null and is at least
  0.3 in size (about 9% of its squared length along frequency). Found for German, not Spanish.
- **Complex noun** *(project usage; frequency-axis D)*. A German noun that is a compound or a
  derived word by the rule in `frequency-axis-prereg.md` (numeral + *-er*, noun + noun,
  verb + *-er*, noun + verb + *-er*).
