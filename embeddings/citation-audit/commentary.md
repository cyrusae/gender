No work was found that reports any of the eight about Zhou et al. specifically. The narrowing is mostly about crediting closer earlier work:

- Zero point: Blanton & Jaccard 2006 make nearly the same argument for the IAT, and Ethayarajh et al. 2019 show a related zero-point problem for WEAT.
- Shift identity: Bolukbasi et al. 2016 already state that equalising makes a pair-based bias measure zero "trivially from the definition". Zhou et al. do cite Gonen & Goldberg, which predates them.
- Orthogonal alignment: the invariance is standard (Artetxe et al. 2016, Conneau et al. 2018). The "must equal" wording needs an exactly orthogonal map.
- Candidate set: Kementchedjhieva et al. 2019 never mentions candidate vocabulary size, so it can't be cited for this. Czarnowska et al. 2019 and Ruder et al. 2018 are closer.

Possible errors in the draft that the agents flagged

- §3.5 says the paper does not give the number of cues. Zhou et al. §4.1 says "we use 7 common adjectives"; it just doesn't say which. The cues are also in a data file the README points to, so "only findable by checking the code" is too strong.
- §3.1 vs §4.2: §3.1 calls the zero point the midpoint of the attribute words, and §4.2 calls it the origin of the embedding space.
- "Never justified": Zhou et al. p. 5278 do remark that inanimate nouns "lie near the origin point" in their Figure 1.
- p = 0: the zero needs both the bound and the code's strict "greater than" comparison; §3.1 names only the bound.