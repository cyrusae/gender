# Follow-up reading: the IAT zero-point debate (§3.1 zero point)

Agent `zero-point-psych`, 2026-12-26. Follows `novelty/zero-point.md`, whose verdict is "needs narrowing". Below, "strengthens" means the work adds support for that verdict. Page numbers are journal pages unless marked. Local paths are under `/Users/watcher/GitHere/related-work-machine/paper-a/fulltext/leads/`.

## Summary

- Verdict stays "needs narrowing". None of the works mentions word embeddings, WEAT or MWEAT.
- Closer to the draft's remedy than the 2006 exchange: Blanton, Jaccard & Burrows 2015 (p. 438) ask for "an empirical-based zero point of the metric (which may or may not be the observed zero point on the IAT)", placed where behaviour is unbiased. Recommended addition to the citation.
- Evidence of a displaced zero: Blanton, Jaccard, Strauts, Mitchell & Tetlock 2015 report that behaviourally neutral people tend to score above zero. ABSTRACT ONLY: the full text was not available.
- Evidence against, to be cited with it: Cvencek et al. 2020 report that the IAT zero is valid as an "indifference" point, and dispute the 2015 regression method. They also say a valid zero is required for meaningful interpretation, which supports the draft's premise.
- Useful distinction from Cvencek et al. (p. 192): a zero meaning "neutral" is not the same as a zero meaning "no difference between two things". The IAT supports only the second.

Corrections for `zero-point.md`:
- The Assessment paper is by Blanton, Jaccard & **Burrows**, not "Burroughs".
- Two 2015 papers have Blanton as lead author. Cvencek et al. cite the Journal of Applied Psychology one, not the Assessment one.
- The bullet saying the debate ended in "test it" can be extended: later tests were run and still disagree (entries 3 and 4).

## Blanton, Jaccard, Gonzales & Christie 2006, "Decoding the implicit association test: Implications for criterion prediction", Journal of Experimental Social Psychology 42(2), 192-212

- Copy read: `blanton2006jesp.pdf`; published version; all 21 pages including Appendix A (title and authors confirmed from the file)
- Status: read in full
- Bears on: §3.1 zero point
- What it says on the question: It does not discuss whether the IAT zero is neutral. It describes how the sign of the score is read, and refers to the authors' then in-press American Psychologist paper there. Its own subject is whether the two latencies may be subtracted at all: in Study 1 (202 participants, math/arts IAT) single-factor models that would justify a difference score fitted poorly, and a two-factor model fitted better. Study 2 builds a test around control categories assumed to be near neutral and constant; the authors say constancy is the assumption that matters, and concede it may be wrong.
- Passages:
  - "If, averaging across trials, responses to the compatible task are faster than responses to the incompatible task, this is interpreted as an implicit evaluative preference for Whites over Blacks." (p. 194)
  - "the test used two control categories that were hypothesized to have evaluations that were near neutral and constant." (p. 205, Study 2, Measures)
  - "Note that the crucial assumption is that of constancy, not neutrality." (p. 205, fn 13)
  - "It is possible that our assumption of a constant ‘‘control category’’ is wrong." (p. 208, fn 16)
- Reader's inference, not a claim of the paper: Appendix A (p. 209) writes the difference score as (a1 − a2) + 2·λ1·RIE + error. A score of 0 then matches a true preference of 0 only if the two intercepts are equal. The paper does not draw this out; the 2006 "Redux" Appendix A does treat the conditions for a rational zero.
- Does not cover: where zero falls, any test of it, or embeddings.
- Evidence against the draft's point: none.
- Effect on the earlier verdict: no change. Not needed as a zero-point citation.
- BibTeX (doi.org metadata, checked against the file):

```
@article{blanton2006decoding,
  title={Decoding the implicit association test: Implications for criterion prediction},
  author={Blanton, Hart and Jaccard, James and Gonzales, Patricia M. and Christie, Charlene},
  journal={Journal of Experimental Social Psychology},
  volume={42}, number={2}, pages={192--212}, year={2006},
  doi={10.1016/j.jesp.2005.07.003}
}
```

## Blanton, Jaccard & Burrows 2015, "Implications of the Implicit Association Test D-Transformation for Psychological Assessment", Assessment 22(4), 429-440

