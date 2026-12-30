# The p = 0 in Zhou et al.'s Table 1 is fixed by the construction of the permutation test, and the post-mitigation p-values are decided by ties (B1; draft §3.1, Appendix D)

Agent: `perm-lists`. Run date: 2026-12-21. Line numbers in passages refer to `fulltext/leads/<name>.txt`; page numbers are those printed in the copy named. Full passage log: `novelty/perm-lists-notes.md`.

## What the draft claims

- Draft §3.1 (line 115): "The Table 1 MWEAT permutation test is degenerate. The p-values in the original paper's Table 1 are invalid. Specifically, p = 0 is guaranteed before mitigation (see Phipson & Smyth 2010 for why a p-value of 0 is categorically inappropriate) by the fact that, since the masculine and feminine totals have opposite signs, the observed MWEAT is the largest value any permutation could produce."
- Appendix B row B1: "When the masculine and feminine totals have opposite signs, the observed MWEAT is the largest value any permutation can produce, so p = 0 is guaranteed before mitigation (Spanish: 0 of 20,000 permutations exceed it). After Shift, 75.7% (ES) and 94.5% (FR) of permutations equal the observed value exactly, so the p-value is decided by floating-point r[ounding]".
- Appendix D: the statistic is ||T_m| − |T_f||; a re-partition of the 2n words keeps T_m + T_f fixed; ||x| − |y|| ≤ |x + y| "with equality exactly when x and y have opposite signs"; the released code counts strict exceedances.
- Draft §3.5 (line 153): Shift Ori and Hybrid Ori print the same 0.3090 but p = 0.113 vs 0.733, "only because the permutation test is decided by ties".
- The only work the draft cites for this finding is Phipson & Smyth 2010.

The finding has four separable parts: (a) a reported permutation p of exactly 0 is not a valid p-value; (b) the observed statistic is the permutation maximum because of a sum invariant; (c) many permutations tie the observed value exactly, so strict-versus-non-strict counting matters; (d) with exact ties, floating-point rounding decides the count.

## Nearest earlier work

Closest first. None of the works below mentions Zhou et al.'s Table 1 p-values.

- **Ethayarajh, Duvenaud & Hirst, 2019, ACL (P19-1166), pp. 1696–1705.** Closest in the WEAT literature to part (b), for a different statistic and a different mechanism.
  - §4, Proposition 2, p. 1699: "Let X = {x},Y = {y}, and the target word sets be T1 = {w1 }, T2 = {w2 }. Regardless of what the target words are, the effect size of their association with X and Y is maximal in one direction, according to WEAT."
  - p. 1700: "the effect size is necessarily 2 in one direction and −2 in the other; it is at its maximum regardless of how small individual similarities are"; "manipulate the attribute sets to claim that an association is not statistically significant (p = 0.5), despite a large effect size". Table 1 of that paper prints only p = 0.0 and p = 0.5.
  - §5.2, p. 1701: "the notion of statistical significance in WEAT is disingenuous, as it ignores how the spuriousness of an association depends on co-occurrence frequency in the training corpus".
  - Covers: a WEAT quantity that sits at its maximum by construction; WEAT p-values that are an artefact of set choice. Does not cover: the permutation distribution; a sum that re-partitioning preserves; ties; strict versus non-strict counting; the absolute-difference-of-magnitudes statistic; Spanish or French; Zhou et al. (the paper appeared in July 2019, before Zhou et al.).

- **Phipson & Smyth, 2010, Statistical Applications in Genetics and Molecular Biology 9(1), Art. 39** (read in the arXiv 1603.05766v1 copy; already cited by the draft). Covers part (a) and names the ingredients of part (c).
  - p. 3: "Of particular concern is the tendency of many public software packages to return p̂-values that can be exactly zero. It is obvious that a permutation test could never yield an exactly zero p-value if all permutations were exhaustively enumerated, and it makes no inferential sense to assert that the p-value can be reduced to zero by considering only a subset of the permutations."
  - p. 5, §3: "p̂ = B/m, where B is the number of permutations yielding a test statistic at least as extreme as that observed from the original data."
  - p. 7: "For simplicity, we will assume that the yi are all distinct"; p. 8, §6.3: "different permutations can lead to the same test statistic, especially for two-sided tests with balanced samples".
  - Covers: p = 0 from sampled permutations is invalid; the count uses "at least as extreme" (≥). Does not cover: an observed value that is the maximum for an algebraic reason; a strict comparison; ties in the mass seen here; rounding. Its zero arises from sampling; the draft's zero would persist under exhaustive enumeration with a strict comparison, which is a different cause from the one this paper analyses.

