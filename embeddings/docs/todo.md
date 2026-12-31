# To do (embeddings: papers A, B, C)

Kept by Claude at the PI's request (2026-12-22) so nothing is forgotten, and so the PI can ask
"keep me honest on the draft text". Tick items off with the commit or date; don't delete them.
Newest additions at the bottom of each section.

## Waiting on runs

- [x] (2026-12-22, 7345434, bcd7690; vault paper B D4 + D tables + C.1 updated) *femenino* rerun (`scripts/femenino_rerun.sh`, 21 steps) → compare every verdict with
      `results/femenina_sensitivity/` (`compare_fem.py` in the session scratchpad; recreate if gone) →
      record the changes as a deviation in each paper (paper B: D4 in vault `Paper-B-Appendices.md` A.2,
      regenerate Appendices C and D; paper C preregs; paper A: list changed numbers, see below).
- [x] (2026-12-22, a5a4175) Italian Omrani erasure (`scripts/it_gg.py 19 30`) → `gvalnorm_omrani.py it 19 30`, held-out JSONs →
      Results section in `inanimates-it-prereg.md`.
- [x] (2026-12-22) Omrani Spanish attribute variants (`scripts/gg_attrfix.py 14 28`; as released, *tío*, *femenino*,
      both, pair dropped) → README in `results/gg_attrfix_es/`; update O19 and `citation-audit/TODO.md`
      / `WORD-LIST-PROVENANCE.md` "still to do" (the stress test).

## Paper A: Appendix B and upstream issues (do en masse after the *femenino* rerun; PI 2026-12-22)

Vault `Zhou/Zhou-replication.md` Appendix B table, and `docs/upstream-issues.md`. Mechanical edits are
Claude's; prose is the PI's.

- [x] (2026-12-22, vault Appendix B) **B8 / Z19:** *tio* is in Project Implicit's own files (19 of 20; Colombia's instructions page has
      *Tío*), so it originates upstream; the French duplicates/names are separate. Replace the corrected-list
      numbers (2.25 → 1.82) with the *femenino* rerun's.
- [x] (2026-12-22, vault Appendix B) **B20 / Z23:** *femenina* is the one departure from every Project Implicit Spanish file; Zhou et al.'s
      own `ES_definitional_pairs.json` has *femenino* and cell 276 swaps *femenina* in. Our corrected list
      now restores *femenino* (decisions 2026-12-21); *femenina* is a sensitivity.
- [x] (2026-12-22, vault Appendix B) **B21 / Z24:** name the source: the Spanish list matches Project Implicit's Gender-Science stimuli
      (Spain/Mexico instructions-page order), not a Caliskan translation; French attributes are the
      definitional pairs.
- [x] (2026-12-22, vault Appendix B) **B9 / Z1:** downstream consequence: W134 implements LDA "following Zhou et al." and finds it the
      weakest estimator; W071 and W089 describe an SVC/SVM.
- [x] (2026-12-22, vault Appendix B) **B5 / Z6:** downstream consequence: W109 repeats as a result that inanimate nouns were measured as
      neutral.
- [ ] Wording rule for all provenance text (`citation-audit/WORD-LIST-PROVENANCE.md`): say the lists
      "match" Project Implicit's; give no motive; don't say anyone copied; a shared intermediate source
      can't be ruled out.
- [x] (2026-12-22) Replace `docs/zhou-downstream-reuse.md` with a short summary of the citation audit (132 works read in
      full; top-10 list; W044's MWEAT figure; W119's reuse of ~6,000 French nouns), keeping the old
      abstract-screen pass as a short "earlier pass" section. (PI to confirm.)
- [ ] W044 (Romanian MWEAT 2.57): use the audit's wording: the only outside MWEAT figure, not comparable
      (formula printed differently, per-pair vs total order, unknown pair count, cosine/dot unstated)
      (`citation-audit/FOLLOW-UPS.md` §2).
- [x] (2026-12-22) Open question for the PI: where `citation-audit/` lives publicly (`zhou-embeddings-replication`, or
      monorepo only; the coding JSONs quote citing works).

## Paper A: draft text, keep the PI honest

**Targeted checklist for the PI (2026-12-26):** vault `Gender/Embeddings/Draft-fixes.md` (line refs, current
wording, suggested fixes, sources) consolidates the PI-prose items below for papers A and B.

Points the audit (`citation-audit/novelty.md`, last section; `commentary.md`) found in the draft's own
wording. The PI writes the prose; Claude's job is to remind and to check each against the source when the
PI revises. Ask: "check the draft-text list".

- [ ] §3.5 says the paper gives no number of cues; Zhou et al. §4.1 says "we use 7 common adjectives" (it
      omits which ones and their gender). "Only findable by checking the code" is too strong: the cue file is
      named in the README. Suggested: "not reported in the paper; visible only in the released cue file".