- Copy read: `blanton2015.pdf`; published version (online 2014); all 12 pages including the appendix and notes
- Status: read in full
- Bears on: §3.1 zero point; also the remedy in §4.2
- What it says on the question: Most of the paper concerns the D scoring formula, which divides by within-person variability and so pushes scores to ±2 as trial noise falls. The closing section "Making Assessments Less Arbitrary" (p. 438) turns to zero. It asks whether a score of zero reflects absence of bias, says the question has not been pursued empirically with vigour, and proposes locating zero from an external criterion: the score at which an employer is equally likely to hire Black and White applicants. It notes that this point need not be the observed zero. It runs no test of the zero. It also says scoring choices matter mainly when a score is read as absolute standing and not as rank order, which parallels the draft's relative/absolute contrast.
- Passages:
  - "But do IAT scores of zero truly reflect the absence of bias?" (p. 438)
  - "IAT researchers have yet to tackle this question empirically with any vigor, and they have instead defaulted to assuming that current conventions lead to meaningful categorization of individuals." (p. 438)
  - "This strategy suggests an empirical-based zero point of the metric (which may or may not be the observed zero point on the IAT)." (p. 438)
  - "Arbitrary metrics become meaningful when researchers conduct studies to map specific observed scores onto outcomes, events, or behaviors that have consensual meaning in relation to the unobserved, theoretical dimensions of interest" (p. 438)
  - "making statements about the absolute standing of people on the underlying dimension of implicit attitude" (p. 437)
- Does not cover: any empirical estimate of where the true zero falls; stimulus choice as a cause of displacement; embeddings.
- Evidence against the draft's point: none.
- Effect on the earlier verdict: strengthens. It is a more explicit statement than the 2006 papers' of the remedy's shape (fix zero by an external neutral reference). The draft's anchor words are the embedding analogue.
- BibTeX (doi.org metadata; year set to the issue year printed in the file):

```
@article{blanton2015implications,
  title={Implications of the Implicit Association Test {D}-Transformation for Psychological Assessment},
  author={Blanton, Hart and Jaccard, James and Burrows, Christopher N.},
  journal={Assessment},
  volume={22}, number={4}, pages={429--440}, year={2015},
  doi={10.1177/1073191114551382}
}
```

## Blanton, Jaccard, Strauts, Mitchell & Tetlock 2015, "Toward a meaningful metric of implicit prejudice", Journal of Applied Psychology 100(5), 1468-1481

