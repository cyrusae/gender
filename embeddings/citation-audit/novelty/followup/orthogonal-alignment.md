# Follow-up reading: orthogonal alignment and within-language statistics (B3), with a check for B15

Read on 2026-12-26 for `novelty/orthogonal-alignment.md` (B3) and `novelty/candidate-set.md` (B15). Items marked "Reader's note" are inferences from the paper's content, not statements the paper makes.

**Overall.** All seven works were obtained and read in full; none was unavailable.

- **B3: the verdict stays "needs narrowing", with more support.** Three of the seven state that orthogonal alignment preserves within-language structure (Doval et al., Jawanpuria et al., Joulin et al.). Doval et al. is the most useful addition, because it says this of MUSE by name. Jawanpuria et al. print a second table in which a within-language score is identical before and after Procrustes. The other four (Smith et al., Xing et al., Søgaard et al., Artetxe et al. 2018) use or describe orthogonal maps without saying that within-language similarities are unchanged. None connects the property to a bias statistic, and none mentions Zhou et al. (2019), which appeared later than all seven.
- **B3: steps that would break the equality.** The works describe length normalisation, mean centring, re-weighting, dimensionality reduction, averaging towards translations, and unconstrained maps (RCSLS). Any of these applied to the Spanish vectors could move a within-language statistic. Only Doval et al. and Joulin et al. say so of their own step.
- **B15: no change.** None of the seven discusses how the size of the candidate vocabulary at retrieval affects accuracy. Smith et al. use the 200k most common words per language. The other vocabulary sizes given are for training or describe the embeddings, and should not be cited for B15.

## Smith, Turban, Hamblin, Hammerla 2017, "Offline bilingual word vectors, orthogonal transformations and the inverted softmax", ICLR 2017
- Copy read: `fulltext/leads/smith2017.pdf`; arXiv 1702.03859v1 (2017-02-13; page header reads "Under review as a conference paper at ICLR 2017"); all 10 pages including appendices A and B.
- Status: read in full
- Bears on: B3, B15
- What it says on the question:
  - (a) It argues that a self-consistent map between two embedding spaces must be orthogonal, describes the map as a rotation, and says that such maps preserve vector norms. It says that only angles between vectors are meaningful, and compares monolingual spaces to maps that are identical up to rotation. It does not state in terms that within-language similarities, or a score computed from them, are unchanged after mapping. Two steps it describes are not orthogonal: dropping the directions with the smallest singular values after alignment, and the first stage of CCA (centring and re-weighting), which it calls redundant. It does not say that either changes within-language similarities. Nothing on bias.
  - (b) It uses the 200k most common words per language. It says nothing about how the size of the candidate set affects precision.
- Passages:
  - "The vectors have no intrinsic meaning, it is only the angles between vectors which are meaningful." (p. 1, §1)
  - "Two maps drawn by two such cartographers will be identical, except that one will be rotated by an unknown angle with respect to the other." (p. 1, §1)
  - "Orthogonal transformations preserve vector norms, so if we normalise X and Y, then the matrix element Sij = |yi||Oxj| cos(θij) = cos(θij)." (p. 3, §2.2; Sij is a source-target similarity, not a within-language one)
  - "We can perform dimensionality reduction by neglecting the vectors {ui, vi} which arise from the smallest singular values. This is trivial to implement by simply dropping the final few rows of U^T and V^T, and we will show below that it leads to a small improvement in the translation performance." (p. 4, §2.2)
  - "In the first stage, we replace our word vector matrices X and Y by two new vector representations" ... "To the authors, the first stage appears redundant." (p. 4, §2.3, on CCA)
  - B15: "The word vectors were trained using word2vec, and then the 200k most common words in both the English and Italian corpora were extracted." (p. 5, §3)
