# Follow-up reading: replication framing, plus one zero-point work (§3.1 zero point)

Agent `replication-framing`, 2026-12-26. Follows `novelty/replication-framing.md` (a framing note, no novelty verdict) and, for entry 6, `novelty/zero-point.md` and `novelty/followup/zero-point-psych.md`. Page numbers are journal or proceedings pages unless marked. Local paths are under `/Users/watcher/GitHere/related-work-machine/paper-a/fulltext/leads/`.

## Summary

- **Closest precedent for the draft's shape: Rodrigues et al. 2020.** Scores were reproduced, then fell on corrected data, and the authors reassess what the original scores showed. They give the pattern no name. They call the reproduction "successful" and the second step a reassessment.
- **Named category for "same results, different conclusion": inferential reproducibility** (Goodman, Fanelli & Ioannidis 2016). The article itself was not available. The definition is known only as quoted by Retraction Watch (entry 2). It covers reanalysis explicitly.
- **Best practical vocabulary is still Cohen et al. 2018** (value / finding / conclusion). It says which level failed; "inferential reproducibility" does not.
- **"Replication" and "reproduction" swap meanings between these papers.** Rerunning the original code on the original data is "reproducibility" for Rodrigues et al. and Wieling et al. and "replication" for Fokkens et al. The draft uses both words, so it should define them once and cite the source of the definition.
- **Against the draft's framing:**
  - Goodman et al. (second-hand) treat differing conclusions from the same results as a normal part of science. The label fits a dispute over interpretation. Several of the draft's points are errors of computation or unequal comparisons (B7, B15), and calling those "inferential" would understate them.
  - Fokkens et al. and Rodrigues et al. show results moving with reasonable choices. A changed result under a new word list is not by itself evidence that the original list was wrong.
- **§3.1 zero point:** Blanton et al. 2015, now read in full, strengthens the verdict "needs narrowing". It estimates where the neutral point falls, re-centres scores by subtracting that value, and shows the conclusions changing. That is closer to MWEAT-0 than anything in the 2006 exchange.

Correction for `novelty/replication-framing.md`, work 1, passage (b): Belz et al. say of Rodrigues et al. that "the SemEval ranking was exactly the same". Rodrigues et al. themselves report one change: NLITrans "would rank third rather than fourth" (p. 5061). Cite Rodrigues et al. directly.

## 1. Rodrigues, Branco, Silva & Branco 2020, "Reproduction and Revival of the Argument Reasoning Comprehension Task", LREC 2020, 5055-5064

- Copy read: `rodrigues2020.pdf`; published version (ACL Anthology); all 10 pages
- Status: read in full
- Bears on: replication framing
- What it says on the question:
  - **Reproduced:** six systems from SemEval-2018 Task 12 (choose the correct warrant for an argument). Five were rerun from released code; TakeLab was re-implemented from its paper. Test accuracy matched exactly for one and was within 0.036 for the rest (Table 2).
  - **Corrected:** the data set, not the systems. Niven & Kao (2019) had found that words such as "not" gave the answer away, and released a balanced version. The authors of this paper did not find the flaw; they ran the reproduced systems on the corrected data.
  - **Change in scores** (Table 3, test accuracy; differences computed here):

    | System | SemEval-2018 | Reproduced | Revised data | Reproduced to revised |
    |---|---|---|---|---|
    | GIST | 0.712 | 0.714 | 0.500 | −0.214 |
    | BLCU NLP | 0.606 | 0.642 | 0.466 | −0.176 |
    | ECNU | 0.604 | 0.583 | 0.498 | −0.085 |
    | NLITrans | 0.590 | 0.623 | 0.555 | −0.068 |
    | SNU IDS | 0.565 | 0.543 | 0.503 | −0.040 |
    | TakeLab | 0.541 | 0.541 | 0.523 | −0.018 |

  - **How they describe it:** the reproduction is "successful"; the original scores were "inflated"; the outcome is a "reassessment" and a call for the task's "revival". They do not say that the original findings failed to replicate.
  - **Terms:** they follow Stodden et al. (2014). "Replication" is independent implementation to validate a finding; "reproducibility" is recalculating results with the original data and methods.
