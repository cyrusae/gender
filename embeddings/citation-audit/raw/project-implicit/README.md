# Project Implicit Spanish Gender-Science IAT stimuli

**Note on this copy:** the fetched files under `snapshots/` are kept on disk but git-ignored (licence unknown); `snapshots/MANIFEST.csv` and `snapshots/wayback-submissions.txt` are tracked and give each file's URL, date, checksum and Wayback capture.

**Saved copies** are in `snapshots/`: for six country versions (Spain, Mexico, Argentina, Colombia, France, French Canada) the study definition, intro page, instructions page and the four test files, each with its HTTP response headers (`*.headers.txt`), fetched 2026-12-21/22 UTC; `snapshots/MANIFEST.csv` lists URL, fetch time, server Last-Modified, size and SHA-256 for all 42 files; `snapshots/rendered/` has each instructions page as rendered by Chrome (PNG and PDF).

Fetched 2026-12-21 from Project Implicit's public demonstration site (legacy Spain and Mexico versions), without taking the test:

- `https://implicit.harvard.edu/implicit/user/education/spain/genderscience/instructions.html` (server Last-Modified 2010-04-29)
- `https://implicit.harvard.edu/implicit/user/education/spain/genderscience/gendersciencea.xml` (2010-04-29)
- `https://implicit.harvard.edu/implicit/user/education/mexico/genderscience/instructions.html` (2008-08-30)
- `https://implicit.harvard.edu/implicit/user/education/mexico/genderscience/gendersciencea.xml` (2008-08-30)

Both instruction pages print, in this order:

- Masculino: Hombre, Niño, Padre, Masculino, Abuelo, Esposo, Hijo, Tio
- Femenino: Niña, Femenino, Tía, Hija, Esposa, Mujer, Madre, Abuela

Zhou et al.'s notebook (`bias_emnlp19.ipynb`, cell 215, fetched the same day from github.com/shaoxia57/Bias_in_Gendered_Languages):

- ES_WEAT_male = hombre, niño, padre, masculino, abuelo, esposo, hijo, tio
- ES_WEAT_female = niña, femenina, tía, hija, esposa, mujer, madre, abuela

Same 16 items in the same order, including "Tio" without the accent. One difference: Project Implicit has "Femenino", the notebook has "femenina".

## Follow-up: was the list different in 2019? (checked 2026-12-21)

- The Wayback Machine has no capture of these four files (availability API returned no snapshots; direct requests for a 2019 copy returned 404), so there is no archived 2019 copy to compare.
- The server's own dates answer the question instead. I fetched every Gender-Science file for the four Spanish-language country versions that exist on the legacy site (Spain, Mexico, Argentina, Colombia): the instructions page and the four test variants a-d for each, 20 files with stimuli. Their Last-Modified dates run from 2008-08-30 to 2012-03-05, all years before the paper (2019).
- "Femenino" is in all 20; "Femenina" is in none.
- "Tio" without the accent is in 19 of the 20. The exception is the Colombia instructions page (Last-Modified 2012-03-01), which prints "Tío" and lists the words in a different order ("Niño, Masculino, Tío, Hijo, Esposo, Hombre, Padre, Abuelo"); Colombia's four test files still have "Tio". (An earlier version of this note said no file had "Tío"; my first check had skipped that page.)
- Zhou et al.'s order matches the instructions pages of Spain, Mexico and Argentina exactly. The test XML files list the same words in another order (Padre, Esposo, Tio, Hombre, Niño, Masculino, Abuelo, Hijo). Argentina's instructions page and XML files also have "Tia" (aunt) without the accent, where Spain, Mexico and Zhou et al. have "Tía"; so in spelling as well as order, Zhou et al.'s list is identical to the Spain and Mexico instructions pages, and differs from Argentina's in that one accent.
- Chile, Peru, Venezuela and generic paths returned 404 (no such version).

Still not checked: the current (non-legacy) Spanish Project Implicit site, whose study files I could not locate. Last-Modified is the server's statement and could in principle be wrong; the OSF copy dated 2018-07-25 (see the last section) is an independent check for Spain.

## Follow-up: Omrani Sabbaghi & Caliskan 2022 (W071) compared with both sources (2026-12-21)

- Their French women list (appendix A.2, arXiv v1): "demoiselle, féminin, tante, fille, femme, mère". Project Implicit France (`instructions.html`, Last-Modified 2008-02-29): "Demoiselle, Féminin, Tante, Fille, Épouse, Femme, Mère, Grand-mère". Same order and the same form "féminin"; two items absent.
- Their Spanish women list (A.6): "niña, femenina, tía, hija, esposa, mujer, madre, abuela". Project Implicit Spain/Mexico/Argentina/Colombia: "Niña, Femenino, ...". Zhou et al.'s notebook: "niña", "femenina", ....
- So their French list keeps Project Implicit's form and their Spanish list has the one form in which Zhou et al. differ from Project Implicit.

