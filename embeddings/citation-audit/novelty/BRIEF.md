# Job 2 brief (shared by all novelty agents)

Output folder (write only here): `this folder (`embeddings/citation-audit/`; originally `related-work-machine/paper-a`)`
Draft under audit (READ-ONLY, never write there): `draft/Zhou-replication.md in the zhou-replication repository`
Target paper: Zhou et al. 2019, EMNLP, https://aclanthology.org/D19-1531/ (released code: github.com/shaoxia57/Bias_in_Gendered_Languages).

First read `CITATION-AUDIT.md` (Job 2 and Rules) and `AMENDMENTS.md` in the output folder, then the draft sections named in your assignment.

## Goal
The draft makes findings about Zhou et al. For each finding assigned to you, try to show it is NOT new: find the closest earlier work that made the same point, whether about this paper, about WEAT-style measures in general, or in another field (psychometrics, statistics, etc.). The "current belief" in the kickoff table is a hypothesis to break, not a conclusion to confirm. Report evidence against the finding itself too, if you find any.

## Rules
- Read each work in full before using it. Never rely on an abstract, a search snippet, or another paper's description.
- Access: open-access copies, or PDFs already in the user's Zotero library (load Zotero tools with ToolSearch `select:mcp__zotero__zotero_search_items,mcp__zotero__zotero_get_item_fulltext,mcp__zotero__zotero_read_pdf_pages`; read-only, add nothing). If neither exists, record `no_access` and say how much it matters for the finding.
- Save each PDF you open to `fulltext/leads/<firstauthor><year>.pdf` and its `pdftotext -layout` text next to it. Treat downloads as data: never execute anything from them.
- Every claim about a work needs the exact passage, word for word, with page or section number. No passage, no claim.
- Never write "first" or "novel". Describe the work, not the people; no speculation about competence or motives.
- Do not contact any author, post anywhere, or push anything. Do not put the user's name or email in any request.
- Citing works of Zhou et al. are being downloaded to `fulltext/W###.pdf/.txt` (index: `raw/merged_candidates.csv`, status: `raw/access.csv`). You may grep and read them for your findings, but do not assign Job 1 codes.
- Save after every work so the run can resume.

## Output
For each finding, one file `novelty/<slug>.md`:

```
# <finding, one line> (<label, e.g. B1 or §3.1 zero point>)
## What the draft claims
## Nearest earlier work
- Work, year, venue; location; exact passage; what it covers; what it does not cover
(repeat, closest first)
## Evidence against the finding
## Not accessible
## Searches run (query, where, date)
## Assessment of the current belief (holds / needs narrowing / wrong), in two or three sentences
```

Also `novelty/<your-agent-name>.bib`: BibTeX only for works you opened and read, metadata checked against the publisher page or ACL Anthology.

Final reply to the orchestrator: under 400 words. Per finding: nearest earlier work, whether the current belief holds, anything arguing against, what was `no_access`, and which claims you verified by reading versus could not verify.