- Passages:
  - "in general, the reproduction of these systems is successful with scores in line with those reported in SemEval2018. However, the performance scores are worst than those, and even below the random baseline, when the reproduced systems are run over the revised data set expunged from data artifacts." (p. 5055, abstract)
  - "there is no established consensus on the terminology that should be used, with the terms replicability, reproducibility and repeatability being used interchangeably in the literature." (p. 5055, §1)
  - "reproducibility, which is the calculation of quantitative scientific results by independent scientists using the original data sets and methods." (p. 5055, §1)
  - "the present paper leads to a reassessment of the state-of-the-art for this task." (p. 5055, §1)
  - "casts doubts on the reliability of the results previously achieved on the ARCT shared task." (p. 5056, §2, on Niven & Kao's result)
  - "They demonstrate that the ARCT task is actually a much harder challenge than what could have been perceived from the inflated, close to human-level performance scores" (p. 5062, §5.3)
  - Tone: "With the present exercise, we did not intend at all to antagonise the teams that entered and organized the ARCT competition. We were driven by the scientific purpose of getting an idea of the reproducibility level of the ARCT systems." (p. 5062, §5.3)
  - On contact: "We undertook a best effort reproduction of a number of systems without contacting the authors of the respective description papers." (p. 5058, §4.1)
- Points to watch if citing:
  - "Lower than the random baseline" does not hold for every system. NLITrans scores 0.555 on the revised data, above the 0.527 baseline printed in Table 2. Cite "fell to near or below the random baseline".
  - The text gives BLCU NLP's difference as +0.038 (p. 5061) and as 0.036 (p. 5059). The table supports 0.036.
  - The task organisers had themselves mentioned the artifacts and a fix (p. 5058, §3.2), so the later correction was not wholly unforeseen.
- Does not cover: errors in the original code or tests, unequal comparisons, any name for the pattern, or embeddings.
- How far the parallel goes: in both studies, numbers reproduce and corrected inputs then lower them. In this paper the correction is to a shared data set and the systems are not at fault. In the draft, part of the problem lies in the original tests and comparisons. Cite it as a precedent for the two-step structure only.
- Effect on the earlier verdict: strengthens the note's suggestion 4 (closest described precedent), now checked at source.
- BibTeX (ACL Anthology; the Anthology splits the first author's name as "António Rodrigues, João", the PDF prints "João Rodrigues"):

```
@inproceedings{antonio-rodrigues-etal-2020-reproduction,
  title={Reproduction and Revival of the Argument Reasoning Comprehension Task},
  author={Ant{\'o}nio Rodrigues, Jo{\~a}o and Branco, Ruben and Silva, Jo{\~a}o and Branco, Ant{\'o}nio},
  booktitle={Proceedings of the Twelfth Language Resources and Evaluation Conference},
  month=may, year={2020}, address={Marseille, France},
  publisher={European Language Resources Association},
  pages={5055--5064}, url={https://aclanthology.org/2020.lrec-1.622/}
}
```

## 2. Goodman, Fanelli & Ioannidis 2016, "What does research reproducibility mean?", Science Translational Medicine 8(341), 341ps12

- Copy read: none. Abstract read in the PubMed record (PMID 27252173); definitions read second-hand in Retraction Watch (1 June 2016) and in Cohen et al. 2018.
- Status: not available as a legal open copy; NOT A TO-DO for an automated pass.
  - Tried: PubMed Central (no record for this article), Crossref, OpenAlex and Semantic Scholar, the publisher's page (HTTP 403), the Heriot-Watt, LSE and CORE repositories (no copy retrieved), and one web search.
  - Semantic Scholar points to an OSF file marked CC BY. It is the publisher's PDF, posted in a course folder by someone who is not an author, so the licence is not theirs to grant. The file was downloaded before this was checked and its opening lines were displayed. It was then deleted, and nothing here is taken from it.
  - A library login should give access.
- Bears on: replication framing
- What it says on the question (second-hand): it splits "reproducibility" into methods, results and inferential reproducibility. Inferential reproducibility is the category for "same results, different conclusion", and the quoted definition names reanalysis explicitly. Methods reproducibility corresponds to rerunning the released code.
- Passages (the article's words as quoted by Retraction Watch, https://retractionwatch.com/2016/06/01/what-does-reproducibility-mean-new-paper-seeks-to-standardize-the-lexicon/; not checked against the article):
  - "Inferential reproducibility, not often recognized as a separate concept, is the making of knowledge claims of similar strength from a study replication or reanalysis. This is not identical to results reproducibility, because not all investigators will draw the same conclusions from the same results, or they might make different analytic choices that lead to different inferences from the same data."
  - "Methods reproducibility is meant to capture the original meaning of reproducibility, that is, the ability to implement, as exactly as possible, the experimental and computational procedures, with the same data and tools, to obtain the same results."
- Mapping to Cohen et al. 2018, in Cohen et al.'s words: "In the lexicon of (Goodman et al., 2016), the dimension of reproducibility of a finding corresponds to results reproducibility." (p. 158, §2.2). They say reproducibility of a value "does not have an equivalent" there (p. 159, §2.3).
- Evidence against the draft's framing: Retraction Watch reports that the article calls inferential reproducibility a possible "unattainable ideal", and quotes Goodman that "the vigorous debate about any givien [sic] interpretation is part of science". On that reading, a failure of inferential reproducibility is not by itself a fault in the original.
- Does not cover: cannot be stated without the full text.
- Effect on the earlier verdict: strengthens, on second-hand evidence. The note's guess about the inferential category was right. Read the article before quoting it.
- BibTeX (Crossref and PubMed metadata):

```
@article{goodman2016reproducibility,
  title={What does research reproducibility mean?},
  author={Goodman, Steven N. and Fanelli, Daniele and Ioannidis, John P. A.},
  journal={Science Translational Medicine},
  volume={8}, number={341}, pages={341ps12}, year={2016},
  doi={10.1126/scitranslmed.aaf5027}
}
```

## 3. Fokkens, van Erp, Postma, Pedersen, Vossen & Freire 2013, "Offspring from Reproduction Problems: What Replication Failure Teaches Us", ACL 2013, 1691-1701

- Copy read: `fokkens2013.pdf`; published version; all 11 pages
- Status: read in full
- Bears on: replication framing; also supports checking sensitivity to unreported choices (word lists, candidate set, statistic used)
- What it says on the question: It offers no name for "same values, different conclusion". Its cases run the other way: values could not at first be matched, and tracing why showed that the answer to the research question depends on unreported choices. In the WordNet case, the best similarity measure changes with the gold standard, part-of-speech restriction, ranking coefficient and settings. In the named-entity case, a re-implementation stayed about 20 F-score points below the original and the cause was not found. It separates replication (same system, same conditions, same numbers) from reproduction (same answer by different means), and says validation is about conclusions, not identical numbers. It sorts sources of variation into five types: preprocessing, experimental setup, versioning, system output, system variation.
- Passages:
  - "Most researchers agree that validating results entails that a method should lead to the same overall conclusions rather than producing the exact same numbers" (p. 1692, §2)
  - "Replication has a somewhat more limited aim, and simply involves running the exact same system under the same conditions in order to get the exact same results as output." (p. 1692, §2)
  - "even while strictly trying to replicate a previous experiment, results may vary up to a point where they lead to different answers to the main question addressed by the experiment." (p. 1692, §1)
  - "This leads to serious questions on how we can interpret our results and how we can compare the performance of different methods." (p. 1698, §6)
  - "when reproduction fails, regardless of whether original code or a reimplementation was used, valuable insights can emerge from investigating the cause of this failure." (p. 1699, §7)
- Parallels in the draft:
  - The choice of rank coefficient and the handling of ties changed their results (p. 1694). The draft's B22 concerns which correlation was reported.
  - "The WordNet replication was only possible, because Pedersen could provide the similarity scores of each word pair." (p. 1698, §5). The draft was similarly blocked where files were not released.
- Tone and contact: no explicit guidance. By example, the authors of both original studies (Pedersen, Freire) are co-authors, and differences are put down to setup: "Both assumptions are reasonable." (p. 1694, §3.2).
- Evidence against the draft's framing: several defensible settings gave different answers, and the authors decline to call one right ("there is no reason why one gold standard would be a better choice than the other", p. 1694). The draft needs an independent reason for each corrected list, not only a changed result.
- Does not cover: released code that reproduces while its tests are invalid; embeddings.
- Effect on the earlier verdict: no change. Useful for one sentence: matching numbers is not the test of a result; matching conclusions is.
- BibTeX (ACL Anthology):

```
@inproceedings{fokkens-etal-2013-offspring,
  title={Offspring from Reproduction Problems: What Replication Failure Teaches Us},
  author={Fokkens, Antske and van Erp, Marieke and Postma, Marten and Pedersen, Ted and Vossen, Piek and Freire, Nuno},
  booktitle={Proceedings of the 51st Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)},
  month=aug, year={2013}, address={Sofia, Bulgaria},
  publisher={Association for Computational Linguistics},
  pages={1691--1701}, url={https://aclanthology.org/P13-1166/}
}
```

## 4. Wieling, Rawee & van Noord 2018, "Reproducibility in Computational Linguistics: Are We Willing to Share?", Computational Linguistics 44(4), 641-649

- Copy read: `wieling2018.pdf`; published version (ACL Anthology); all 9 pages
- Status: read in full
- Bears on: replication framing (definition; base rate for exact reproduction)
- What it says on the question: It has no category for findings or conclusions; reproducibility here means getting the same numbers. It defines reproduction as exact re-creation with the same data and methods, and rejects the opposite usage. Of ten papers whose data and code were obtained, one reproduced exactly and six approximately, allowing deviations up to 2 percentage points and at most 8 hours of human time each. Links to code were present and working for 18.6% (2011) and 36.2% (2016) of the ACL papers that used code.
- Passages:
  - "with reproduction (or reproducibility), we denote the exact re-creation of the results reported in a publication using the same data and methods." (p. 642, fn 1)
  - "we reject the unfortunate swap in the meaning of reproduction and replication by Drummond (2009)." (p. 642, fn 1)
  - "For only a single paper did we obtain the exact same results." (p. 641, abstract)
  - "even if the source code and data are available, there is no guarantee that the results are reproducible. On the basis of five studies selected from 2011 and five studies from 2016, we found that at most 60% of the studies were reproducible when not enforcing an exact reproduction." (p. 647, §4)
- Discrepancies with original authors: "if our results deviated from the results of the authors, we contacted the authors to see if they were able to help." (p. 644, §2.2). No guidance on tone.
- Does not cover: whether reproduced results support their conclusions; validity of tests; embeddings.
- Evidence against the draft's framing: none. Its usage does argue for calling the rerun a "reproduction", not a "replication".
- Effect on the earlier verdict: no change. It adds a second base rate beside Belz et al.'s 14.03%, from a sample of only ten papers under a time limit.
- BibTeX (ACL Anthology, whose title carries the prefix "Squib:"; the PDF does not print it):

```
@article{wieling-etal-2018-squib,
  title={{S}quib: Reproducibility in Computational Linguistics: Are We Willing to Share?},
  author={Wieling, Martijn and Rawee, Josine and van Noord, Gertjan},
  journal={Computational Linguistics},
  volume={44}, number={4}, pages={641--649}, month=dec, year={2018},
  address={Cambridge, MA}, publisher={MIT Press},
  doi={10.1162/coli_a_00330}, url={https://aclanthology.org/J18-4003/}
}
```

## 5. Rathore et al. 2024, "VERB: Visualizing and Interpreting Bias Mitigation Techniques Geometrically for Word Representations", ACM TiiS 14(1), 1-34

- Copy read: `rathore2024.pdf`; accepted manuscript, 34 pages, from the NSF Public Access Repository (https://par.nsf.gov/biblio/10421447, which gives doi 10.1145/3604433). Only the passages quoted from the preprint were checked, as assigned.
- Status: accepted manuscript read in part; published version not available to this agent. The ACM page is listed as free to read but refused the automated request (HTTP 403), so it should open in an ordinary browser.
- Bears on: Shift identity; centring bug. No VERB passage is quoted in `novelty/orthogonal-alignment.md`; the third one is in `novelty/centring-bug.md`.
- Result (pages are manuscript pages, NOT journal pages; the journal pages could not be checked):
  1. "According to its formulation, if WEAT is evaluated on sets of words A, B, X, and Y, then it may be unfair to train a subspace on the same words it is evaluated on. Otherwise, the trained subspace may not generalize to the vast majority of words not in these sets, i.e., overfitting." Unchanged (ms. p. 24, §6.3.1; preprint §5.3.1).
  2. "Note, if we had trained on A, B instead of M, F, then 2-means (which gets the second best score) would get the optimal value of 1." Unchanged (ms. pp. 24-25, §6.3.2; preprint §5.3.2).
  3. Centring remark: reworded, same meaning. The preprint's "A subtle note:" is gone. Now: "Because these vectors are the result of differences, we do not need to “center” them (remove their mean) first as when PCA is used on word vectors." (ms. p. 9, §4.1; preprint §3.1).
- Additional passage, not in the earlier notes: "We note that optimizing for WEAT and other quantitative measures directly on the data used to define concepts could lead to overfitting." (ms. p. 17). It supports the same point as passage 1.
- Does not cover: not assessed beyond these passages.
- Effect on the earlier verdict: no change. The journal article can be cited for passages 1 and 2; quote passage 3 in the new wording. Check wording and page numbers against the published version first.
- BibTeX (Crossref metadata):

```
@article{rathore2024verb,
  title={{VERB}: Visualizing and Interpreting Bias Mitigation Techniques Geometrically for Word Representations},
  author={Rathore, Archit and Dev, Sunipa and Phillips, Jeff M. and Srikumar, Vivek and Zheng, Yan and Yeh, Chin-Chia Michael and Wang, Junpeng and Zhang, Wei and Wang, Bei},
  journal={ACM Transactions on Interactive Intelligent Systems},
  volume={14}, number={1}, pages={1--34}, year={2024},
  doi={10.1145/3604433}
}
```

## 6. Blanton, Jaccard, Strauts, Mitchell & Tetlock 2015, "Toward a Meaningful Metric of Implicit Prejudice", Journal of Applied Psychology 100(5), 1468-1481

**This entry supersedes the abstract-only entry for this work in `novelty/followup/zero-point-psych.md`.**

- Copy read: `blanton2015jap.pdf`, supplied by the user; publisher's Online First version (19 January 2015), all 15 PDF pages; Tables 4 and 6 checked on the page images. This copy is numbered 1-14. Page numbers below are that copy's; the journal page should be that number plus 1467 (computed from the page range, not checked against the issue).
- Status: read in full. The published correction to Table 6 (doi 10.1037/a0039215) was not read.
- Bears on: §3.1 zero point; the remedy in §4.2 (MWEAT-0)
- What it says on the question:
  - **Is zero neutral?** It says IAT researchers assume a "rational zero point", meaning that observed 0 marks true neutrality, with little evidence for it.
  - **Test:** regress IAT scores on a measure of differential treatment of two groups. The intercept is the IAT score expected of someone who treats both the same. If zero is valid, the intercept should be 0.
  - **Where neutrality falls** (D score, range −2 to +2, unless marked):

    | Source | Criterion | Intercept |
    |---|---|---|
    | Hofmann et al. 2008, Study 1 (Italian/African) | five behavioural ratings | about 0.61 |
    | Hofmann et al. 2008, Study 2 (German/Turkish) | five behavioural ratings | about 0.32 |
    | McConnell & Leibold 2001 | interaction quality | roughly 0.42, read off a published plot |
    | Amodio & Devine 2006, race IAT | stereotyped ratings | 0.30 ± 0.11 |
    | Webb 2011 | advice seeking | 0.31 ± 0.21 |
    | Biernat et al. 2009 | shifting standards | 0.32 ± 0.05 |
    | Greenwald et al. 2009 | Obama/McCain preference | 0.03 ± 0.01 |
    | Heider & Skowronski 2007, Study 1 | game cooperation | 274 ± 33 ms (raw score) |
    | Ziegert & Hanges 2005, two conditions | applicant ratings | −0.30 ± 0.55 and −0.28 ± 0.61 (own scoring; not significant) |
    | Meta-analysis of D-score intercepts | mostly explicit attitudes | 0.23 ± 0.09 (SD across studies 0.14) |

  - **Consequence:** subtracting the smallest intercept cut the share of people scored as biased toward their in-group from 84% to 42% (Study 1) and from 79% to 29% (Study 2).
  - **Recommendation:** estimate the intercept in each study and take it into account. No single correction will serve everywhere, and strong claims should wait for such work.
- Passages:
  - "The IAT assumes that a score of 0 on the observed metric maps directly onto this rational zero point. Despite this, there is little empirical evidence to support this supposition." (p. 2)
  - "Our analyses offer evidence that the zero point on the IAT fails to map onto behavioral racial neutrality" (p. 1)
  - "The intercept in this equation reveals the mean IAT score one expects to observe among individuals who exhibit no behavioral preference for Whites versus Blacks." (p. 4)
  - "One can correct for the right bias in the IAT by subtracting the value of the intercept in the regression analysis from each individual’s IAT score so that the observed value of zero on the IAT corresponds to the best estimate of the theoretical zero point where behavior is equal toward Blacks and Whites." (p. 5)
  - "When IAT scores on these different algorithms are recalibrated so that the zero points are correspondent, conclusions about the extent of implicit bias change considerably." (p. 6)
  - "We believe that no one correction factor will apply across all scenarios." (p. 12)
  - "At some point, the zero-point should be linked to actual, detectable forms of behavioral bias or individuals taking the IAT can be labeled as racially biased, simply by fiat." (p. 12)
- Closer to the draft than the 2006 exchange? Yes, in three ways:
  - It gives a direct definition of a "rational zero point" for two-sided constructs (p. 2), usable for the draft's "neither male nor female".
  - It carries out the remedy: find the score of an external neutral reference, subtract it, reread the results. MWEAT-0 has the same form, with anchor words in place of neutral behaviour.
  - It shows conclusions changing after re-centring, which the 2006 papers only argue could happen.
  - It does not discuss how the choice of stimuli moves zero. For that, the 2006 rejoinder (Appendix B) remains the closer source.
- What it says about its own limits (p. 12 unless marked):
  - Explicit attitudes are a doubtful standard of neutrality; included for completeness and because earlier work used them.
  - Behaviour has many causes and may itself be shifted: critics could say that "the behavioral criteria were “left biased”". The reply is that inferences must rest on observable outcomes.
  - The zero may move between situations, behaviours and populations.
  - "Our argument is not that our analyses reveal a definitive answer to the meaning of the IAT metric."
  - Few data sets could be obtained (p. 8). The behavioural standard is called "better, albeit still imperfect" (p. 4).
  - It does not discuss the objection later raised by Cvencek et al. 2020, that the intercept depends on which variable is regressed on which.
- Reader's observations, not claims of the paper:
  - Many of the correlations are near zero (Tables 1 and 4). When the slope is near zero, the intercept is close to the sample's mean IAT score whatever the criterion measures. The agreement across criteria that the paper points to (p. 5) is then expected, and weakly related criteria say little about where neutrality lies. This fits Cvencek et al.'s objection.
  - The text says 29 of 31 explicit-attitude intercepts were significant (p. 10). Table 6 as printed in this copy shows 29 of 34. The published correction concerns this table, so take no count from it.
- Evidence against the draft's point:
  - "The arbitrary nature of metrics in the field of prejudice does not necessarily limit theory tests if researchers are not invested in making claims about the absolute meaning of specific scores" (p. 2). The objection bites only where MWEAT is read as an absolute amount of bias, not where scores are compared.
  - One behavioural result (0.03) lies very near zero and two others do not differ from it, so displacement is not universal. Zhou et al.'s zero may also be close to neutral, as the draft's own anchors suggest. "Not validated" is safe; "wrong" is not.
  - "No one correction factor" applies to MWEAT-0 too: an offset estimated from one anchor list need not carry over to another embedding or language.
- Does not cover: embeddings, WEAT or MWEAT; stimulus choice as a cause of displacement.
- Effect on the earlier verdict: strengthens "needs narrowing". The idea of testing a nominal zero against an outside neutral reference and re-centring on it was already published and applied to the IAT. What remains particular to the draft is the application to MWEAT with anchor words. Cite it with Cvencek et al. 2020, which disputes the method.
- BibTeX (Crossref metadata):

```
@article{blanton2015toward,
  title={Toward a meaningful metric of implicit prejudice},
  author={Blanton, Hart and Jaccard, James and Strauts, Erin and Mitchell, Gregory and Tetlock, Philip E.},
  journal={Journal of Applied Psychology},
  volume={100}, number={5}, pages={1468--1481}, year={2015},
  doi={10.1037/a0038379}
}
```

## Suggested wording for the draft (advisory)

- Terms: "We use *reproduction* for rerunning the original code on the original data (Wieling et al. 2018), and distinguish the reproducibility of a value, a finding and a conclusion (Cohen et al. 2018)."
- Shape: "As in Rodrigues et al. (2020), most reported scores reproduce, and the picture changes once the inputs are corrected."
- If "inferential reproducibility" is used, read Goodman et al. 2016 first, and keep it for differences of interpretation, not for coding errors or unequal comparisons.
