# Plan: a script that traces every number in the base-model paper

**Status: stage 1 built (PI go, 2026-12-28); stages 2 and 3 not started.** How to use it:
`docs/writeups/trace/README.md`. Two changes from the plan: the list is `numbers.toml`, not a CSV,
and section 3.11 itself has no numbers, so stage 1 covers the results sentences behind its claims.

## What it is for

Hand checks of the drafts have repeatedly found wrong numbers. This script re-reads each number
from its result file and fails if the paper says something else, so the check can be rerun after
every edit instead of repeated by hand.

It checks numbers only. It can't tell whether the sentence around a number is fair. That matters
here: in the 2026-12-22 dossier, most of the 71 mismatches were correct numbers in wording the
result contradicts, or stale counts. Those stay a reading job, from `gender-dig/base/problems.md`.

## How it would work

1. **A list beside the paper** (`docs/writeups/trace/numbers.csv`), one row per number: a short
   quote from the paper containing it, the result file, where in the file to look, and any
   arithmetic (a percentage, a count of layers). The prose itself gets no markers, so the PI can
   edit freely.
2. **`gbleed trace DRAFT.md`** looks each one up and compares it at the precision the paper prints.
   Output: a short summary, with the full table written to a file.
3. **Four outcomes per number:** match; mismatch (shows both values); quote not found (the sentence
   was edited, so the row needs re-pointing); untraced (a number in the paper with no row).
4. **Numbers that aren't results** (dates, citation years, section numbers, "8B") are skipped by
   written rules. The skipped list is printed, so nothing is dropped silently.

It exits with an error on any mismatch or untraced result. Tests include a planted wrong number,
to show the script can fail.

## What already exists

`gender-dig/base/claims.csv` has 428 checked claims with file and location. It is a head start, not
a finished list: 269 rows point at a single file, 158 at several files or a pattern such as
`<model>`, and the locations are written for people, so each has to be turned into an exact lookup.
The main draft and the paper-style draft each contain a little over 900 number-like strings,
including dates and model names.

## Stages

1. **Script, tests, and the numbers behind the claims table** (main draft section 3.11) and
   `supplement-table.md`. These are needed whichever result leads. Stop and show the PI.
2. **The new manuscript.** The PI is rewriting the paper from scratch in paper style (2026-12-28), so
   the rest of the old drafts won't be traced. The lookups in `numbers.toml` carry over; only the
   quotes change.
3. **A second reader:** a fresh agent picks 30 rows at random and checks that the file and location
   really are the right source. The script can't catch a number traced to the wrong file.

## Rules

- Result files are read, never changed. A mismatch is reported; the PI decides what the text says.
- A number whose file is on the external drive is reported as "not checked" if the drive is
  unplugged, never as a match.
- If a number can't be found in any result file, it is listed as untraceable rather than given a
  plausible source.

## Decisions for the PI

1. **Go for stage 1?** Recommended. It costs no compute and runs on this Mac.
2. **Copy `claims.csv` into this repo?** Recommended: `gender-dig` isn't under version control and
   the script would depend on it. This repo is public, so the copy would be too.
3. **Papers A–C later?** The same script could serve them. Suggest deciding after stage 1.