- Reader's note: Table 3 (p. 6) shows precision @1 falling with the frequency rank of the source word (0.690 for ranks 0-5k, 0.200 for 100-200k). That varies the query, not the candidate set, so it is not evidence for B15.
- Does not cover: any monolingual evaluation before and after mapping, bias, or candidate-set size as a variable.
- Effect on the earlier verdict: no change on B3 (a weaker statement of the premise than Artetxe et al. 2016 or Conneau et al. 2018; it adds dimensionality reduction as a non-orthogonal step in a published pipeline). No change on B15 (200k convention only).
- BibTeX:
```
@inproceedings{smith-etal-2017-offline,
    title = "Offline bilingual word vectors, orthogonal transformations and the inverted softmax",
    author = "Smith, Samuel L. and Turban, David H. P. and Hamblin, Steven and Hammerla, Nils Y.",
    booktitle = "International Conference on Learning Representations ({ICLR})",
    year = "2017",
    url = "https://arxiv.org/abs/1702.03859",
    eprint = "1702.03859",
    archivePrefix = "arXiv"
}
```

## Xing, Wang, Liu, Lin 2015, "Normalized Word Embedding and Orthogonal Transform for Bilingual Word Translation", NAACL-HLT 2015
- Copy read: `fulltext/leads/xing2015.pdf`; published version (ACL Anthology N15-1104); all 6 pages.
- Status: read in full
- Bears on: B3, B15
- What it says on the question:
  - (a) It constrains the map to be orthogonal so that mapped vectors keep unit length. It does not say that within-language similarities or the monolingual geometry are preserved. Its monolingual word-similarity experiment compares normalised with unnormalised embeddings, not embeddings before and after mapping. Two steps it describes are not orthogonal: length normalisation during training, which changes the word-similarity score, and padding with a constant followed by renormalising when the two dimensions differ. Nothing on bias.
  - (b) Nothing on how candidate vocabulary size affects accuracy, and no 200k convention. It reports its own vocabulary sizes and the share of gold translations in the target vocabulary.
- Passages:
  - "To respect the normalization constraint on word vectors, the linear transform in the bilingual projection has to be constrained as an orthogonal transform." (p. 1007, §1)
  - "In this case, the normalization constraint on word vectors can be satisfied by constraining W as an orthogonal matrix" (p. 1008, §4)
  - "It can be observed that the normalized word vectors offer a high correlation with human judgement than the unnormalized counterparts." (p. 1009, §5.2, wording as printed)
  - "we extend the low-dimensional vector space by padding a small tunable constant at the end of the word vectors" ... "The vectors are then renormalized after the padding to respect the normalization constraint." (p. 1009, §4)
  - B15: "The training resulted in embedding of 169k English tokens and 116k Spanish tokens." (p. 1009, §5.1); "Note that not all the words translated by Google are in the vocabulary of the target language; the vocabulary coverage is 99.5% in our test." (p. 1010, §5.3)
- Does not cover: preservation of angles or dot products under the map, bias, or candidate-set size as a variable.
- Effect on the earlier verdict: no change on either finding. It is a source for the orthogonality constraint and for the normalisation step, not for monolingual invariance.
- BibTeX:
```
@inproceedings{xing-etal-2015-normalized,
    title = "Normalized Word Embedding and Orthogonal Transform for Bilingual Word Translation",
    author = "Xing, Chao and Wang, Dong and Liu, Chao and Lin, Yiye",
    booktitle = "Proceedings of the 2015 Conference of the North {A}merican Chapter of the Association for Computational Linguistics: Human Language Technologies",
    month = may # "--" # jun,
    year = "2015",
    address = "Denver, Colorado",
    publisher = "Association for Computational Linguistics",
    url = "https://aclanthology.org/N15-1104/",
    doi = "10.3115/v1/N15-1104",
    pages = "1006--1011"
}
```

## Doval, Camacho-Collados, Espinosa-Anke, Schockaert 2018, "Improving Cross-Lingual Word Embeddings by Meeting in the Middle", EMNLP 2018
- Copy read: `fulltext/leads/doval2018.pdf`; published version (ACL Anthology D18-1027); all 11 pages.
- Status: read in full
- Bears on: B3, B15
- What it says on the question:
  - (a) It says that orthogonally constrained alignment leaves the structure of the monolingual spaces unchanged, and says so of MUSE and VecMap by name. MUSE is the tool Zhou et al. name. It then adds a step that is not orthogonal: an unconstrained least-squares map on each language towards the average of translation pairs. It says that this step changes the internal structure of both monolingual spaces, and reports changed monolingual word-similarity scores. It gives Spanish masculine and feminine nouns as an example of language-specific structure, and expects the extra step to give more "neutral" monolingual embeddings by reducing language-specific and corpus-specific biases. It does not measure social or gender bias.
  - (b) Nothing on the size of the candidate or target vocabulary, and no 200k figure.
