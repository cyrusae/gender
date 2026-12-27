# Where the Spanish gender words came from

Evidence note, last updated 2026-12-22 (UTC) by local Claude (Claude Code), at Cyrus's request. It replaces the version written by Claude (chat) on 2026-12-21. Local Claude fetched and checked Project Implicit's files, the OSF releases, both papers and both code releases; Claude (chat) checked both papers and both code releases and had not seen the Project Implicit files. Sources, URLs, dates and saved copies are in `raw/project-implicit/` (start with its `README.md`).

## The chain

| Source | *tío* | "feminine" | Word order |
| --- | --- | --- | --- |
| Project Implicit: Spain and Mexico instructions pages | Tio | Femenino | Hombre, Niño, Padre, Masculino, Abuelo, Esposo, Hijo, Tio |
| Project Implicit: Argentina instructions page | Tio | Femenino | same; but *Tia* (aunt) has no accent |
| Project Implicit: Colombia instructions page (2012) | **Tío** | Femenino | different |
| Project Implicit: current Mexico site (files dated 2026) | **Tío** | Femenino | different (the US demo order) |
| Zhou et al. 2019, notebook cell 215 | tio | **femenina** | same as Spain/Mexico (and *tía* accented, as there) |
| Omrani Sabbaghi & Caliskan 2022, notebook cell 10 and Appendix A.6 | tio | **femenina** | same as Zhou et al. |

Across the 20 Spanish Project Implicit files found (instructions page and four test files for each of Spain, Mexico, Argentina and Colombia), *Femenino* is in all 20 and *femenina* in none. *Tio* is in 19; the exception is Colombia's instructions page. Colombia's test files still have *Tio*. The test files list the same words in a different order from the instructions pages.

## What each clue shows

- **The order and *tio*** tie Zhou et al.'s list to the Spain/Mexico instructions page, which it matches in order and in every spelling except *femenina*. Argentina's page has the same order but *Tia* without the accent. These clues alone can't show whether the 2022 paper took its list from Zhou et al. or from that same page.
- ***Femenina*** links the 2022 list to Zhou et al.'s.
- **The 2022 paper's other lists** follow Project Implicit. Its English men/women list has the word order of the US demo-site materials. Its French, German, Italian and Polish lists have the order and word forms of the matching Project Implicit instructions pages (French keeps *féminin*, German keeps *Weiblich* and *Männlich*; Italian, German and Polish are identical item for item; the German and Polish list ends were checked on 2026-12-26). Spanish is the only one of the six that departs from the Project Implicit files, and it departs in the same item as Zhou et al.'s.
- **The 2022 paper's noun lists are its own.** Its Spanish and French grammatical-gender noun files share 22–49% of their words with Zhou et al.'s, in a different order.

## What the papers say

