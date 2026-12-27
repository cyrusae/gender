# Framing note: how to describe a reanalysis whose numbers reproduce but whose interpretation changes

Agent: `cues-candidates`. Date: 2026-12-21. This is a framing note, not a novelty finding; it has no Appendix B label.

## What the draft does (for reference)

The abstract says: "Rerunning their released code, we reproduce the headline statistics and find that the tests behind them are uninformative or invalid" and "we provide a reconstruction and replication of the original, along with corrected tests and word lists." Appendix A marks rows as "exact", "exact as Spearman", "exact, but not a mitigation effect", etc. The draft uses "replication", "reproduction", "reconstruction" and "reanalysis" (title) without defining them.

## Works read in full

### 1. Belz, Agarwal, Shimorina & Reiter 2021, "A Systematic Review of Reproducibility Research in Natural Language Processing", EACL 2021, pp. 381–393 (`fulltext/leads/belz2021.pdf`)

**How often NLP reproductions match (their own count, 34 paper pairs, 549 score pairs).** §3, p. 383–384:

> "We analysed reproduction studies under same conditions from 34 pairs of papers, and identified 549 individual score pairs where reproduction object, method and outcome were clear enough to include in comparisons"

> "This left 513 cases where the reproduction study produced a value that could be compared to the original score. Out of these, just 77 (14.03%) were exactly the same. Out of the remaining 436 score pairs, in 178 cases (40.8%), the reproduction score was better than the original, and in 258 cases (59.2%) it was worse."

> "However, the majority of differences, or 3/5, are greater than +/-1%, and about 1/4 are greater than +/-5%."

§6 Conclusions, p. 385:

> "a tiny 14.03% of the 513 original/reproduction score pairs we looked at were the same. At the same time, worryingly small differences in code have been found to result in big differences in performance."

**Survey figures it relays (from Mieskes et al. 2019).** §1, p. 381:

> "24.9% of attempts to reproduce own results, and 56.7% of attempts to reproduce another team's results, are reported to fail to reach the same conclusions (Mieskes et al., 2019)"

(Checked against Mieskes et al. 2019, see work 3 below: the 56.7% is the sum of two answer categories, and "fail to reach the same conclusions" is Belz et al.'s wording, not the survey's.)

**Categories it uses.** These are categories of reproduction *study*, not of outcome. §2, p. 383:

> "Reproduction under same conditions: As near as possible exact recreation or reuse of an existing system and evaluation set-up, and comparison of results."

> "Reproduction under varied conditions: Reproduction studies with deliberate variation of one or more aspects of system and/or measurement, and comparison of results."

> "Multi-test studies: Multiple reproduction studies connected e.g. because of an overall multi-test design, and/or use of same methodology."

Outcomes are reported per score pair as same / better / worse / no score produced (§3, quoted above; Appendix A Table 1), and, for varied-conditions studies, as whether a finding was "confirmed" (Appendix B Table 2, column "Summary of outcome (as interpreted by authors)").

**Terminology.** §2, p. 382–383 reviews incompatible definitions (ACM, Rougier et al., Wieling et al., Whitaker) and concludes:

> "The different definitions of reproducibility and replicability above, put forward in six different contexts, are not compatible with each other."

It adopts the metrology (VIM) sense in which reproducibility is a property of a *measurement*:

> "Firstly, in a key conceptual shift, reproducibility and repeatability are properties of measurements (not of systems or abstract findings)."

> "Finally, we refer to experiments carrying out repeat measurements regardless of same/varied conditions as 'reproduction studies.'"

**Passages closest to "numbers reproduce, interpretation changes".**

(a) §4, p. 384, pointing to a three-way distinction between value, finding and conclusion:

> "Abdellatif and Elgammal (2020) varied conditions of reproduction for classification results by Howard and Ruder (2018), and were able to confirm outcomes for three new non-English datasets, in all three respects (value, finding, conclusion) identified by Cohen et al. (2018)."

(b) §5, p. 385, a case where scores reproduced and a corrected data set then changed what the scores meant:

> "Rodrigues et al. (2020) recreated six SemEval'18 systems from the Argument Reasoning Comprehension Task, following system descriptions and/or reusing code, with no time limit. Scores were the same for one system, and within +/- 0.036 points for the other five; the SemEval ranking was exactly the same. Systems were also run on a corrected version of the shared-task data (which contained unwitting clues). This resulted in much lower scores casting doubt on the validity of the original shared task results."

(c) §5, p. 385, on there being no agreed rule for calling a reproduction a success:

> "An aspect the organisers did not control was how to draw conclusions about reproducibility; most contributions provide binary conclusions but vary in how similar they require results to be for success."

(d) §3, p. 383, on small set-up differences:

> "results often depend in surprising ways and to surprising degrees on seemingly small differences in model parameters and settings, such as rare-word thresholds, treatment of ties, or case normalisation (Fokkens et al., 2013; Van Erp and Van der Meij, 2013; Dakota and Kübler, 2017)."

(e) §6, p. 385, the closing sentence separates rerunning from validity:

> "it is to be hoped that we can solve the vexing and scientifically uninteresting problem of how to rerun code and get the same results soon, and move on to addressing far more interesting questions of how reliable, stable and generalisable promising NLP results really are."

(f) Appendix A, Table 1 caption, p. 391, on tone when reporting differences:

> "Where scores obtained in a repeatability study (reproduction under same conditions) are worse than in the original work, this should not be interpreted as casting the original work in a negative light."

> "Our intention here is to summarise differences that have been reported in the literature, rather than draw conclusions about what may have caused the differences."

(g) Appendix C, Table 4 (ACM badge text, quoted by Belz et al.), p. 393:

> "In each case, exact replication or reproduction of results is not required, or even expected. Instead, the results must be in agreement to within a tolerance deemed acceptable for experiments of the given type. In particular, differences in the results should not change the main claims made in the paper."

**What it does not cover.** It has no category for a study in which the scores reproduce and the *validity* of the measurement is then contested. Its outcome vocabulary is about score agreement (same/better/worse) and confirmation of findings; (b) is the only such case it describes, in one sentence, and it does not name the pattern. It does not discuss reanalysis of released code for errors.

### 2. Cohen, Xia, Zweigenbaum, Callahan, Hargraves, Goss, Ide, Névéol, Grouin & Hunter 2018, "Three Dimensions of Reproducibility in Natural Language Processing", LREC 2018, pp. 156–165 (`fulltext/leads/cohen2018.pdf`) — pointed to by Belz et al. §4

This is the work with the vocabulary the draft needs.

§1, p. 157:

> "Replicability or repeatability is a property of an experiment: the ability to repeat—or not—the experiment described in a study."

> "Reproducibility is a property of the outcomes of an experiment: arriving—or not—at the same conclusions, findings, or values."

§2, p. 157: "1. Reproducibility of a conclusion. 2. Reproducibility of a finding. 3. Reproducibility of a value."

§2.1, p. 158: "By conclusion, we mean a broad induction that is made based on the results of the reported research."

§2.2, p. 158:

> "By finding, we mean a relationship between the values for some reported figure of merit with respect to two or more dependent variables."

> "Two papers could have the same findings but reach different conclusions based on those findings because the conclusions of a paper are based on an interpretation of its findings—two researchers might interpret a given set of findings quite differently."

§2.3, p. 158: "By value, we mean a number, whether measured (e.g. a count of false positives) or calculated (e.g. a standard deviation)."

§4.4, p. 162:

> "reproducibility is not a binary, you-are-or-you-aren't condition— it is more nuanced than that"

§4.5, p. 162:

> "We have also shown that the value for one dimension is not dependent on the others. For example, in the extended analysis of (Cohen et al., 2017a), we showed a case where a value was not reproduced and a finding was not reproduced, but the conclusion was."

§3.3–3.4, pp. 159–161 is a worked case in which a bug found in the authors' own released code changed a value and one finding while the conclusion held; §4.4, p. 162: "We also note that trying to replicate the work was very productive—it led not only to discovering that some files were absent from the repository (which directly affects the repeatability of the work), but it led directly to the finding of the first bug."

§4.5, p. 163, on tone:

> "we should be charitable to each other other [sic], recognizing that failures of reproducibility can occur even in spite of the best intentions of the researchers."

**What it does not cover.** Its cases run in the direction "value not reproduced, conclusion reproduced". The draft's main pattern is the reverse for several rows: the *value* is reproduced exactly, the *finding* drawn from it (e.g. "translation improves after mitigation", "the F/M MRR gap measures bias") does not hold once the comparison is made on equal terms, and the *conclusion* (a masculine default exists; utility is preserved) partly survives on other evidence. The paper's sentence "Two papers could have the same findings but reach different conclusions" covers interpretation changing at the finding→conclusion step, but no example in the paper has a value reproducing while the finding built on it fails.

### 3. Mieskes, Fort, Névéol, Grouin & Cohen 2019, "Community Perspective on Replicability in Natural Language Processing" (PDF title: "NLP Community Perspectives on Replicability"), RANLP 2019, pp. 768–775 (`fulltext/leads/mieskes2019.pdf`) — source of Belz et al.'s 24.9% / 56.7%

