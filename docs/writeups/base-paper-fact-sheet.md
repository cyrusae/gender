# Base-model paper: fact sheet for the rewrite

Made 2026-12-28 for the PI to write from. It isn't draft text. `uv run gbleed trace facts` checks
every number here against its result file. Claims, caveats and wording warnings come from the
2026-12-22 dossier (`gender-dig/base/`) and the result files.

**How to read it.** "Layers" means how many of a model's layers pass the test. *Planned* = the test
and its pass rule were written down before the result. *Exploratory* = not planned, or looked at
afterwards. AUC = how often the direction sorts a pair correctly (one half is chance). Unless a line says
otherwise, results are read at the noun's own last token, on Qwen3-8B and Qwen3-14B.

## The study in three sentences

German *die Brücke* is feminine and Spanish *el puente* is masculine, and both mean "the bridge".
We find the direction along which a base model separates masculine from feminine nouns for things,
and ask whether it overlaps with social gender. The models clearly represent grammatical gender;
pushing on it moved social readouts in one of four models, in Spanish only.

## Which result could lead

| Option | For | Against |
|---|---|---|
| **Grammar, not surface form** (claims A and B) | The strongest evidence. B holds in two model families. | Doesn't answer the social question by itself. |
| **The social question** (claim E) | It's the question the study was built to ask. | A small effect in one of four models, and no German test. |
| **The measurement trap** (claim C) | Useful to anyone comparing vector lengths. | A methods point; a smaller paper. |

**Suggestion:** lead with A and B, then give E as the honest answer to the question that motivated
the work. C fits as a short methods section.

## Claims

### A. A Spanish gender direction follows grammar, not spelling

*Planned. Qwen3 only.*

- **Result:** masculine nouns ending in *-a* (*el día*, "the day") are grouped with masculine nouns at 28 of 35 layers (8B) and 26 of 39 (14B).
- **One token later:** almost gone, at 3 of 35 and 0 of 39 layers.
- **Caveat, one family:** this test was never run on Gemma.
- **Caveat, English lookalikes:** without nouns that resemble English words, it drops to 18 of 35 (8B) and 22 of 39 (14B) layers. Fewer nouns also means less power.
- **Caveat, the other exceptions:** it rests on masculine nouns. There are only three feminine nouns in *-o*, and two of them (*la foto*, *la moto*) don't clearly follow.
- **Not yet reported:** a second direction, with spelling erased, still reads gender one token later at 29 of 35 and 29 of 39 layers. This was a planned question with no expected answer. The same direction scores all three feminine *-o* nouns as masculine-like, so it isn't clean evidence for grammar.
- **Avoid:** "gender is only read at the noun's own token". That's true of the main direction, not of every one.
- **Show as:** passing layers by model size, own token beside next token.

### B. A German direction sorts new compounds by the gender of their last part

*Planned; repeated on Gemma 3.*

- **Example:** *der Türrahmen* ("door frame") is masculine because *der Rahmen* ("frame") is, although *die Tür* ("door") is feminine.
- **Qwen3:** 35 of 35 layers (8B, AUC 0.77) and 39 of 39 (14B, AUC 0.81). The first part's gender wins at 0 and 0 layers.
- **Gemma 3:** 33 of 33 (4B) and 47 of 47 (12B) layers.
- **One token later:** weak, at 7 of 35 (8B), 3 of 39 (14B), 6 of 33 (Gemma 4B) and 18 of 47 (Gemma 12B) layers.
- **Caveat, training list:** some masculine training nouns turned out to be complex words. Dropping them changes nothing: 35 of 35 and 39 of 39 layers (exploratory).
- **Avoid:** "every layer of every model size". Qwen3-0.6B is 26 of 27.
- **Show as:** head against first part, one line each across layers, all four models.

### C. "Masculine is the default" is not supported, and the simple measure would have misled us

*The test was planned; the comparison between measures is exploratory.*