- Passages:
  - "These alignments are generally modeled as linear transformations, which are constrained such that the structure of the initial monolingual spaces is left unchanged. This can be achieved by imposing an orthogonality constraint on the linear transformation (Xing et al., 2015; Artetxe et al., 2016)." (p. 294, §1)
  - "While VecMap and MUSE do not transform the initial monolingual spaces, our model transforms both spaces simultaneously." (p. 299, §4.2.2)
  - "Our approach is motivated by the fact that these alignment methods do not change the structure of the individual monolingual spaces." (p. 301, §5)
  - "Importantly, the internal structure of the two monolingual fragments themselves is also affected by this step. By averaging between the representations obtained from different languages, we hypothesize that the impact of language-specific phenomena and corpus specific biases will be reduced, thereby ending up with more “neutral” monolingual embeddings." (pp. 296-297, §3.2; "this step" is their extra, non-orthogonal one)
  - "this structure is influenced by language-specific phenomena, e.g., the fact that Spanish distinguishes between masculine and feminine nouns (Davis, 2015) as well as the specific biases of the different corpora" (p. 294, §1)
  - "VecMap uses an orthogonal transformation over normalized word embeddings." (p. 296, §3.1)
  - B15, closest passage: "word translations are retrieved through a nearest-neighbor search of words in the target language, using cosine distance." (p. 298, §4.2.1)
- Points to weigh against the draft:
  - One sentence is softer than the others: "the methods presented in the previous section apply constraints to ensure that the structure of the monolingual embeddings is largely preserved" (p. 296, §3.2; "largely").
  - The paper offers a published mechanism by which moving Spanish towards English could change Spanish-internal relations, but only with a non-orthogonal step after the alignment. Zhou et al. do not describe such a step for De-Align.
- Reader's note: Table 2 (p. 299) gives slightly different Spanish monolingual similarity scores for the VecMap and MUSE versions of the same embeddings (SemEval r 70.0 and 70.5; RG-65 r 86.6 for both). The paper does not explain the difference. VecMap's preprocessing is a possible source. The unmapped embeddings are not scored, so the table does not test invariance.
- Does not cover: a monolingual score before and after alignment alone, or any bias statistic.
- Effect on the earlier verdict: strengthens the "needs narrowing" verdict on B3. It is a further published statement of the premise, made about MUSE by name, in a paper that mentions Spanish grammatical gender. No change on B15.
- BibTeX:
```
@inproceedings{doval-etal-2018-improving,
    title = "Improving Cross-Lingual Word Embeddings by Meeting in the Middle",
    author = "Doval, Yerai and Camacho-Collados, Jose and Espinosa-Anke, Luis and Schockaert, Steven",
    booktitle = "Proceedings of the 2018 Conference on Empirical Methods in Natural Language Processing",
    month = oct # "-" # nov,
    year = "2018",
    address = "Brussels, Belgium",
    publisher = "Association for Computational Linguistics",
    url = "https://aclanthology.org/D18-1027/",
    doi = "10.18653/v1/D18-1027",
    pages = "294--304"
}
```

## Jawanpuria, Balgovind, Kunchukuttan, Mishra 2019, "Learning Multilingual Word Embeddings in Latent Metric Space: A Geometric Approach", TACL 7
- Copy read: `fulltext/leads/jawanpuria2019.pdf`; published version (ACL Anthology Q19-1007); all 14 pages.
- Status: read in full
- Bears on: B3, B15
- What it says on the question:
  - (a) It says in one sentence that orthogonality preserves monolingual distances. Its Table 5 gives a monolingual analogy score that is identical for the original and the Procrustes-mapped English embeddings and lower for two methods with non-orthogonal steps. Its own map combines language-specific rotations with a shared positive-definite metric, and it calls the result non-orthogonal. Nothing on bias.
  - (b) No statement on candidate-set size at retrieval. The vocabulary sizes it gives (25,000 and 200,000) are for training or dictionary induction, not for the evaluation candidate set.
