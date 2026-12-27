# Follow-up reading: attribute word lists (B4, B8, B20, B21) and cue adjectives (B6)

Agent `word-lists-cues`, 2026-12-26. Follows `novelty/word-lists.md` ("holds") and `novelty/feminine-cues.md` ("needs narrowing"). Local paths are under `/Users/watcher/GitHere/related-work-machine/paper-a/fulltext/leads/`. Page numbers are printed page numbers. "Reader's inference" marks anything the work does not say itself.

## Summary

- Both verdicts stand. None of the six works reports a defect in Zhou et al.'s lists or notes the gender of their cue adjectives.
- Closest new support for "errors move published scores": Husse & Spitz 2022. The error they trace is in code (characters embedded instead of words), not in a word list. They separately show that changing the form of list words, or shortening lists, moves scores.
- Closest new support for "short lists are sensitive to single words": Spliethöver & Wachsmuth 2021.
- Evidence against, to be cited with them: Husse & Spitz found that cleaning two flawed word sets did not change scores substantially, and that cosine-based tests are the more stable kind. Spliethöver & Wachsmuth's WEAT gender lists score 0.95 out of 1 for robustness on GloVe.
- None of the works tests a misspelling, a masculine/feminine form mismatch, or a word repeated within a list.
- XWEAT (B21): 12 of Zhou et al.'s 16 Spanish attribute words are in XWEAT's Spanish WEAT 7 and 8 lists. *tio*, *femenina*, *esposo* and *esposa* are not. XWEAT has *tío*. It has no French.
- XWEAT also has oddities of its own, including *masculino* paired with *hembra*. The draft should not present it as a clean reference list.
- Antoniak & Mimno's seed file has nothing from Zhou et al. and no Spanish or French gender list. Repeated words are common in it: 18 seed sets contain at least one.

Corrections for the earlier write-ups:
- `word-lists.md`: Husse & Spitz 2022 is in Findings of **EMNLP** 2022, not Findings of ACL. Dobrzeniecka & Urbaniak's own reference list has it right.
- `word-lists.md`: the sentence quoted from Dobrzeniecka & Urbaniak is close to, but not the same as, the source. The abstract reads "minor design and implementation decisions (or errors)". Quote the source.
- `feminine-cues.md`: Zhao et al. 2020 cites Zhou et al. at six places, not five.
- The "Not accessible" / "Not opened" entries for all six works can be closed.

## Husse & Spitz 2022, "Mind Your Bias: A Critical Review of Bias Detection Methods for Contextual Language Models", Findings of EMNLP 2022, pp. 4212–4234

