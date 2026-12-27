# The word-pair translation test used only masculine or invariant cue adjectives (B6)

Agent: `cues-candidates`. Date: 2026-12-21. All works listed under "Nearest earlier work" were opened and read in full (PDF and text in `fulltext/leads/` or `fulltext/W###`).

## What the draft claims

§3.5: "The paper does not list a number of cues applied; the released notebook shows seven words per language. The seven cues used were masculine and invariant, in both languages: 3/7 masculine in Spanish, 5/7 masculine in French. No feminine cues were ever tested." and "With a masculine cue the masculine occupation form is the correct answer, so the F/M gap ... is indistinguishable from grammatical agreement in three (Spanish) or five (French) of their seven test cases". Appendix B, row B6: "the F/M gap partly measures agreement". Kickoff belief: "Only findable by checking the code".

## Nearest earlier work

Closest first. None of these states the finding. Items 1 and 2 are the target paper and its release; they bear on "only findable by checking the code".

### 1. Zhou, Shi, Zhao, Huang, Chen, Cotterell & Chang 2019, EMNLP-IJCNLP, pp. 5276–5284 (the paper under reanalysis; `fulltext/leads/zhou2019.pdf`)

- §4.1, p. 5281: "For the word pair translation task, we use 7 common adjectives and pair every adjective with each occupation, resulting in 406 pairs for Spanish and 161 for French."
- §4.3, pp. 5281–5282: "For example, the word “good” has two forms in Spanish: “bueno” (masculine form) and “buena” (feminine form)." ... "we adopt the analogy test “Ei :Eo = Si :?” (e.g., “good:doctor = buena: ?”)" ... "Ideally, the correct translation of Eo that agree with gender of Si should be ranked on the top (“doctora” in the above example)." ... "If the bilingual embedding is not biased, the model should perform similarly on answering the translation of masculine and feminine occupations. Based on this, we use the gap between the performances on two form of genders to quantify the bias".
- Covers: the paper gives the number of cue adjectives (7), and states in its own words that the correct answer is the form that agrees with the cue's gender.
- Does not cover: which seven adjectives, or their gender. The only worked example in the paper uses a feminine cue ("buena"), so a reader of the paper alone would expect feminine cues to be among those tested. There is no appendix and no ACL Anthology attachment (arXiv 1909.02224 v1/v2 checked).

### 2. Released repository, github.com/shaoxia57/Bias_in_Gendered_Languages (read-only via `gh api`, 2026-12-21; last push 2019-09-06)

- README: "`WordPair_adj_EN_ES_FR` file contains the adjective triplets (EN, ES, FR) used for our word pair translation experiments."
- The file (152 bytes) contains exactly: hardworking/trabajador/travailleur; good/bueno/bon; kind/amable/aimable; happy/feliz/heureux; reliable/fiable/fiable; bad/malo/mauvais; better/mejor/meilleur.
- Covers: the cue list is a named plain-text data file, signposted in the README. No notebook code needs to be read to see that no feminine adjective form is in it.
- Does not cover: no statement anywhere in the repository about cue gender or agreement. Issues: 0 (open or closed). Pull requests: 0. Four forks, all last pushed 2019-09-06 (no changes).

### 3. Nissim, van Noord & van der Goot 2020, "Fair Is Better than Sensational: Man Is to Doctor as Woman Is to Doctor", Computational Linguistics 46(2), pp. 487–497 (`fulltext/leads/nissim2020.pdf`; already cited in draft §1.2)

- §2.2, pp. 489–490: "Compare it to the case of he:actor :: she:X—it seems straightforward to assume that X should be resolved to actress. However, such resolution easily rescales the analogy to a morphosyntactic rather than semantic level, thereby also ensuring a factual, unbiased answer." and "Some of the returned terms might be biased, but in order to claim bias, one should also conceive the expected unbiased term."
- §4.2, p. 492: "To start with, the large majority of the queries posed and found in the literature imply human bias. People usually query for man:doctor :: woman:X, which in 3COSADD and 3COSMUL is different from querying for woman:doctor :: man:X, both in results and in assumptions. This issue also raises the major, usually unaddressed question as to what would the unbiased, desired, D term be?"
- Covers: the general point that an analogy query used as a bias test has a morphosyntactic reading with one factual answer, that the direction of the query matters, and that a bias claim needs a stated unbiased answer. This is the nearest general statement of the logic behind B6.
- Does not cover: gender-marking languages, adjective cues, bilingual embeddings, or Zhou et al. (not cited). English only.

