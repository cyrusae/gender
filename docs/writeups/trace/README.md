# Number tracing

`uv run gbleed trace` re-reads the numbers in the write-ups from the result files and says which
ones disagree. `uv run gbleed trace supplement` (or `draft`, or `facts` for
the rewrite's fact sheet) checks one document. It exits with an
error if anything needs attention, and writes every check to `report.csv`.

| File | What it is |
|---|---|
| `numbers.toml` | The list: each sentence or table row, with blanks for its numbers, and where each comes from |
| `report.csv` | The latest run, one line per number (generated) |
| `claims-2026-12-22.csv` | The dossier's 428 checked claims, copied from `gender-dig/base/`; the starting point for stage 2 |

**Reading the results**

- `match`: the paper agrees with the file, to the precision printed.
- `MISMATCH`: they differ. Either the paper or the list may be wrong, so check both.
- `QUOTE NOT FOUND` / `QUOTE REPEATED`: the sentence was edited, or isn't unique. Update its quote.
- `NOT CHECKED`: the file or the place in it is missing. Never counted as a match.
- `UNTRACED`: a number nobody has listed. Reported only for documents marked `complete`.

**Limits**

- It checks numbers, not wording. A right number in an overstated sentence passes.
- It can't tell that a number was traced to the wrong file. A second reader should sample the list.
- It checks against the saved results, not that those results were computed correctly.
- Phase 4 devices in the supplement aren't checked: the summary files don't record them.
