# Retrieval notes (second pass, 2026-12-21)

One line per work. Covers the 34 works left unresolved by the first pass, plus W057. Zotero was searched (read-only) for every work that ended as `no_access`; none was held.

## Retrieved

- W002: published version (CEUR-WS Vol-3670, paper 97). Metadata fix: authors are Michele Dusi, Alfonso Emilio Gerevini, Luca Putelli, Ivan Serina (candidates file has none); year 2024. Same group as W066.
- W010: published version (CEUR-WS Vol-2624, SwissText/KONVENS 2020), not the ARBOR repository copy.
- W012: workshop version (BIAS 2020 @ ECML-PKDD, 15 pp), from the organisers' shared file linked on the workshop programme page. Same four authors as W041 and overlapping content; W041 looks like the journal follow-up. Separate works, both cite Zhou, but expect near-identical citing passages.
- W027: published version (IJCAI 2020 proceedings).
- W041: published version (SIGKDD Explorations 23(1), kdd.org copy). See W012.
- W044: published version (NeurIPS 2021 Datasets and Benchmarks, round 1). OpenReview copy was behind a bot challenge.
- W046: published version (Dialogue 2021). The DOI resolves to a dead www.dialog-21.ru URL; the same path on dialogue-conf.org works.
- W052: open-access PhD dissertation (UMass Amherst, 258 pp), via the repository API because the web download link serves a login shell.
- W053: open-access master's thesis (CC BY-NC-ND). Metadata fix: the repository is UOC (Universitat Oberta de Catalunya, handle 10609/133647), not Repositori UJI. Translation-studies thesis, off-topic for NLP; check whether the citation is substantive.
- W057: REPLACED. W056 and W057 are two versions of one arXiv record (2207.06591): W057's title is v1 (July 2022, 19 pp, 7 authors), W056's title is v3 (March 2023, 24 pp, 12 authors, retitled). W057 now holds v1; W056 holds the latest version. Treat as a version pair, not two independent citing works.
- W066: published version (CEUR-WS Vol-3287, NL4AI 2022, paper 16).
- W074: author-hosted research statement (Muhao Chen, USC), Wayback Machine capture of 2022-12-06, 9 pp, title "Robust, Generalizable and Minimally Supervised Knowledge Acquisition". DUPLICATE of W075, see there.
- W075: same document as W074, capture of 2022-08-19, 8 pp, title "... Knowledge Acquisition from Human Language". CONFIRMED DUPLICATE: W074 and W075 are successive revisions of one file (muhao_research_statement_2022.pdf on the author's homepage; a third revision in Oct 2022 was titled "... from Natural Language Text"). Not a thesis: a research statement, unpublished and not peer reviewed. Zhou et al. appears in the reference list of every revision (Muhao Chen is a co-author of Zhou et al., so this is a self-citation). The live homepage now links a 2025 statement that does not cite Zhou.
- W076: institution-hosted survey report (CFILT, IIT Bombay, June 2022), not peer reviewed.
- W091: author-hosted unpublished PhD thesis proposal (Charles University, 2023).
- W094: published version, from a Wayback Machine capture (2025-05-03) of the publisher's own URL because jissr.net returned 502 throughout. Metadata fix: authors are Ge Zhang and Dong Zhou (candidates file has none).
- W114: published version (REIS 187). The file is bilingual: Spanish on pp. 1-18, the journal's English translation on pp. 19-36. Code one language only or citations will be double counted.
- W119: published version (PLOS ONE printable PDF).
- W121: published version (STIL 2025, SBC OpenLib), in English.
- W137: author-hosted manuscript in LNCS format (TSD 2026), from the second author's homepage; the Springer version is paywalled. Page numbers will not match the published chapter (pp. 176-187).
- W144: form `html`. This is the user's own Zenodo software deposit (code and results for the Zhou et al. reproduction, v0.2.0), not a paper. Only the record description was saved (212 words); the code archive was not downloaded. Suggest excluding it from the audit as a self-citation by the audited project.
- W145: published version, Spanish original (16 pp). The journal also publishes a full English version (galley 6293/6659, 15 pp), not saved.

## No access

- W001: could not be located anywhere. Same title as Wang et al. (ACL 2020) but different authors (Banerjee, Ereyi, Castro): apparently a student reproduction report testing Double-Hard Debias on Spanish embeddings, indexed only by Semantic Scholar with no source URL. Do not confuse with arXiv 2104.06973 (a different reproduction, by Aekula et al.). Relevant in topic (Spanish embeddings), but unpublished.
- W004: could not be located. Lin and Frank 2019, indexed only by Semantic Scholar with no venue or source URL; likely an unpublished manuscript or class report from Yale. Topic (gender subspaces in BERT and XLM) is close to Zhou et al.
- W014: IMPORTANT, WORTH FINDING A COPY. Basta, Costa-jussà and Casas, Neural Computing and Applications 33 (2021): journal extension of their 2019 GeBNLP paper, directly on gender bias in embeddings. Paywalled at Springer; the UPCommons deposit is restricted. The open precursor (arXiv 1904.08783) predates Zhou et al. and cannot stand in for it.
- W037: the article is open access (CC BY) at ACM, but dl.acm.org refuses automated requests. A manual browser download of https://dl.acm.org/doi/pdf/10.1145/3442442.3452325 should work.
- W047: WiNLP 2021 non-archival abstract (Kirtane and Anand). Only the one-page poster is public (assets.underline.io, lecture 39671); it does not mention Zhou et al., so it was not saved. An author upload exists on Academia.edu behind login. The later arXiv 2205.05901 is a different paper.
- W049: IEEE ISTAS 2021, paywalled, no preprint found.
- W061: an anonymous submission on OpenReview (PDF id 16453cf3...), open to people but behind a browser-verification challenge for scripts. A manual browser download should work. Metadata is wrong: the author list in the candidates file ("Neural Network; Zhuosheng Zhang; ...") is a scraping artefact; the true authors are unknown.
- W062: Springer/Asser Press book chapter (Law and Artificial Intelligence, ch. 6), paywalled. The first author has uploaded the full text to ResearchGate (publication 361783049), which a person can download; a third-party copy on diversityatlas.io was not used because its rights status is unclear. Same author group as W012 and W041.
- W082: IEEE ICNLP 2022, paywalled, no preprint found. Semantic Scholar lists the venue as "ICON", which is wrong.
- W092: IEEE ICEACE 2023, paywalled, no preprint found.
- W104: Springer journal article (Int. J. Data Science and Analytics), paywalled, no preprint found.
- W124: Springer proceedings chapter (PCCDA 2024), paywalled, no preprint found.
- W125: WORTH FINDING A COPY. IEEE WI-IAT 2025, paywalled, no preprint or repository copy found. Evaluates post-processing debiasing on Spanish embeddings, including grammatical-gender disentanglement, so it very likely engages with Zhou et al. substantively.

## Access problems seen

- Sites refusing automated requests (not worked around): dl.acm.org, openreview.net, researchoutput.csu.edu.au, dblp.org, researchgate.net, academia.edu, semanticscholar.org pages, papers.ssrn.com.
- The Semantic Scholar API began returning 429 part-way through; the CORE and OpenAIRE APIs returned nothing usable.
- The OpenAlex key worked for all requests.
