# W052 part 1: PDF pages 1–140
- Pages read: all (1–140), in order. Pages 33, 112, 119, 120 and 126 were also rendered and viewed, for Figures 2.2 and 7.1–7.4 and the bias-score equation; the other figures (2.1, 4.1–4.4) were read from their extracted text only.
- Chapters/sections covered: front matter; Ch. 1 Introduction; Ch. 2 corpus of African American Language; Ch. 3 language identification; Ch. 4 dependency parsing; Ch. 5 survey of bias in NLP; Ch. 6 language and justice; Ch. 7 taxonomy of harms; Ch. 8 opening page only (8.1 and the start of 8.2).
- Reference entry (from the coders' files; the bibliography is in part 2): "[605] Pei Zhou, Weijia Shi, Jieyu Zhao, Kuan-Hao Huang, Muhao Chen, and KaiWei Chang. Examining gender bias in languages with grammatical genders. In Proceedings of Empirical Methods in Natural Language Processing (EMNLP), pages 5279–5287, Hong Kong, China, 2019."

## Citations of the target paper
1. PDF p. 90, §5.2.2.1 Motivations, paragraph "Papers' motivations conflate allocational and representational harms." `already recorded` (coders A and B, both `critique`).
   > Many of these papers use the imagined downstream effects to justify focusing on particular system behaviors, even when the downstream effects are not measured. Papers on bias in embedding spaces are especially likely to do this because embeddings are often used as input to other systems: However, none of these papers [on embeddings] have recognized how blatantly sexist the embeddings are and hence risk introducing biases of various types into real-world systems. [Bolukbasi et al., 2016] It is essential to quantify and mitigate gender bias in these embeddings to avoid them from affecting downstream applications. [Zhou et al., 2019]

No other citation in this part. The other two recorded citations (PDF pp. 150 and 201) are in part 2.

Not a citation of the target paper: PDF p. 117, footnote 4, "Not only female but often young, as with the 18-year-old female persona of the XiaoIce chatbot [Zhou et al., 2020]." This is a different work.

## Use of its metric, lists, mitigations or method
None. No MWEAT, word lists, Shift / Hybrid / De-Align, or grammatical/semantic two-direction method in the text, tables or figures of this part.

False-match warning: "MUSE" in this thesis means Mainstream U.S. English, not the MUSE bilingual embeddings. "CoNLL MUSE embeddings" (Tables 4.2 and 4.4, PDF pp. 74 and 76) are English parser embeddings.

## Other passages bearing on the draft's issues
None of these cites the target paper, and none gets a code.

1. PDF p. 112, §7.2.1, on the co-occurrence bias score of Bordia and Bowman [2019] (nearest: §3.1 zero point, on what a score of zero is taken to mean):
   > This measure is very strong; it suggests that ideally, the words identified as non-gendered should be entirely statistically disassociated from gendered words.
2. PDF p. 119, §7.2.2.5 Erasure (nearest: §3.9, English as the default):
   > Additionally, NLP research papers often fail to name the language they work on, which, when unnamed, is often implicitly taken to be English [Bender, 2019]. By contributing to the assumption that English is the default focus of research, this practice erases the many language varieties on which research is not being conducted.
3. PDF p. 91, §5.2.2.2 Techniques, about the 146 surveyed papers as a group (context for the p. 90 critique):
   > We find that although 21% of the papers include allocational harms in their motivations, only four papers actually propose techniques for measuring or mitigating allocational harms.

Nothing in this part on WEAT permutation p-values, word-list sensitivity, or candidate vocabulary in translation evaluation. The thesis's discussion of subspace projection and of WEAT/WEFAT (§8.3) falls in part 2.

## Verdict for this part: nothing new