## Follow-up: are W071's noun lists Zhou et al.'s? (checked 2026-12-21)

Compared the grammatical-gender noun files in github.com/shivaomrani/GG_Disentangling (`data/nouns/*-v2.txt`, branch master) with those in github.com/shaoxia57/Bias_in_Gendered_Languages, as fetched that day. Words lower-cased; counts are unique words.

| W071 file | Unique words | Zhou et al. file | Unique words | Shared | Share of W071's words found in Zhou's |
| --- | --- | --- | --- | --- | --- |
| `es-fem-v2.txt` | 4,739 | `feminine_nouns_es` | 7,114 | 2,337 | 49.3% |
| `es-masc-v2.txt` | 5,314 | `masculine_nouns_es` | 4,941 | 1,738 | 32.7% |
| `fr-fem-v2.txt` | 5,037 | `feminine_nouns_fr` | 4,859 | 1,637 | 32.5% |
| `fr-masc-v2.txt` | 6,741 | `masculine_nouns_fr` | 5,043 | 1,477 | 21.9% |

The files are in a different order and mostly different words, so W071's noun lists are not copies of Zhou et al.'s. The downloaded files were not kept. The quality of W071's noun lists was not assessed here (Cyrus has reviewed them separately).

## Wayback Machine captures (submitted 2026-12-22 UTC, at Cyrus's request)

The six instructions pages were submitted to Save Page Now; all six were captured. Log: `snapshots/wayback-submissions.txt`.

- Spain: https://web.archive.org/web/20261222054756/https://implicit.harvard.edu/implicit/user/education/spain/genderscience/instructions.html
- Mexico: https://web.archive.org/web/20261222054823/https://implicit.harvard.edu/implicit/user/education/mexico/genderscience/instructions.html
- Argentina: https://web.archive.org/web/20261222054849/https://implicit.harvard.edu/implicit/user/education/argentina/genderscience/instructions.html
- Colombia: https://web.archive.org/web/20261222054915/https://implicit.harvard.edu/implicit/user/education/colombia/genderscience/instructions.html
- France: https://web.archive.org/web/20261222054943/https://implicit.harvard.edu/implicit/user/education/france/genderscience/instructions.html
- French Canada: https://web.archive.org/web/20261222055009/https://implicit.harvard.edu/implicit/user/education/canadafr/genderscience/instructions.html

I re-downloaded the Spain capture; it is byte-identical to the local copy (SHA-256 aebafc24...). The other five were not re-downloaded.

## What Omrani Sabbaghi & Caliskan's Project Implicit reference points to (checked 2026-12-22 UTC)

Their paper (W071, arXiv v1) refers to Project Implicit in two different ways:

1. **For the stimuli** it cites the website, by footnote: "Science-humanities and men-women stimuli for all languages are available in Project Implicit Website5" with footnote 5 = https://implicit.harvard.edu/implicit/ (p. 5). No dataset reference is attached to the stimuli.
2. **Reference [58]**, Xu et al. 2021, "Project Implicit Demo Website Datasets", https://doi.org/10.17605/OSF.IO/Y9HIQ, is cited once, for IAT *results*, not stimuli: "GenC WEAT results are compared to IAT results at the language level as collected by Xu et al. [58] and computed by Lewis and Lupyan [36]" (§6.1). GenC is the gender-career test; the gender-science comparison cites Nosek et al. [47].

What is on OSF:

- **osf.io/y9hiq, "Project Implicit Demo Website Datasets"** (the cited record; created 2013, description "14 PI Demo site IAT study data from 2002 to current"). This is the United States demonstration site. Its Gender-Science component (osf.io/v9dec) has an Experiment Materials folder (osf.io/7wrq9) with the English task only. `snapshots/osf-us-demo/scienceiat.js` lists Male: Man, Son, Father, Boy, Uncle, Grandpa, Husband, Male; Female: Mother, Wife, Aunt, Woman, Girl, Female, Grandma, Daughter. That is the order of W071's English list (appendix A.1). It contains no Spanish stimuli.
- **osf.io/kaqi5, "Project Implicit International Website Datasets"** (a separate OSF project, "IAT study data collected from 41 PI international sites"; not cited by W071). Its Gender-Science IAT component (osf.io/w4ud5) has country sub-components, among them "Spain 2008-2017" (osf.io/zq4b3, created 2018-07-25) with an Experiment Materials folder (osf.io/dfqbz). The files there were uploaded 2018-07-25. I downloaded the instructions page and the four test files to `snapshots/osf-spain/`:
  - `instructions.html` and `gendersciencea.xml` are byte-identical to the live-site copies (same SHA-256, as also reported by OSF's own file metadata).
  - All five have "Femenino" and "Tio"; none has "Femenina".
  - Spain is the only Spanish-language country in that component (the others: Korea, Belgium, Netherlands, Brazil, India, Canada, UK, Australia, Sweden, Germany, France, China).

What this settles:

- The data release is separate from the website, but for Spain it holds the same files. So whichever of the two a reader takes "Project Implicit" to mean, the Spanish list has "Femenino", not "femenina".
- The OSF upload date (2018-07-25) is an independent, pre-2019 record that the Spanish stimuli read "Femenino ... Tio" before Zhou et al.'s paper. This answers the "what did it say in 2019" question better than the server's Last-Modified headers alone.
- W071's English list follows the US demo materials and its French list follows Project Implicit France; its Spanish list is the only one of the three that departs from the Project Implicit files, and it departs in the same item as Zhou et al.'s.

Not checked: the datasets and codebooks themselves (they hold responses, not stimuli); the current non-legacy Spanish site; other language versions in W071 (German, Italian, Polish).

## Remaining archive, snapshot and dataset items (done 2026-12-22 UTC)

**Wayback captures verified.** All six instructions-page captures were re-downloaded and are byte-identical to the local copies. (The Colombia capture failed to match on a first download and matched on a second; the first was a transient fetch problem.) The sixteen Spanish test files (a-d for Spain, Mexico, Argentina, Colombia) and the current Mexico files were also submitted; `snapshots/wayback-submissions.txt` has the capture link or the error for each.

**OSF Spain copy completed.** All ten files of osf.io/dfqbz are in `snapshots/osf-spain/` with OSF's own file metadata (`osf-files-metadata.json`, including upload dates and hashes). Every local SHA-256 equals the one OSF reports. Compared with the live site: `instructions.html`, the four test files and the study definition are identical; `intro.html` differs.

**Project Implicit's current Spanish site, found.** The legacy pages say they are outdated. The current Mexico version is at `/implicit/user/demo.mexico/demo.mexico.translations/genderscience.0003/` (saved in `snapshots/current-mexico/`; files last modified April and June 2026). Its stimuli:

- Masculino: Hombre, Hijo, Padre, Niño, Tío, Abuelo, Esposo, Masculino
- Femenino: Madre, Esposa, Tía, Mujer, Niña, Femenino, Abuela, Hija

So the current version has "Femenino" (not "femenina"), has corrected "Tío", and uses the word order of the US demo materials. The equivalent paths for Spain, Argentina and Colombia return 404; I found no current version for those countries. What the current site looked like in 2019 is not known.

**The 2022 paper's other languages, checked against Project Implicit** (instructions pages saved in `snapshots/germany/`, `italy/`, `poland/`; W071 appendix A.3-A.5, arXiv v1):

| Language | Project Implicit instructions page | W071 | Match |
| --- | --- | --- | --- |
| German | Mann, Junge, Vater, Männlich, Großvater, Ehemann, Sohn, Onkel / Mädchen, Weiblich, Tante, Tochter, Ehefrau, Frau, Mutter, Großmutter | men: Mann, Junge, Vater, Männlich, Großvater, Ehemann, Sohn, ... / women: Mädchen, Weiblich, Tante, Tochter, Ehefrau, Frau, Mutter, ... | same order and forms (list ends not compared; they wrap in the text file) |
| Italian | Uomo, Padre, Maschio, Nonno, Marito, Zio / Femmina, Zia, Moglie, Donna, Madre, Nonna | uomo, padre, maschio, nonno, marito, zio / femmina, zia, moglie, donna, madre, nonna | identical |
| Polish | mężczyzna, chłopiec, ojciec, nastolatek, dziadek, mąż, syn, wujek / dziewczyna, kobieta, ciocia, córka, żona, nastolatka, matka, babcia | mężczyzna, chłopiec, ojciec, nastolatek, dziadek, mąż, syn, ... / dziewczyna, kobieta, ciocia, córka, żona, nastolatka, matka, ... | same order and forms (ends not compared) |

With English and French (above), five of W071's six men/women lists follow Project Implicit's files. Spanish is the only one that differs, in "femenina".

**Code releases pinned.** `raw/code-releases/*/SOURCE.txt` records the files used here from both repositories at a named commit, with SHA-256 and permalinks. The copies themselves were not brought into this repository (no licence); the same commits are cloned in `embeddings/external/Bias_in_Gendered_Languages` and `embeddings/external/GG_Disentangling`:

- shaoxia57/Bias_in_Gendered_Languages at commit 63927020 (2019-09-06, the latest): notebook, the three definitional-pairs files, README, adjective file. The repository has 10 commits, from 2019-02-07 (initial) to 2019-09-06; the data and notebook arrive in the 2019-08-31 commits.
- shivaomrani/GG_Disentangling at commit 725d8132 (2023-05-09, the latest): `main.ipynb`, README, `utils.py`. Six commits, the first on 2022-05-23.

Both notebooks already have "femenina" and "tio" in the earliest commit that contains them: Zhou et al.'s at 1597f9aa (2019-08-31, the commit that adds the notebook) and the 2022 paper's at c654236b (2022-05-23, its first commit). Neither repository's history shows the list in any other form.
