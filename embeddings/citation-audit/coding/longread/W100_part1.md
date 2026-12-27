# W100 part 1: PDF pages 1–111
- Pages read: all (1–111), in order. Pages 22, 93, 94 and 96 were also rendered and viewed (Figures 1.1 and 4.1–4.3 and Equation 4.1); the other figures (Chapters 2 and 3) were read from their captions and extracted text only.
- Chapters/sections covered: front matter; Ch. 1 Introduction; Ch. 2 explainable active learning; Ch. 3 D-BIAS (tabular data); Ch. 4 WordBias (word embeddings), complete; Ch. 5 DramatVis Personae, from the start to 5.3.4 (opening lines only).
- Reference entry (from the coders' files; the bibliography is in part 2): "[363] P. Zhou, W. Shi, J. Zhao, K.-H. Huang, M. Chen, R. Cotterell, and K.-W. Chang, Examining gender bias in languages with grammatical gender, in Proceedings of the 2019 Conference on Empirical Methods in Natural Language Processing and the 9th International Joint Conference on Natural Language Processing (EMNLP-IJCNLP), 2019, pp. 5276–5284."

## Citations of the target paper
1. PDF p. 103, §4.7 Discussion, Limitations & Future Work, paragraph "Word Embedding". `already recorded` (coders A and B, both `finding`, depends = no).
   > Similar social biases based on gender, etc. have been found in embeddings trained on other languages like French, Spanish, Hindi, German, Arabic, Dutch, etc. [201, 244, 257, 269, 363].

No other citation in this part. Every bracketed citation was also checked by script: 363 occurs once, and this part has no citation ranges that could hide it. The author name "Zhou" does not occur. The other recorded citation (PDF p. 133) is in part 2.

## Use of its metric, lists, mitigations or method
None. No MWEAT, Shift / Hybrid / De-Align, or grammatical/semantic two-direction method in the text, tables or figures viewed.

Checked and not a match: the WordBias score (PDF p. 94, §4.3.2, Eq. 4.1).
- The score is cosine_distance(w, g1) − cosine_distance(w, g2), where g1 and g2 are the averages of each subgroup's word vectors. It is called Relative Norm Difference and attributed to [121].
- Like the target paper's s(w, A, B), it is a signed difference of association with two word sets. It has no absolute-value step and no comparison of masculine and feminine forms of a pair, so it is not MWEAT.
- Word lists: the group words and neutral words are English and attributed to other work: "We used group words from the existing literature for each bias type [48, 121, 190] (see Appendix)." (PDF p. 97). The lists themselves are in the appendix (part 2), so they were not compared item by item here. The words shown in this part (Figures 4.1 and 4.3, Table 4.1) are English and are not the target paper's Spanish or French lists.

## Other passages bearing on the draft's issues
None of these cites the target paper, and none gets a code.

1. PDF p. 102, §4.7, paragraph "Group Words" (nearest: B8 and §3.3, word-list sensitivity):
   > They play a critical role in computation of bias scores [355].

   > So far, there is no objective way to choose group words.
2. PDF p. 101, §4.7, paragraph "Quantifying Bias" (nearest: B8 and §3.3):
   > So, the bias scores reported by our tool are susceptible to the possible limitations of this metric and the group words used.
3. PDF p. 97, §4.3.5, Control Panel (nearest: §3.1 zero point; words expected to score zero are named, with no test of where zero lies):
   > Lastly, we included a set of neutral words corresponding to categories like professions, personality traits, etc. which should ideally have no association with bias types like gender, race, etc.
4. PDF p. 94, §4.3.3 Feature Scaling (nearest: the note to the draft's Table 3 that raw values are not comparable across languages; here the comparison is across bias types):
   > For example, a 0.3 bias score for gender bias might mean a much stronger/weaker degree of association compared to the same score for race bias.
5. PDF p. 102, §4.7 (nearest: §3.1 zero point; what a two-pole score does to a word that belongs to neither pole):
   > This can impact the bias scores of words that do not fit into either categories. For example, our tool reports white (race) orientation for the word ‘Asian’ even though it is a different race altogether.

Nothing in this part on WEAT permutation p-values or candidate vocabulary in translation evaluation. WEAT is named once (PDF p. 92, citing [48]) in a list of bias metrics.

## Verdict for this part: nothing new