- **Hemerik & Goeman, 2018, TEST 27(4), 811–825** (read in the arXiv 1411.7565v3 copy). Covers part (c) in general statistical terms.
  - p. 5: "The test of theorem 1 is not always exact. When the data are discrete then the basic permutation test is often slightly conservative, due to a non-zero probability of tied values in X."
  - p. 7: "D = #{g ∈ G : T (gX) ≥ T (X)}" and "This is indeed what is usually considered to be the permutation p-value."
  - p. 16: "#{1 ≤ j ≤ w : T (gj X) ≥ T (X)}/w, a p-value in the weak sense [...] when w is large and there are few ties among the test statistics, it tends to closely approximate p′".
  - Covers: ties, the ≥ convention, and a randomised p-value for tied values. Does not cover: a statistic bounded by a permutation invariant; rounding; WEAT.

- **SciPy `scipy.stats.permutation_test` documentation, in releases from v1.9.0 (29 July 2022); text quoted from v1.11.0, `scipy/stats/_resampling.py` lines 1492–1505.** Covers part (d) as a general software warning.
  - "Due to the use of finite precision arithmetic, some statistic functions return numerically distinct values when the theoretical values would be exactly equal. In some cases, this could lead to a large error in the calculated p-value. `permutation_test` guards against this by considering elements in the null distribution that are "close" (within a factor of ``1+1e-14``) to the observed value of the test statistic as equal to the observed value of the test statistic."
  - SciPy issue #18798 (opened 30 June 2023): "because due to symmetry exact equality occurs often but not necessarily numerically equal." SciPy issue #27180 (opened 14 December 2026): "When the data have ties, many permutations have a statistic that is mathematically equal to the observed one, but most of them come out slightly smaller due to floating-point rounding and are not counted."
  - Covers: a permutation p-value moved by rounding among mathematically tied values. Does not cover: WEAT, Zhou et al., or a case where the ties make up most of the distribution. Only the `permutation_test` docstring and p-value code were read, not the whole file.

- **Dobrzeniecka & Urbaniak, 2024, Computational Linguistics 50(2), 563–617.** A critique of WEAT significance testing on other grounds.
  - Abstract, p. 563: "such metrics and the related statistical significance calculations rely on treating pre-averaged data as individual data points and utilizing bootstrapping techniques with low sample sizes. We show that similar results can be easily obtained using such methods even if the data are generated by a null model lacking the intended bias."
  - §3.2, p. 574: "The p-value is the frequency of how often it is the case that s(Xi , Yi , A, B) > s(X, Y, A, B) for sampled equally sized partitions Xi , Yi of X ∪ Y." (strict comparison, stated without comment.)
  - Covers: WEAT p-values overstate evidence. Does not cover: maximum by construction, ties, rounding, MWEAT; does not cite Zhou et al.

