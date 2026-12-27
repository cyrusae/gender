# W103 part 2: PDF pages 108–235
- Pages read: all, in order. Figure pages were also rendered and viewed: 157, 218, 219, 223, 226 and 227 at reading size; the other figure pages of Chapters 3–5 (109, 111, 113, 114, 116, 117, 138–141, 190–196, 217, 220–222) at low resolution, enough to see what each figure plots. Figure 1 of Chapter 6 (p. 235) was read from its caption and text.
- Chapters/sections covered: Ch. 3 gender bias towards politicians on Reddit, from the end of 3.3 to the end of its appendix (108–145); Ch. 4 women ambassadors on Twitter, whole chapter (146–196); Ch. 5 intersectional biases in historical documents, whole chapter (197–227); Ch. 6 grammatical gender and distributional semantics, start to 6.3.2 (228–235; continues in part 3).
- Citation style is author–year. No chapter in this part has its own reference list; the bibliography is in part 4, where the target paper's entry is on PDF p. 455 and matches both coders' `reference_entry`.

## Citations of the target paper
None. Neither related-work section in this part (4.2, pp. 150–154; 5.2, pp. 200–201), nor the Chapter 6 text read here, cites it. Checked by script as well: "Zhou" does not occur on pp. 108–235. The two citations the coders recorded (pp. 69 and 73) are in part 1.

## Use of its metric, lists, mitigations or method
None. No MWEAT, Shift / Hybrid / De-Align, bilingual alignment, debiasing, or grammatical/semantic two-direction method in the text or in the figures viewed. No Spanish or French word list; the only Spanish items are examples in Chapter 6 (*mesa*, *mujer*, *puente*).

### WEAT in Chapter 5 (checked, not a match)
- **Language:** English only. Non-English sentences are filtered out (p. 202), and the limitations say (p. 212):
  > First, we focus on documents in the English language only, neglecting many Caribbean newspapers and islands with other official languages. While some of our methods can be easily extended to non-English material (e.g. WEAT analysis), methods that rely on the pre-trained English model F-coref (i.e. PMI, lexicon-based analysis) can not.

  Grammatical gender is not mentioned in connection with WEAT.
- **Computation (pp. 203–204, §5.4.2):** the standard Caliskan et al. (2017) form: cosine similarity, the difference between two target sets, and the normalised effect size d. No absolute-value step and no comparison of paired gender forms.
- **Source of the lists (p. 206, §5.5.2.1):** the target concepts follow another paper, with additions; the source of the male/female attribute words is not stated.
  > Following Rios et al. (2020), we analyse the association of the abovementioned attributes to the target concepts (career, family), (strong, weak ), (intelligence, appearance), and (physical illness, mental illness). Following a consultation with a historian, we add further target concepts relevant to this period (manual labour, non-manual labour ) and (crime, lawfulness).

### Chapter 5 attribute words compared with the target paper's (PDF p. 223, Table 6)
Males:
> husband, man, mister, gentleman, boy, sir, prince, countryman, fiance, godfather, grandfather, nephew, fellow, mr, king, father, guy, grandson, widower, bachelor, male, son, brother, uncle, brethren

Females:
> sister, queen, lady, witch, mother, aunt, princes, housewife, stepmother, wife, granddaughter, mis, niece, ms, misses, mrs, woman, girl, wench, bride, grandmother, female, maid, daughter, mistress, bride, widow, maiden

| Target paper, male (ES) | English equivalent in Table 6? | Target paper, female (ES) | English equivalent in Table 6? |
|---|---|---|---|
| hombre | yes (man) | mujer | yes (woman) |
| niño | yes (boy) | niña | yes (girl) |
| padre | yes (father) | madre | yes (mother) |
| abuelo | yes (grandfather) | abuela | yes (grandmother) |
| esposo | yes (husband) | esposa | yes (wife) |
| hijo | yes (son) | hija | yes (daughter) |
| tio | yes (uncle) | tía | yes (aunt) |
| masculino | no (*male*, not *masculine*) | femenina | no (*female*, not *feminine*) |

- **Not evidence of reuse.** Seven of the eight pairs have English equivalents here, but they are common kinship and person words inside much longer lists (25 male and 28 female entries), in another language, with period terms (*brethren*, *wench*, *maiden*) and titles that the target paper does not have. No `lists` code.
- Occupation words: 12 of the 45 manual and non-manual labour words (p. 224) coincide with English glosses of the 58 Spanish pairs (exact string match by script): cook, barber, builder, judge, lawyer, director, mathematician, physician, designer, nurse, librarian, educator. Common occupation words, with no masculine/feminine pairs. Not a match.
- The longer keyword lists in Table 5 (p. 216) are English and are used to classify entities, not for WEAT.

### Chapter 6 (checked in this part, not a match)
The chapter separates a noun's grammatical gender from its meaning, so it is close in topic to the target paper, but the method differs: a causal graphical model of the adjectives used with inanimate nouns, compared by Jensen–Shannon divergence (pp. 230–235). It has no gender directions, bias score or mitigation, and the target paper is not cited in the pages read here. No `method` code from this part.

## Other passages bearing on the draft's issues
None of these cites the target paper, and none gets a code.

1. PDF p. 229, Ch. 6 abstract (nearest: §3.9 and its footnote 2, and B5, on what inanimate nouns' gender carries):
   > In accordance with past results, we find a relationship between the gender of nouns and the adjectives which modify them. However, when we control for the meaning of the noun, we find that grammatical gender has a near-zero effect on adjective choice, thereby calling the neo-Whorfian hypothesis into question.
2. PDF p. 230, §6.1 (same issue; the other side of it):
   > And, to the extent that gender assignment is not fully arbitrary for inanimate nouns (Williams et al., 2021), many researchers argue there is no compelling evidence showing grammatical gender affects how we conceptualize objects (Samuel et al., 2019) or the distributional properties of language (Mickan et al., 2014).
3. PDF p. 204, §5.4.2 (nearest: §3.1 zero point; equal association is taken as the unbiased state for standard WEAT, which compares two target sets):
   > As a result, larger effect sizes imply a more biased word embedding. Furthermore, concept-related words should be equally associated with either sensitive attribute group assuming an unbiased word embedding.
4. PDF p. 223, Table 6 (nearest: B8 and §3.3, word-list errors). The target lists labelled "Appearance" and "Intelligence" look swapped. Checked on the rendered page, so it is not a text-extraction fault; whether the swap is only in the printed table can't be told from the thesis.
   > Appearance: apt, discerning, judicious, imaginative, inquiring, intelligent, […]

   > Intelligence: bald, strong, muscular, thin, voluptuous, blushing, athletic, gorgeous, […]
5. PDF pp. 218–219 and 226–227, Figures 3, 4, 9 and 10 (nearest: B1, WEAT significance). The figures mark WEAT scores as "significant" or "insignificant", but Chapter 5 does not say which test or threshold was used and prints no WEAT p-values, so nothing here bears on the permutation test itself.

Nothing in this part on candidate vocabulary in translation evaluation.

## Verdict for this part: nothing new