- [ ] §3.1 calls the zero point the midpoint of the attribute words; §4.2 calls it the origin of the
      embedding space. Pick one.
- [ ] "Never justified" / "without ever establishing it" is too strong: Zhou et al. p. 5278 say inanimate
      nouns "lie near the origin point" (Figure 1, a different axis).
- [ ] p = 0 (B1): needs the code's strict "greater than" comparison stated, not only the bound; other splits
      can share the maximum.
- [ ] B3 / §3.4 "must equal" holds only for an exactly orthogonal map with no other processing; keep "the
      source of 3.5748 is undetermined".
- [ ] Don't say Zhou et al. were silent on Shift's limits (they cite Gonen & Goldberg); "circular
      evaluation" is the draft's own label.
- [ ] §3.7 and the summary table: the translation gain appears in Table 2; the paper's text doesn't claim it.
- [ ] "Replication / reproduction / reconstruction / reanalysis" are undefined; avoid an unqualified
      "replication" in title/abstract (Cohen et al. 2018's value/finding/conclusion vocabulary fits).
- [ ] §3.3 cites only Antoniak & Mimno (whose WEAT experiment held attributes fixed); Ethayarajh et al. 2019
      and Zhang et al. 2020 are closer support.
- [ ] Novelty: five of eight findings need narrowing (credit Blanton & Jaccard 2006 for the zero point,
      Bolukbasi et al. 2016 / Gonen & Goldberg 2019 for the Shift identity, Artetxe et al. 2016 / Conneau
      et al. 2018 for orthogonal invariance, Czarnowska et al. 2019 / Ruder et al. 2018 for the candidate
      set); `citation-audit/novelty.md`. Never write "first" or "novel".
- [x] (2026-12-22) Vault, mechanical: Table 3 corrected columns (*tío* + *femenino*: Original 1.9189, Shift Ori
      2.1126 / 1.8022 midpoint), Table 6 Spanish native column, §4.2 common-gender Δ (−4.41 [−6.65, −2.20]), B7
      consequence (2.11 vs 1.80), Figure 4 image + caption range (0.04–2.11), Appendix E Spanish list (*femenina* →
      *femenino*) and caption, Appendix C D3 (separate file and the inline copy). Backups:
      scratchpad `Zhou-replication.backup1.md`, `Zhou-appendix-C.backup1.md`.
- [ ] **PI prose, *femenino* (suggested wording; PI decides):**
      - §3.3, *masculino/femenina* paragraph (line ~135): now that *femenino* is in the corrected list, e.g. "The
        Spanish list matches Project Implicit's Spanish Gender-Science stimuli, in order, except that *Femenino* has
        become *femenina* … Our corrected list restores *femenino*; with *femenina* instead, Table 1's Original ES is
        $2.25$ rather than $1.92$ ($1.75$ without the pair)."
      - §3.3, *tio* paragraph (line ~137): "With the corrected Spanish list and the released centring as written,
        Shift Ori's reduction is $2.25$ → $1.82$ (−19%)" → with *tío* + *femenino*: Shift Ori moves $1.92$ → $2.11$
        (+10%; no reduction) with the released centring, $1.92$ → $1.80$ (−6%) with the described centring.
        Also: *tio* is already in Project Implicit's files (don't call it Zhou et al.'s misspelling).
      - §4.1 "Attribute words" (line ~235): "We correct one Spanish misspelling (*tio* for *tío*)" → add that the
        Spanish list is Project Implicit's and that *femenina* is restored to the source's *femenino* (D3).
      - Appendix D (Shift identity), "The result is sensitive to the attribute words (B8)": the *tío*-only numbers
        (2.2455 → 1.8153, −19%) are still true as written; consider adding the *tío* + *femenino* values
        (1.9189 → 2.1126, +10%).
      - Wording rule: "matches" Project Implicit; no motive; nobody "copied".
- [x] (2026-12-22) Add to Zotero: Beattie et al. 2023 (W089, "Evaluation Framework for Understanding Sensitive Attribute
      Association Bias in Latent Factor…", ACM TORS, 10.1145/3777548) and Friðriksdóttir & Einarsson 2024 (W109,
      LREC, 10.63317/2qudr7em2fho); cited as "[not in Zotero]" in B9 and B5.
- [x] (2026-12-22: passage identical in the published version, refs renumbered [45, 84]; B9 switched; Zotero date set to print issue 2027-03, online 2026-10 in Extra) Beattie et al.: switch B9 to the published version (`@beattie.etal-understanding-2026`, ACM TORS 5(2),
      10.1145/3777548) after checking the passage. Preprint v1 (`citation-audit/fulltext/W089.txt`): "We draw
      inspiration for this technique from past NLP research that trained SVC models to predict grammatical gender
      in word embeddings [45, 66]" ([66] = Zhou et al.). ACM blocks automated download (403); arXiv has only v1.
      **PI to download the published PDF** (browser) onto Zotero item LJSNN3NZ; then Claude compares and switches
      the citation (or reports the difference).
- [x] **Table 1 corrected Spanish, *femenino*: Original 1.92 → Shift Ori 2.11 (+10%: Shift does not reduce it)**;
      was 2.25 → 1.82 (−19%) with *femenina*. B8's "on its own this changes how the mitigation claim reads"
      sentence needs the new numbers and possibly a stronger reading (PI's prose). `results/attrfix_femenino/README.md`.
- [ ] After the *femenino* rerun: every Spanish corrected-list number in the draft (Table 1 corrected
      values, B8, zero point, figures) changes; Claude lists them, PI decides wording.

## Paper B

- [ ] **Prose fix (PI):** `Paper-B.md` line 5 says S7 "moves the [French] crime lean from borderline-inconclusive
      to male-leaning". Wrong: that compared S7 with the published-list baseline; with the corrected list the
      French crime lean is male-leaning without S7 (0.037 [0.001, 0.079]) and S7 changes nothing
      (`results/S7_ES_FR_README.md`, decisions 2026-12-22). Appendix D.9 is fixed and carries a note.
- [ ] Paper B body: French crime probe is male-leaning under the corrected list (D1); check any sentence that
      calls it inconclusive/borderline.

- [ ] Abstract: the demographics sentence is not supported by the primary labour test (Spanish β 0.16
      [−0.04, 0.34]; frequency ratio strongest). PI rewording (`occupation-labour-prereg.md` Results).
- [ ] Add the labour test, person-noun plurals and the corrected generic-masculine run to the body; labour
      test and FR/IT CSLS to Appendix A/D as needed.
- [x] (2026-12-22, `results/it_attr6_sensitivity/`; vault A.3 row added) Italian attribute words: ours are an 8 + 8 translation of the corrected Spanish list (*maschio/femmina*);
      Project Implicit Italy has 6 + 6 (*Uomo, Padre, Maschio, Nonno, Marito, Zio* / *Femmina, Zia,
      Moglie, Donna, Madre, Nonna*; no boy/girl, no son/daughter; `citation-audit/FOLLOW-UPS.md` §1).
      Say so in Appendix B. **PI 2026-12-22: run the 6 + 6 sensitivity (exploratory) after everything else
      finishes**: every Italian native-attribute analysis (MWEAT-0 by group and S7, stereotype probe, crime
      probe, common-gender check, epicene gap, ValNorm Italian-attribute arm, symmetry native) with
      Project Implicit's list, via an attribute switch, outputs in suffixed folders; compare verdicts.
- [ ] Paper B's own repo (B and C each get one; `gender-embeddings` is interim).

- [ ] **PI prose:** Italian MWEAT-0 "occupations feminine-further" is not robust to the attribute list (6 + 6:
      inconclusive, −0.050 [−0.114, 0.016]). Hedge wherever paper B states it; Appendix B should say our Italian
      list is an 8 + 8 translation, not Project Implicit's 6 + 6.
- [x] Caliskan has a paper saying WEAT-style tests need at least eight words per set (PI, 2026-12-22).
      Found (2026-12-26): Toney & Caliskan 2021 (ValNorm, §4.1) and Omrani Sabbaghi & Caliskan 2022 (§4, p. near
      eqs. 6–7) say almost verbatim "Following WEAT, each word set contains at least 8 words to satisfy concept
      representation significance", pointing to Ethayarajh et al. 2019 for the limitations. No direct source:
      Ethayarajh et al. state no eight-word rule, and Caliskan et al. 2017's main text has none (grepped the full
      texts in ../related-work-machine). Most likely an in-house rule taken from WEAT's stimuli sizes. Note: Omrani's
      printed 6 + 6 Italian list (O20) falls below their own stated minimum.

## Paper C

- [ ] Symmetry: mitigated spaces not run (PI); post hoc bound (~⅓ of Δ) labelled descriptive.
- [x] Italian ValNorm and Omrani arm done (a5a4175). Paper C: O19 and O20 (notebook 8 + 8 vs paper 6 + 6 Italian attributes) go in as O-numbered issues.
- [ ] O19 (Omrani lists) goes in paper C as an O-numbered issue.
- [x] Erasure table (exploratory, `results/omrani_table2/`, 2026-12-29): raw gap/SD/raw β_H for es/fr/it, and Spanish with *tío* + *femenino*. Corrected list flips Spanish β_G from "survives" to "reduced" (after/before 0.49 vs 0.59, threshold 0.5); β_H survives under both. Decided 2026-12-30 (PI): corrected list primary, labelled deviation, released beside it (decisions.md).
