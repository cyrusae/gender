# Pilot: 10 works coded, for Cyrus to check

Coded 2026-12-21 by one agent per work, from full text. Every passage below was machine-checked word for word against the PDF text on the stated page (47 passages; 43 exact; 3 are table rows re-joined cell by cell in W115; 1 in W098 runs across a page break).

Mark each work **agree** or say what should change. Questions that need a ruling before the full run are at the end.

| Work | Year | Title | Codes (count) |
| --- | --- | --- | --- |
| W071 | 2022 | Measuring Gender Bias in Word Embeddings of Gendered Languages Requires Disentan | mention (2), method (2), critique (2), lists (1) |
| W015 | 2020 | Gender Bias in Multilingual Embeddings and Cross-Lingual Transfer | mention (3), finding (3), mitigation (2) |
| W134 | 2026 | Estimating Grammatical Gender Directions in Contextual Embeddings under Controll | method (2), mention (4) |
| W115 | 2025 | A systematic review of bias detection methods for non-English word embeddings an | finding (1), critique (1), mention (13) |
| W018 | 2020 | Language (Technology) is Power: A Critical Survey of “Bias” in NLP | critique (1), mention (2) |
| W036 | 2021 | Debiasing Multilingual Word Embeddings: A Case Study of Three Indian Languages | finding (1) |
| W098 | 2023 | Sesgos de género en la Inteligencia Artificial: El Estado de derecho frente a la | finding (1) |
| W013 | 2020 | Evaluating Bias In Dutch Word Embeddings | mention (1) |
| W111 | 2024 | Mitigating gender bias at the language representation level through latent struc | mention (2) |
| W073 | 2022 | Proceedings of BigScience Episode #5 -- Workshop on Challenges & Perspectives in | mention (3) |

## W071: Measuring Gender Bias in Word Embeddings of Gendered Languages Requires Disentangling Grammatical Gender Signals (2022)

