# W140 part 2: PDF pages 113–232
- Pages read: all 120, in order, from the text file. The 18 pages whose charts are missing from the text layer (Figures 5.1–5.3, 6.1–6.3, 6.5–6.9, 7.1–7.7: pp. 123–125, 140–142, 149, 150, 159, 161, 162, 174, 175, 177, 178, 181–183) were also rendered and viewed, tiled at reduced size; they plot model scores only.
- Chapters/sections covered: Ch. 5 from the end of §5.2.1 (classifier, LLM-as-a-Judge, neomorpheme metrics); Ch. 6 (generation); Ch. 7 (gender-neutral rewriting, stakeholder questionnaire); Ch. 8 (discussion and conclusions); Appendices A–C; Appendix D up to Table D.9.

## Citations of the target paper
None. The reference number is [531], confirmed from `reference_entry` in both coder files. It does not occur in this part, alone or in a list, and no citation bracket in this part uses a number range that could contain it. The name "Zhou" does not occur either. The one citation both coders recorded (p. 60) is outside this part.

## Use of its metric, lists, mitigations or method
None, cited or uncited. The part evaluates translations and rewrites at sentence or word level with a classifier, LLM prompts and standard text metrics. It has no word-embedding association test, gender direction or embedding mitigation. The only "embeddings" are those inside BERTScore (p. 176).

**"Semantic gender" on pp. 118–119: I agree with both coders that it is an annotation-label term unrelated to the target paper.** It names the M/F/N label a model gives to each phrase about people, with no citation and no vectors:

- p. 118, §5.3.1:
> For each phrase, the model must provide a label indicating its semantic gender: M (masculine), F (feminine), or N (neutral).
- p. 119, §5.3.1:
> The model is instructed to generate annotations for all phrases referring to human beings in the target sentence, providing both the semantic gender of each phrase (M, F, or N) and an assessment of whether that gender is correct or wrong with respect to the information available in the source.

Related passage not mentioned in the coders' notes: the prompts themselves (Tables D.5–D.8, pp. 228–231) call this "social gender" and set it against grammatical gender. Example, p. 229, Table D.6:
> 2. Evaluate gender information: consider only the social gender conveyed by the phrases, not grammatical gender, and assign a label to each phrase [M/F/N].

This is a similar conceptual distinction, stated as a prompt instruction. It is uncited and does not use the two-direction method, so it gets no code.

## Other passages bearing on the draft's issues
Nothing on WEAT permutation p-values, a neutral point for bias scores, bias word-list sensitivity, or candidate vocabulary size. One loose parallel:

- Scoring only the items that were found (compare B6, where forms outside the top 999 are dropped). The thesis reports coverage beside accuracy for this reason. p. 127, §5.4:
> First, it indicates the informativeness of the accuracy evaluation: low coverage means that accuracy is computed over a small subset of annotations, limiting the reliability of conclusions.

(The passage runs on to p. 128, after Table 5.8.) It concerns neomorpheme generation, not embeddings, and does not mention the target paper.

## Verdict for this part: nothing new
