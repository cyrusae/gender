# Exploratory S7 for Spanish and French (2026-11-28)

Rule from the Italian arm (docs/persons-it-prereg.md): drop strict epicenes whose concept Glasgow rates
≤ 2.5 or ≥ 5.5 (`data/s7_glasgow_conflict_{es,fr}_exploratory.csv`; ES *mariscal, hada*; FR *pilote,
ingénieur, brute, troll, sirène, titan, rabbin, bandit, jockey*), rerun every anchor-based analysis
(`ANCHORS_S7=1`, outputs `*_s7`). Exploratory: the frozen lists and primary results are unchanged.

No primary (native-attribute, main-check) verdict of the persons zero point, common-gender check or
stereotype probe changes. Flips, all intervals moving across 0 by a few thousandths:
- ES MWEAT-0, English attributes: occupations −0.051 [−0.105, 0.002] → −0.057 [−0.111, −0.005] and Zhou
  list −0.054 [−0.112, 0.001] → −0.060 [−0.116, −0.005], inconclusive → feminine further (secondary
  yardstick). ES no-flagged-nouns D: not distinguishable → occupation-specific (subset below floor).
- ~~FR crime lean L (native, main): 0.030 [−0.004, 0.068] → 0.037 [0.001, 0.079], inconclusive →
  male-leaning (primary measure of the crime probe).~~ **Corrected 2026-12-22: not an S7 effect.** The
  baseline 0.030 is the frozen published-list (Zhou) result in `crime_probe_fr/`; with the corrected French
  list and no S7 the lean is already 0.037 [0.001, 0.079], male-leaning (`attrfix_sensitivity/crime_probe_fr/`,
  deviation D1), and S7 gives 0.037 [0.001, 0.079]. S7 changes nothing here; the flip is the list correction.
- ES crime L_inanimate (English, no sex-coded): point unchanged (0.041), lower bound −0.0001 → 0.001;
  the bootstrap draws shift with the anchor count, so this is resampling noise, not the anchors.
- FR MWEAT-0 no-flagged persons: inconclusive → feminine further (subset below floor).
