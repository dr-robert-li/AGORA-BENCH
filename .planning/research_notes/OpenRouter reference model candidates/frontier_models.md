# Frontier reference model candidates on OpenRouter (catalogue read 2026-12-13)

Method notes that apply to every section:

- The OpenRouter catalogue `https://openrouter.ai/api/v1/models` was fetched without a key on 2026-12-13. HTTP 200, 928,255 bytes, 466 models, parsed completely (not truncated). Per-provider endpoint listings (`/api/v1/models/<id>/endpoints`) were fetched the same day for six candidates.
- "Release date" below is the catalogue `created` timestamp converted on a UTC+10 machine, so it can read one day later than the lab's announcement date (for example Claude Fable 5.2 shows 2026-11-10; the lab release was 2026-11-09).
- The catalogue now carries extra fields beyond those named in the brief: `reasoning` (`mandatory`, `default_enabled`, `default_effort`, `supported_efforts`), `benchmarks.artificial_analysis.intelligence_index`, `expiration_date`, `is_open_weight`, `default_parameters`. These were used directly.
- Catalogue `description` fields are truncated with "..." in the JSON, so full model-page text was not read.
- No API call was made to any model. Everything about runtime behaviour comes from catalogue metadata and documentation, not from a test request.
- Prices are USD per million tokens, catalogue headline (cheapest/top provider) unless stated.

## Which models on OpenRouter are the current flagship or strongest-reasoning models from each major lab?

### Takeaway
Each major lab has a late-2026 flagship on OpenRouter; the top tier by independent index is Anthropic `anthropic/claude-fable-5.2`, OpenAI `openai/gpt-6.3-astra` and Google `google/gemini-4-neon` / `google/gemini-4-carbon`, with every other lab at least 12 index points behind. All flagships list `reasoning`, `include_reasoning` and `max_tokens`; `seed` and `temperature` support varies and is missing exactly on the two strongest models (Fable 5.2: neither; GPT-6.3 Astra: seed only).

### Cited Findings

