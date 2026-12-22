# Recheck report

Each passage was compared with the rendered PDF page (image) and with `pdftotext` output of that page. Page = PDF page number.

## Task 1: random sample (15 rows)

| # | coder | work_id | code | stated page | verdict | note |
|---|---|---|---|---|---|---|
| 1 | A | W028 | finding | 19 | PASS |  |
| 2 | A | W041 | finding | 4 | PASS |  |
| 3 | B | W115 | mention | 12 | PASS | Table cell fragment, matches. |
| 4 | A | W039 | mention | 5 | PASS |  |
| 5 | A | W134 | critique | 2 | PASS |  |
| 6 | A | W134 | mention | 4 | PASS |  |
| 7 | A | W076 | mention | 8 | PASS |  |
| 8 | A | W032 | mention | 8 | PASS |  |
| 9 | A | W115 | mention | 32 | PASS | Table row; all quoted cells are in this row, in order. |
| 10 | B | W008 | mention | 6 | PASS |  |
| 11 | B | W137 | mention | 10 | PASS |  |
| 12 | A | W121 | mention | 2 | PASS-spans-pages | Starts and has its citation on p. 2; "an evaluation metric ... Spanish and French." is on p. 3. |
| 13 | A | W060 | finding | 2 | PASS |  |
| 14 | A | W090 | finding | 4 | PASS |  |
| 15 | B | W141 | mention | 2 | PASS |  |

## Task 2: script-unmatched rows (38 rows)

| # | coder | work_id | code | stated page | verdict | note |
|---|---|---|---|---|---|---|
| 1 | A | W003 | critique | 1 | PASS |  |
| 2 | A | W005 | mention | 3 | PASS-spans-pages | Starts on p. 2 ("This word embedding work ... (Gonen et al., 2019; Williams"); the Zhou et al., 2019 marker is on stated p. 3. |
| 3 | A | W009 | mention | 2 | PASS-spans-pages | Starts and cites Zhou on p. 2; only "Raijmakers, 2020)." is on p. 3. |
| 4 | A | W019 | finding | 2 | PASS |  |
| 5 | A | W035 | mention | 1 | PASS |  |
| 6 | A | W042 | finding | 4 | PASS |  |
| 7 | A | W042 | mention | 5 | PASS |  |
| 8 | A | W043 | mention | 9 | PASS |  |
| 9 | A | W086 | critique | 4 | PASS-spans-pages | DOUBTFUL page: the passage starts on p. 3 with "Zhou et al." (last words of that page). Stated p. 4 holds "(2019)", i.e. only the year half of the citation marker, and all the remaining text. Counted as a pass because part of the marker is on p. 4; a reading that needs the whole marker there would make it a FAIL (wrong page). Wording is exact. |
| 10 | A | W093 | mention | 2 | PASS |  |
| 11 | A | W097 | mention | 301 | PASS |  |
| 12 | A | W100 | finding | 133 | PASS-spans-pages | Starts on p. 132 ("Having said that ... transcend societies"); the marker [269, 363] is on stated p. 133. |
| 13 | A | W106 | mention | 2 | PASS |  |
| 14 | A | W110 | mention | 2 | PASS |  |
| 15 | A | W115 | mention | 24 | PASS | Table row; all quoted cells are in this row, in order. |
| 16 | A | W115 | mention | 32 | PASS | Table row; all quoted cells are in this row, in order. |
| 17 | A | W115 | mention | 46 | PASS | Table row; all quoted cells are in this row, in order. |
| 18 | A | W118 | mention | 1 | PASS |  |
| 19 | A | W119 | finding | 2 | FAIL | Coder wrote: `the word vector " " (female nurse)` and `the word vector "‫( " ﺽ‬male nurse)`. PDF prints: `the word vector "ممرضة" (female nurse)` and `the word vector "ممرض" (male nurse)`. The first Arabic word is missing altogether (empty quotes); the second is reduced to its last letter, and the opening bracket and closing quote around it are out of order. All English words match. Passage also runs from p. 2 to p. 3 ("which ideally should be ..."). |
| 20 | A | W121 | mention | 2 | PASS-spans-pages | Starts and has its citation on p. 2; "an evaluation metric ... Spanish and French." is on p. 3. |
| 21 | B | W003 | mention | 1 | PASS |  |
| 22 | B | W005 | mention | 3 | PASS-spans-pages | Starts on p. 2 ("This word embedding work ... (Gonen et al., 2019; Williams"); the Zhou et al., 2019 marker is on stated p. 3. |
| 23 | B | W019 | finding | 2 | PASS |  |
| 24 | B | W035 | mention | 1 | PASS |  |
| 25 | B | W042 | finding | 4 | PASS |  |
| 26 | B | W042 | mention | 5 | PASS |  |
| 27 | B | W043 | mention | 9 | PASS |  |
| 28 | B | W060 | finding | 2 | PASS-spans-pages | Only the first word, "Embeddings", is on p. 1; the rest, with the Zhou et al. (2019) marker, is on stated p. 2. |
| 29 | B | W086 | critique | 3 | PASS-spans-pages | Stated p. 3 holds only the start, "Zhou et al."; everything from "(2019) and Gonen" on is on p. 4. |
| 30 | B | W093 | mention | 2 | PASS |  |
| 31 | B | W097 | mention | 301 | PASS |  |
| 32 | B | W100 | finding | 133 | PASS-spans-pages | Starts on p. 132 ("Having said that ... transcend societies"); the marker [269, 363] is on stated p. 133. |
| 33 | B | W101 | mention | 3 | PASS-spans-pages | Starts on p. 2 ("Few recent works have explored the is-"); the Zhou et al., 2019 marker is on stated p. 3. |
| 34 | B | W106 | mention | 2 | PASS |  |
| 35 | B | W110 | mention | 2 | PASS |  |
| 36 | B | W118 | mention | 1 | PASS |  |
| 37 | B | W119 | finding | 2 | FAIL | Coder wrote: `the word vector " " (female nurse)` and `the word vector "‫( " ﺽ‬male nurse)`. PDF prints: `the word vector "ممرضة" (female nurse)` and `the word vector "ممرض" (male nurse)`. The first Arabic word is missing altogether (empty quotes); the second is reduced to its last letter, and the opening bracket and closing quote around it are out of order. All English words match. Passage also runs from p. 2 to p. 3 ("which ideally should be ..."). |
| 38 | B | W121 | mention | 2 | PASS-spans-pages | Starts and has its citation on p. 2; "an evaluation metric ... Spanish and French." is on p. 3. |

## Totals

- Task 1: 0 FAIL, 14 PASS, 1 PASS-spans-pages (15 rows).
- Task 2: 2 FAIL, 25 PASS, 11 PASS-spans-pages (38 rows).

The two task 2 FAILs are the same W119 passage, recorded identically by both coders. One further row is doubtful on page number only: coder A, W086, p. 4.