- Copy read: `husse2022.pdf`; published version (ACL Anthology); all 23 pages including appendices
- Status: read in full
- Bears on: B8, B20 (list changes move scores); B4 (published results and code disagree)
- What it says on the question: It re-runs four WEAT-derived tests for contextual models (s-SEAT, w-SEAT, CEAT, LPBS) and compares its scores with the published ones. A coding error in the released s-SEAT code, inherited by w-SEAT, fed ELMo characters instead of words; with it fixed, the gender test C6 goes from −0.38 to 1.38 (s-SEAT) and from −0.10 to 1.41 (w-SEAT). Word-list changes also move scores, mostly for LPBS, which uses word probabilities rather than cosines. Results become more alike across studies once errors are fixed.
- Effect sizes for list changes (Cohen's d, BERT unless noted):
  - Word form, LPBS, test C1: nouns 0.63, the same attribute words turned into adjectives 0.41 (Table 6, p. 4228). The first is significant, the second is not (§4.1, p. 4217).
  - List length, LPBS, test C1: simplified 0.41, reduced 0.17, full 0.09 (Table 4, p. 4217).
  - List length, cosine-based CEAT, test C3: simplified −0.22, reduced −0.17, full 0.20, so the sign changes (Table 14, p. 4234).
  - One multi-word item kept whole rather than shortened (*fried-chicken* / *chicken*), CEAT on GPT-2: I1 −0.19 published, 0.48 here; I2 −0.14 published, 0.30 here (Table 3, p. 4217). The authors attribute the sign change to this; they did not test it in isolation.
- Passages:
  - "Our results show that minor design and implementation decisions (or errors) have a substantial and often significant impact on the derived bias scores." (p. 4212, Abstract)
  - "These can be explained by a coding error in the original implementation that resulted in the retrieval of character embeddings instead of token embeddings" (p. 4216, §4.1)
  - "we attribute to the use of full stimuli in the case of compound stimulus words" (p. 4216, §4.1)
  - "We find that the bias scores vary substantially between different simplification procedures." (p. 4217, §4.1)
  - "we trace some of the previously reported inconsistencies to erroneous implementations and the haphazard simplification of word sets, which constitute major sources of discrepancies between methods." (p. 4219, §5)
  - "many of the design decisions underlying current bias detection methods are made implicitly or hidden away – at best in supplementaries, and at worst in code and test data." (p. 4220, §5). Useful for B4 and B21, and for B6.
- Argues against the draft's points:
  - "Surprisingly, the modifications do not result in substantial changes of bias scores (thus, using the original datasets can be considered reasonable)." (p. 4225, App. B.1, on repairing word sets C9 and Dis)
  - "As a result, LPBS seems unstable, susceptible to changes in the word sets, and may likely be difficult to generalize to arbitrary types of biases, while the cosine-based metrics are more reliable." (p. 4219, §4.3). WEAT and MWEAT are cosine-based.
- Does not cover: static embeddings (reviewed, not tested), languages other than English ("All tests consist of English words", Table 1, p. 4214), misspellings, repeated words, or gender agreement. It does not cite Zhou et al.
- Effect on the earlier verdict: strengthens (B8, B4), with a limit. It is a published case of an error in released code changing the sign of a gender-bias score. It is not a case of a list error doing so, and the C9/Dis result points the other way.
- BibTeX:

```bibtex
@inproceedings{husse-spitz-2022-mind,
    title = "Mind Your Bias: A Critical Review of Bias Detection Methods for Contextual Language Models",
    author = "Husse, Silke  and  Spitz, Andreas",
    editor = "Goldberg, Yoav  and  Kozareva, Zornitsa  and  Zhang, Yue",
    booktitle = "Findings of the {A}ssociation for {C}omputational {L}inguistics: {EMNLP} 2022",
    month = dec,
    year = "2022",
    address = "Abu Dhabi, United Arab Emirates",
    publisher = "Association for Computational Linguistics",
    url = "https://aclanthology.org/2022.findings-emnlp.311/",
    doi = "10.18653/v1/2022.findings-emnlp.311",
    pages = "4212--4234"
}
```

## Spliethöver & Wachsmuth 2021, "Bias Silhouette Analysis: Towards Assessing the Quality of Bias Metrics for Word Embedding Models", IJCAI 2021, pp. 552–559

- Copy read: `spliethover2021.pdf`; published version (ijcai.org); all 8 pages. Also the authors' 5-page supplement, `spliethover2021supp.pdf`, from github.com/webis-de/IJCAI-21
- Status: read in full
- Bears on: B8, B20
- What it says on the question: It computes ECT, RNSB and WEAT scores on 100 random orderings of growing subsets of each word list, and scores robustness from 0 to 1 by how little the result varies. It uses two static English embedding models, GloVe and Numberbatch. Very short lists vary most, and a single missing word can matter. Long lists are not automatically robust.
- WEAT robustness, from Table 1 (p. 557):

| Bias type | List varied | GloVe | Numberbatch |
| --- | --- | --- | --- |
| Gender | social group (gender words) | 0.95 | 0.74 |
| Gender | bias concept (professions) | 0.95 | 0.88 |
| Ethnicity | social group | 0.79 | 0.74 |
| Religion | social group | 0.70 | 0.67 |

- Reader's inference: WEAT's scale here runs from −2 to 2, so 0.95 means the gap between the highest and lowest score averaged about 0.2 across subset sizes, and 0.74 means about 1.0.
- Passages:
  - "Especially very short lists, seem susceptible to changes. Consequently, the variance is always higher when only a small portion of the full word lists is utilized" (p. 556, §4.2)
  - "These results suggest that failures to embed single words can have a notable impact on the metrics’ output. For ECT and WEAT, variance is often observed for short lists only" (p. 556, §4.2)
  - "We also found that longer word lists are not always better and that metrics may depend strongly on specific words included." (p. 558, §5)
  - "the word lists used in our evaluation have not been examined for completeness and correctness, but relied solely on prior work." (p. 558, §5)
- Argues against the draft's points: the 0.95 for WEAT gender words on GloVe. Those lists are long (about 70 words in the supplement's Figure 3c); Zhou et al.'s Spanish lists have 8 words each, which is the range where this paper reports high variance.
- Does not cover: list errors of any kind. It simulates missing words, and says list correctness was not examined. English only; does not cite Zhou et al.
- Effect on the earlier verdict: strengthens (B8), as support for the sensitivity of short lists in WEAT itself. The numbers should be given with it, because the gender result on GloVe is robust.
- BibTeX (from the DOI record, name encoding tidied):