§4.3, p. 770 (replicating others' work; 211 answers from 130 respondents):

> "Approximately 40% of the answers state that they reached the same general conclusions or figures, while another 33.6% of the answers state that they managed to re-implement or re-run the system, but with significantly different results. Nearly 23.1% of the responses state that re-implementation or re-runnning of experiments was not achieved"

> "This means that over half of the replication experiments failed, either early on or at the level of results achieved."

§4.2, p. 770 (own work; 234 answers):

> "nearly half (47.0%) report that they reached the same general conclusions, while 23.1% state that they reached the same figures."

The survey's answer options separate "same general conclusions" from "same figures", i.e. the same value/conclusion split as Cohen et al. 2018. These are self-reports by survey respondents (225 responses), not audited reproductions. The 56.7% in Belz et al. = 33.6% + 23.1%.

## Suggested use in the draft (advisory)

1. Define terms once, early, and cite a source for them. Cohen et al. 2018's value / finding / conclusion split fits Appendix A directly: most rows are "value reproduced"; B15, B6, B22 and the Shift identity are "value reproduced, finding not supported"; "a masculine default exists" and "utility is preserved" are "conclusion reproduced on other evidence". The Appendix A status column could use those three words.
2. In Belz et al.'s terms the draft contains two kinds of study: reproduction under same conditions (rerunning the notebook; Appendix A/C.3) and reproduction under varied conditions (corrected lists, feminine cues, common candidate set; §4). Saying so separates "did we get their numbers" from "do the numbers mean what was claimed".
3. The exact-match rate in the draft is high against Belz et al.'s base rate (14.03% of 513 score pairs exactly the same). That supports a sentence of the form "the released code reproduces the printed values to the last digit in most rows, which is uncommon", and removes any reading that the reanalysis is a failed reproduction.
4. The closest described precedent in Belz et al. for the draft's overall shape is the Rodrigues et al. 2020 case in §5 (scores reproduce; corrected data lowers them and casts doubt on validity). **Read in full in the follow-up round (2026-12-26)**, `novelty/followup/replication-framing.md`: scores reproduced within 0.036, then fell to near or below baseline on corrected data (Table 3, p. 5062); the flaw was in the shared data, not the systems; the pattern is given no name. **Correction:** Belz et al.'s statement, quoted above, that the ranking was "exactly the same" does not match Rodrigues et al., who report one change in the ranking (p. 5061).
5. Tone: Belz et al.'s Table 1 caption and Cohen et al.'s closing paragraph both ask that differences be reported without inference about the original authors; this matches the audit's own rule.
6. Avoid the bare phrase "failed to replicate" and avoid an unqualified "replication" in the title or abstract: by Cohen et al.'s definition the experiment *was* replicable and most values were reproduced; what changed is the findings and part of the conclusions.

## Other surveys pointed to by Belz et al. that bear on this (read in the follow-up round, 2026-12-26)

Notes with passages are in `novelty/followup/replication-framing.md`.

- Rodrigues, Branco, Silva & Branco 2020, "Reproduction and revival of the argument reasoning comprehension task", LREC 2020. Read in full (see point 4).
- Fokkens et al. 2013, "Offspring from reproduction problems: What replication failure teaches us", ACL 2013. Read in full: "same overall conclusions rather than producing the exact same numbers" (p. 1692).
- Wieling, Rawee & van Noord 2018, "Reproducibility in computational linguistics: Are we willing to share?", Computational Linguistics 44(4). Read in full: definition at p. 642, fn. 1; 1 of 10 papers reproduced exactly.
- Goodman, Fanelli & Ioannidis 2016, "What does research reproducibility mean?", Science Translational Medicine: **not available** (no legal open copy; not a to-do item). "Inferential reproducibility" is known here only second-hand.
- Branco et al. 2020 (REPROLANG overview), LREC 2020.
- Open Science Collaboration 2015, Science 349(6251).
- Goodman, Fanelli & Ioannidis 2016, "What does research reproducibility mean?" (cited by Cohen et al. 2018 for "methods / results / inferential reproducibility"; the inferential category may be the best-known name for "same results, different interpretation", but this agent did not open it).

## Not accessible

None. All three works read are open access (ACL Anthology).

## Searches run

- ACL Anthology direct fetch: 2021.eacl-main.29, L18-1025, R19-1089, P13-1166 (2026-12-21).
- No keyword search was run for this note; works 2 and 3 were followed from Belz et al.'s citations.