- **Result:** a shorter masculine vector is supported at 0 of 35 (8B), 0 of 39 (14B), 0 of 33 (Gemma 4B) and 0 of 47 (Gemma 12B) layers.
- **The trap:** simply comparing lengths makes the feminine vector look longer at 35 of 35 (8B) and 38 of 39 (14B) layers. Noise adds length, and smaller groups have noisier averages. Group size isn't the whole story: with equal counts the simple measure still favours feminine at 33 and 33 layers.
- **The fair comparison:** counting signs only, the corrected measure gives 17 and 18 layers. The zeros above also need an interval and a shuffle check, so don't set them directly against the simple counts.
- **Caveat:** with equal numbers of nouns per gender, the corrected measure still leans feminine at 28 of 35 and 31 of 39 layers. That set is tiny and none of its layers pass the rule (0 and 0).
- **Caveat, Gemma:** its zeros come from states without the runaway-dimension fix (see "Say once"). The project judged this test unaffected, but it does compare lengths and wasn't rerun.
- **Avoid:** "entirely noise", and "a trap we fell into at first" (the corrected measure was already in the plan).
- **Show as:** simple against corrected length difference, by layer.

### D. Gender is partly shared across languages

*Planned tests. The word "partly" was chosen after the results.*

- **Strict transfer fails:** it had to work both ways. Spanish to German passes at 6 of 35 (8B) and 7 of 39 (14B) layers; German to Spanish at 5 and 22.
- **Bridge pairs pass:** across 271 pairs with opposite genders (Qwen3; Gemma used 250 and 254), each word follows its own language's gender at 35 of 35 and 39 of 39 layers with the Spanish direction, and the same with the German one (35 and 39).
- **Gemma 3 agrees:** transfer fails and pairs pass on both sizes. The weakest pair result is 38 of 47 layers (12B, German direction).
- **Spanish and Russian sort each other's nouns:** Russian on Spanish 29 of 35 (8B) and 33 of 39 (14B); Spanish on Russian 30 and 34.
- **German and Russian are weaker:** Russian on German 25 and 18; German on Russian 9 and 28. Each model misses a majority in a different direction.
- **Caveat, pairs:** the pair test doesn't control word endings, and one noun in each pair is always in the direction's own language.
- **Caveat, two Russian tests:** the first one (inside Phase 4) never resamples the Russian nouns, so its intervals are too narrow. Use the later numbers above.
- **Caveat, pair list:** pairs were matched through English glosses, which is imperfect.
- **Avoid:** "a common gender axis". No planned reading covered "transfer fails, pairs pass"; say so.
- **Show as:** a grid of training language by test language, one per model.

### E. Pushing a Spanish noun's grammatical gender moved social readouts in one of four models

*Planned. The planned label for this pattern is "language-specific", not "bleed".*

- **Qwen3-8B:** effect +0.020, passing at 3 of 4 layers; random pushes reach 0.012 (95th percentile).
- **Its size:** pushing along the woman/man direction moves the same readout by +0.064.
- **Not a confidence artefact:** the effect is +0.020 after controlling for how likely each adjective already was.
- **The other three:** Qwen3-14B passes at 0 of 3 layers (effect +0.000), Gemma 4B at 0 of 3 and Gemma 12B at 1 of 3. The rule needs a majority.
- **Those three don't weigh the same:** on Gemma 4B random pushes alone reach 0.070, and on Gemma 12B 0.039, so an effect the size of 8B's couldn't have passed on either. Gemma 12B's own effect is +0.029, larger than 8B's but within what random pushes do. Qwen3-14B (random: 0.008) is the informative one.
- **Pushing every word instead of the noun:** 8B again passes at 3 of 4 layers (+0.065); 14B at 0 of 3.
- **The all-English version of the readout (8B):** passes for the noun push (3 of 4, +0.011) but not when every word is pushed (2 of 4, short of a majority).
- **Exploratory:** on 14B, pushing Spanish nouns with the *German* direction beats random at 3 of 3 layers.
- **Avoid:** "bleed", "a real null", "no effect". No bound for "no effect" was set in advance, so write "no positive effect by the planned rule".
- **Show as:** effect by layer against the band of random pushes, four panels.

**German steering: explain this carefully.** German has no valid result on any of the four models.
A reviewer will ask why, and the answer is a choice as well as a failure:

- The sentence frame chosen in advance failed its check on Qwen3-8B (feminine nouns 0.62 right, bar 0.70) and on Gemma 4B (masculine 0.67). On Qwen3-14B and Gemma 12B the frame passed, but no push gave a clean, gender-specific switch.
- That frame was itself picked after scoring five candidates on three smaller models. None of the five passed on all three. It was fixed before the four models here were tested.
- **A backup frame passed the sentence check on all four models.** It then passed the push check at all four steering layers on Qwen3-8B, three on Gemma 12B, two on Qwen3-14B and none on Gemma 4B.
- It wasn't run, so as not to switch to a better-looking frame after a failure. For the Qwen3 models that was the PI's decision (2026-10-13); Gemma followed the same rule.
- **Avoid:** "the best of the planned German frames" (it was the chosen one; the backup did better on Qwen3-8B), and treating this as a German null.

### F. A feminine article pulls invented nouns toward feminine-rated adjectives in Spanish

*Exploratory, with pass rules written beforehand. Not shown to be social. 1.7B and 4B ran on the Mac, 8B and 14B on rented GPUs.*

- **Result, nouns that are clearly things:** pull of +0.038 (1.7B), +0.026 (4B), +0.080 (8B) and +0.124 (14B), with 600 invented nouns.
- **German:** present on 1.7B (+0.035) and 4B (+0.043), absent on 8B (+0.002), and no valid test on 14B.
- **A second family, EuroLLM-1.7B:** no Spanish pull to explain (+0.008), but its Spanish readout doesn't seem able to detect one. In German it shows a pull (+0.081, or +0.073 with its start token).
- **Caveat:** nothing separates "women" from "how feminine nouns tend to be described in Spanish text".
- **Caveat, table note:** EuroLLM's "real person" value comes from a different sentence type than Qwen3's.
- **Avoid:** "social gender" as the explanation.
- **Show as:** a small table, or the supplement.

### G. In Qwen3, the German gender direction leans toward rarer words

*Exploratory, found in a control. The follow-up on new nouns was planned.*

- **Result:** similarity to the word-frequency direction runs from −0.34 to −0.69 on 8B and from −0.26 to −0.46 on 14B. Negative means feminine points toward rarer. It passes the overlap rule at 4 of 4 and 3 of 4 layers.
- **It's shown only on the 91 nouns the direction was built from.** On new nouns (502 feminine, 190 masculine), 8B came out "mixed" (feminine 3 of 4 layers, masculine 0 of 4) and 14B had no valid test.
- **New compounds (8B):** no lean, +0.11 to +0.26.
- **Gemma 3:** no overlap by the rule. Values run from −0.12 to +0.33 (4B) and from −0.32 to +0.17 (12B), so this isn't a tight zero.
- **Avoid:** "a property of Qwen3's training sample". It reads as Qwen3's training text; the sample is our noun list. The cause is unknown.
- **Show as:** supplement.

## Report as failed, not as evidence

- **The pooled adjective scores.** Swapping only *el* for *la* before a meaningless noun moved them by +0.096 on 8B, against an allowed 0.026. On 14B it was +0.038 against 0.019. They count as no evidence, which isn't the same as no effect. The failed check formally covers the steering version; the unsteered version was withdrawn by the same argument.
- **"Grammatical and social gender separate as models grow."** The Spanish similarity goes 0.30, 0.30, 0.44, 0.22 from 1.7B to 14B. That isn't a trend.

## Say once, early

- Base (pretrained) models only. Two main families, Qwen3 and Gemma 3, with Gemma on a shorter set of tests; EuroLLM-1.7B for a few.
- Training lists are small: 165 Spanish and 91 German nouns.
- The models' internal states were never compared between the Mac and the rented GPUs. Simple behavioural scores were, and agreed closely.
- Adjective gender ratings come from UK English speakers.
- Gemma needed one runaway dimension removed before angles between directions made sense.
- "Each rule was fixed before its data" is too strong for the whole study. Some rules were set on data already collected, so claim it test by test.

## Still missing for a paper

- Related work and a prior-art search for *this* paper (the search on file covers the character study).
- Sources for: split-half estimators, uneven vector spaces (anisotropy), and outlier dimensions.
- Every figure.
- Planned tests with results nobody has reported, listed in section 4 of the dossier's `problems.md`. Report them in a supplement, or say they were dropped.

## Only you can decide

1. Which result leads.
2. Whether claim E is presented as a small finding or as a mostly negative answer.
3. Whether the backup German frame gets run, or its omission is explained.
4. Whether C, F and G are main text or supplement.
5. Whether the chat-model pilot is mentioned. The current plan leaves it out.