- Zhou et al. say they take Caliskan et al.'s male and female attribute words "and translate them to Spanish and French". Neither the paper nor the code release mentions Project Implicit, and the paper never prints the Spanish list.
- The 2022 paper attributes its men-women words to the Project Implicit website, by footnote (https://implicit.harvard.edu/implicit/). It cites Zhou et al. seven times, always for the grammatical-gender method (comparison with prior work, LDA as inspiration, one LDA pass not being enough), and never for a word list.
- The 2022 paper's dataset reference (Xu et al. 2021, "Project Implicit Demo Website Datasets", osf.io/y9hiq) is cited once, for gender-career IAT results, not for stimuli. That release is the US site; its Gender-Science materials are English only.
- Zhou et al.'s `ES_definitional_pairs.json` has *tío* and *femenino*. Notebook cell 276 runs `ES_defs[6][0] = 'femenina'`, so the change is explicit in the code there. The same cell appends *abuela/abuelo* and *esposa/esposo*, which moves the definitional pairs toward the Project Implicit set. Cell 215, which hard-codes the attribute lists with *femenina*, comes earlier in the notebook.
- Both notebooks have *femenina* and *tio* from the earliest commit that contains them (Zhou et al.: 2019-08-31; the 2022 paper: 2022-05-23), so neither repository's history shows the list in another form.

## Limits to state

- **Dates.** The live files' dates are the server's last-modified headers (2008 to 2012). The Wayback Machine has no capture of these files from 2019 or any earlier year. For Spain there is an independent pre-2019 record: Project Implicit's own OSF release of the Spain Gender-Science materials (osf.io/dfqbz, in "Project Implicit International Website Datasets", uploaded 2018-07-25) is byte-identical to the live instructions page and first test file, and all five stimulus files there have *Femenino* and *Tio*. No such record was found for Mexico, Argentina or Colombia, which are not in that release.
- **Current site.** Project Implicit's current Spanish version was found for Mexico only. It has *Femenino* and a corrected *Tío*, in a different word order, with files dated 2026. What that version looked like in 2019, or whether it existed then, is not known. No current version was found for Spain, Argentina or Colombia.
- A common intermediate source for both papers can't be ruled out.

## Still to do

- [x] Archive the pages, including Colombia, since it is the exception. Six instructions pages (Spain, Mexico, Argentina, Colombia, France, French Canada) were captured by the Wayback Machine on 2026-12-22 UTC; links are in `raw/project-implicit/README.md`. All six captures were re-downloaded and are byte-identical to the local copies. The sixteen Spanish test files, the current Mexico files and the two code repositories' pages were submitted as well; results are in `raw/project-implicit/snapshots/wayback-submissions.txt`.
- [x] Save the files with their headers and checksums. Done: 63 legacy files for nine country versions (the six above plus Germany, Italy and Poland) and five current-site Mexico files, with response headers and `MANIFEST.csv` (URL, fetch time, last-modified, size, SHA-256), plus rendered PNG and PDF of each instructions page, in `raw/project-implicit/snapshots/`. The full OSF Spain folder is saved there too, with OSF's own upload dates and hashes, and the files used from both code releases are identified by commit, SHA-256 and permalink in `raw/code-releases/*/SOURCE.txt` (the files themselves are in `embeddings/external/`, at the same commits; the snapshot files are kept locally and git-ignored).
- [x] Check the "Project Implicit Demo Website Datasets" (Xu et al., 2021), which the 2022 paper cites, for Spanish stimuli. Done: none there (US site, English only). The Spanish materials are in the separate international release noted above.
- [ ] Ask Ryan where the list came from and how *femenina* got in
- [x] Run Table 1 and the 2022 paper's Spanish test with *tio/tío* crossed with *femenina/femenino*. Done by the main gender agent 2026-12-22: the 2022 paper's GG-WEAT and GenS conclusions hold under every variant (`results/gg_attrfix_es/README.md`); Table 1 with *tío* + *femenino*: Original 1.92 → Shift Ori 2.11 (`results/attrfix_femenino/README.md`).

## Wording the evidence supports

- "The Spanish attribute words match Project Implicit's Gender-Science stimuli as listed on its Spain and Mexico instructions pages, in the same order and with the same misspelling (*tio*). The one difference is *femenina*, where every Project Implicit file we found has *femenino*."
- "Omrani Sabbaghi & Caliskan's list is identical to Zhou et al.'s, including *femenina*, although their paper attributes it to Project Implicit."

Don't write "every Spanish version has *tio*", give a motive for the change, or say that anyone copied without credit. Say the lists "match" Project Implicit's; neither paper's text establishes how the list reached it.

## Where it goes

- **Paper A, section 3.3**, with B8 (the Spanish *tio* is in Project Implicit's files; the French items in B8 are a separate matter), B20 (*femenina* is the one departure from those files) and B21 (the Spanish list matches Project Implicit's stimuli and is not a translation of Caliskan et al.'s lists; the French attributes are the definitional pairs)
- **Paper C**, as an O-numbered issue on the 2022 paper
- **`zhou-downstream-reuse.md`**, as a case of apparent reuse