- Passages:
  - "Orthogonality preserves monolingual distances and ensures the transformation is reversible." (p. 108, §2)
  - Table 5, "Results on the monolingual word analogy task" (p. 115): Original English embeddings 76.66; Procrustes 76.66; MSF 76.59; GeoMM 75.21 (accuracy, %).
  - "We observe that there is no significant drop in the monolingual performance by the use of non-orthogonal mappings compared with monolingual embeddings as well as other bilingual embeddings (Procrustes and MSF)." (p. 115, §6.4)
  - "Søgaard et al. (2018) have argued that monolingual embedding spaces across languages are not necessarily isomorphic, hence learning an orthogonal transformation alone may not be sufficient." (p. 110, §3.1)
  - B15, closest passages: "In order to keep the computational cost low, we restrict the vocabulary list to k most frequent words for both the languages" (p. 116, §8); "RCSLS uses the full vocabulary list of the source and target languages (200,000 words each) during training." (p. 117, §8)
- Reader's note: the first three Table 5 values (76.66, 76.66, 76.59) are the same as in Artetxe et al. 2016, Table 1, on what appears to be the same data. Treat the table as repeating that result, not as clearly independent evidence.
- Does not cover: any association or bias statistic, or candidate-set size as a variable.
- Effect on the earlier verdict: strengthens B3's "needs narrowing" verdict slightly (a second published table with a within-language score unchanged under Procrustes). No change on B15.
- BibTeX:
```
@article{jawanpuria-etal-2019-learning,
    title = "Learning Multilingual Word Embeddings in Latent Metric Space: A Geometric Approach",
    author = "Jawanpuria, Pratik and Balgovind, Arjun and Kunchukuttan, Anoop and Mishra, Bamdev",
    journal = "Transactions of the Association for Computational Linguistics",
    volume = "7",
    year = "2019",
    address = "Cambridge, MA",
    publisher = "MIT Press",
    url = "https://aclanthology.org/Q19-1007/",
    doi = "10.1162/tacl_a_00257",
    pages = "107--120"
}
```

## Søgaard, Ruder, Vulić 2018, "On the Limitations of Unsupervised Bilingual Dictionary Induction", ACL 2018
- Copy read: `fulltext/leads/sogaard2018.pdf`; published version (ACL Anthology P18-1072); all 11 pages.
- Status: read in full
- Bears on: B3, B15
- What it says on the question:
  - (a) It does not say that an orthogonal map leaves monolingual similarities unchanged. Its subject is whether the embedding spaces of two languages have the same shape to begin with, and it finds that they do not. It describes the MUSE pipeline step by step: adversarial mapping, then refinement by solving the orthogonal Procrustes problem, then CSLS retrieval. It names dimensionality reduction as a step that changes the geometry. Nothing on social or gender bias (its one use of "bias" is about language selection).
  - (b) It adopts the 1,500-pair MUSE test sets and reports P@1. It states no candidate or target vocabulary size and does not discuss its effect. It does show that P@1 depends on the make-up of the query set: part of speech, frequency and shared spelling.
- Passages:
  - "A new translation matrix W that translates between the spaces X and Y of these frequent word pairs is then induced by solving the Orthogonal Procrustes problem" (p. 781, §3.2)
  - "dimensionality reduction will alter the geometric shape and remove characteristics of the embedding graphs that are important for alignment" (p. 780, §3.1)
  - "We take this as evidence that word embeddings are not approximately isomorphic across languages." (p. 779, §2)
  - B15, closest passages: "each test set in each language consists of 1500 gold translation pairs." (p. 781, §4); "Here, we analyze the performance of the unsupervised approach across different parts-of-speech, frequency bins, and with respect to query words that have orthographically identical counterparts in the target language" (p. 785, §4.6)