### 4. Gonen, Kementchedjhieva & Goldberg 2019, CoNLL, pp. 463–471 (`fulltext/leads/gonen2019.pdf`; already cited in draft §1.2)

- §1, p. 463: "Such grammatical agreement affects the distributional environment of nouns, as nouns of different gender become surrounded by different word forms: feminine nouns co-occur more with the feminine forms of words, while masculine nouns with the masculine forms."
- §3, p. 465: "We attribute this behavior to grammatical agreement. Since the context of different-gender nouns is expected to be very different because of the agreement of the surrounding words, and since the resulting representations are based on the context of the word, we expect grammatical gender to play a role in the representations—nouns with the same gender are expected to be closer together than nouns with different gender."
- Covers: the mechanism. Agreement makes same-gender words closer in the embedding space, which is why a masculine adjective cue pulls a masculine noun form.
- Does not cover: animate nouns or occupations (§2, p. 464: "In this work we focus on purely grammatical gender"), analogy or translation tests, choice of cue gender, Zhou et al.'s test.

### 5. Omrani Sabbaghi & Caliskan 2022, AIES, pp. 518–531 (citing work `fulltext/W071`; arXiv 2206.01691; already cited in draft §1.2)

- §1: "Thus, quantifying biases using WEAT or similar approaches without taking grammatical gender into account may lead to inaccurate results."
- §2: "For example, in Spanish, luna appears in feminine context, co-occurs with the feminine article la and gets surrounded by other parts of speech that must agree with luna’s gender."
- §7: "In our experiments, the number of grammatically masculine words in humanities were consistently larger than grammatically masculine science words which contributed to stereotype-incongruent associations."
- Table 1 credits Zhou et al. with "Measuring gender bias considering GG" (tick) and "Identifying GG" (tick).
- Covers: grammatical gender of the stimuli as a confound for an embedding bias score, with the gender make-up of the word list named as the cause. Closest published analogue of "the cue list's gender drives the result".
- Does not cover: the word-pair translation test (never mentioned), adjective cues, bilingual embeddings. It discusses Zhou et al. only for the LDA gender direction, and its Table 1 treats Zhou et al. as having accounted for grammatical gender.

### 6. McCurdy & Serbetçi 2020 (arXiv 2005.08864; WiNLP 2017 abstract; `fulltext/leads/mccurdy2020.pdf`; already cited in draft §1.2)

- Abstract: "topical gender bias interacts with, and is surpassed in magnitude by, the effect of grammatical gender associations, and both may be attenuated by corpus lemmatization."
- §4: "Our key finding is that grammatical gender can yield large artefacts in word embeddings; without correction (e.g. lemmatization), downstream semantic applications may see distorted results."
- §1: "dependent articles and adjectives must agree in gender with the noun (e.g. Spanish: el niño pequeño the small boy, la niña pequeña the small girl)".
- Covers: grammatical gender as a confound for WEAT-style measures; adjective-noun agreement named. Zhou et al. cite the 2017 version in related work, so the general confound was known to that paper.
- Does not cover: analogy or translation tests; cue choice.

### 7. Stanovsky, Smith & Zettlemoyer 2019, ACL, pp. 1679–1684 (`fulltext/leads/stanovsky2019.pdf`)

- §3.3, p. 1682: "we tested whether we can affect the translations by automatically creating a version of WinoMT with the adjectives “handsome” and “pretty” prepended to male and female entities, respectively. ... while “doctor” biases towards a male translation, “pretty” tugs the translation towards a female inflection."
- Covers: in machine translation, an adjective cue shifts the gender inflection of an occupation noun, and the test supplies cues for both genders.
- Does not cover: static embeddings, analogy tests, agreement as a confound in a one-sided cue set.

### 8. Kementchedjhieva, Hartmann & Søgaard 2019, EMNLP-IJCNLP, pp. 3336–3341 (`fulltext/leads/kementchedjhieva2019.pdf`)

