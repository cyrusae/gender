# W140 part 1: PDF pages 1–112
- Pages read: all (1–112), in order, as extracted text. Page 2 is blank. The pages with figures (35, 62, 84, 85) and the citation page (60) were also rendered and viewed; the tables were read from the extracted text.
- Chapters/sections covered: front matter; Ch. 1 Introduction; Ch. 2 Technical Foundations and Background; Ch. 3 Frameworks for Gender-Inclusive Machine Translation; Ch. 4 Gender-Inclusive Translation Evaluation: Data; Ch. 5 Gender-Neutral Translation Evaluation: Methodologies, from the start into 5.2.1.
- Citation style and reference list: numeric. This part does not reach the bibliography. The target paper is [531], confirmed in both coder files and in the bibliography entry in the full text. Brackets in this part are comma lists; a script search found no numeric ranges that could hide 531.

## Citations of the target paper
One, already recorded by both coders.

1. PDF p. 60 (printed p. 42), §3.1 Understanding Gender-Inclusive Language. Code `mention`. **already recorded**
   > While some languages already feature convenient gender-neutral resources, such as the well-established singular they in English [39, 18],2 speakers of other languages, such as Italian, cannot rely on similar devices [531].

   ("2" is a footnote marker. Checked against the rendered page.) The passage continues:
   > They can, however, resort to gender-neutralization strategies, such as the preference for epicene words, i.e., words that are not gender-marked and can be used regardless of the referent's gender

**What the paper is credited with.** It is the only source given for the statement that speakers of languages such as Italian have no device comparable to singular *they*. The thesis does not name the paper or describe its contents, metric, languages or results, here or anywhere else in this part.

**Does the target paper say this?** Not in those terms. A search of its text (`fulltext/leads/zhou2019.txt`) finds no "Italian", "singular they", "epicene" or "non-binary", and "neutral" only for the neutral position in a figure description and in a reference title. It works on Spanish and French word embeddings. The nearest statement is its abstract and introduction on gender agreement in such languages, which is related background but not a claim about neutral devices.

**Note for the audit summary.** `SUMMARY.md` (line 110) lists W140 under "Misdescriptions", for a claim about Italian. The passage supports a narrower wording: the citation is attached to a claim the paper does not make. The thesis does not describe the paper as an Italian study or as a study of something else.

**Places where a citation might be expected but there is none:**
- p. 45, §2.2.1, on grammatical gender languages and agreement: cites other works.
- p. 48, §2.2.2, on bias in word representations: "from word representations that associate professional competence with male terms [59, 430]". [59] is Bolukbasi et al.
- pp. 50–53, §2.3.1, on bias evaluation and mitigation: covers machine translation only.
- p. 53, §2.3.2, on debiasing word representations: describes Bolukbasi et al. [59] only.
- pp. 53–54, §2.3.2, repeats the claim that Italian, Spanish and German lack an equivalent to singular *they*, without citing [531].

## Use of its metric, lists, mitigations or method
None, cited or uncited. A script search of this part for WEAT (which covers MWEAT), De-Align, Hybrid, MUSE, fastText, "gender direction" and "semantic gender" also finds nothing.

Checked and not a match:
- p. 45 separates formal gender from the gender conveyed about a referent. This is a conceptual distinction about language, with no embedding directions or projections:
  > This thesis is concerned not with formal gender as a morphosyntactic category, but with the gender that is actually conveyed about human referents through linguistic choices.
- p. 53 describes the debiasing in Bolukbasi et al. [59] as background. It is not applied, and no aligned or bilingual space is involved.
- pp. 106–110 score each output against a gendered and a neutral reference and compare the two scores. This uses translation metrics (BLEU, TER, COMET and others), not association scores.
- p. 112's roughly 200 seed triplets (neutral, masculine, feminine) are described as extracted from Europarl or created manually, not taken from the target paper's lists. Only example triplets are printed in this part.

## Other passages bearing on the draft's issues
Neither cites the target paper, and neither gets a code.

1. PDF p. 78, §3.3.3 (nearest: the draft's §3.9 and its footnotes, on grammatical gender not matching the gender conveyed about a person):
   > in grammatical gender languages, gender-neutral expressions may carry formal gender even when functioning as conceptually neutral.
2. PDF p. 47, §2.2.2 (nearest: the draft's §3.9, on the masculine and feminine forms not being symmetrical in the language itself):
   > Italian tutti (masculine plural) is conventionally used to address mixed-gender groups, even when women constitute the majority

Nothing in this part on WEAT permutation p-values, a neutral point for embedding bias scores, word-list sensitivity, or candidate vocabulary in translation evaluation.

## Verdict for this part: nothing new