- Reader's note: the refinement step ends in a Procrustes solution of the form UVᵀ, which is exactly orthogonal. So the earlier write-up's caveat about an "approximately orthogonal" MUSE map applies to the adversarial map before refinement, not to a refined or supervised Procrustes map (see also Conneau et al. 2018, §2.2: "we apply the Procrustes solution in (2) on this generated dictionary"). Zhou et al. do not say which mode they used, so this narrows the caveat and does not remove it.
- Does not cover: any within-language score before and after alignment, or candidate-set size.
- Effect on the earlier verdict: no change on either finding.
- BibTeX:
```
@inproceedings{sogaard-etal-2018-limitations,
    title = "On the Limitations of Unsupervised Bilingual Dictionary Induction",
    author = "S{\o}gaard, Anders and Ruder, Sebastian and Vuli{\'c}, Ivan",
    booktitle = "Proceedings of the 56th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)",
    month = jul,
    year = "2018",
    address = "Melbourne, Australia",
    publisher = "Association for Computational Linguistics",
    url = "https://aclanthology.org/P18-1072/",
    doi = "10.18653/v1/P18-1072",
    pages = "778--788"
}
```

## Artetxe, Labaka, Agirre 2018, "A robust self-learning method for fully unsupervised cross-lingual mappings of word embeddings", ACL 2018
- Copy read: `fulltext/leads/artetxe2018.pdf`; published version (ACL Anthology P18-1073); all 10 pages. Identity confirmed from the title page: this is the ACL 2018 VecMap paper. It is not the AAAI 2018 paper "Generalizing and improving bilingual word embedding mappings with a multi-step framework of linear transformations", which it cites as 2018a and which was not on this list and not read.
- Status: read in full
- Bears on: B3, B15
- What it says on the question:
  - (a) It does not say that an orthogonal map leaves monolingual similarities unchanged. It is the most detailed account in this set of the non-orthogonal steps in a common pipeline: length normalisation, mean centring and a second length normalisation before mapping, and symmetric re-weighting by the square root of the singular values after it. It describes whitening and de-whitening as part of an earlier framework. It does not say that these steps change within-language similarities. Nothing on bias.
  - (b) It restricts the vocabulary used to induce the dictionary during training (20,000 words) and reports slightly better accuracy than with 100,000. That is a training setting. It does not state the candidate vocabulary used for evaluation, or say how its size would affect accuracy.
- Passages:
  - "Our method starts with a pre-processing that length normalizes the embeddings, then mean centers each dimension, and then length normalizes them again." (p. 791, §3.1)
  - "we apply re-weighting symmetrically in both languages, taking WX = US^{1/2} and WZ = VS^{1/2}." (p. 793, §3.4; exponents transcribed)
  - "orthogonal methods, which map the embeddings in one or both languages under the constraint of the transformation being orthogonal" (p. 790, §2)
  - B15, closest passages: "we propose to restrict the dictionary induction process to the k most frequent words in each language, where we find k = 20,000 to work well in practice." (p. 792, §3.3); "The frequency-based vocabulary cutoff also has a positive effect, yielding to slightly better accuracies and much faster runtimes." (p. 796, §5.3); "some datasets comprise unusually small embeddings, with only 50 dimensions and around 5,000-10,000 vocabulary items" (p. 793, §4, given as one of the "favorable conditions" of earlier evaluations)
- Reader's note: Table 4's cutoff row (EN-ES average 37.33 with k = 20,000 and 34.88 with k = 100,000) should not be cited for B15. The cutoff changes the learned mapping, not the candidate set at test time. The "favorable conditions" remark is the closest to B15, but it lists small vocabularies together with low dimensionality and does not separate their effects.
- Does not cover: any within-language score, or the evaluation candidate set.
- Effect on the earlier verdict: no change on either finding. It is a citable source for the steps that would break the exact-orthogonality condition.
- BibTeX:
```
@inproceedings{artetxe-etal-2018-robust,
    title = "A robust self-learning method for fully unsupervised cross-lingual mappings of word embeddings",
    author = "Artetxe, Mikel and Labaka, Gorka and Agirre, Eneko",
    booktitle = "Proceedings of the 56th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)",
    month = jul,
    year = "2018",
    address = "Melbourne, Australia",
    publisher = "Association for Computational Linguistics",
    url = "https://aclanthology.org/P18-1073/",
    doi = "10.18653/v1/P18-1073",
    pages = "789--798"
}
```

