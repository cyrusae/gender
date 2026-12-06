# gpt-oss-120b replication protocol

Frozen on 2026-11-28, after the Luna and Qwen results and before collecting any replication
outputs. This is a separate model replication of the completed Writer and Character experiments.
The aim is to see which effects recur at a different model's baseline pronoun distribution.

## Generation

Use the original 191 nouns, frozen prompt builders and stimuli, both Writer and Consider frames,
and the final `free_noted` name instruction. Match the original stopping point with fixed draw
counts. Arm lengths or effect sizes observed during the replication do not change those counts.

| Experiment | Arms per noun across the two frames | Draws per noun and arm | Requests |
|---|---:|---|---:|
| Q1 Writer | 30 | 10 each | 57,300 |
| Q2 Character | 160 | 10 for plain a/an in each frame, 2 for every other arm | 64,176 |
| **Total** | | | **121,476** |

Q1 includes the German and Spanish article and bare-word arms, the English-word and plain-persona
controls, and Finnish, Japanese, and Turkish. Q2 uses 80 phrases per frame, including the six
planned nonce adjectives. *Frindle* was added to the original generation at a friend's request and
excluded from the primary analyses. Omit it from this replication's generation as well.

Send `openai/gpt-oss-120b` through OpenRouter Batch, with only DeepInfra allowed and provider
fallbacks disabled. The runner checks that the provider's only published batch route for this model
is bf16 and that it lists the requested settings. Fix reasoning to medium, the default used for
the v9 pilot. Use temperature 1.0, top-p 1.0, a 16,384-token cap covering reasoning and answer, and
the original seed schedule with replication seed 0. Saving the request seeds records what was
requested. Exact replay depends on provider behavior. OpenRouter lists reasoning as mandatory
for this model, with low, medium, and high effort. A low-versus-medium run would measure effort
within reasoning mode. The PI chose to retain the single medium run on 2026-11-28. For a
three-model comparison in reasoning mode, use Luna medium, Qwen thinking-on with its original
sampling settings, and gpt-oss medium. The original Q4 on/off contrast and Qwen sampling control
have no counterpart in this run. Casey/Riley (Q3) was deferred in the original study.
[OpenRouter model catalog](https://openrouter.ai/api/v1/models) ·
[OpenRouter Batch quickstart](https://openrouter.ai/docs/batch-quickstart) ·
[Published batch route and rates](https://openrouter.ai/api/v1/models/openai/gpt-oss-120b:batch/endpoints)

## Analyses

Use the original validity gates and pronoun coder. Report the full distribution, the valid
she/he denominator, and the coverage by arm. Primary pronoun estimates use she / (she + he)
among valid responses. The replication estimates have their own output table and the original
four-cell estimates retain their original scope.

- **Q1** estimates the feminine-minus-masculine difference in the foreign-versus-English
  shift using the reported noun-clustered model, pooling frames within noun and language as
  before. Use the original five gender-marked languages, with the neuter mean shift reported
  separately. Include the 2,000 within-language shuffles, frame and language estimates, matched
  German and Spanish article contrasts, English-word versus plain persona, and the genderless
  noun-baseline check. Run the saved noun-random-intercept logistic fit as a sensitivity analysis.
- **Q2** estimates each modifier's shift against its article-matched plain baseline and the
  prespecified antonym pairs. Use separate Holm families for the 70 modifier tests and 15 pairs.
  Report the six-wug composite, the miryal–sputul pair, and frame-specific pointwise estimates.
- **Q5** estimates Writer minus Consider in each experiment, using the Q1 foreign-word arms
  (including article forms) and the 80 Q2 phrases. Report point estimates in percentage points
  and retain the original 5-point threshold of interest.

See the [original preregistration](prereg_v1.md) for the original design and amendments.

## Run

From the repository root, using the study's Python environment and the existing OpenRouter
key lookup (`OPENROUTER_API_KEY` or `~/.config/openrouter/gender-key`). The first command only
builds local files. The next two submit paid requests.

```sh
.venv/bin/python character/scripts/run_gptoss_replication.py prepare
.venv/bin/python character/scripts/run_gptoss_replication.py run --shards 1
.venv/bin/python character/scripts/run_gptoss_replication.py run
.venv/bin/python character/scripts/analyze_gptoss_replication.py
```

The first paid batch has 80 planned draws across both experiments and frames. It checks the
provider, response format, and result retrieval. It counts toward the 121,476 draws. The full
command resumes from receipts and continues with the remaining shards. It sends up to four
shards at a time by default. Use `--concurrent 1` to reduce simultaneous admissions. At the
published rates and using v7 and v9 pilot token averages, inference is estimated at **$11.32**
before any request retries. Actual spend depends on output lengths, including reasoning. The
provider may check affordability using the token cap at admission, about **$4.47** per
2,000-request shard at these rates. [OpenRouter Batch pricing and limits](https://openrouter.ai/docs/guides/features/batch-api)

The runner joins paginated results by request ID. Missing or API-failed slots from a returned
batch get one retry with the same settings and seed. Keep successful API responses even if
they are truncated, empty, or fail the coder. Slots still missing after the retry enter the
audit as errors. A batch-level validation failure with no result artifact stops the run for
inspection. If a submission's receipt is interrupted, inspect the OpenRouter Batch logs and
use `adopt SHARD BATCH_ID` to resume an accepted batch. `status` shows locally recorded progress.

Generation artifacts go to `character/results/gptoss_replication_v1/`. Keep the manifest, batch
receipts, and the raw JSONL outputs with the study's data archive. The analysis writes
`replication.csv`, `q2_by_frame.csv`, `q1_logistic.csv`, and `arm_counts.csv` under `analysis/`.
The frozen coder uses the same SSA names data and WordNet setup as the original study.

## Execution record

Collection finished on 2026-11-29 with all 57,300 Writer and 64,176 Character responses.
Two individual requests succeeded on retry. OpenRouter reported **$10.87** in settled charges.
An admission request initially returned HTTP 402 while earlier batches were active. Submissions
resumed after those batches settled. The later $12 projection alert, $20 exposure limit, and
two-hour inactivity limit remained untriggered.

The initial export wrote a literal Unicode line separator in 16 JSONL records. Re-exporting with
JSON Unicode escapes preserved the decoded responses and let the frozen coder read each row.
The original manifest and prior raw-file hashes are retained alongside the final collection.

## Exploratory content scoring

The local Glasgow scores and summary are under `analysis/`. The Kaggle package is staged in
`character/results/gptoss_replication_v1/kaggle/`, with a new private dataset and a separate
two-T4 kernel. The dataset contains generated answers, join keys, the frozen coder's pronoun
labels, and the exact anchor lists recovered from the original Kaggle dataset. The five
transformer scorers run in fp32 using the original inputs and masking logic. This preserves an
implementation detail of the Luna and Qwen content runs. Glasgow masks modifier words in the
Character experiment. The transformer scorer leaves them in.

From the repo root, use these commands to rebuild the local package.

```sh
run=character/results/gptoss_replication_v1
.venv/bin/python character/scripts/kaggle_prep.py "$run/kaggle" \
  --replication-dir "$run" --anchors "$run/kaggle/original-anchors/anchors.json"
```

Once the authorized Kaggle run returns, save its output locally and analyze it with the same
exploratory contrasts. The importer checks the expected chunks and row counts for each scorer.

```sh
.venv/bin/python character/scripts/content_analysis.py bge-m3 \
  --replication-dir "$run" --kaggle-output "$run/kaggle/output"
```

### Kaggle execution record

Version 1 completed on 2026-11-30 on two T4 GPUs in fp32. The kernel saved all 95
chunks. Local import verified finite scores from each embedder for all 120,579 valid
paragraphs. Kaggle reported 6.47 hours of GPU quota used after the run. The downloaded
chunks are under `kaggle/output/` and the five summaries are in
`analysis/content_transformers.txt`. [Private Kaggle run](https://www.kaggle.com/code/cyruseosphoros/gbleed-gptoss-content)

The pooled Q1 content estimate was positive for all five embedders. The 95% intervals
excluded zero for E5 and EmbeddingGemma. Across the 70 Q2 modifiers, pronoun shifts and
transformer content shifts had correlations of +0.49 to +0.81. The Q2 content estimates
include the modifier words retained by the original transformer masking code.
