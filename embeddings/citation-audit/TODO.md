# To do (Cyrus)

Added 2026-12-21, at your request.

## Stress-test Omrani Sabbaghi & Caliskan (2022) on the Spanish attribute list, in the replication

**What to test.** Whether their Spanish gender-science (GenS) WEAT result survives a corrected attribute list. They report a reversed association for Spanish (men with humanities, women with science) that becomes neutral (d ≈ 0) after grammatical gender is disentangled (their §6.1 and Table 2; arXiv v1 p. 14 for the list).

**Why.** Their Spanish men/women list is the same 16 items, in the same order, as Zhou et al.'s notebook (cell 215), including:
- *tio* without the accent (your B8), which comes from Project Implicit's Spanish stimuli;
- *femenina* against *masculino* (your B20), which is in Zhou et al.'s list and theirs but not in any Project Implicit Spanish file found (all have *Femenino*).

Their French list keeps Project Implicit's form (*féminin*), so the Spanish list appears to have come through Zhou et al. or a shared intermediate. That route is an inference, not something their paper states.

**Suggested variants** (mirroring what you did for MWEAT): *tío* for *tio*; *femenino* for *femenina*; both; and the pair dropped. Report their GenS effect size before and after disentangling under each.

**Related, from your own review.** You found separate problems in their noun lists (used for the grammatical-gender direction). Those lists are their own, not Zhou et al.'s (22–49% overlap), so that is a second, independent thing to stress-test.

**Where the evidence is.** `raw/project-implicit/README.md` (sources, URLs, dates, overlap table); `citing-works.csv` row W071; their code at github.com/shivaomrani/GG_Disentangling.

**Not done.** I did not run their code, so whether the list changes their result is unknown.

**Done 2026-12-22 (main gender agent):** `results/gg_attrfix_es/README.md`. No conclusion changes: GG-WEAT stays significant after erasure under every list (lowest with *femenino*); GenS is non-significant before and near 0 after under every list. The noun-list stress test is still open.