- Copy read: none. Abstract read in the PubMed record (PMID 25602125, https://doi.org/10.1037/a0038379); method known second-hand from the Cvencek et al. supplement, pp. 16-20.
- Status: not available to this agent; NOT A TO-DO for an automated pass. OpenAlex, Unpaywall and Semantic Scholar list one open copy, a submitted version on SSRN (https://doi.org/10.2139/ssrn.2559212). SSRN refused the automated request (HTTP 403), as did the University of Virginia law school page and a CORE link of unconfirmed content. Three web searches found no other full text. The SSRN page may open in an ordinary browser.
- Bears on: §3.1 zero point
- What it says on the question (abstract): It re-examines published data to find the IAT scores that go with observable bias, and reports that the metric is "right biased": behaviourally neutral people tend to score above zero.
- What it says (second-hand, Cvencek et al. supplement): IAT scores were regressed on measures believed to have valid zeros, and the intercept was read as the IAT score of a neutral person. The supplement gives an average shift of "about 1.5 standard deviations" for the race IAT.
- Passages (abstract only):
  - "By reexamining data from published studies, we found evidence that the IAT metric is "right biased," such that individuals who are behaviorally neutral tend to have positive IAT scores."
  - "Current scoring conventions fail to take into account these dynamics and can lead to faulty inferences about the prevalence of implicit prejudice."
- Does not cover: cannot be stated without the full text.
- Effect on the earlier verdict: strengthens, on abstract-level evidence. It is a published report that a difference score's nominal zero is displaced from an externally defined neutral point. Cite only for what the abstract states unless the paper is read. A correction to Table 6 was published (doi 10.1037/a0039215); the notice says no conclusions change.
- BibTeX (doi.org metadata, agrees with PubMed):

```
@article{blanton2015toward,
  title={Toward a meaningful metric of implicit prejudice},
  author={Blanton, Hart and Jaccard, James and Strauts, Erin and Mitchell, Gregory and Tetlock, Philip E.},
  journal={Journal of Applied Psychology},
  volume={100}, number={5}, pages={1468--1481}, year={2015},
  doi={10.1037/a0038379}
}
```

## Cvencek et al. 2020 (issue 2021), "Meta-Analytic Use of Balanced Identity Theory to Validate the Implicit Association Test", Personality and Social Psychology Bulletin 47(2), 185-200

- Copy read: `cvencek2020.pdf`; published version, from the University of Washington I-LABS site; main text and notes in full (pp. 185-198). Supplement: `cvencek2020supp.pdf`, from an author's page; only the zero-point section read (supplement pp. 16-20, PDF pp. 32-36).
- Status: read in full (main text); supplement read in part
- Bears on: §3.1 zero point; "Evidence against the finding" in `zero-point.md`
- What it says on the question: It treats the zero as an assumption needing a test, and reports that the IAT passes. Data are 36 samples (IAT n = 9,808). Balanced identity theory predicts a multiplicative relation among three association measures that holds only if their zeros are valid. Test one: shifting the zeros by added constants weakened support for the prediction, with the maximum at no shift. Test two: regressing the correlation between two measures on the mean of the third should pass through the origin; the 95% CIs of 17 of 19 regression intercepts did, with a median intercept of −0.004. It separates two kinds of zero, neutrality (no valence) and indifference (no preference between two objects), and says the IAT supports only indifference. The supplement disputes the regression method of entry 3: on the same 37 data sets the intercept is 0.51 SD regressing IAT on the criterion, but −0.01 in the reverse direction.
- Passages:
  - "IAT attitude measures allow only the indifference interpretation of zero, indicating no preference." (p. 192)
  - "If the IAT or self-report measures used in these predictors have valid zero points, these zero-point displacements should impair the support for the balance–congruity provided by the undisplaced tests of those predictions" (p. 192)
  - "The 95% confidence intervals (CIs) for 17 of the 19 regression intercepts included the origin" (p. 194)
  - "This valid zero value is required not only for tests of the balance–congruity principle, but also for meaningful interpretation of IAT measures." (p. 195)
  - "in the absence of valid zero values, a positive value on a self-esteem IAT might not validly indicate positive valence associated with self" (p. 198, note 11)
  - "Applying Blanton et al.’s logical model, this very close-to-zero result indicates that the IAT’s zero point is located at an appropriate rational-zero value." (supplement p. 19)
- Does not cover: embeddings; stimulus choice as a source of displacement; an external neutral reference (its test is internal to the theory, so it depends on the theory holding).
- Evidence against the draft's point: yes, the strongest found for the IAT. The nominal zero of a difference-based association measure can be valid, and was reported so here. It does not carry over to MWEAT, for which no such test was located. It does mean the draft should say "not validated", not "invalid".
- Effect on the earlier verdict: no change to "needs narrowing", but the counter-evidence should be cited beside entries 2 and 3. It also supports the premise that an absolute reading needs a valid zero.
- Implications for the draft (reader's inference, not claims of the paper):
  - Equal association with the masculine and feminine attribute sets is an indifference zero. Calling it "gender-neutral" is a further step, which the draft can name in these terms.
  - Regression intercepts depend on which variable is the predictor. The anchor-word check averages the scores of words taken as neutral, so it does not have that particular problem; it rests instead on the anchors being neutral.
- BibTeX (doi.org metadata; year set to the issue year printed in the file):

```
@article{cvencek2021meta,
  title={Meta-Analytic Use of Balanced Identity Theory to Validate the {Implicit Association Test}},
  author={Cvencek, Dario and Meltzoff, Andrew N. and Maddox, Craig D. and Nosek, Brian A. and Rudman, Laurie A. and Devos, Thierry and Dunham, Yarrow and Baron, Andrew S. and Steffens, Melanie C. and Lane, Kristin and Horcajo, Javier and Ashburn-Nardo, Leslie and Quinby, Amanda and Srivastava, Sameer B. and Schmidt, Kathleen and Aidman, Eugene and Tang, Emilie and Farnham, Shelly and Mellott, Deborah S. and Banaji, Mahzarin R. and Greenwald, Anthony G.},
  journal={Personality and Social Psychology Bulletin},
  volume={47}, number={2}, pages={185--200}, year={2021},
  doi={10.1177/0146167220916631}
}
```