All rows: [OpenRouter catalogue, read 2026-12-13](https://openrouter.ai/api/v1/models). AA = Artificial Analysis Intelligence Index value embedded in the catalogue record. "Params" shows which of `reasoning` / `include_reasoning` / `seed` / `temperature` / `max_tokens` appear in `supported_parameters` (Y or -, in that order).

| Lab | OpenRouter id | Created | Context | Max output | In $/M | Out $/M | Params R/I/S/T/M | AA | Notes |
|---|---|---|---|---|---|---|---|---|---|
| Anthropic | `anthropic/claude-fable-5.2` | 2026-11-10 | 1,000,000 | 128,000 | 8.00 | 40.00 | Y/Y/-/-/Y | 65 | Flagship. `:batch` variant at 4/20 |
| Anthropic | `anthropic/claude-mythos-5.2` | 2026-11-09 | 1,000,000 | 128,000 | 8.00 | 40.00 | Y/Y/-/-/Y | n/a | Same model as Fable 5.2, for verified organisations only |
| Anthropic | `anthropic/claude-opus-5.5` | 2026-09-23 | 1,000,000 | 128,000 | 4.00 | 20.00 | Y/Y/-/-/Y | 59 | Second tier |
| Anthropic | `anthropic/claude-sonnet-5.5` | 2026-09-29 | 1,000,000 | 128,000 | 2.00 | 10.00 | Y/Y/-/-/Y | 55 | |
| OpenAI | `openai/gpt-6.3-astra` | 2026-12-11 | 1,050,000 | 128,000 | 8.00 | 40.00 | Y/Y/Y/-/Y | 64 | Flagship, two days old at time of reading. Price doubles to 16/60 above 272,000 prompt tokens |
| OpenAI | `openai/gpt-6.2-astra` | 2026-11-18 | 1,050,000 | 128,000 | 8.00 | 40.00 | Y/Y/Y/-/Y | 62 | Previous flagship |
| OpenAI | `openai/gpt-6.2-astra-pro` | 2026-11-18 | 1,050,000 | 128,000 | 8.00 | 40.00 | Y/Y/Y/-/Y | n/a | Same model with `reasoning.mode` = `pro`; description warns pro mode spends far more tokens |
| OpenAI | `openai/gpt-6.2-sol` | 2026-11-18 | 1,050,000 | 128,000 | 2.00 | 10.00 | Y/Y/Y/-/Y | 57 | Mid tier |
| Google | `google/gemini-4-neon` | 2026-11-18 | 1,048,576 | 943,718 (65,536 on the default AI Studio endpoint) | 3.00 | 15.00 | Y/Y/Y/Y/Y | 62 | Described as "fast, mid-priced" but has the highest Google index score |
| Google | `google/gemini-4-carbon` | 2026-11-11 | 1,048,576 | 943,718 (32,768 on the default AI Studio endpoint) | 4.00 | 20.00 | Y/Y/Y/Y/Y | 60 | "Frontier Gemini 4 model ... for coding, agentic and complex reasoning work" |
| Google | `google/gemini-4-argon` | 2026-10-14 | 1,048,576 | 943,718 | 4.00 | 20.00 | Y/Y/Y/Y/Y | 51 | Described as "Google's flagship reasoning model" but scores below Neon and Carbon |
| xAI (listed as "SpaceXSI") | `x-ai/grok-4.7` | 2026-09-22 | 500,000 | 450,000 | 2.00 | 6.00 | Y/Y/Y/Y/Y | 35 | Default temperature 0.7, top_p 0.95. 4/12 above 200,000 prompt tokens |
| Meta | `meta/muse-wonder` | 2026-10-12 | 1,048,576 | 943,718 | 4.00 | 20.00 | Y/Y/Y/Y/Y | 44 | "Frontier reasoning model from Meta". Closed weights |
| DeepSeek | `deepseek/deepseek-v4.1-flash-1017` | 2026-10-17 | 1,048,576 | 393,216 | 0.15 | 0.60 | Y/Y/Y/Y/Y | 32 | Newest DeepSeek; open weight; time-of-day pricing overrides up to 0.30/1.20 |
| DeepSeek | `deepseek/deepseek-v4-pro-0813` | 2026-08-13 | 1,048,576 | 393,216 | 0.55 | 2.00 | (not extracted) | 23 | Newest "Pro"; scores below V4.1 Flash. Alias `~deepseek/deepseek-pro-latest` |
| Alibaba/Qwen | `qwen/qwen4-max` | 2026-11-16 | 1,000,000 | 131,072 | 1.425 | 4.275 | Y/Y/Y/Y/Y | 43 | Flagship of Qwen4 series; closed weights |
| Moonshot | `moonshotai/kimi-k3.1-pro` | 2026-10-24 | 1,048,576 | 693,000 | 0.253 | 8.10 | Y/Y/Y/Y/Y | 47 | Open weight; default top_p 0.95; about 40 provider endpoints |
| Zhipu (Z.ai) | `z-ai/glm-5.4` | 2026-12-02 | 1,048,576 | 943,718 | 1.40 | 4.40 | Y/Y/Y/Y/Y | 42 | Open weight; default temperature 1, top_p 0.95 |
| Mistral | `mistralai/mistral-large-4-0` | 2026-10-06 | 1,048,576 | 262,144 | 0.70 | 2.10 | Y/Y/Y/Y/Y | 26 | Open weight; efforts only `high` or `none` |
| MiniMax | `minimax/minimax-m4` | 2026-12-04 | 1,000,000 | 524,288 | 0.80 | 3.10 | Y/Y/-/Y/Y | 47 | Described as open weight, 66B active / 2.74T total parameters |
| Amazon | `amazon/ergo-1.0` | 2026-12-02 | 1,048,576 | 131,072 | 1.00 | 3.00 | Y/Y/Y/Y/Y | 38 | Open weight; no effort levels exposed |
| StepFun | `stepfun/step-5` | 2026-11-30 | 1,048,576 | 64,000 | 1.00 | 2.70 | Y/Y/-/Y/Y | 40 | |
| Tencent | `tencent/hy4` | 2026-11-04 | 1,048,576 | 65,536 | 0.417 | 1.25 | Y/Y/Y/Y/Y | 35 | |
| Sakana | `sakana/fugu-ultra-v2` | 2026-09-11 | 1,000,000 | 128,000 | 5.00 | 30.00 | Y/Y/-/-/- | n/a | "Learned multi-agent orchestration system", not a single model; `max_tokens` not supported |

- Ranking of all catalogue models by the embedded index (non-batch ids): Fable 5.2 65; GPT-6.3 Astra 64; Gemini 4 Neon 62; GPT-6.2 Astra 62; Gemini 4 Carbon 60; Opus 5.5 59; GPT-6.2 Sol 57; GPT-6 Astra 57; GPT-6.1 Sol 55; Sonnet 5.5 55; Gemini 4 Hydrogen 54; GPT-6.1 Terra 51; Gemini 4 Argon 51; Fable 5.1 50; MiniMax M4 47; Kimi K3.1 Pro 47; Muse Wonder 44; Qwen4 Max 43; GLM 5.4 42; Step 5 40; Amazon Ergo 38; Grok 4.7 35; DeepSeek V4.1 Flash 1017 32; Mistral Large 4 26. 128 of 466 catalogue entries carry an index value — [OpenRouter catalogue](https://openrouter.ai/api/v1/models)
- Per-provider detail for Fable 5.2: four endpoints (Anthropic, Anthropic fast at 16/80, Google Vertex, Azure), all 1,000,000 context and 128,000 max output, none list `seed` or `temperature` — [OpenRouter endpoints](https://openrouter.ai/api/v1/models/anthropic/claude-fable-5.2/endpoints)
- Per-provider detail for GPT-6.3 Astra: OpenAI (seed yes), OpenAI fast at 16/80, Amazon Bedrock (seed no); none list `temperature` — [OpenRouter endpoints](https://openrouter.ai/api/v1/models/openai/gpt-6.3-astra/endpoints)
- Per-provider detail for Gemini 4 Carbon: Google AI Studio standard (4/20, max output 32,768), AI Studio flex (2/10), Vertex global (4/20), two priority tiers (7.2/36); all list seed and temperature; 1-day uptime 99.1 to 100 percent — [OpenRouter endpoints](https://openrouter.ai/api/v1/models/google/gemini-4-carbon/endpoints)
- Per-provider detail for Gemini 4 Neon: AI Studio standard (3/15, max output 65,536), flex (1.5/7.5), Vertex global (3/15), priority (5.4/27) — [OpenRouter endpoints](https://openrouter.ai/api/v1/models/google/gemini-4-neon/endpoints)
- Per-provider detail for Kimi K3.1 Pro: about 40 endpoints at prices from 0.253/8.10 to 4.6/23, quantisation ranging over mxfp4, fp4, fp8, bf16 and "unknown", seed support on some and not others, one provider at 61.5 percent 1-day uptime — [OpenRouter endpoints](https://openrouter.ai/api/v1/models/moonshotai/kimi-k3.1-pro/endpoints)
- GPT-6.3 Astra was released Friday 2026-12-11 and is available in the API as `gpt-6.3-astra`; API pricing unchanged from GPT-6.2 Astra — [OpenAI announcement](https://openai.com/index/introducing-gpt-6-3-astra/) (read via search summary, not fetched directly)
- Claude Fable 5.2 was released 2026-11-09 alongside Claude Mythos 5.2, generally available, including on OpenRouter — [DataCamp comparison](https://www.datacamp.com/blog/claude-fable-5-2-vs-gemini-4-carbon)

### Inferences
- Google's naming is not a reliable guide to strength: the catalogue calls Argon the "flagship reasoning model", yet Neon (62) and Carbon (60) outscore it (51) on the independent index. Choose the Google reference by score, not by description.
- For open-weight models with many providers (Kimi K3.1 Pro especially), results will depend on which provider and quantisation OpenRouter routes to. A reproducible calibration run would need to pin a provider in the request; the headline 0.253/8.10 price belongs to one provider with a smaller 770,000 context.
- DeepSeek, xAI and Mistral currently have no model on OpenRouter within 25 index points of the leaders, so they are weak choices for the "strongest available" calibration anchor, though usable as lower-tier references.
- The 32,000 output-token ceiling fits every candidate's maximum (lowest relevant limit: Gemini 4 Carbon's default AI Studio endpoint at 32,768).

### Gaps
- `supported_parameters` for `deepseek/deepseek-v4-pro-0813` was not extracted.
- Full model-page descriptions were not read (catalogue text is truncated), so restrictions stated only on model pages may have been missed.
- The catalogue's `knowledge_cutoff` field is null for almost every candidate.
- No test request was made, so whether a parameter listed as supported is actually honoured by every provider is unconfirmed.

## Which three to five are generally regarded as the strongest at hard reasoning in late 2026, with evidence?

### Takeaway
On the one independent composite found, the top five are Claude Fable 5.2 (65), GPT-6.3 Astra (64), Gemini 4 Neon (62), Gemini 4 Carbon (60) and Claude Opus 5.5 (59); the first two are within one point and trade claims. Humanity's Last Exam, GPQA and ARC-AGI-2 figures for these exact models were not found, and the older headline benchmarks (ARC-AGI-2, FrontierMath Tier 4) were already reported as saturated by GPT-6 Astra in September 2026.

### Cited Findings
- Artificial Analysis leaderboard, as read 2026-12-13 (no index version or date printed on the page): Claude Fable 5.2 (Max, Default Fallback) 65; GPT-6.3 Astra (Max) 64; Gemini 4 Neon (Xhigh) 62; Gemini 4 Carbon (High) 60; Claude Opus 5.5 (Max, Default Fallback) 59; GPT-6.2 Sol (Max) 57; Claude Sonnet 5.5 55; Gemini 4 Hydrogen 54; GPT-6.1 Terra 51; Gemini 4 Argon (High) 51; Muse Wonder Full 50; MiniMax-M4 47; Kimi K3.1 Pro 47; Muse Wonder 44; Qwen4 Max 43; GLM-5.4 42; Step 5 40; Amazon Ergo 38; Grok 4.7 (Xhigh) 35; DeepSeek V4.1 Flash 1017 32 — [Artificial Analysis leaderboard](https://artificialanalysis.ai/leaderboards/models)
- The same page mentions GPT-6.3 Astra (Persistent) at 63, Claude Fable 5.2 (Xhigh) at 62 and GPT-6.3 Astra (Xhigh) at 62, so the effort setting moves the score by about 2 to 3 points — [Artificial Analysis leaderboard](https://artificialanalysis.ai/leaderboards/models)
- The index values embedded in the OpenRouter catalogue match the leaderboard for the top five (65, 64, 62, 60, 59) — [OpenRouter catalogue](https://openrouter.ai/api/v1/models)
- The catalogue also embeds domain sub-indices. Fable 5.2: finance 65, strategy and operations 67, legal 63, healthcare 65, engineering 73, economics 67. GPT-6.3 Astra: finance 61, strategy and operations 63, legal 59, engineering 68, economics 62. Gemini 4 Neon: finance 65, strategy and operations 64, legal 64, healthcare 60, engineering 67, economics 62 — [OpenRouter catalogue](https://openrouter.ai/api/v1/models)
- Index v5 was introduced 2026-10-27; at that time Claude Opus 5.5 (max) led at 58, GPT-6 Astra (max) 57, GPT-6.1 Sol (max) 55, Gemini 4 Argon (high) 50; Kimi K3.1 Pro was the top open-weight model at 46 — [Artificial Analysis v5 article](https://artificialanalysis.ai/articles/artificial-analysis-intelligence-index-v5) (via search summary)
- Launch coverage of GPT-6.3 Astra: OpenAI reports beating Claude Fable 5.2 on agentic coding at lower cost, while the Artificial Analysis index "still has Fable ahead by 0.8 points" — [The New Stack](https://thenewstack.io/openai-gpt-6-3-astra) (via search summary)
- Fable 5.2 versus Gemini 4 Carbon on vendor-published tables: FrontierSWE v2 69.9 vs 61.2 percent; Terminal-Bench-Science 0.1 74.6 vs 64.8; OSWorld 2.1 offline 89.3 vs 81.5; AA-Briefcase v1.1 66.1 vs 61.8 rubric; Chartography (no tools) 73.4 vs 72.5; AutomationBench 51.4 vs 53.9 (Carbon ahead). Fable leads on 7 of 8 shared benchmarks. These are mostly agentic and coding tasks, not pure reasoning — [DataCamp comparison](https://www.datacamp.com/blog/claude-fable-5-2-vs-gemini-4-carbon)
- Anthropic reports Humanity's Last Exam results for Fable 5.2, but the secondary source gives no number — [DataCamp comparison](https://www.datacamp.com/blog/claude-fable-5-2-vs-gemini-4-carbon)
- GPT-6 Astra (the September 2026 predecessor, not 6.3): ARC-AGI-3 62.7 percent under ARC Prize's standard harness and 99.9 percent under a provider adapter harness — [ARC Prize](https://arcprize.org/blog/astra); ARC-AGI-2 95.0 percent and two of 68 open problems solved on the FrontierMath Erdős set — [The Decoder](https://the-decoder.com/benchmarks-disagree-on-gpt-6-astra-but-its-human-beating-efficiency-on-arc-agi-3-pulls-chollets-agi-forecast-forward/); FrontierMath Tier 4 98 percent, self-reported — [OpenAI](https://openai.com/blog/gpt-6-astra). All via search summary
- An alternative aggregator puts Fable 5.2 at 61.3 and Gemini 4 Carbon at 57.8 on its own composite — [LLM Stats](https://llm-stats.com/models/compare/claude-fable-5-2-vs-gemini-4-carbon) (via search summary)

### Inferences
- A defensible top-three from three different labs is Fable 5.2 (Anthropic), GPT-6.3 Astra (OpenAI) and Gemini 4 Neon or Carbon (Google). Since the benchmark's generator was written with Claude, GPT-6.3 Astra is the natural non-Anthropic "strongest available" anchor, with a Gemini 4 model as the second independent lab.
- The gap between the top two (65 vs 64) is smaller than the gap produced by changing effort level (2 to 3 points), so "strongest model" depends on the effort setting chosen for the calibration run. The index scores above were obtained at max or xhigh effort, which a 32,000-token output cap may not allow (see next question).
- The catalogue's legal, strategy and economics sub-indices are the closest available proxies for governance reasoning; on those, Fable 5.2 and Gemini 4 Neon are roughly level and GPT-6.3 Astra is about 4 points lower. This is weak evidence, from a single source.
- GPT-6.3 Astra's index of 64 was published within two days of release; early scores are sometimes revised.

### Gaps
- No Humanity's Last Exam, GPQA, ARC-AGI-2 or FrontierMath score was found for Claude Fable 5.2, GPT-6.3 Astra, GPT-6.2 Astra, Gemini 4 Neon or Gemini 4 Carbon. One targeted search returned only results for older model generations.
- The Artificial Analysis page showed no index version or update date; it is assumed to be v5 or later.
- Lab announcement pages and system cards were not fetched directly; figures attributed to OpenAI and Anthropic come through secondary coverage.
- "Muse Wonder Full" (50) appears on the leaderboard, but the catalogue has only `meta/muse-wonder` (44); whether the "Full" configuration is reachable through OpenRouter is unknown.
- A search summary reported one source claiming Gemini 4 Carbon was number one on index v5 on 2026-10-28; this conflicts with the current leaderboard (Carbon 60, fourth) and could not be reconciled.

## For each strong candidate: temperature, reasoning always on, reasoning tokens in max_tokens, effort settings and defaults, known restrictions

### Takeaway
Reasoning is mandatory on all five top candidates and reasoning tokens count against `max_tokens`, so a 32,000-token cap with high or max effort leaves little or nothing for the visible answer. Temperature cannot be set on Fable 5.2 or GPT-6.3 Astra, and Fable 5.2 has no `seed` either, so a single shared temperature/seed setting across reference models is not possible.

### Cited Findings

Per-model, from the [OpenRouter catalogue](https://openrouter.ai/api/v1/models) `reasoning`, `supported_parameters` and `default_parameters` fields:

| Model | Temperature | Seed | Reasoning mandatory | Supported efforts | Default effort | Moderated |
|---|---|---|---|---|---|---|
| `anthropic/claude-fable-5.2` | not supported | not supported | yes | max, xhigh, high, medium, low | high | no |
| `anthropic/claude-opus-5.5` | not supported | not supported | yes | max, xhigh, high, medium, low | high | yes |
| `openai/gpt-6.3-astra` | not supported | supported (OpenAI endpoint; not Bedrock) | yes | max, xhigh, high, medium, low | medium | yes |
| `openai/gpt-6.2-astra` | not supported | supported | yes | max, xhigh, high, medium, low | medium | yes |
| `google/gemini-4-neon` | supported | supported | yes | xhigh, high, medium, low | medium | no |
| `google/gemini-4-carbon` | supported | supported | yes | high, medium, low | medium | no |
| `meta/muse-wonder` | supported | supported (Vertex endpoint; not Meta's own) | yes | max, xhigh, high, medium, low, minimal | medium | no |
| `moonshotai/kimi-k3.1-pro` | supported (not on Bedrock endpoints) | provider-dependent | no (on by default) | max, high, low, none | max | no |
| `minimax/minimax-m4` | supported | not supported | yes | max, xhigh, high, medium, low | max | no |
| `qwen/qwen4-max` | supported | supported | no (on by default) | xhigh, high, low, none | high | no |
| `z-ai/glm-5.4` | supported (default 1) | supported | yes | max, high, low | max | no |
| `x-ai/grok-4.7` | supported (default 0.7) | supported | yes | xhigh, high, medium, low | high | no |

- Reasoning counts against the output limit: "On most providers, the request's `max_output_tokens` limit applies to reasoning and visible output combined." If reasoning uses the whole budget the response comes back incomplete with no message, and the reasoning tokens are still billed — [OpenRouter reasoning tokens documentation](https://openrouter.ai/docs/use-cases/reasoning-tokens)
- Effort maps to an approximate share of the output limit: max/xhigh about 95 percent, high about 80 percent, medium about 50 percent, low about 20 percent, minimal about 10 percent, none disables reasoning. Use either `reasoning.effort` or `reasoning.max_tokens`, not both — [OpenRouter reasoning tokens documentation](https://openrouter.ai/docs/use-cases/reasoning-tokens)
- Reasoning tokens "are considered output tokens and charged accordingly"; `exclude: true` hides reasoning from the response but it is still generated, billed and counted — [OpenRouter reasoning tokens documentation](https://openrouter.ai/docs/use-cases/reasoning-tokens)
- For models with `mandatory: true`, "do not send `effort: "none"` — the model rejects it" — [OpenRouter reasoning tokens documentation](https://openrouter.ai/docs/use-cases/reasoning-tokens)
- Anthropic through OpenRouter: a reasoning `max_tokens` has a 1,024 minimum, effort-based budgets are capped at 128,000, and the output limit "must be strictly higher than the reasoning budget". Google: effort maps to `thinkingLevel`, and a token budget is mapped to a level "so you will not get precise token control" — [OpenRouter reasoning tokens documentation](https://openrouter.ai/docs/use-cases/reasoning-tokens)
- Claude Fable 5.2 on the lab's own API: adaptive thinking is always on; effort controls depth, default high; sending a fixed thinking budget or disabling thinking returns a 400 error; `temperature`, `top_p` and `top_k` must be omitted — [Anthropic migration guide](https://platform.claude.com/docs/en/models/fable-5-2/migration-guide) (via search summary)
- Setting `temperature`, `top_p` or `top_k` on Fable 5.2 returns a 400 error, as does forcing tool use — [DataCamp comparison](https://www.datacamp.com/blog/claude-fable-5-2-vs-gemini-4-carbon)
- Fable 5.2 safeguards: classifiers block some cybersecurity and biology requests. On the Messages API the default is no automatic fallback (a blocked request returns a refusal stop reason); server-side fallback is opt-in and in beta; the listed fallback models are Opus 4.8 and Opus 5 — [Anthropic "What's new in Claude Fable 5.2"](https://platform.claude.com/docs/en/models/fable-5-2/whats-new-fable-5-2) (via search summary)
- Artificial Analysis labels its Fable 5.2, Opus 5.5 and Sonnet 5.5 results "Default Fallback", indicating its scores were measured with the fallback behaviour in place — [Artificial Analysis leaderboard](https://artificialanalysis.ai/leaderboards/models)
- Claude Mythos 5.2 is the same model as Fable 5.2 without those safeguards, available only to organisations verified through Anthropic's programmes such as the Cyber Verification Program — [OpenRouter catalogue](https://openrouter.ai/api/v1/models); [DataCamp comparison](https://www.datacamp.com/blog/claude-fable-5-2-vs-gemini-4-carbon)
- Gemini 4 Carbon access: as of 2026-11-10 one source said it was limited to vetted cyber defenders in Google's Fairwind Program and not on OpenRouter — [DataCamp comparison](https://www.datacamp.com/blog/claude-fable-5-2-vs-gemini-4-carbon); another said it became generally available 2026-11-10 — [aggregator, via search summary](https://agentpedia.codes/blog/gemini-4-carbon-vs-claude-fable-5-2). On 2026-12-13 the catalogue lists it (created 2026-11-11) with five live endpoints and 99 to 100 percent 1-day uptime — [OpenRouter endpoints](https://openrouter.ai/api/v1/models/google/gemini-4-carbon/endpoints)
- GPT-6.3 Astra: OpenAI rates it "critical" for cybersecurity and tightened default restrictions on higher-risk cybersecurity requests — [launch coverage](https://venturebeat.com/technology/openai-launches-gpt-6-3-astra-with-native-audio-video-perception-and-24-hour-persistent-mode) (via search summary)
- No frontier candidate has an `expiration_date` in the catalogue. Entries that do expire soon are older or minor models (for example `openai/gpt-4o-2024-05-13` on 2027-01-13, `z-ai/glm-4.5` on 2026-12-31). `per_request_limits` is null for every candidate — [OpenRouter catalogue](https://openrouter.ai/api/v1/models)

### Inferences
- With `max_tokens` = 32,000 the approximate reasoning allowance is: low 6,400; medium 16,000; high 25,600; max/xhigh 30,400. At default effort, Fable 5.2 and Opus 5.5 (high) would leave about 6,400 tokens for the answer and GPT-6.3 Astra and the Gemini 4 models (medium) about 16,000. Kimi K3.1 Pro, MiniMax M4 and GLM 5.4 default to max, leaving about 1,600. Setting effort explicitly per model, rather than relying on defaults, is needed for a fair comparison, and empty or truncated answers should be detected and counted separately from wrong answers.
- Published index scores were obtained at max/xhigh effort with far larger output budgets. Under a 32,000-token cap the reference models will probably perform below their leaderboard standing, which matters when targeting a 25 to 35 percent solve rate.
- Determinism cannot be requested uniformly: Fable 5.2 accepts neither seed nor temperature; GPT-6.3 Astra accepts seed only. Repeated runs are the only way to estimate run-to-run variance for those two.
- A governance and multi-stakeholder benchmark is unlikely to trigger cyber or biology classifiers, but any item touching security, weapons policy or biosecurity governance could yield a refusal on Fable 5.2 or a restricted answer on GPT-6.3 Astra; refusals should be logged as a distinct outcome.
- The Gemini 4 Carbon access conflict is most simply explained by timing: restricted at announcement (2026-10-28), opened around 2026-11-10/11. The catalogue evidence is the most recent.
- The catalogue shows no "requires your own provider key" flag on any candidate, and the standard OpenRouter-billed endpoints are live, so no bring-your-own-key restriction is evident. This was not confirmed with a request.

### Gaps
- Whether OpenRouter applies the effort-to-share mapping identically for the newest models (GPT-6.x, Gemini 4, Fable 5.2) is not stated; the documentation's provider notes still refer to older series (o-series, GPT-5, Gemini 3).
- Whether OpenRouter enables Fable 5.2's server-side fallback by default (which would silently return an answer from an older Opus model) was not established.
- Account-level rate limits for these models on OpenRouter were not found; the catalogue field is null.
- GPT-6.3 Astra's "persistent" mode and the `-pro` reasoning mode: availability and token behaviour through chat completions were not checked. No `openai/gpt-6.3-astra-pro` id exists in the catalogue as of this reading.
- Whether reasoning text is returned (or only summarised or hidden) for each model was not checked.

## Which models on the list are closely related to Anthropic's Claude?

### Takeaway
The Claude family on OpenRouter is the `anthropic/*` set (Fable 5.2, Mythos 5.2, Opus 5.5, Sonnet 5.5, Haiku 5.5 and older). Outside it, models from Moonshot (Kimi K3 line), Alibaba (Qwen), DeepSeek, MiniMax, Zhipu (GLM) and Xiaomi (MiMo) come from labs that Anthropic or a US official has publicly accused of distilling Claude; no such allegation was found against OpenAI, Google, Meta or xAI models.

### Cited Findings
- Anthropic models in the catalogue (38 entries including batch variants and aliases). Current generation: `anthropic/claude-fable-5.2`, `anthropic/claude-mythos-5.2`, `anthropic/claude-opus-5.5`, `anthropic/claude-sonnet-5.5`, `anthropic/claude-haiku-5.5`; aliases `~anthropic/claude-fable-latest`, `~anthropic/claude-opus-latest`, `~anthropic/claude-sonnet-latest`, `~anthropic/claude-haiku-latest`; older: Fable 5.1, Fable 5, Mythos 5 and 5.1, Opus 5, Sonnet 5, Opus 4.8 down to Opus 4.1 — [OpenRouter catalogue](https://openrouter.ai/api/v1/models)
- On 2026-02-23 Anthropic accused DeepSeek, Moonshot AI and MiniMax of illicit distillation campaigns totalling more than 16 million exchanges with Claude through fraudulent accounts — [Anthropic](https://www.anthropic.com/news/detecting-and-preventing-distillation-attacks) (via search summary); [Fortune](https://fortune.com/2026/02/24/anthropic-china-deepseek-theft-claude-distillation-copyright-national-security/)
- Anthropic's September 2026 threat intelligence report (covering February to August 2026) accuses seven Chinese developers, five named: Alibaba, DeepSeek, Moonshot AI, Xiaomi and Zhipu (Z.ai) — [The Batch, 2026-09-18](https://www.deeplearning.ai/the-batch/some-kimi-and-deepseek-users-were-served-claude-instead-anthropic-says)
- Alibaba ran the largest distillation effort Anthropic had identified, May to June 2026, 151 million exchanges through about 5,000 fraudulent accounts — [The Batch](https://www.deeplearning.ai/the-batch/some-kimi-and-deepseek-users-were-served-claude-instead-anthropic-says); a different figure of 25,000 fake accounts and 28.8 million exchanges from April to June 2026 is reported by [Tom's Hardware](https://www.tomshardware.com/tech-industry/artificial-intelligence/anthropic-claims-that-chinas-alibaba-illicitly-distilled-its-models-from-april-to-june-2026-says-effort-involved-25-000-fake-accounts-and-28-8-million-exchanges-on-claude)
- DeepSeek and Moonshot AI allegedly routed their own customers' queries to Claude and presented the output as their own models' responses — [The Batch](https://www.deeplearning.ai/the-batch/some-kimi-and-deepseek-users-were-served-claude-instead-anthropic-says)
- Xiaomi is named as running a distillation campaign aimed at extracting Claude's reasoning transcripts — [The Batch](https://www.deeplearning.ai/the-batch/some-kimi-and-deepseek-users-were-served-claude-instead-anthropic-says)
- Zhipu allegedly used US frontier models, first Claude Fable then Opus 4.6 and another US model, to solve and evaluate cybersecurity challenges — [The Batch](https://www.deeplearning.ai/the-batch/some-kimi-and-deepseek-users-were-served-claude-instead-anthropic-says)
- In July 2026 a White House science and technology official posted that Moonshot AI distilled Claude Fable to develop Kimi K3. This claim is from the official, not from Anthropic's report — [The Batch](https://www.deeplearning.ai/the-batch/some-kimi-and-deepseek-users-were-served-claude-instead-anthropic-says)
- `moonshotai/kimi-k3.1-pro` is described as "a post-trained successor to Kimi K3"; `fireworks/ember-1` is described as "built on Kimi K3" — [OpenRouter catalogue](https://openrouter.ai/api/v1/models)
- The article reports no response from the accused labs; some commentators were sceptical of Anthropic's February claims — [The Batch](https://www.deeplearning.ai/the-batch/some-kimi-and-deepseek-users-were-served-claude-instead-anthropic-says); [Decrypt](https://decrypt.co/358911/critics-mock-anthropics-claims-chinese-ai-labs-stealing-data)
- A text search of all 466 catalogue descriptions for "distill", "Claude" or "Anthropic" outside the `anthropic/` namespace found no model described as derived from Claude (hits were unrelated: a Meta model distilled from Meta's own Muse Spark, a code-apply tool, and a model stating it used no distillation) — [OpenRouter catalogue](https://openrouter.ai/api/v1/models)

### Inferences
- Grouping for the "unexpected Claude advantage" check: (a) Claude itself: all `anthropic/*`; (b) alleged Claude-distilled lineage, in descending strength of the public claim: `moonshotai/kimi-k3.1-pro` and `fireworks/ember-1` (specific model-level claim about Kimi K3), then `qwen/qwen4-max` (largest alleged campaign, mid-2026, shortly before Qwen4), then `deepseek/*`, `minimax/minimax-m4`, `z-ai/glm-5.4`, `xiaomi/mimo-*` (lab-level allegations, no specific model named); (c) no reported link: `openai/*`, `google/*`, `meta/*`, `x-ai/*`, `mistralai/*`, `amazon/ergo-1.0`.
- The allegations are one-sided claims by an interested party and a government official; they establish reported lineage risk, not confirmed training data. For the benchmark's purpose, treating group (b) as "possibly Claude-influenced" is prudent regardless.
- A clean design would use GPT-6.3 Astra and a Gemini 4 model as the independent frontier references, Fable 5.2 as the Claude reference, and optionally Kimi K3.1 Pro as a "reported Claude-distilled" probe: if Fable 5.2 and Kimi K3.1 Pro both beat expectations relative to their index scores while OpenAI and Google models do not, that would suggest a generator-family effect.
- `sakana/fugu-ultra-v2` is an orchestration system over other models; it could call Claude models underneath and should be avoided as an "independent" reference unless its components are known.

### Gaps
- No evidence was found either way on whether OpenAI, Google, Meta or xAI models have Claude-derived training data; absence of reports is not proof.
- The two unnamed labs of the seven in Anthropic's September 2026 report were not identified.
- The 151 million versus 28.8 million figures for Alibaba were not reconciled.
- Anthropic's September report and the official's post were not read directly, only through The Batch.
- Which underlying models Sakana Fugu orchestrates was not determined (catalogue description truncated).

## Rough cost of one calibration run per model

### Takeaway
At 450 requests averaging 5,000 input and 8,000 output tokens, a run costs about 162 USD on either Fable 5.2 or GPT-6.3 Astra, 61 to 81 USD on a Gemini 4 model, and under 45 USD on every other candidate; the worst case (all requests hitting 32,000 output tokens) is about 594 USD for each of the two top models. Output tokens dominate, so the reasoning effort setting drives cost.

### Cited Findings
- Prices used are the catalogue headline prices read 2026-12-13 — [OpenRouter catalogue](https://openrouter.ai/api/v1/models)
- Reasoning tokens are billed as output tokens — [OpenRouter reasoning tokens documentation](https://openrouter.ai/docs/use-cases/reasoning-tokens)
- GPT-6.3 Astra's higher price tier applies only above 272,000 prompt tokens, and Grok 4.7's above 200,000, so neither applies at 1,000 to 20,000 input tokens — [OpenRouter catalogue](https://openrouter.ai/api/v1/models)

### Inferences
Calculation: input = 450 x 5,000 = 2.25M tokens. Output average = 450 x 8,000 = 3.6M tokens. Output worst case = 450 x 32,000 = 14.4M tokens. Cost = 2.25 x input price + output tokens (M) x output price. No caching or batch discount assumed.

| Model | In / Out $/M | Average run (USD) | Worst case, 32k output (USD) |
|---|---|---|---|
| `anthropic/claude-fable-5.2` | 8 / 40 | 162.00 | 594.00 |
| `openai/gpt-6.3-astra` | 8 / 40 | 162.00 | 594.00 |
| `openai/gpt-6.2-astra` | 8 / 40 | 162.00 | 594.00 |
| `google/gemini-4-carbon` | 4 / 20 | 81.00 | 297.00 |
| `anthropic/claude-opus-5.5` | 4 / 20 | 81.00 | 297.00 |
| `meta/muse-wonder` | 4 / 20 | 81.00 | 297.00 |
| `google/gemini-4-neon` | 3 / 15 | 60.75 | 222.75 |
| `openai/gpt-6.2-sol` | 2 / 10 | 40.50 | 148.50 |
| `anthropic/claude-sonnet-5.5` | 2 / 10 | 40.50 | 148.50 |
| `moonshotai/kimi-k3.1-pro` (typical provider) | 2 / 10 | 40.50 | 148.50 |
| `moonshotai/kimi-k3.1-pro` (cheapest provider) | 0.253 / 8.10 | 29.73 | 117.21 |
| `x-ai/grok-4.7` | 2 / 6 | 26.10 | 90.90 |
| `z-ai/glm-5.4` | 1.40 / 4.40 | 18.99 | 66.51 |
| `qwen/qwen4-max` | 1.425 / 4.275 | 18.60 | 64.77 |
| `minimax/minimax-m4` | 0.80 / 3.10 | 12.96 | 46.44 |
| `mistralai/mistral-large-4-0` | 0.70 / 2.10 | 9.14 | 31.82 |
| `deepseek/deepseek-v4.1-flash-1017` | 0.15 / 0.60 | 2.50 | 8.98 |

- If every request also carried the maximum 20,000 input tokens (9M input in total), add 6.75 x the input price to the figures above: about 54 USD more for Fable 5.2 or GPT-6.3 Astra, 27 USD for Gemini 4 Carbon.
- A three-model run of Fable 5.2, GPT-6.3 Astra and Gemini 4 Neon comes to about 385 USD at the average and about 1,411 USD at the worst case. Substituting Gemini 4 Carbon for Neon gives about 405 USD and 1,485 USD.
- The `:batch` variants halve the price (Fable 5.2 batch 4/20, GPT-6.3 Astra batch 4/20, Gemini 4 Neon batch 1.5/7.5, Gemini 4 Carbon batch 2/10), bringing the three-model average run to roughly 190 to 200 USD, if asynchronous turnaround is acceptable and the batch variants behave the same through chat completions (not verified).
- Because effort sets reasoning to a share of `max_tokens`, running at high or max effort with a 32,000 cap will push actual output much closer to the worst-case column than to the 8,000-token average. The 8,000 average is realistic only at low or medium effort.

### Gaps
- Actual output length per request is unknown until a pilot is run; the 8,000 average is the brief's assumption.
- Whether OpenRouter adds fees on top of the listed token prices for this account type was not checked.
- How the `:batch` variants are invoked and their turnaround time were not researched.