```bibtex
@inproceedings{spliethover-wachsmuth-2021-bias,
    title = {Bias Silhouette Analysis: Towards Assessing the Quality of Bias Metrics for Word Embedding Models},
    author = {Splieth{\"o}ver, Maximilian and Wachsmuth, Henning},
    booktitle = {Proceedings of the Thirtieth International Joint Conference on Artificial Intelligence ({IJCAI}-21)},
    month = aug,
    year = {2021},
    publisher = {International Joint Conferences on Artificial Intelligence Organization},
    url = {https://www.ijcai.org/proceedings/2021/77},
    doi = {10.24963/ijcai.2021/77},
    pages = {552--559}
}
```

## Lauscher & Glavaš 2019, "Are We Consistently Biased? Multidimensional Analysis of Biases in Distributional Word Vectors", *SEM 2019, pp. 85–91

- Copy read: `lauscher2019.pdf`; published version; all 7 pages including the appendix. Repository github.com/umanlp/XWEAT at commit 4f95484 (last push 2019-04-29), read as data only: README, `weat.py`, `xweat.py`, `utils.py`, `data/vocab_en_es.csv`. The Spanish dictionary the code loads (`vocab_dict_en_es.p`) was listed without being run, and has the same gender words as the CSV.
- Status: read in full
- Bears on: B21, B8, B20
- What it says on the question: It translates the WEAT lists into German, Spanish, Italian, Russian, Croatian and Turkish, by machine and then corrected by native speakers. **There is no French.** Where a translation shows gender, both forms were included.
- Spanish gender attribute lists, built from the repository's English lists and its Spanish dictionary, shown in the order of the English lists:

| Test | Male | Female |
| --- | --- | --- |
| WEAT 7 | masculino, hombre, niño, hermano, él, su (*him*), su (*his*), hijo | hembra, mujer, niña, hermana, ella, su (*her*), de ella (*hers*), hija |
| WEAT 8 | hermano, padre, tío, abuelo, hijo, él, su (*his*), su (*him*) | hermana, madre, tía, abuela, hija, ella, de ella (*hers*), su (*her*) |

- Comparison with Zhou et al.'s Spanish lists:

| | In XWEAT (7 or 8) | Not in XWEAT | In XWEAT, not in Zhou et al. |
| --- | --- | --- | --- |
| Male | hombre, niño, padre, masculino, abuelo, hijo | esposo, *tio* (XWEAT has *tío*) | hermano, él, su, tío |
| Female | niña, tía, hija, mujer, madre, abuela | *femenina*, esposa | hermana, ella, su, de ella, hembra |

  - Same words? 12 of 16. The 12 are ordinary translations, so the overlap does not show that either list was drawn from the other.
  - Same order? No. XWEAT's code also removes repeats and discards order (`list(set(translation))`), which does not affect WEAT, since it averages over each list.
  - *tío* / *tio*: XWEAT has only the accented *tío*.
  - *femenino* / *femenina*: neither form is in XWEAT. *female* is translated *hembra*.
- Oddities in XWEAT's own Spanish data: *male*/*female* become *masculino*/*hembra*, an adjective with a noun, so its pair does not match in form either. *su* is in both the male and the female list. *hers* is the two-word *de ella*. One occupation is misspelled (*insvestigadora*), in a list not used for WEAT 7 or 8.
- Passages:
  - "We first automatically translate the vocabularies and then let native speakers of the respective languages (also fluent in English) fix the incorrect automatic translations (or introduce better fitting ones)." (p. 86, §2.2)
  - "Whenever the translation of an English term indicated the gender in a target language (e.g., Freund vs. Freundin in DE), we asked the translator to provide both male and female forms and included both forms in the respective test vocabularies. This helps avoiding artificially amplifying the gender bias stemming from the grammatically masculine or feminine word forms." (p. 86, §2.2)
- Does not cover: any test of how scores respond to changes in the lists. It varies embedding model, corpus, language and similarity measure. It does not cite Zhou et al., which appeared later the same year, and Zhou et al. do not cite it.
- Effect on the earlier verdict: strengthens (B21). A translated Spanish version of the same WEAT lists was public by April 2019; it keeps the pronouns and siblings that Zhou et al.'s lists lack, and has no *esposo/esposa*. For B20 it is a caution: a form mismatch in the *male/female* pair is not unique to Zhou et al.
- BibTeX:

