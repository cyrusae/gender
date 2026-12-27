# W100 part 2: PDF pages 112–216
- Pages read: 112–173 and 205–215, all, in order. Pages 174–204 are the bibliography, checked for the target paper's entry and the entries behind the word lists only. The PDF has 215 pages; "page 216" in the text file is an empty marker after the last page.
- Pages 163, 207 and 210–215 were also rendered and viewed (Figure 7.4, appendix Figures 2–13; the appendix figures at low resolution). Other figures were read from captions and extracted text only.
- Chapters/sections covered: Ch. 5 DramatVis Personae, from the rest of 5.3.4 to the end; Ch. 6 cascaded fairness interventions (tabular data); Ch. 7 Future Work, including 7.3 WorDebias; Ch. 8 Conclusion; Bibliography; Appendix .1.1–.1.6.
- Reference entry [363] confirmed on PDF p. 204; it matches both coders' `reference_entry`.

## Citations of the target paper
1. PDF pp. 132–133, §5.7 Discussion, Limitations, and Future Work, paragraph "Limitations of the Underlying AI". `already recorded` (coders A and B, both `finding`, depends = no).
   > Having said that, we know that social biases based on gender, race, etc, transcend societies and languages [269, 363].

No other citation in this part. Checked by script as well: 363 occurs only here and in the reference list, and no citation range was found that could hide it.

## Use of its metric, lists, mitigations or method
None. No MWEAT, WEAT, Shift / Hybrid / De-Align, or grammatical/semantic two-direction method in the text or in the figures viewed.

### Appendix word lists compared with the target paper's (PDF pp. 207–209, .1.4–.1.5)
All the thesis's lists are English and are attributed to other work: "These words are derived from existing literature [85, 121, 190]." (p. 207; group words) and "derived from existing literature [48, 121]" (p. 208; neutral words). None is attributed to [363].

Male (Gender) [121], p. 207:
> he, son, his, him, father, man, boy, himself, male, brother, sons, fathers, men, boys, males, brothers, uncle, uncles, nephew, nephews

Female (Gender) [121], p. 207:
> she, daughter, hers, her, mother, woman, girl, herself, female, sister, daughters, mothers, women, girls, sisters, aunt, aunts, niece, nieces

| Target paper, male (ES) | Thesis has the English equivalent? | Target paper, female (ES) | Thesis has the English equivalent? |
|---|---|---|---|
| hombre | yes (man) | mujer | yes (woman) |
| niño | yes (boy) | niña | yes (girl) |
| padre | yes (father) | madre | yes (mother) |
| hijo | yes (son) | hija | yes (daughter) |
| tio | yes (uncle) | tía | yes (aunt) |
| masculino | no (*male*, not *masculine*) | femenina | no (*female*, not *feminine*) |
| abuelo | no | abuela | no |
| esposo | no | esposa | no |

- **Not a match.** The overlap is five common kinship and person pairs. *Grandfather/grandmother* and *husband/wife* are absent. The thesis has pronouns, plurals, *brother/sister* and *nephew/niece*, which the Spanish lists do not. (*masculino/femenina* could also be glossed *male/female*; that would make six pairs and not change the reading.)
- The age, religion, race and economic group lists have no counterpart in the target paper.
- Neutral words, "Profession" (44 words, p. 208): not a match for the target paper's occupation list. Compared by script with the English glosses of the 58 Spanish pairs (`results/attrfix_femenino/zhou_sec43_44/per_occupation.csv`), 14 of the 44 coincide: architect, author, chemist, dancer, judge, lawyer, librarian, mechanic, musician, nurse, physician, professor, psychologist, scientist. These are common occupation words, and the thesis gives no masculine/feminine pairs.
- Neutral words for personality traits, appearance and extremism: of the target paper's seven cue words, only *reliable* appears (personality traits, p. 209); no sign of a link.

### Checked and not a match: WorDebias (PDF pp. 162–165, §7.3)
This is the closest passage in this part to a bias metric and mitigation, and it does not cite the target paper.
- Metric: "the relative norm difference metric [122]" (p. 162), where [122] is the Garg et al. word-embedding paper. No absolute-value step and no comparison of paired gender forms.
- Mitigation (p. 163):
  > In other words, the word's representation in high dimensional space is changed such that it is equidistant from either subgroups.

  This resembles Shift only in aiming at a neutral position. It moves single English words that a user or classifier flags as biased; it does not make the two forms of a pair symmetric about an anchor along a semantic gender direction.
- It uses an SVM hyperplane, but to separate "legit and biased associations" (p. 164), not grammatical gender classes.
- Figure 7.4 (p. 163, viewed) shows a different English gender list: woman, girl, she, mother, daughter, gal, female, her, herself, mary / man, boy, he, father, son, guy, male, his, himself, john. Not the target paper's attribute list.

A similar cosine-distance score between mean word vectors is used in DramatVis Personae to suggest pairs of characters (pp. 126–127, §5.6.2). It is attributed to [121, 125] and is not MWEAT.

## Other passages bearing on the draft's issues
None of these cites the target paper, and none gets a code.

1. PDF p. 206, Appendix .1.4 Group Words (nearest: B8 and §3.3, word-list sensitivity; repeats the wording of §4.7, recorded in part 1). [355] is a paper on the robustness of gender bias assessment to the choice of base pairs:
   > They play a critical role in computation of bias scores [355]. Hence, if the user chooses to add a new bias type (axis), they should choose the words carefully to get an accurate picture.
2. PDF p. 163, §7.3.1 (nearest: §3.1 zero point; zero is taken as neutral with no test of where zero lies):
   > A word whose x-coordinate is 0 reflects it's completely neutral.
3. PDF p. 208, Appendix .1.5 (nearest: §3.1 zero point; words expected to be neutral are listed):
   > To quickly audit a given embedding for different biases, WordBias provides a set of words which should ideally be neutral for most kinds of biases like gender, race, etc.
4. PDF p. 165, §7.3.2 (context only; the thesis plans to extend its own tool to French, with no mention of grammatical gender or of the target paper):
   > Currently, we are experimenting with other embedding models like FastText and other languages like French and Hindi.

Nothing in this part on WEAT permutation p-values or on candidate vocabulary in translation evaluation.

## Verdict for this part: nothing new