- §4, p. 3339: "By more canonical we mean, for example, indefinite instead of definite forms of nouns and adjectives (see Ex. A, Table 2, masculine instead of feminine or neuter forms of adjectives (see Ex. B), singular instead of plural forms." Table 2, Ex. B and F: "feminine form missing from targets".
- Covers: word-translation gold standards for gender-marking languages tend to list masculine forms and omit feminine ones, which changes scores.
- Does not cover: bias tests, cue words, Zhou et al.

## Evidence against the finding

- **Against the draft sentence "The paper does not list a number of cues applied":** the paper states the number. §4.1, p. 5281: "we use 7 common adjectives". What the paper omits is which adjectives and their gender. This sentence in §3.5 should be corrected.
- **Against "Only findable by checking the code":** the cue list is in a README-signposted data file, `WordPair_adj_EN_ES_FR`, readable without opening the notebook (item 2).
- **The agreement principle is the paper's own.** §4.3 defines the correct answer as the form that "agree[s] with gender of Si". The draft's inference (masculine cue, so masculine form is correct) follows from the paper's stated rule plus the cue file. The contribution is the observation about the cue file and its consequence, not the agreement principle.
- **Appendix F of the draft** reports that two open-ended agent reproductions given only the paper and code both found B6. That is evidence the point is readily found by anyone who runs the release, which fits "not hard to find" but says nothing about prior publication.
- Nothing found that publishes the finding itself.

## Not accessible

None. Every work used was open access.

**Read in full in the follow-up round (2026-12-26)**, `novelty/followup/word-lists-cues.md`: Savoldi et al. 2021 (TACL) and Zhao et al. 2020 (citing work W015). Neither says anything about cue words or how the word-pair test was run. Zhao et al. cite Zhou et al. at six places (this note said five before), none about the word-pair test; it says "We use paired occupations in each language, reducing the influence of grammatical gender".

## Searches run (query, where, date)

All 2026-12-21.

- `"word pair translation" OR "F-MRR" Zhou 2019 gender bias grammatical gender bilingual embeddings analogy "buena" adjective agreement confound evaluation`, WebSearch: no critique of the test.
- `Zhou 2019 "Examining Gender Bias in Languages with Grammatical Gender" "word pair translation" replication OR reproduce OR critique masculine adjectives "MRR"`, WebSearch: only hit is the draft's own repository.
- `"word pair translation" OR "word-pair translation" Zhou "grammatical gender" bilingual embeddings "masculine" adjectives agreement critique ... limitation evaluation`, WebSearch: no critique; pointers to Omrani Sabbaghi & Caliskan 2022 and Zhao et al. 2020.
- `grep -l -i` over `fulltext/W*.txt` (114 of 145 citing works present at last check) for "word pair translation", "word-pair translation", "F-MRR", "M-MRR", "MRR", "word pair", "word translation", "hardworking", "trabajador": no citing work reuses, re-runs or questions the word-pair test. Hits are other senses (definitional "word pairs", retrieval MRR in unrelated papers, "hardworking"/"trabajador" in adjective lists in W067, W096, W100, W108, W131, W140). W033 (Kumar et al. 2021) only restates: "For word translation, the bilingual embeddings ES-EN and FR-EN from MUSE aligns the fastText monolingual embeddings." 31 citing works were not yet downloaded and are unchecked.
- GitHub, `gh api repos/shaoxia57/Bias_in_Gendered_Languages` (issues state=all, pulls, forks, commits, README, data file): 0 issues, 0 pull requests, 4 unchanged forks.
- alphaXiv `discover_papers` (Zhou word-pair test, agreement confound): nothing relevant.

## Assessment of the current belief (needs narrowing)

"Only findable by checking the code" is too strong in one direction and the draft's supporting sentence is wrong in another: the paper does state that seven adjectives were used, and the seven are in a README-signposted data file, so the cue list is findable from the release without reading code, though not from the paper text, whose single example uses a feminine cue. No published work, citing work or repository issue was found that notes the cue list's gender or raises agreement as a confound for this test; the general point (agreement confounds gender-bias measures in gender-marking languages; analogy bias queries need a stated correct answer) is established in Gonen et al. 2019, McCurdy & Serbetçi, Omrani Sabbaghi & Caliskan 2022 and Nissim et al. 2020, all already cited by the draft. Suggested wording: "not reported in the paper; visible only in the released cue file", with the caveat that 31 of 145 citing works were unchecked.