- Version coded: preprint v1 (arXiv:2206.01691v1, 3 Jun 2022; carries the AIES'22 ACM reference block); language: en; in-text citations: 7
- Reference entry: [62] Pei Zhou, Weijia Shi, Jieyu Zhao, Kuan-Hao Huang, Muhao Chen, Ryan Cotterell, and Kai-Wei Chang. 2019. Examining Gender Bias in Languages with Grammatical Gender. In Proceedings of the 2019 Conference on Empirical Methods in Natural Language Processing and the 9th International Joint Conference on Natural Language Processing (EMNLP-IJCNLP). Association for Computational Linguistics, Hong Kong, China, 5276–5284. https://doi.org/10.18653/v1/D19-1531
- Notes: The `lists` code is an uncited word-for-word match, not a stated reuse: page 4 (4.2 WEAT Stimuli) says "Science-humanities and men-women stimuli for all languages are available in Project Implicit Website". The work does not use MWEAT or Shift/Hybrid/De-Align; its French men/women stimuli differ from the target paper's French list.

**`method`**, p. 4, 5.1 Grammatical Gender Signal Identification

> Our method of disentangling grammatical gender from embeddings is inspired by Zhou et al. [62]’s use of LDA for identifying grammatical gender. We define the binary classification task of classifying inanimate grammatically feminine and masculine nouns to extract a decision hyperplane that corresponds to grammatical gender.

- Appendix B issue: B9; B13
- Depends: **no**. The work takes only the idea of a classifier-derived grammatical-gender direction; it trains its own linear SVC on its own Universal Dependencies noun lists with animate nouns removed, and reports SVC rather than LDA, so neither the target paper's LDA/SVM discrepancy nor its noun lists enter its results.

**`method`**, p. 3, 3 RELATED WORK

> Our study is similar to [62] in the sense that we also use LDA-like methods (SVC) to identify grammatical gender. However, instead of preserving grammatical gender and using it for other purposes, we disentangle it from embeddings.

- Appendix B issue: B9; B13
- Depends: **no**. Same borrowing as stated in 5.1: the classifier, noun data and embeddings are the work's own, and it removes the grammatical direction rather than using the target paper's semantic-direction construction.

**`critique`**, p. 5, 5.2 Grammatical Gender Signal Disentanglement

> While Zhou et al. [62] apply LDA once to obtain the representation of grammatical gender, our method suggests that the hyperplane obtained using this technique (𝑑®𝑔 ) does not fully capture grammatical gender signals: after 𝑑®𝑔 is projected out of embeddings, 𝑤®′ still carries significant grammatical gender signal as classifiers are still able to classify the grammatical gender of inanimate nouns with high accuracy.

**`critique`**, p. 3, 3 RELATED WORK

> Furthermore, we notice that one iteration of applying LDA/SVC is not sufficient for identifying grammatical gender, so we apply it iteratively to fully capture and disentangle grammatical gender information.

**`lists`**, p. 14, A.6 Spanish (Appendix A WEAT STIMULI LIST), GenS

> men: hombre, niño, padre, masculino, abuelo, esposo, hijo, tio women: niña, femenina, tía, hija, esposa, mujer, madre, abuela

- Appendix B issue: B8; B20; B21
- Depends: **can't tell**. These 16 Spanish men/women words are the same words in the same order as the target paper's released Spanish attribute lists, including the unaccented 'tio' and the mismatched 'masculino'/'femenina', but the work gives no citation here and states its men-women stimuli come from the Project Implicit website, so a shared source rather than reuse is possible; the list is an attribute set in the work's Spanish GenS WEAT (reported -0.32 before, 0.04 after) and the text does not show how much the result moves with the list.

**`mention`**, p. 3, 3 RELATED WORK

> Zhou et al. [62] identify (but do not disentangle) grammatical gender signals by applying Linear Discriminant Analysis (LDA) [20] on 6,000 grammatically feminine and masculine nouns. The resulting vector is projected out of an "overall gender" vector to obtain semantic gender. Since inanimate nouns should not carry semantic gender information, semantic gender component is removed from these nouns while grammatical gender is preserved.

**`mention`**, p. 3, Table 1 caption (in 3 RELATED WORK)

> Our methodology is not directly comparable to Zhou et al. [62] since grammatical gender is not disentangled from word embeddings in their study.

## W015: Gender Bias in Multilingual Embeddings and Cross-Lingual Transfer (2020)

- Version coded: published (Proceedings of the 58th Annual Meeting of the Association for Computational Linguistics, pages 2896–2907, July 5 - 10, 2020); language: en; in-text citations: 6
- Reference entry: Pei Zhou, Weijia Shi, Jieyu Zhao, Kuan-Hao Huang, Muhao Chen, Ryan Cotterell, and Kai-Wei Chang. 2019. Examining gender bias in languages with grammatical gender. In Proceedings of the 2019 Conference on Empirical Methods in Natural Language Processing and the 9th International Joint Conference on Natural Language Processing (EMNLP-IJCNLP), pages 5279–5287.
- Notes: No citation marker is attached at the page 8 passage; it is coded `mitigation` as the same align-to-debiased-English procedure the work ties to Zhou et al. on page 6. The work does not use MWEAT, the target paper's word lists, Shift or Hybrid; its reference entry prints pages 5279–5287.

**`finding`**, p. 2, 2 Related Work (Gender Bias in Word Representations)

> McCurdy and Serbetci (2017) reveal that bias exists in languages with grammatical gender while Zhou et al. (2019) and Lauscher and Glavaš (2019) show that there is bias in bilingual word embeddings.

- Appendix A claim: No number is repeated; the target paper's bilingual-embedding evidence is the Table 2 word pair rows, Original ES and FR (F-MRR / M-MRR gap).
- Appendix B issue: B6
- Depends: **no**. The sentence motivates the study in the related-work section; the work's bilingual results come from its own inBias metric and MIBs word pairs, not from the target paper's word-pair translation test.

**`finding`**, p. 4, 3.2.1 Analyzing Bias before Alignment

> Bias commonly exists across all the four languages. Such results are also supported by WEAT in Zhou et al. (2019), demonstrating the validity of our metric.

- Appendix A claim: Table 1 ES MWEAT, Original (3.6918) and Table 1 FR MWEAT, Original (2.3437), with their reported p-values; no number is repeated.
- Appendix B issue: B1; §3.1 zero point; B8; B4
- Depends: **yes**. Only for the metric-validity statement: the inBias scores in Table 1 are computed independently on the work's own word pairs, but agreement with the target paper's (M)WEAT result is the one external support the text offers for the validity of inBias.

**`finding`**, p. 6, 3.3 Bias after Mitigation

> Similar to Zhou et al. (2019), we find that when we align other embeddings to the ENDEB space, we can reduce the bias in those embeddings.

- Appendix A claim: Table 1 ES MWEAT, De-Align (3.5748 against Original 3.6918), and the Table 1 FR De-Align value (2.3436); no number is repeated.
- Appendix B issue: B3
- Depends: **no**. The target paper's result is cited as agreeing with the work's own Table 3 measurement (e.g. ES 0.0803 to 0.0665 after alignment to ENDEB), which is computed separately and does not use the target paper's numbers.

**`mitigation`**, p. 6, 3.3 Bias after Mitigation

> We analyze how the bias changes after we align the embeddings to such ENDEB space. The ENDEB embeddings are obtained by adopting the method in Bolukbasi et al. (2016) on the original fastText monolingual word embeddings. Table 3 and 4 show the bias score and BLI performance when we do the alignment between ENDEB and other languages. Similar to Zhou et al. (2019), we find that when we align other embeddings to the ENDEB space, we can reduce the bias in those embeddings.

- Appendix B issue: B3
- Depends: **can't tell**. Aligning to hard-debiased English is the De-Align procedure, and inBias is computed between source-language occupation words and source-language seed words, the kind of within-language quantity B3 says an orthogonal alignment cannot change; the work aligns with RCSLS and the text does not say whether the learned map is orthogonal, so it cannot be determined from the text what produces the Table 3 reductions.

**`mitigation`**, p. 8, 4.2 Characterizing Bias in Multilingual Models (Bias after Mitigation)

> To get the less biased multilingual word embeddings, we align other embeddings to the ENDEB space previously obtained in Section 3. Table 9 demonstrates that by adopting such less biased embeddings, we can reduce the bias in transfer learning.

- Appendix B issue: B3
- Depends: **can't tell**. The extrinsic results in Tables 6 and 9 use the same ENDEB-aligned embeddings; the transfer setting does involve English-side vectors, where B3 allows a real effect, but the monolingual ES rows (es-endeb) use only source-language vectors and the text does not say whether the alignment map is orthogonal.

**`mention`**, p. 1, 1 Introduction

> Other studies show that such bias is exhibited in various components of the NLP systems, such as the training dataset (Zhao et al., 2018a; Rudinger et al., 2018), the embeddings (Bolukbasi et al., 2016; Caliskan et al., 2017; Zhou et al., 2019; Manzini et al., 2019) as well as the pre-trained models (Zhao et al., 2019; Kurita et al., 2019).

**`mention`**, p. 2, 2 Related Work (Gender Bias in Word Representations)

> Comparing to Zhou et al. (2019), we show that a different choice of alignment target can help to reduce the bias in multilingual embeddings from both intrinsic and extrinsic perspectives.

**`mention`**, p. 3, 3.1 Quantifying Bias in Multilingual Embeddings (Bias Definition)

> Compared to Zhou et al. (2019), we do not need to separately generate the two gender directions, as in our definition, the difference of the distance already contains such information. In addition, we no longer need to collect the gender neutral word list.

## W134: Estimating Grammatical Gender Directions in Contextual Embeddings under Controlled and Natural Contexts (2026)

- Version coded: preprint v1 (arXiv:2606.30152v1, 29 Jun 2026); language: en; in-text citations: 7
- Reference entry: 5. Zhou P, Shi W, Zhao J, Huang KH, Chen M, Cotterell R, et al. Examining Gender Bias in Languages with Grammatical Gender. In: Proceedings of the 2019 Conference on Empirical Methods in Natural Language Processing and the 9th International Joint Conference on Natural Language Processing (EMNLP-IJCNLP); 2019. p. 5276-84. Available from: https://aclanthology.org/D19-1531/. doi:https://doi.org/10.18653/v1/D19-1531.
- Notes: Numeric citation style; Zhou et al. is reference 5, cited 7 times (pages 2, 4, 8). No MWEAT, no target-paper word lists (noun and occupation lists are generated for this work) and no Shift/Hybrid/De-Align; the WEAT-style score is attributed to Caliskan et al., and the file is the arXiv v1 preprint rather than the conference version named in the candidates list.

**`method`**, p. 8, 4.2 Estimate Grammatical Gender Directions under Different Noise

> The second estimator is based on linear discriminant analysis (LDA), following Zhou et al. [5], which models grammatical gender as a supervised separation problem and identifies the direction that maximizes class separability.

- Appendix B issue: B9
- Depends: **no**. All three estimators (centroid, LinearSVC, LDA) are re-implemented and run on this work's own inanimate-noun lists and contextual embeddings, so its ranking (centroid best, LDA lowest harmonic trade-off) does not inherit any number from the target paper; B9 bears only on the label, since the arm presented as following Zhou et al. is LDA while the target paper's released results come from a linear SVM, the estimator this work attributes to a different source.

**`method`**, p. 2, 1 Introduction

> To generate robust grammatical gender axes, we implement centroid-based [21], SVM-based [22] and LDA-based [5] estimators, and further introduce mean-normalized and median-normalized weighting strategies to down-weight semantically contaminated nouns.

- Appendix B issue: B9
- Depends: **no**. All three estimators (centroid, LinearSVC, LDA) are re-implemented and run on this work's own inanimate-noun lists and contextual embeddings, so its ranking (centroid best, LDA lowest harmonic trade-off) does not inherit any number from the target paper; B9 bears only on the label, since the arm presented as following Zhou et al. is LDA while the target paper's released results come from a linear SVM, the estimator this work attributes to a different source.

**`mention`**, p. 4, 2.2 Disentanglement of Grammatical and Semantic Gender in Word Representations

> Zhou et al. [5] pioneered a disentanglement paradigm that separately estimates grammatical and semantic gender directions in embedding space, and further eliminates grammatical gender components from semantic gender vectors to isolate social gender bias.

**`mention`**, p. 2, 1 Introduction

> While a small body of literatures [5, 19] have proposed disentanglement pipelines to separate the two gender dimensions, all these existing methods [5, 19, 20] rely exclusively on static word embeddings trained from unconstrained natural corpus contexts, and no prior work has attempted such disentanglement within contextual pre-trained language models.

**`mention`**, p. 2, 1 Introduction

> Extensive research [2–4] has confirmed that these models encode pervasive social gender stereotypes within their word and sentence representations, motivating a wide range of embedding debiasing techniques based on orthogonal projection [2, 5, 6].

Plus 1 more `mention` passages (pages 2); all are in `coding/pilot/W134.json`.

## W115: A systematic review of bias detection methods for non-English word embeddings and language models (2025)

- Version coded: published (Artificial Intelligence Review (2025) 58:370, published online 8 October 2025); language: en; in-text citations: 17
- Reference entry: Zhou P, Shi W, Zhao J et al (2019) Examining gender bias in languages with grammatical gender. arXiv preprint arXiv:1909.02224
- Notes: Survey: Zhou et al. is one of its 32 reviewed studies; MWEAT is described (p. 27, with the attribute lists given as the paper states them, cf. B21, and LDA for the grammatical direction, cf. B9) but not run, so no metric/lists/mitigation code; the critique code is a one-clause limitation remark (metric gives no direction of bias) and is borderline. The text file drops the absolute-value bars and summation signs of the MWEAT equation (Eq. 7) that the PDF page shows, and "[...]" in passages marks omitted equations/sentences.

**`finding`**, p. 44, 5.2.10 Comparison of bias metrics

> Zhou et al. (2019) use the WEAT metric to evaluate debiasing techniques derived from Bolukbasi et al. (2016), showing that WEAT scores on DirectBias are at least somewhat correlated.

- Appendix A claim: No Appendix A row matches the wording exactly. Closest rows: Table 1 ES/FR MWEAT, Original vs Shift Ori / Hybrid Ori (MWEAT falls after mitigation along the semantic gender direction); possibly §4.4 / Figure 4 Spearman (WEAT EN vs MWEAT ES), the only correlation the target paper reports.
- Appendix B issue: B2; B3; B7; B8 (if the Table 1 reduction is meant); B17 (if the §4.4 correlation is meant)
- Depends: **no**. The work is a literature review that ran no experiments; this is a single sentence in its comparison-of-metrics subsection and its recommendations (more languages, more bias types, metric limitations) are not built on it.

**`critique`**, p. 28, 5.2.2 Non-English bias detection using WEAT-inspired methods / Modifying WEAT metrics for gendered languages

> Like the metrics in Zhou et al. (2019), Papakyriakopoulos et al. (2020), inBias does not indicate the direction of bias or to what extent encoded bias matches stereotypical bias.

**`mention`**, p. 12, 4 Dimensions of biases, Table 1 (Main types of bias identified in the analyzed papers), row Gender

> Zhou et al. (2019), Zhao et al. (2020),

**`mention`**, p. 22, 5.2.2 Non-English bias detection using WEAT-inspired methods

> Strategies for taking grammatical gender into account involve including all gender forms of translated words in wordlists (Lauscher and Glavaš 2019; Zhou et al. 2019; Zhao et al. 2020), replacing nouns with similar masculine and feminine adjectives (Goldfarb-Tarrant et al. 2020), or comparing the effect of restricting to attributes with a given grammatical gender (McCurdy and Serbetci 2020). Several studies modify the computation of the bias metric to reflect grammatical gender (Zhou et al. 2019; Papakyriakopoulos et al. 2020; Zhao et al. 2020; Lewis and Lupyan 2020),

**`mention`**, p. 24, 5.2.2, Table 4 (Table summarizing all WEAT-like metrics; columns Paper / Languages / Tests / Targets / Attributes), table row re-joined cell by cell

> Zhou et al. (2019) FR, ES MWEAT Male form vs female form of occupations Male vs. female terms

Plus 10 more `mention` passages (pages 27, 28, 28, 32, 34, 34, 35, 46, 47, 50); all are in `coding/pilot/W115.json`.

## W018: Language (Technology) is Power: A Critical Survey of “Bias” in NLP (2020)

- Version coded: published (ACL 2020 proceedings, pages 5454–5476); language: en; in-text citations: 3
- Reference entry: Pei Zhou, Weijia Shi, Jieyu Zhao, Kuan-Hao Huang, Muhao Chen, and Kai-Wei Chang. 2019. Examining gender bias in languages with grammatical genders. In Proceedings of Empirical Methods in Natural Language Processing (EMNLP), pages 5279–5287, Hong Kong, China.
- Notes: Zhou et al. is one of the 146 surveyed papers; the critique passage is about its stated motivation (downstream effects invoked but not measured), not about MWEAT, the word lists or the reported numbers, and the bracketed ellipsis marks an omitted Bolukbasi quote plus the page 3/4 break (framing sentence is on page 3, the Zhou quote on page 4). The two appendix lists classify its motivation as “Vague/unstated” and its technique as “Stereotyping”; coded as mention because they only categorise the paper. Text file drops the fi/ffi ligatures (e.g. “confate”); passages are copied as printed there.

**`critique`**, p. 4, 3.1 Motivations (paragraph "Papers’ motivations confate allocational and representational harms.")

> Many of these papers use the imagined downstream effects to justify focusing on particular system behaviors, even when the downstream effects are not measured. Papers on “bias” in embedding spaces are especially likely to do this because embeddings are often used as input to other systems: [...] “It is essential to quantify and mitigate gender bias in these embeddings to avoid them from affecting downstream applications.” —Zhou et al. (2019)

**`mention`**, p. 22, A.2 Full categorization: Motivations (Vague/unstated)

> Vague/unstated Rudinger et al. (2018); Webster et al. (2018); Dinan et al. (2019); Florez (2019); Jumelet et al. (2019); Lauscher et al. (2019); Liang et al. (2019); Maudslay et al. (2019); May et al. (2019); Prates et al. (2019); Prost et al. (2019); Qian et al. (2019); Swinger et al. (2019); Zhao et al. (2019); Zhou et al. (2019); Ethayarajh (2020);

**`mention`**, p. 23, B Full categorization: Techniques (Stereotyping, list continued from page 22)

> Sedoc and Ungar (2019); Stanovsky et al. (2019); Tan and Celis (2019); Zhao et al. (2019); Zhou et al. (2019); Chopra et al. (2020);

## W036: Debiasing Multilingual Word Embeddings: A Case Study of Three Indian Languages (2021)

- Version coded: preprint v2 (arXiv:2107.10181v2, 22 Jul 2021; carries the HT '21 ACM reference block); language: en; in-text citations: 1
- Reference entry: [21] Pei Zhou, Weijia Shi, Jieyu Zhao, Kuan-Hao Huang, Muhao Chen, Ryan Cotterell, and Kai-Wei Chang. 2019. Examining Gender Bias in Languages with Grammatical Gender. In Proceedings of EMNLP.
- Notes: Single citation, in the related-work survey; coded `finding` because of the wording "reveal that bias exists", but it functions as background and a stricter reading would make it `mention`. No MWEAT, target-paper word lists or Shift/Hybrid/De-Align anywhere in the text.

**`finding`**, p. 2, 2 RELATED WORK

> Zhou et al. [21] reveal that bias exists in languages with grammatical gender and make an attempt to debias English-Spanish embeddings.

- Appendix A claim: No number is repeated; the closest Appendix A rows are the Table 1 MWEAT Original values (ES 3.6918, FR 2.3437), which the target paper presents as showing that Spanish and French embeddings exhibit bias.
- Appendix B issue: B1; §3.1 zero point; B8
- Depends: **no**. The sentence is the work's only use of the target paper; its own experiments use Hindi, Bengali, Telugu and English with InBias/ExBias metrics and linear-projection debiasing, and take no measure, list, mitigation or number from the target paper.

## W098: Sesgos de género en la Inteligencia Artificial: El Estado de derecho frente a la discriminación algorítmica por razón de sexo (2023)

- Version coded: published (Revista Internacional de Pensamiento Político, I Época, Vol. 18, 2023; journal PDF); language: es; in-text citations: 1
- Reference entry: Zhou, P., Shi, W., Zhao, J., Huang, K., Chen, M., Cotterell, R., Chang, K-W. (2019). “Examining Gender Bias in Languages with Grammatical Gender”, en Proceedings of the 2019 Conference on Empirical Methods in Natural Language Processing and the 9th International Joint Conference on Natural Language Processing (EMNLP-IJCNLP). Hong Kong, China. Association for Computational Linguistics. (pp. 5276–5284). https://aclanthology.org/D19-1531/. Fecha de consulta: 08/09/2023.
- Notes: Single in-text citation; the first sentence of the passage begins at the foot of PDF page 5 and the cited sentence is on page 6. The passage presents the result as behaviour of AI translation (it follows a ChatGPT translation example), whereas the row it most resembles concerns retrieval in static bilingual word embeddings.

**`finding`**, p. 6, 2. Sesgos algorítmicos de género: qué son y por qué se producen

> Esta asociación automática de los sistemas de IA, en los idiomas que marcan el género gramatical, como el español o el francés, de determinadas palabras como masculinas o femeninas no es causal ni accidental, sino que responde a la existencia de sesgos de género en las traducciones. Este sesgo opera también para otras profesiones, así, por ejemplo, al traducir del inglés la palabra lawyer, esta tiende a identificarse antes con el sustantivo masculino abogado que con abogada (Zhou et al., 2019).

> [This automatic association by AI systems, in languages that mark grammatical gender, such as Spanish or French, of certain words as masculine or feminine is neither causal (sic; 'casual' is probably meant) nor accidental, but responds to the existence of gender biases in translations. This bias also operates for other professions; thus, for example, when the word lawyer is translated from English, it tends to be identified with the masculine noun abogado sooner than with abogada (Zhou et al., 2019).]

- Appendix A claim: No Appendix A row states this in these words. Closest row: Table 2 word pair, Original ES (ASD / F-MRR / M-MRR / diff) — the masculine occupation form is retrieved ahead of the feminine one for an English occupation word; it also corresponds to the target paper's Figure 2 statement (draft §2.1, §2.5) that masculine occupation nouns lie closer to their English translation than feminine ones.
- Appendix B issue: B6
- Depends: **no**. The article is a legal and policy analysis of algorithmic sex discrimination and its regulation; the Zhou et al. citation supplies one illustrative example in the section defining gender bias, and the article's regulatory conclusions are argued from other cases (voice assistants, Amazon hiring, BOSCO, VioGén) and from EU/Spanish instruments.

## W013: Evaluating Bias In Dutch Word Embeddings (2020)

- Version coded: published (Proceedings of the Second Workshop on Gender Bias in Natural Language Processing, pages 56–71, December 13, 2020); language: en; in-text citations: 1
- Reference entry: Pei Zhou, Weijia Shi, Jieyu Zhao, Kuan-Hao Huang, Muhao Chen, Ryan Cotterell, and Kai-Wei Chang. 2019. Examining Gender Bias in Languages with Grammatical Gender. EMNLP-IJCNLP 2019 - 2019 Conference on Empirical Methods in Natural Language Processing and 9th International Joint Conference on Natural Language Processing, Proceedings of the Conference, pages 5276–5284, 9.
- Notes: Single background citation. The work's own measures are standard WEAT, clustering accuracy and SEAT on Dutch with Hard-Debias and Sent-Debias; no MWEAT, target-paper word lists or Shift/Hybrid/De-Align appear.

**`mention`**, p. 2, 2 Related Work

> While some work has been done in languages that contain grammatical gender like Spanish and French (Zhou et al., 2019), these proposed methods are restricted to traditional embeddings.

## W111: Mitigating gender bias at the language representation level through latent structure understanding and beyond (2024)

- Version coded: thesis (PhD dissertation, University of Delaware, Fall 2024); language: en; in-text citations: 2
- Reference entry: [226] Pei Zhou, Weijia Shi, Jieyu Zhao, Kuan-Hao Huang, Muhao Chen, Ryan Cotterell, and Kai-Wei Chang. Examining gender bias in languages with grammatical gender. In Kentaro Inui, Jing Jiang, Vincent Ng, and Xiaojun Wan, editors, Proceedings of the 2019 Conference on Empirical Methods in Natural Language Processing and the 9th International Joint Conference on Natural Language Processing (EMNLP-IJCNLP), pages 5276–5284, Hong Kong, China, November 2019. Association for Computational Linguistics.
- Notes: All experiments are on English GloVe/Word2vec, Hindi-to-English NMT and English resumes; no MWEAT, Zhou et al. word lists, or Shift/Hybrid/De-Align appear anywhere (the bias score in Eq. 3.12, a difference of absolute cosines to mean feminine/masculine vectors, is attributed to [174, 197], not to Zhou et al., and was not coded). Body (PDF pp. 1-99) and appendix (pp. 136-142) were read in full; the bibliography (pp. 100-135) was searched rather than read entry by entry.

**`mention`**, p. 50, Chapter 4, Mitigating Gender Bias in Hindi to English Neural Machine Translation via De-biased Word Embedding (chapter introduction, before 4.1 Related Work)

> Efforts to understand gender bias in NMT [172] have been reviewed by [189], although their focus primarily revolves around monolingual applications, potentially limiting applicability to languages beyond English and cross-lingual settings [226, 220, 192].

**`mention`**, p. 82, 6.1 Using Latent Variable for Automated De-biasing in Word Embeddings

> 1. Intuition: Think of the latent space as a multidimensional “concept map” of word meanings [3, 226].

## W073: Proceedings of BigScience Episode #5 -- Workshop on Challenges & Perspectives in Creating Large Language Models (2022)

- Version coded: published (workshop paper, proceedings pp. 26-41 = PDF pp. 34-49 of the full proceedings volume); language: en; in-text citations: 3
- Reference entry: Pei Zhou, Weijia Shi, Jieyu Zhao, Kuan-Hao Huang, Muhao Chen, Ryan Cotterell, and Kai-Wei Chang. 2019. Examining Gender Bias in Languages with Grammatical Gender. In Proceedings of the 2019 Conference on Empirical Methods in Natural Language Processing and the 9th International Joint Conference on Natural Language Processing (EMNLP-IJCNLP), pages 5275–5283, Hong Kong, China. Association for Computational Linguistics.
- Notes: The file is the whole 183-page proceedings volume; the only paper in it that cites Zhou et al. is Talat, Névéol, Biderman et al., "You Reap What You Sow: On the Challenges of Bias Evaluation Under Multilingual Settings" (PDF pp. 34-49), which was read in full and coded, while the rest of the volume was searched (Zhou, MWEAT, grammatical gender, Cotterell, co-author names, arXiv id, De-Align) with no other hit. It is a position paper with no experiments; its reference entry prints pages 5275–5283.

**`mention`**, p. 38, 3.4 Bias Measures are Anglo-centric

> Despite the need for evaluating LLMs for a wide range of languages, bias benchmarks that cover non-English languages are rare (Zhou et al., 2019; Joshi et al., 2020).

**`mention`**, p. 38, 3.4 Bias Measures are Anglo-centric

> For instance, many gender bias evaluations focus on Western professions, which are grammatically gendered in some languages (Chen et al., 2021; Zhou et al., 2019) or may not cover other prevalent occupations outside the U.S. (Escudé Font and Costa-jussà, 2019).

**`mention`**, p. 41, 5.3 Acknowledging Differences

> Moreover, the applicability of bias measures across various languages suggests the necessity for cross-linguistic metrics or measurements that can be extended to different languages or cultures (Zhou et al., 2019; Escudé Font and Costa-jussà, 2019; Malik et al., 2021).