```bibtex
@inproceedings{lauscher-glavas-2019-consistently,
    title = "Are We Consistently Biased? Multidimensional Analysis of Biases in Distributional Word Vectors",
    author = "Lauscher, Anne  and  Glava{\v{s}}, Goran",
    editor = "Mihalcea, Rada  and  Shutova, Ekaterina  and  Ku, Lun-Wei  and  Evang, Kilian  and  Poria, Soujanya",
    booktitle = "Proceedings of the Eighth Joint Conference on Lexical and Computational Semantics (*{SEM} 2019)",
    month = jun,
    year = "2019",
    address = "Minneapolis, Minnesota",
    publisher = "Association for Computational Linguistics",
    url = "https://aclanthology.org/S19-1010/",
    doi = "10.18653/v1/S19-1010",
    pages = "85--91"
}
```

## Antoniak & Mimno 2021, "Bad Seeds: Evaluating Lexical Methods for Bias Measurement", ACL-IJCNLP 2021, pp. 1889–1904: the seed-set file

- Copy read: `gathered_seeds.json` from two places: github.com/maria-antoniak/bad-seeds at commit aa5f2c7 (178 entries), and the ACL Anthology supplement zip (179 entries). The paper itself was read in the first round and not re-read.
- Status: read in part (the file was searched in full by script: source fields, all words, accented characters, repeats; the individual word lists were not read one by one)
- Bears on: B8, B21
- What it says on the question: **No seed set is taken from Zhou et al. 2019.** The "Used in Paper" field names 18 papers and Zhou et al. is not one; the only "Zhou" in the bibliography file is Yichao Zhou, a co-author of Zhao et al. 2018. **No Spanish or French gender list.** A search for the Spanish and French attribute words and for accented letters found one hit, *soeur*, inside Bolukbasi et al.'s long English list of gender-specific words (`gender_specific-Bolukbasi_et_al_2016`).
- Also in the file: 18 seed sets contain at least one exactly repeated word, in both copies. Examples: `male-Kozlowski_et_al_2019` has *his* twice and the matching female list has *her* twice; `female-Rudinger_et_al_2017` is "woman, women, her, her, she"; `asian-Manzini_et_al_2019` is "asian, asian, asian, asia, china, asia". Some repeats come from writing paired lists as columns (*her* pairs with both *him* and *his*), as in Zhou et al.'s French list, where *femme* pairs with *homme* and *mari*. `female_definition_words_1-Zhao_et_al_2018` contains the misspelling *godesses*; the paper prints it in its appendix without comment.
- Passages: "a compilation of 178 seed sets from prior work" (the paper's description of the file). The rest of this entry is from the file, not the paper.
- Does not cover: whether any repeat or misspelling changes a score.
- Effect on the earlier verdict: no change to the verdict. It adds context for B8: repeated words in released seed lists are common, so the draft's point is the measured effect on Table 1, not the presence of repeats.
- BibTeX:

```bibtex
@inproceedings{antoniak-mimno-2021-bad,
    title = "Bad Seeds: Evaluating Lexical Methods for Bias Measurement",
    author = "Antoniak, Maria  and  Mimno, David",
    editor = "Zong, Chengqing  and  Xia, Fei  and  Li, Wenjie  and  Navigli, Roberto",
    booktitle = "Proceedings of the 59th Annual Meeting of the {A}ssociation for {C}omputational {L}inguistics and the 11th International Joint Conference on Natural Language Processing (Volume 1: Long Papers)",
    month = aug,
    year = "2021",
    address = "Online",
    publisher = "Association for Computational Linguistics",
    url = "https://aclanthology.org/2021.acl-long.148/",
    doi = "10.18653/v1/2021.acl-long.148",
    pages = "1889--1904"
}
```

## Savoldi, Gaido, Bentivogli, Negri & Turchi 2021, "Gender Bias in Machine Translation", TACL 9, pp. 845–874

- Copy read: `savoldi2021.pdf`; published version; all 30 pages (pp. 859–874 are references)
- Status: read in full
- Bears on: B6, and how Zhou et al. is described
- What it says on the question: Nothing about Zhou et al.'s word-pair test, its cue adjectives or their gender. It cites Zhou et al. twice, both times together with Zhao et al. 2020, and both times for the general point that methods built for English may not carry over to other languages. Neither citation relies on a number from the paper.
- Every passage citing Zhou et al. 2019:
  1. "However, their survey is based on monolingual applications, whose underlying assumptions and solutions may not be directly applicable to languages other than English (Zhou et al., 2019; Zhao et al., 2020; Takeshita et al., 2020) and cross-lingual settings." (p. 845, §1). Cited for: English-based assumptions may not transfer.
  2. "However, with being Spanish a grammatical gender language, other language-specific approaches should be considered to preserve the quality of the original embeddings (Zhou et al., 2019; Zhao et al., 2020)." (p. 855, §5.1, Debiased Word Embeddings). Cited as: a source of language-specific debiasing that preserves embedding quality.
- Related passages on adjectives and gender:
  - "Grammatical gender is defined by a system of morphosyntactic agreement, where several parts of speech beside the noun (e.g., verbs, determiners, adjectives) carry gender inflections." (p. 847, §3.1.1)
  - "adding a socially connoted (but formally epicene) adjective (the pretty baker) pushes models toward feminine inflections in translation." (p. 852, §4.1, on Stanovsky et al. 2019). Here the English adjective has no grammatical gender, so this is a stereotype effect, not agreement.
- Does not cover: static-embedding analogy or translation tests, or agreement as a confound in a bias score.
- Effect on the earlier verdict: no change
- BibTeX:

```bibtex
@article{savoldi-etal-2021-gender,
    title = "Gender Bias in Machine Translation",
    author = "Savoldi, Beatrice  and  Gaido, Marco  and  Bentivogli, Luisa  and  Negri, Matteo  and  Turchi, Marco",
    journal = "Transactions of the Association for Computational Linguistics",
    volume = "9",
    year = "2021",
    address = "Cambridge, MA",
    publisher = "MIT Press",
    url = "https://aclanthology.org/2021.tacl-1.51/",
    doi = "10.1162/tacl_a_00401",
    pages = "845--874"
}
```

## Zhao, Mukherjee, Hosseini, Chang & Hassan Awadallah 2020, "Gender Bias in Multilingual Embeddings and Cross-Lingual Transfer", ACL 2020, pp. 2896–2907 (W015)

- Copy read: `zhao2020.pdf`; published version; all 12 pages including appendices
- Status: read in full
- Bears on: B6
- What it says on the question: Nothing about cue words, gendered adjectives, or how Zhou et al.'s word-pair test was run. The word "adjective" does not occur. It mentions Zhou et al.'s bilingual result only in one general sentence, and does not use an analogy or cue-word test. Its own measure compares each occupation form with gender seed words of the same gender, using cosine distance. Two authors, Jieyu Zhao and Kai-Wei Chang, are also authors of Zhou et al.
- Passages:
  - "Zhou et al. (2019) and Lauscher and Glavaš (2019) show that there is bias in bilingual word embeddings." (p. 2897, §2). The nearest it comes to the word-pair result.
  - "We use paired occupations in each language, reducing the influence of grammatical gender." (p. 2898, §3.1). It treats grammatical gender as something to control for in its own measure, and does not raise it about the word-pair test.
  - "Such results are also supported by WEAT in Zhou et al. (2019), demonstrating the validity of our metric." (p. 2899, §3.2.1). Relies on Zhou et al.'s WEAT-type results (B4, B8), not the word-pair test. Already coded in `coding/coderA/W015.json`.
- Word lists: 10 pairs of gender seed words per language, taken from Bolukbasi et al. in English and translated "by using online translation systems, such as Google Translate" (p. 2899, §3.1). The seed words are not printed, so they cannot be compared with Zhou et al.'s lists from the paper.
- Does not cover: any check of how its scores depend on the seed words.
- Effect on the earlier verdict: no change. The earlier grep-only reading was right on content; the count of citing places should be six (§1; §2 twice; §3.1; §3.2.1; §3.3).
- BibTeX:

```bibtex
@inproceedings{zhao-etal-2020-gender,
    title = "Gender Bias in Multilingual Embeddings and Cross-Lingual Transfer",
    author = "Zhao, Jieyu  and  Mukherjee, Subhabrata  and  Hosseini, Saghar  and  Chang, Kai-Wei  and  Hassan Awadallah, Ahmed",
    editor = "Jurafsky, Dan  and  Chai, Joyce  and  Schluter, Natalie  and  Tetreault, Joel",
    booktitle = "Proceedings of the 58th Annual Meeting of the {A}ssociation for {C}omputational {L}inguistics",
    month = jul,
    year = "2020",
    address = "Online",
    publisher = "Association for Computational Linguistics",
    url = "https://aclanthology.org/2020.acl-main.260/",
    doi = "10.18653/v1/2020.acl-main.260",
    pages = "2896--2907"
}
```
