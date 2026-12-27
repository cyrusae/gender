# W103 part 1: PDF pages 1–107
- Pages read: all (1–107), in order, as extracted text. Pages 24, 25, 26, 28, 30, 34, 37, 39, 47 and 63 were also rendered and viewed (Figures 1.1–1.5, 1.8, 1.9 and 2.1, Table 1.2, the WEAT equations); page 63 at full size, the others as small images. Figures 1.6 and 1.7 (pp. 31, 33) were read from caption and extracted text only.
- Chapters/sections covered: front matter; Ch. 1 Executive Summary; Ch. 2 A Survey on Gender Bias in NLP, complete; Ch. 3 Quantifying Gender Biases Towards Politicians on Reddit, from the start into 3.3.2.3 Lexical Biases.
- Citation style and reference list: author–year ("Zhou et al., 2019"). No chapter in this part has its own reference list; the table of contents (PDF p. 10) shows one Bibliography at the end of the thesis, outside this part. Reference entry (from the coders' files): "Pei Zhou, Weijia Shi, Jieyu Zhao, Kuan-Hao Huang, Muhao Chen, Ryan Cotterell, and Kai-Wei Chang. Examining gender bias in languages with grammatical gender. In Proceedings of the 2019 Conference on Empirical Methods in Natural Language Processing and the 9th International Joint Conference on Natural Language Processing (EMNLP-IJCNLP), pages 5276–5284 [...]"

## Citations of the target paper
1. PDF p. 69, Table 2.4 (printed between 2.6.4 and 2.7), row group "Bias in Word Embeddings and Language Models". `already recorded` (coders A and B, `mention`).
   > Lauscher and Glavaš (2019); Zhou et al. (2019); Bartl et al. (2020); May et al. (2019)
2. PDF p. 73, §2.7.2 Detecting Gender Bias in Word Embeddings and Language Models. `already recorded` (coders A and B, `finding`, depends = no).
   > In particular, gender bias in word embeddings of languages with grammatical gender can be expressed in different ways, such as in a discrepancy in semantics between the masculine and feminine forms of the same noun in word embeddings. For example, it has been shown that when aligning Spanish to English word embeddings, the word “abogado” (male lawyer) is closer to “lawyer” than “abogada” (female lawyer) (Zhou et al., 2019).

No other citation in this part; a script search for "Zhou" also finds only these two.

## Use of its metric, lists, mitigations or method
None, cited or uncited. No MWEAT, Shift / Hybrid / De-Align, word lists (beyond the abogado/abogada example above) or grammatical/semantic two-direction method. No other paper in the survey is described as using them.

Checked and not a match:
- The measures section (2.6) and its Table 2.3 (p. 60) do not list the target paper. The embedding measures described are direct/indirect bias, relative norm distance, axis projection, WEAT, SEAT and bias amplification (pp. 62–64). None compares the masculine and feminine forms of a noun.
- The mitigation section (2.8) and its Table 2.5 (p. 79) do not list the target paper. The "shifting" on p. 82 describes Bolukbasi et al. (2016), not the target paper's Shift: "Bolukbasi et al. (2016) suggest shifting word embeddings to be equally male and female in terms of their vector direction."
- The Ch. 6 summary (pp. 29–31) concerns grammatical gender of inanimate nouns and adjective choice. It uses word embeddings as inputs to a causal model and, as summarised here, no gender direction. The chapter itself is outside this part.

## Other passages bearing on the draft's issues
None of these cites the target paper, and none gets a code.

1. PDF pp. 63–64, §2.6.2.2 (nearest: B1 and §3.1, permutation test; standard WEAT, not MWEAT):
   > In Caliskan et al. (2017), the null hypothesis is tested with a permutation test, i.e., the probability that there is no difference between X and Y (in relation to A and B) and therefore, that the word category is not biased. However, results obtained with WEAT should be treated with a grain of salt since Ethayarajh et al. (2019) prove that WEAT systematically overestimates bias.
2. PDF p. 84, §2.8.2.2 (nearest: §3.9, English-derived debiasing applied to grammatical-gender languages; the target paper is not cited here):
   > However, Sun et al. (2019) note that it is unclear if gender-neutralised word embeddings are applicable to languages with grammatical genders.
3. PDF p. 83, §2.8.2.1 (nearest: §3.3, word-list errors):
   > However, these methods strongly rely on the pre-defined lists of gender-neutral words Sedoc and Ungar (2019). Moreover, Zhao et al. (2018b) prove that an error in identifying gender-neutral words affects the performance of the downstream model.
4. PDF p. 62, §2.6.1.2 (nearest: §3.1 zero point; here zero is defined, for a co-occurrence score rather than an embedding score):
   > A word is used in a neutral way if the stereotype score is 0, which means it occurs equally frequently with male and female words in the text.
5. PDF p. 73, §2.7.2 (nearest: §3.4, monolingual versus cross-lingual bias):
   > Interestingly, Lauscher and Glavaš (2019) find that the level of bias in cross-lingual embedding spaces can roughly be predicted from the bias of the corresponding monolingual embedding spaces.

Nothing in this part on candidate vocabulary in translation evaluation.

## Verdict for this part: nothing new
