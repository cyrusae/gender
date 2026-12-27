# W052 part 2: PDF pages 141–259
- Pages read: body and appendices (141–205) in full, in order. The bibliography (206–258) was skimmed for the Zhou entry only, as assigned. "Page 259" in the chunk file is empty: the PDF has 258 pages. Pages 148, 150 and 201 were also rendered and viewed (equations 8.3–8.4; the disputed citation; the underlining in Table A.3). The other figures and tables (8.1–8.5, A.1, A.2, A.4) are text-only and were read from the extracted text.
- Chapters/sections covered: Ch. 8 from §8.2 on (measurement modeling; analogy tests; subspace projection; WEAT/WEFAT; NLI probes; "geometry of culture"; bias in machine translation, sentiment and toxicity systems); Ch. 9 Style and bias; Ch. 10 Conclusion; Appendices A.1–A.6; bibliography.
- Reference entry (PDF p. 258): "[605] Pei Zhou, Weijia Shi, Jieyu Zhao, Kuan-Hao Huang, Muhao Chen, and KaiWei Chang. Examining gender bias in languages with grammatical genders. In Proceedings of Empirical Methods in Natural Language Processing (EMNLP), pages 5279–5287, Hong Kong, China, 2019."

## Citations of the target paper
1. PDF p. 150, §8.3.2.1 Evaluating subspace projection as a measurement model, paragraph "Construct validity". `already recorded` (coder A `mention`, coder B `finding`). Full paragraph:
   > We further observe that this metric was designed for an English embedding space, and relies on the fact that the English language lacks grammatical gender.3 In many languages with grammatical gender, nouns are gendered and dependent adjectives, articles, or verbs must agree with the noun’s gender. As Zhou et al. [2019] and Zmigrod et al. [2019] point out, occupation words in such languages4 therefore automatically carry gender information; the subspace metric applied in such embedding spaces would therefore fail to separate undesirable gendered associations from obligatory morphological agreement.5 For these languages, discriminant validity is therefore threatened.

   Footnotes on the same page:
   > 3 English does have some gendered pronouns.

   > 4 where the gender classes correspond to human gender

   > 5 English also has many non-gender-neutral occupation words, such as actor and actress, or policeman and policewoman, the use of which is decreasing in favor of gender-neutral occupation words or phrases such as police officer ; the subspace projection metric would fail on these as well.

   "This metric" is the subspace projection (direct bias) metric of Bolukbasi et al. [2016], not anything from the target paper.

2. PDF p. 201, Appendix A.5, Table A.3, row "Embeddings". `already recorded` (both coders, `mention`).
   > Schramowski et al. [2019], Sedoc and Ungar [2019], Sweeney and Najafian [2019], Swinger et al. [2019], Tan and Celis [2019], Zhao et al. [2019], Zhou et al. [2019], Babaeianjelodar et al. [2020],

   Detail visible only on the rendered page: Zhou et al. [2019] is not underlined. The caption (p. 203) says "Underlining denotes work not included in the analysis presented in Ch. 5.", so the target paper is among the papers analysed in the Ch. 5 survey. This fits the p. 90 critique and changes no code.

No other citation in this part. Not citations of the target paper: "[604] Li Zhou, Jianfeng Gao, Di Li, and Heung-Yeung Shum" (XiaoIce, 2020), and Yichao Zhou as a co-author in [600].

### The p. 150 disagreement: the text supports `mention`
- What is attributed is a linguistic premise, not a result. Occupation words in these languages "therefore automatically carry gender information" is derived in the passage from agreement rules ("must agree with the noun's gender"), not from anything measured.
- The same premise is in the target paper's Introduction, before any analysis: "When the grammatical gender exists, such bias definition is problematic as masculine and feminine words naturally carry gender information." and "This is due to morphological agreement and should not be considered as a stereotype." (p. 5276, from `fulltext/leads/zhou2019.txt`, columns rejoined). The next step in the thesis, that a projection metric fails in such languages, also matches that motivation.
- It is credited jointly to Zmigrod et al. [2019], a paper on counterfactual data augmentation, which fits a shared premise better than one of the target paper's experimental results.
- No Appendix A claim matches (both coders say so), and no number, metric, list or mitigation is used.
- Ruling 1 covers a "generic one-sentence restatement of a result". Its example is that bias exists in such languages. This passage does not say that; it says the gender information there may be ordinary agreement.
- Case for `finding`: the point is stated as established and carries weight in the thesis's discriminant-validity argument. If `finding` is kept on that ground, `depends` should stay "no": the argument rests on the grammar of these languages, not on the target paper's measurements.

## Use of its metric, lists, mitigations or method
None. No MWEAT, word lists, Shift / Hybrid / De-Align, or grammatical/semantic two-direction method in the text, tables, figures or appendices of this part. §8.3.3 covers WEAT, WEFAT and the multiclass MAC metric of Manzini et al. [2019], and does not mention the target paper's modified WEAT.

## Other passages bearing on the draft's issues
None of these cites the target paper, and none gets a code.

1. PDF p. 153, §8.3.3.2, on WEAT in languages with grammatical gender (nearest: §3.1 and §3.9). The support cited is McCurdy and Serbetçi [2017], not the target paper:
   > In addition, like the subspace projection metric, WEAT was designed for the English setting and may not be effective for languages with grammatical gender; McCurdy and Serbetçi [2017] find that WEAT effect sizes are statistically significant for two languages with natural gender (English and Dutch), but not for two languages with grammatical gender (German and Spanish).
2. PDF pp. 153–154, §8.3.3.2 Reliability, on word-list sensitivity (nearest: §3.3, B8):
   > As with subspace projection, WEAT is dependent on the choices of attribute and target words, and small variations in the choices of these words may affect measured effect sizes.
3. PDF pp. 150–151, §8.3.2.1 Reliability, on the choice of definitional pairs (nearest: §3.3, B8):
   > Abdin et al. show that the metric is sensitive to the choice of defining sets; for example, they find that 19.7% of phrases show a male association when projected on to a gender direction computed using Bolukbasi et al.’s [2016] defining sets, but a female association when projected onto a direction computed using Garg et al.’s [2018].6
4. PDF p. 148, §8.3.2, on what counts as unbiased under subspace projection (nearest: §3.1 zero point):
   > intuitively, according to this metric, bias is minimized if each neutral word’s vector is equidistant from each member of any given defining set.
5. PDF p. 178, §8.6, on what a mitigation result can show (nearest: §3.2, §3.4):
   > No approach, therefore, can be said to “debias” in general, and any proposed approach must be carefully contextualized with the harm it responds to, and how that harm is operationalized.

Nothing in this part on WEAT permutation p-values or on candidate vocabulary in translation evaluation.

## Verdict for this part: nothing new
Both citations were already recorded. On the disputed p. 150 code, the text supports `mention`.