- **Schröder et al., 2021/2024, arXiv 2111.07864v2 (preprint) and Schröder, Schulz, Hinder & Hammer, 2024, ICPRAM, pp. 160–168 (read as arXiv 2401.15499v2).** Bounds on the WEAT effect size, not on the permutation test.
  - 2111.07864, §2.2.1, eq. (6), p. 5: "p = Pr [s(Xi , Yi , A, B) > s(X, Y, A, B)]" (strict; not analysed further).
  - 2111.07864, §3.4.1, pp. 11–12: "the effect size reaches its extreme values only if all x ∈ X achieve the same similarity score s(x, A, B) and s(y, A, B) = −s(x, A, B) ∀ y ∈ Y"; Theorem 7, p. 12: "The bias score function d(X, Y, A, B) of WEAT is not skew-sensitive."; §6, p. 21: "While high effect sizes with a low p-value prove the presence of stereotypes, low effect sizes (and high p-values) are not particularly meaningful."
  - 2401.15499, §2.1, p. 2: "As a statistical test WEAT is suited to confirm a hypothesis (such that a certain type of stereotype exists in a model), but it cannot prove the opposite."
  - Covers: a high p after mitigation is not evidence of absence (relevant to Zhou et al.'s reading of p > 0.05). 2111.07864 cites Zhou et al. three times as a WEAT variant (pp. 1, 5, 6) without analysing MWEAT. Does not cover any of parts (b)–(d).

- **Antoniak & Mimno, 2021, ACL-IJCNLP, pp. 1889–1904** (already cited by the draft, for §3.3). One sentence on the test: §9, p. 1897: "Permutation tests are sometimes used, but these do not account for seeds outside of those already selected." Does not cover the degeneracy.

- **Gonen & Goldberg, 2019, NAACL (N19-1061), pp. 609–614.** Shows a WEAT p of 0 printed as a result rather than discussed: p. 611 "A permutation test estimates the probability that a random permutation of the target words would produce equal or greater similarities to the attribute sets."; p. 612 "we get a p-value of 0 for the first experiment". Not a critique; listed because it shows the practice Phipson & Smyth warn against is not specific to Zhou et al.

Works read that contain nothing on the permutation test: Zhang, Sneyd & Stevenson 2020 (AACL); Du, Fang & Nguyen 2021 (EMNLP).

## Evidence against the finding

- No work was found that contradicts the algebra (sum preserved, observed value at the bound) or that reports different Table 1 p-values.
- A point about wording, from the draft's own algebra rather than from any source: the bound ||x| − |y|| ≤ |x + y| is met by every re-partition whose two totals have opposite signs, not only by the observed one. The observed value is therefore a maximum that can be shared. "Largest value any permutation could produce" is correct; a reader could take it to mean "strictly larger than every other permutation", which holds only when no other split has opposite-sign totals. Under the conventional count (≥, Phipson & Smyth p. 5; Hemerik & Goeman p. 7) the pre-mitigation p would be the share of opposite-sign splits plus the observed one, not 0. So the zero depends on two things together: the bound and the strict comparison in the released code. The draft states both in Appendix D; §3.1 names only the first.
- Phipson & Smyth analyse zeros that come from sampling. Citing them for "why a p-value of 0 is categorically inappropriate" is supported by the p. 3 passage, but their corrected estimator (b+1)/(m+1) would give 6/20,001 (Spanish) and 13/20,001 (French) here, counting the 5 and 12 of 20,000 random re-partitions that tie the observed value (`results/zhou_perm_max_{es,fr}.csv`; corrected 2026-12-29, the earlier "1/20,001" ignored ties; a different run from Table C.1, so don't combine the two), which is still near the smallest attainable value and would not repair the test. The citation supports part (a) only.

## Not accessible

- Caliskan, Bryson & Narayanan 2017 (Science): **read in the follow-up round (2026-12-26)**, arXiv v4 in full (`novelty/followup/centring-pzero.md`). The p-value is defined one-sided with a strict `>` over all partitions (arXiv p. 9), although the prose says "(or greater)". The strict comparison therefore belongs to the WEAT definition and not to Zhou et al.'s code alone.
- "Permuting Labels, Changing the Statistic: Floating-point counterexamples for exact enumeration": **found and read in the follow-up round (2026-12-26)**. AI-generated, not peer reviewed, and about a different mechanism; not to be cited. No claim rests on it.
- Textbook treatments (Lehmann & Romano 2005; Pesarin & Salmaso 2010; Good 2004): **not available** (checked 2026-12-26: no legal open copies; not a to-do item). They are the likely place for a general statement that a permutation statistic which is a function of an invariant is degenerate. An open review article by Pesarin & Salmaso, read in part, supports the ≥ convention (p. 488) and not the bound. Added from the follow-up round: Prokosch 2023 (thesis, p. 13) says Zhou et al.'s approach "leads to another interpretation of the p-values" because of gender imbalance in the partitions and uses bootstrapping instead; it does not say p = 0 is guaranteed (`novelty/followup/zero-point-nlp.md`).

## Searches run (query, where, date)

All on 2026-12-21.

- `WEAT permutation test p-value critique "exchangeability" word embedding association test invalid significance` — web search. No critique of the WEAT permutation test on these grounds; hits describe the standard procedure.
- `permutation test "observed" statistic "maximum" by construction sum invariant under permutation degenerate p-value ties two-sample absolute difference` — web search. General permutation-test material; nothing on a sum-invariant bound.
- `Zhou "Examining Gender Bias in Languages with Grammatical Gender" replication OR reproduction MWEAT p-value word list error` — web search. Only hit that is a rerun: the public repository `cyrusae/zhou-embeddings-replication`, which is the project under audit, not earlier work. No other rerun of Table 1 found.
- `floating point rounding ties permutation test p-value "ties" "floating point" exact equality test statistic tolerance` — web search. Led to the SciPy documentation and issues quoted above.
- `WEAT "p-value" "permutation" problems "ties" OR "strict inequality" OR "one-sided" ... "p-value of 0"` — web search. Led to Gonen & Goldberg 2019; papers differ on > versus ≥ without discussing it.
- `Hemerik Goeman "Exact testing with random permutations" ties identity permutation p-value` — web search; paper then read in full.
- GitHub API, `shaoxia57/Bias_in_Gendered_Languages`: issues (state=all) 0, pull requests (state=all) 0, 4 forks with no commits after forking. Read-only; nothing posted.
- `grep -i "permutation"`, `"p-value"`, `"MWEAT"` over `fulltext/W*.txt` (111 text files present). "MWEAT" occurs only in W033 (mention) and W115 (Puttick et al. 2025, restates the formula; no p-values, no rerun). Every "permutation" hit describes a WEAT-type test in general or the citing paper's own test; none concerns Zhou et al.'s Table 1.

## Assessment of the current belief (holds / needs narrowing / wrong)

**Holds, with narrowing.** The general warnings are each documented: p = 0 is not a valid permutation p-value (Phipson & Smyth 2010), ties and the ≥ convention (Phipson & Smyth; Hemerik & Goeman 2018), rounding among tied permutation values (SciPy documentation from 2022), and WEAT quantities that are maximal or non-significant by construction of the word sets (Ethayarajh et al. 2019). No work was found that states the sum-invariance bound for this statistic, that reran Zhou et al.'s Table 1 p-values, or that reports the tie mass after Shift. The narrowing is that the draft cites one source for a four-part argument: Phipson & Smyth support only the "zero is invalid" part, and the draft's zero has a different cause from theirs, so the ties and rounding parts need their own citations and Ethayarajh et al. should be cited as the nearest WEAT precedent.