## Joulin, Bojanowski, Mikolov, Jégou, Grave 2018, "Loss in Translation: Learning Bilingual Word Mapping with a Retrieval Criterion", EMNLP 2018
- Copy read: `fulltext/leads/joulin2018.pdf`; published version (ACL Anthology D18-1330); all 6 pages. Also the 4-page supplement from the Anthology, saved as `fulltext/leads/joulin2018supp.pdf`.
- Status: read in full
- Bears on: B3, B15
- What it says on the question:
  - (a) It states both directions: an orthogonal map preserves distances and word similarities, and a non-orthogonal map changes dot products. It then measures the size of the change for its own non-orthogonal aligner (RCSLS), including for Spanish aligned to English. It describes refinement, and centring for English-Chinese only. Nothing on bias.
  - (b) It mentions a 200k vocabulary only for training (the extended normalisation in its loss). It does not state the candidate-set size at retrieval or discuss its effect. It does show that accuracy depends on the make-up of the test set: removing exact string matches generally lowers scores.
- Passages:
  - "This choice preserves distances between word vectors, and likewise word similarities." (p. 2980, §2)
  - "Non-orthogonal mapping of word vectors changes their dot products. We evaluate the impact of this mapping on word analogy tasks" (p. 2983, §4.5)
  - "Regardless of the source language, the mapping does not negatively impact the word vectors. Similarly, our alignement has also little impact on word similarity, as shown in Table 6." (p. 2983, §4.5, spelling as printed)
  - Spanish rows, original against mapped to English: analogies, total 56.8 and 57.9 (Table 4, p. 2982); WS353 word similarity 59 and 61 (Table 6, p. 2983). French rows: analogies, total 68.5 and 68.1 (Table 4).
  - "These experiments concur with the previous observation that a linear non-orthogonal mapping does not hurt the geometry of the word vector space, and even improves it in some cases." (supplement, §3)
  - B15, closest passages: "“Ext.” uses the full 200k vocabulary and “Train” only uses the pairs from the training lexicon." (Table 2 caption, p. 2982; about training); "the performance of all the methods drop when the exact string matches are removed" (supplement, §4)
- Point to weigh against the draft: these are published small changes in Spanish within-language scores after a non-orthogonal alignment to English. They are analogy and similarity scores, not association scores, so they do not show that such a map produced Zhou et al.'s 3.5748. They do show that small within-language changes after an alignment are ordinary when the map is not orthogonal. That supports the draft leaving the source "undetermined".
- Reader's note: in supplement Table 7 the BP averages rise slightly when exact matches are removed (NN 54.6 to 56.6; CSLS 60.8 to 61.5), so the sentence about "all the methods" does not hold for BP.
- Does not cover: any bias statistic, or candidate-set size as a variable.
- Effect on the earlier verdict: no change on B3 (the main passages were already quoted in the earlier write-up; the Spanish rows are added here). No change on B15.
- BibTeX:
```
@inproceedings{joulin-etal-2018-loss,
    title = "Loss in Translation: Learning Bilingual Word Mapping with a Retrieval Criterion",
    author = "Joulin, Armand and Bojanowski, Piotr and Mikolov, Tomas and J{\'e}gou, Herv{\'e} and Grave, Edouard",
    booktitle = "Proceedings of the 2018 Conference on Empirical Methods in Natural Language Processing",
    month = oct # "-" # nov,
    year = "2018",
    address = "Brussels, Belgium",
    publisher = "Association for Computational Linguistics",
    url = "https://aclanthology.org/D18-1330/",
    doi = "10.18653/v1/D18-1330",
    pages = "2979--2984"
}
```
