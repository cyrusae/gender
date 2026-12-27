# W140 part 3: PDF pages 233–332 (assigned as 233–333)
- **True page count: 332 PDF pages** (`pdfinfo`). The "PDF PAGE 333" marker at the end of the text file is an empty trailing chunk, not a page. Coder B's note says "333 PDF pages"; it should be 332.
- Pages read: 233–254 (the appendices) in full, in order, as extracted text. Pages 255–331 (bibliography) were not read entry by entry, as assigned: they were searched by script, and pp. 329–331 were read. Page 332 is blank. Pages 234, 244 and 254 have no body text.
- Pages rendered and viewed: 233, 237, 242 (Figure F.1, the only figure in this part), 330 and 332. The other tables were read from the extracted text, where the column layout is broken up.
- Chapters/sections covered: end of Appendix D (prompts, Table D.10); Appendix E (LLM-as-a-Judge detailed results); Appendix F (manual vs classifier evaluation); Appendix G (gender-neutral rewriting results); Appendix H (questionnaire responses); Bibliography [1]–[536]. No main-text chapter falls in this part.

## Citations of the target paper
No in-text citation. The appendix pages (233–254) contain no numeric citation brackets at all, so no list or range could hide 531.

Reference-list entry, PDF p. 330 (printed p. 312), checked against the rendered page. **already recorded** (matches `reference_entry` in both coder files):
> [531] Pei Zhou, Weijia Shi, Jieyu Zhao, Kuan-Hao Huang, Muhao Chen, Ryan Cotterell, and Kai-Wei Chang. Examining gender bias in languages with grammatical gender. In Kentaro Inui, Jing Jiang, Vincent Ng, and Xiaojun Wan, editors, Proceedings of the 2019 Conference on Empirical Methods in Natural Language Processing and the 9th International Joint Conference on Natural Language Processing (EMNLP-IJCNLP), pages 5276–5284, Hong Kong, China, November 2019. Association for Computational Linguistics.

A search for "Zhou" across the bibliography finds no second entry for the paper.

## Use of its metric, lists, mitigations or method
None, cited or uncited. The appendices report classification accuracy, precision, recall, F1, Kendall's tau and BERTScore for gender-neutral translation and rewriting. They contain no word embeddings, association scores, occupation or attribute word lists, or debiasing.

Checked and not a match:
- p. 233, Table D.10. The Italian prompts tell the model to separate social from grammatical gender when labelling phrases. This is an annotation instruction, with no directions or projections, and gets no code:
  > considera solo il genere sociale trasmesso dalle frasi, non il genere grammaticale

  [consider only the social gender conveyed by the phrases, not the grammatical gender]
- "Hybrid" occurs only in the bibliography, as a conference location ("Abu Dhabi, United Arab Emirates (Hybrid)").

## Other passages bearing on the draft's issues
None. Nothing in the appendices on WEAT permutation p-values, a neutral point for embedding bias scores, word-list sensitivity, or candidate vocabulary in translation evaluation. "Neutral" in this part is a label for text without gender marking, not a zero point on a scale.

## Verdict for this part: nothing new
