# Older (2024-era) and mid-tier models still served on OpenRouter, as read on 2026-12-13

Method note (applies to every section). The catalogue `https://openrouter.ai/api/v1/models` was fetched without a key on 2026-12-13 (HTTP 200, 928,255 bytes, 466 entries, not truncated). Per-model provider lists were read from `https://openrouter.ai/api/v1/models/{id}/endpoints` on the same day, also without a key. "Catalogue" below means the first URL; "endpoints" means the second. Prices are USD per million tokens, input/output. Parameter flags are from `supported_parameters`: S = `seed`, T = `temperature`, M = `max_tokens`. Catalogue-level flags are the union over providers; the per-provider flags are in the endpoints tables. The catalogue `created` field is the OpenRouter listing date, not the lab's release date. Only 25 of 466 entries have a 2024 listing date and one has a 2023 date; 104 are from 2025 and 336 from 2026.

## Which models first released in 2024 are still available, with ids, limits, prices and parameter support?

### Takeaway
About 20 chat models from 2024 are still served. The survivors are GPT-4o and GPT-4o mini (both with a lab shutdown date of 14 January 2027), Llama 3.1 8B/70B, Llama 3.2 3B, Llama 3.3 70B, Mistral Nemo, Qwen2.5 72B and Coder 32B, Gemma 2 27B, Command R / R+ (08-2024) / R7B, Amazon Nova Micro/Lite/Pro and DeepSeek V3. The whole Claude 3 / 3.5 family, Gemini 1.5, Mistral Large 2, Phi-3, Gemma 2 9B, Llama 3.0, Llama 3.1 405B and Qwen2.5 7B are gone (see next question).

### Cited Findings

All rows: [catalogue](https://openrouter.ai/api/v1/models), read 2026-12-13. "Listed" is the catalogue `created` date. "Max out" is `top_provider.max_completion_tokens`.

| OpenRouter id | Lab release | Listed | Context | Max out | $ in / out per M | S T M | Open weight |
|---|---|---|---|---|---|---|---|
| `openai/gpt-4o` | 2024-05-13 | 2024-05-13 | 128,000 | 16,384 | 2.50 / 10.00 | S T M | no |
| `openai/gpt-4o-2024-08-06` | 2024-08-06 | 2024-08-06 | 128,000 | 16,384 | 2.50 / 10.00 | S T M | no |
| `openai/gpt-4o-2024-11-20` | 2024-11-20 | 2024-11-20 | 128,000 | 16,384 | 2.50 / 10.00 | S T M | no |
| `openai/gpt-4o-2024-05-13` | 2024-05-13 | 2024-05-13 | 128,000 | 4,096 | 5.00 / 15.00 | S T - | no (expires 2027-01-13) |
| `openai/gpt-4o-mini` | 2024-07-18 | 2024-07-18 | 128,000 | 16,384 | 0.15 / 0.60 | S T M | no |
| `openai/gpt-4o-mini-2024-07-18` | 2024-07-18 | 2024-07-18 | 128,000 | 16,384 | 0.15 / 0.60 | S T M | no |
| `google/gemma-2-27b-it` | 2024-06-27 | 2024-07-13 | 8,192 | 2,048 | 0.65 / 0.65 | S T M | yes |
| `mistralai/mistral-nemo` (12B) | 2024-07-18 | 2024-07-19 | 131,072 | 16,384 | 0.029 / 0.03 | S T M | yes |
| `meta-llama/llama-3.1-8b-instruct` | 2024-07-23 | 2024-07-23 | 131,072 | 117,964 | 0.05 / 0.08 | S T M | yes |
| `meta-llama/llama-3.1-70b-instruct` | 2024-07-23 | 2024-07-23 | 131,072 | 8,192 | 0.72 / 0.72 | - T M | yes |
| `cohere/command-r-08-2024` | 2024-08-30 | 2024-08-30 | 128,000 | 4,000 | 0.15 / 0.60 | S T M | yes |
| `cohere/command-r-plus-08-2024` | 2024-08-30 | 2024-08-30 | 128,000 | 4,000 | 2.50 / 10.00 | S T M | yes |
| `qwen/qwen-2.5-72b-instruct` | 2024-09-19 | 2024-09-19 | 32,768 | 16,384 | 0.36 / 0.40 | S T M | yes |
| `meta-llama/llama-3.2-3b-instruct` | 2024-09-25 | 2024-09-25 | 131,072 | 117,964 | 0.05 / 0.33 | S T M | yes |
| `qwen/qwen-2.5-coder-32b-instruct` | 2024-11-12 | 2024-11-11 | 32,768 | 29,491 | 0.66 / 1.00 | S T M | yes |
| `amazon/nova-micro-v1` | 2024-12-03 | 2024-12-05 | 128,000 | 5,120 | 0.035 / 0.14 | - T M | no |
| `amazon/nova-lite-v1` | 2024-12-03 | 2024-12-05 | 300,000 | 5,120 | 0.06 / 0.24 | - T M | no |
| `amazon/nova-pro-v1` | 2024-12-03 | 2024-12-05 | 300,000 | 5,120 | 0.80 / 3.20 | - T M | no |
| `meta-llama/llama-3.3-70b-instruct` | 2024-12-06 | 2024-12-06 | 131,072 | 32,768 | 0.59 / 0.79 | S T M | yes |
| `cohere/command-r7b-12-2024` | 2024-12-13 | 2024-12-14 | 128,000 | 4,000 | 0.0375 / 0.15 | S T M | yes |
| `deepseek/deepseek-chat` (DeepSeek V3) | 2024-12-26 | 2024-12-26 | 163,840 | 16,384 | 0.32 / 0.89 | S T M | yes |
| `microsoft/phi-4` (14B) | announced 2024-12-12, weights 2025-01-08 | 2025-01-10 | 16,384 | 14,745 | 0.07 / 0.14 | S T M | yes (expires 2026-12-31) |

- Batch variants `openai/gpt-4o:batch` (1.25 / 5.00) and `openai/gpt-4o-mini:batch` (0.075 / 0.30) are also listed. — [catalogue](https://openrouter.ai/api/v1/models)
- Other 2024-listed entries are role-play fine-tunes, not useful as references: `sao10k/l3-lunaris-8b` (Llama 3 8B base, 8,192 context, 0.04 / 0.05), `thedrummer/unslopnemo-12b` (0.40 / 0.40). The one 2023 entry is `gryphe/mythomax-l2-13b` (4,096 context). — [catalogue](https://openrouter.ai/api/v1/models)
- The OpenAI route for `openai/gpt-4o` and `openai/gpt-4o-mini` supports S T M; the Azure route supports S T but not `max_tokens`. — [gpt-4o endpoints](https://openrouter.ai/api/v1/models/openai/gpt-4o/endpoints), [gpt-4o-mini endpoints](https://openrouter.ai/api/v1/models/openai/gpt-4o-mini/endpoints)
- `meta-llama/llama-3.1-70b-instruct` has a single endpoint, Amazon Bedrock, which does not support `seed`. — [endpoints](https://openrouter.ai/api/v1/models/meta-llama/llama-3.1-70b-instruct/endpoints)
- All three Nova v1 models have a single endpoint, Amazon Bedrock, with no `seed` and a 5,120-token output cap. — [nova-lite endpoints](https://openrouter.ai/api/v1/models/amazon/nova-lite-v1/endpoints)
- All three Cohere 2024 models have a single endpoint (Cohere) with a 4,000-token output cap. — [command-r endpoints](https://openrouter.ai/api/v1/models/cohere/command-r-08-2024/endpoints)
- No model with "claude-3", "gemini-1", "gemini-2.0", "phi-3", "mistral-large-24", "llama-3-" or "deepseek v2.5" in its id appears in the catalogue. — [catalogue](https://openrouter.ai/api/v1/models)

### Inferences
- Output caps disqualify several 2024 models from a run that needs 2,000 to 8,000 output tokens: Gemma 2 27B (2,048 out, and 8,192 context cannot hold a 5,000-token prompt plus a long answer), Command R / R+ / R7B (4,000), Nova v1 (5,120), `gpt-4o-2024-05-13` (4,096). Phi-4's 16,384 context leaves about 11,000 tokens after a 5,000-token prompt, which is workable but tight.
- 2024 models that pass all practical checks (long context, at least 8,000 output tokens, S T M on at least one endpoint, no announced end date): `mistralai/mistral-nemo`, `meta-llama/llama-3.1-8b-instruct`, `meta-llama/llama-3.3-70b-instruct`, `qwen/qwen-2.5-72b-instruct` (32,768 context), `deepseek/deepseek-chat`, `meta-llama/llama-3.2-3b-instruct`.
- A cross-lab, cross-size low-end set that avoids anything with an end date: Llama 3.1 8B (Meta, 8B), Mistral Nemo (Mistral, 12B), Llama 3.3 70B or Qwen2.5 72B (70B class), with DeepSeek V3 as the top of the 2024 range.

### Gaps
- Lab release dates in the table are from my prior knowledge of the original announcements and were not re-fetched this session; each is within two weeks of the catalogue listing date, which was read today. Announcement pages to verify against: [GPT-4o](https://openai.com/index/hello-gpt-4o/), [GPT-4o mini](https://openai.com/index/gpt-4o-mini-advancing-cost-efficient-intelligence/), [Gemma 2](https://blog.google/technology/developers/google-gemma-2/), [Mistral Nemo](https://mistral.ai/news/mistral-nemo), [Llama 3.1](https://ai.meta.com/blog/meta-llama-3-1/), [Qwen2.5](https://qwenlm.github.io/blog/qwen2.5/), [Llama 3.3 model card](https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct), [DeepSeek V3](https://huggingface.co/deepseek-ai/DeepSeek-V3), [Phi-4](https://huggingface.co/microsoft/phi-4).
- Whether a provider honours `seed` deterministically was not tested; the flag only says the parameter is accepted.

## Which have been removed, deprecated or have an announced end date?

### Takeaway
Most 2024 flagships are already gone from OpenRouter, and the remaining OpenAI 2024 models are scheduled to shut down on 14 January 2027, one month from now. GPT-4o, GPT-4o mini, GPT-4.1, GPT-4.1 mini, Phi-4 and the first GPT-5 family should not be used as durable anchors.

### Cited Findings
- The catalogue carries an `expiration_date` field. Eight entries have one set: `microsoft/phi-4` 2026-12-31, `openai/gpt-4o-2024-05-13` 2027-01-13, `z-ai/glm-4.5` 2026-12-31, `z-ai/glm-4.5v` 2026-12-31, `mistralai/codestral-2508` (and `:batch`) 2026-12-31, `inclusionai/ling-3.0-flash-vl` 2026-12-15, `inclusionai/lingsante-3.1-air-vl` 2027-01-10. — [catalogue](https://openrouter.ai/api/v1/models)
- OpenAI's deprecations page lists `gpt-4o`, `gpt-4o-2024-08-06`, `gpt-4o-2024-11-20`, `gpt-4o-mini`, `gpt-4.1` and `gpt-4.1-mini` with notice 14 October 2026 and shutdown 14 January 2027 (replacement `gpt-6-luna`). — [OpenAI deprecations](https://developers.openai.com/api/docs/deprecations)
- The same page lists `gpt-4o-2024-05-13`, `gpt-4.1-nano`, `o1`, `o3-mini` and `o4-mini` as shut down on 23 October 2026, and `gpt-5`, `gpt-5-mini`, `gpt-5-nano` and `o3` as shut down on 11 December 2026. `gpt-5.1` shuts down 1 April 2027. — [OpenAI deprecations](https://developers.openai.com/api/docs/deprecations)
- Consistent with that, `openai/gpt-5`, `openai/gpt-5-mini`, `openai/gpt-5-nano` and `openai/gpt-4o-2024-05-13` are now served on OpenRouter by Azure only, and that Azure route does not accept `max_tokens` (and for GPT-5, not `temperature`). `openai/gpt-4.1-nano` is still in the catalogue (S T, no M). — [gpt-5-mini endpoints](https://openrouter.ai/api/v1/models/openai/gpt-5-mini/endpoints), [gpt-4o-2024-05-13 endpoints](https://openrouter.ai/api/v1/models/openai/gpt-4o-2024-05-13/endpoints), [catalogue](https://openrouter.ai/api/v1/models)
- The following ids are absent from the catalogue, and their endpoints URL returns the model's name with an empty `endpoints` list (a made-up id returns 404 instead), meaning OpenRouter knows the model but no provider serves it: `anthropic/claude-3-haiku`, `anthropic/claude-3-opus`, `anthropic/claude-3.5-sonnet`, `anthropic/claude-3.5-haiku`, `anthropic/claude-3.7-sonnet`, `anthropic/claude-sonnet-4`, `google/gemini-flash-1.5`, `google/gemini-pro-1.5`, `google/gemini-2.0-flash-001`, `google/gemini-2.5-flash`, `mistralai/mistral-large`, `mistralai/mistral-large-2407`, `mistralai/mistral-7b-instruct`, `microsoft/phi-3-mini-128k-instruct`, `microsoft/phi-3-medium-128k-instruct`, `google/gemma-2-9b-it`, `meta-llama/llama-3-8b-instruct`, `meta-llama/llama-3-70b-instruct`, `meta-llama/llama-3.1-405b-instruct`, `meta-llama/llama-3.2-1b-instruct`, `meta-llama/llama-3.2-11b-vision-instruct`, `qwen/qwen-2.5-7b-instruct`, `cohere/command-r-plus`, `openai/gpt-4-turbo`, `openai/gpt-3.5-turbo`, `openai/o1`, `openai/o3-mini`, `openai/o4-mini`, `x-ai/grok-2-1212`, `x-ai/grok-4`, `deepseek/deepseek-r1`, `moonshotai/kimi-k2`. — for example [claude-3.5-sonnet endpoints](https://openrouter.ai/api/v1/models/anthropic/claude-3.5-sonnet/endpoints), [gemini-pro-1.5 endpoints](https://openrouter.ai/api/v1/models/google/gemini-pro-1.5/endpoints), [mistral-large-2407 endpoints](https://openrouter.ai/api/v1/models/mistralai/mistral-large-2407/endpoints)
- `google/gemini-2.5-pro-preview` is in the catalogue but its endpoints response (canonical id `google/gemini-2.5-pro`) lists no endpoints. — [endpoints](https://openrouter.ai/api/v1/models/google/gemini-2.5-pro-preview/endpoints)
- A web search found no OpenRouter page defining a model deprecation policy or the `expiration_date` field; the closest is the API versioning page. — [OpenRouter versioning](https://openrouter.ai/docs/api_reference/versioning)

### Inferences
- A model with `expiration_date: null` is not safe by that alone: `openai/gpt-4o` has no expiry in the catalogue although OpenAI shuts it down on 14 January 2027. It may survive on Azure only afterwards, as GPT-5 has, but then without `max_tokens`.
- Single-provider open-weight 2024 models are the most exposed to silent removal: Gemma 2 27B (NextBit only), Llama 3.1 70B (Bedrock only), Qwen2.5 72B (DeepInfra only), Qwen2.5 Coder 32B (Cloudflare only), Llama 3.2 3B (Parasail only), Phi-4 (DeepInfra only, expiring). Mistral Nemo (4 providers), Llama 3.1 8B (4), Llama 3.3 70B (7) and DeepSeek V3 (2) are safer.
- Open-weight low-end anchors have a fallback closed models lack: if OpenRouter drops them they can still be run locally from the pinned Hugging Face weights.

### Gaps
- Removal dates for the retired ids were not found; only their current absence was confirmed.
- No Anthropic, Google or Mistral deprecation page was read this session; their removal is shown by the catalogue only.

## Which small open-weight 2024 models are served, by which providers, at what quantisation?

### Takeaway
In the 7B to 12B class only Llama 3.1 8B and Mistral Nemo 12B remain as plain instruct models (plus Command R7B and Llama 3.2 3B below it); in the 27B to 72B class Gemma 2 27B, Qwen2.5 Coder 32B, Llama 3.1 70B, Llama 3.3 70B and Qwen2.5 72B remain. Most routes are fp8; bf16/fp16 routes exist for Llama 3.1 8B, Llama 3.3 70B, Llama 3.2 3B and Phi-4.

### Cited Findings

Per-provider rows from the endpoints API, 2026-12-13. Quantisation is as stated by OpenRouter; "unknown" means not stated.

| Model | Provider | Quantisation | Context | Max out | $ in / out | S T M |
|---|---|---|---|---|---|---|
| `meta-llama/llama-3.1-8b-instruct` | DeepInfra | fp8 | 131,072 | 16,384 | 0.02 / 0.04 | S T M |
| | Groq | unknown | 131,072 | 117,964 | 0.05 / 0.08 | S T M |
| | CoreWeave | bf16 | 131,072 | 117,964 | 0.22 / 0.22 | S T M |
| | Amazon Bedrock | unknown | 131,072 | 8,192 | 0.22 / 0.22 | - T M |
| `mistralai/mistral-nemo` | Io Net | fp8 | 131,072 | 128,000 | 0.0175 / 0.0228 | S T M |
| | DeepInfra | fp8 | 131,072 | 16,384 | 0.029 / 0.03 | S T M |
| | Parasail | fp8 | 131,072 | 104,857 | 0.03 / 0.03 | S T M |
| | NextBit | int4 | 131,072 | 104,857 | 0.03 / 0.03 | S T M |
| `meta-llama/llama-3.2-3b-instruct` | Parasail | bf16 | 131,072 | 117,964 | 0.05 / 0.33 | S T M |
| `cohere/command-r7b-12-2024` | Cohere | unknown | 128,000 | 4,000 | 0.0375 / 0.15 | S T M |
| `microsoft/phi-4` (14B) | DeepInfra | bf16 | 16,384 | 14,745 | 0.07 / 0.14 | S T M |
| `google/gemma-2-27b-it` | NextBit | int4 | 8,192 | 2,048 | 0.65 / 0.65 | S T M |
| `qwen/qwen-2.5-coder-32b-instruct` | Cloudflare | unknown | 32,768 | 29,491 | 0.66 / 1.00 | S T M |
| `meta-llama/llama-3.1-70b-instruct` | Amazon Bedrock | unknown | 131,072 | 8,192 | 0.72 / 0.72 | - T M |
| `meta-llama/llama-3.3-70b-instruct` | DeepInfra (turbo) | fp8 | 131,072 | 16,384 | 0.10 / 0.32 | S T M |
| | AkashML | fp8 | 131,072 | 128,000 | 0.20 / 0.52 | S T M |
| | Parasail | fp8 | 131,072 | 16,384 | 0.22 / 0.50 | S T M |
| | Cloudflare | fp8 | 24,000 | 21,600 | 0.293 / 2.253 | S T M |
| | Groq | unknown | 131,072 | 32,768 | 0.59 / 0.79 | S T M |
| | CoreWeave | fp16 | 128,000 | 115,200 | 0.71 / 0.71 | S T M |
| | Amazon Bedrock | unknown | 131,072 | 8,192 | 0.72 / 0.72 | - T M |
| `qwen/qwen-2.5-72b-instruct` | DeepInfra | fp8 | 32,768 | 16,384 | 0.36 / 0.40 | S T M |
| `deepseek/deepseek-chat` (V3, 685B, for reference) | DeepInfra | fp4 | 163,840 | 16,384 | 0.32 / 0.89 | S T M |
| | StreamLake | unknown | 128,000 | 16,000 | 0.257 / 1.029 | - T M |

Sources: [llama-3.1-8b](https://openrouter.ai/api/v1/models/meta-llama/llama-3.1-8b-instruct/endpoints), [mistral-nemo](https://openrouter.ai/api/v1/models/mistralai/mistral-nemo/endpoints), [llama-3.2-3b](https://openrouter.ai/api/v1/models/meta-llama/llama-3.2-3b-instruct/endpoints), [phi-4](https://openrouter.ai/api/v1/models/microsoft/phi-4/endpoints), [gemma-2-27b](https://openrouter.ai/api/v1/models/google/gemma-2-27b-it/endpoints), [qwen-2.5-coder-32b](https://openrouter.ai/api/v1/models/qwen/qwen-2.5-coder-32b-instruct/endpoints), [llama-3.1-70b](https://openrouter.ai/api/v1/models/meta-llama/llama-3.1-70b-instruct/endpoints), [llama-3.3-70b](https://openrouter.ai/api/v1/models/meta-llama/llama-3.3-70b-instruct/endpoints), [qwen-2.5-72b](https://openrouter.ai/api/v1/models/qwen/qwen-2.5-72b-instruct/endpoints), [deepseek-chat](https://openrouter.ai/api/v1/models/deepseek/deepseek-chat/endpoints).

- Early-2025 small open-weight models that fill the gaps left by removed 2024 ones: `mistralai/mistral-small-24b-instruct-2501` (DeepInfra fp8, 32,768 context, 0.05 / 0.08), `google/gemma-3-12b-it` (DeepInfra bf16, NextBit int4; 131,072 context; 0.05 / 0.15), `google/gemma-3-27b-it` (DeepInfra, Parasail, Nebius, all fp8; 0.08 / 0.16), `google/gemma-3-4b-it` (0.05 / 0.10). — [catalogue](https://openrouter.ai/api/v1/models), [gemma-3-12b endpoints](https://openrouter.ai/api/v1/models/google/gemma-3-12b-it/endpoints), [gemma-3-27b endpoints](https://openrouter.ai/api/v1/models/google/gemma-3-27b-it/endpoints), [mistral-small-2501 endpoints](https://openrouter.ai/api/v1/models/mistralai/mistral-small-24b-instruct-2501/endpoints)
- A request can pin one provider with `provider.order` plus `allow_fallbacks: false` (a variant slug such as `deepinfra/turbo` targets one endpoint), filter with `provider.quantizations` (values `int4`, `int8`, `fp4`, `mxfp4`, `nvfp4`, `fp6`, `fp8`, `mxfp8`, `fp16`, `bf16`, `fp32`, `unknown`), and set `require_parameters: true` so providers that ignore `seed` or `max_tokens` are skipped. — [OpenRouter provider routing](https://openrouter.ai/docs/guides/routing/provider-selection)
- OpenRouter's documentation warns that "Quantized models may exhibit degraded performance for certain prompts, depending on the method used." — [OpenRouter provider routing](https://openrouter.ai/docs/guides/routing/provider-selection)

### Inferences
- Without provider pinning the same id can be answered at fp8, int4 or bf16 on different requests (Mistral Nemo, Llama 3.1 8B, Llama 3.3 70B). For a reference score the provider and quantisation should be pinned and recorded.
- Full-precision (bf16/fp16) hosted routes exist among the 2024 small models only for Llama 3.1 8B (CoreWeave), Llama 3.3 70B (CoreWeave), Llama 3.2 3B (Parasail) and Phi-4 (DeepInfra).

### Gaps
- Provider line-ups change often; this is one day's reading. Groq, Bedrock, Cloudflare and Cohere do not state a quantisation.

## Which widely known mid-tier models from 2025 and 2026 would make good middle anchors?

### Takeaway
The frontier in the catalogue is Claude Fable 5.2, GPT-6.3 Astra and Gemini 4 (catalogue intelligence index 60 to 65), so "one generation behind" now means the GPT-5.x, Claude 4.x, Gemini 3.x, DeepSeek V3.2/V4, Qwen3, GLM-4.6/4.7 and Kimi K2.5 lines. All are still listed; the cleanest non-reasoning anchors are open-weight (DeepSeek V3-0324, Qwen3 235B Instruct 2507, Mistral Large 2512, Llama 4 Maverick), and the cleanest controllable-reasoning anchors are Claude Sonnet 4.5/4.6, Gemini 3 Flash Preview, GPT-5.4 mini and DeepSeek V3.2.

### Cited Findings

All rows: [catalogue](https://openrouter.ai/api/v1/models), 2026-12-13. "R" = accepts the `reasoning` parameter; "mandatory" = catalogue `reasoning.mandatory` is true, so reasoning cannot be switched off.

Non-reasoning (no `reasoning` parameter):

| id | Listed | Context | Max out | $ in / out | S T M | Notes |
|---|---|---|---|---|---|---|
| `openai/gpt-4.1-mini` | 2025-04-14 | 1,047,576 | 32,768 | 0.40 / 1.60 | S T M | OpenAI shutdown 2027-01-14 |
| `openai/gpt-4.1` | 2025-04-14 | 1,047,576 | 32,768 | 2.00 / 8.00 | S T M | OpenAI shutdown 2027-01-14 |
| `deepseek/deepseek-chat-v3-0324` | 2025-03-24 | 163,840 | 147,456 | 0.25 / 1.00 | S T M | open weight; SiliconFlow fp8, Featherless fp4 |
| `meta-llama/llama-4-maverick` | 2025-04-05 | 524,288 | 32,768 | 0.35 / 1.00 | S T M | open weight; Parasail fp8 only |
| `meta-llama/llama-4-scout` | 2025-04-05 | 1,310,720 | 16,384 | 0.10 / 0.30 | S T M | open weight; DeepInfra fp8 |
| `mistralai/mistral-small-3.2-24b-instruct` | 2025-06-20 | 131,072 | 16,384 | 0.075 / 0.20 | S T M | open weight; DeepInfra fp8, Parasail bf16 |
| `qwen/qwen3-235b-a22b-2507` | 2025-07-21 | 262,144 | 16,384 | 0.09 / 0.55 | S T M | open weight; DeepInfra, Parasail fp8 |
| `mistralai/mistral-large-2512` | 2025-12-01 | 262,144 | 209,715 | 0.50 / 1.50 | S T M | open weight flag set; Mistral, Bedrock |
| `cohere/command-a` | 2025-03-13 | 256,000 | 8,192 | 2.50 / 10.00 | S T M | |

Reasoning-capable:

| id | Listed | Context | Max out | $ in / out | S T M R | Mandatory reasoning |
|---|---|---|---|---|---|---|
| `google/gemini-2.5-flash-lite` | 2025-07-22 | 1,048,576 | 65,535 | 0.10 / 0.40 | S T M R | no |
| `anthropic/claude-haiku-4.5` | 2025-10-15 | 200,000 | 64,000 | 1.00 / 5.00 | - T M R | no |
| `anthropic/claude-sonnet-4.5` | 2025-09-29 | 1,000,000 | 64,000 | 3.00 / 15.00 | - T M R | no (Bedrock only) |
| `anthropic/claude-sonnet-4.6` | 2026-02-17 | 1,000,000 | 128,000 | 3.00 / 15.00 | - T M R | no |
| `anthropic/claude-opus-4.5` | 2025-11-24 | 200,000 | 64,000 | 5.00 / 25.00 | - T M R | no |
| `openai/gpt-5.1` | 2025-11-13 | 400,000 | 128,000 | 1.25 / 10.00 | S - M R | no; OpenAI shutdown 2027-04-01 |
| `openai/gpt-5.2` | 2025-12-10 | 400,000 | 128,000 | 1.75 / 14.00 | S - M R | no |
| `openai/gpt-5.4-mini` | 2026-03-17 | 400,000 | 128,000 | 0.75 / 4.50 | S - M R | no |
| `openai/gpt-5.4` | 2026-03-05 | 1,050,000 | 128,000 | 2.50 / 15.00 | S - M R | no |
| `google/gemini-3-flash-preview` | 2025-12-17 | 1,048,576 | 65,536 | 0.50 / 3.00 | S T M R | no |
| `google/gemini-3.1-flash-lite` | 2026-05-07 | 1,048,576 | 65,536 | 0.25 / 1.50 | S T M R | no |
| `deepseek/deepseek-r1-0528` | 2025-05-28 | 163,840 | 32,768 | 0.50 / 2.15 | S T M R | yes; open weight |
| `deepseek/deepseek-v3.2` | 2025-12-01 | 163,840 | 65,536 | 0.28 / 0.42 | S T M R | no; open weight |
| `deepseek/deepseek-v4-flash` | 2026-04-24 | 1,048,576 | 393,216 | 0.09 / 0.18 | S T M R | no; open weight |
| `qwen/qwen3-32b` | 2025-04-28 | 131,072 | 16,384 | 0.08 / 0.28 | S T M R | no; open weight |
| `z-ai/glm-4.6` | 2025-09-30 | 202,752 | 131,072 | 0.50 / 2.00 | S T M R | no; open weight (fp4 routes) |
| `z-ai/glm-4.7` | 2025-12-22 | 202,752 | 131,072 | 0.40 / 1.75 | S T M R | no; open weight (fp4 routes) |
| `moonshotai/kimi-k2.5` | 2026-01-27 | 262,144 | 235,929 | 0.50 / 2.50 | S T M R | no; open weight |
| `x-ai/grok-4.20` | 2026-03-31 | 2,000,000 | 1,800,000 | 1.25 / 2.50 | S T M R | no |
| `openai/gpt-oss-120b` | 2025-08-05 | 131,072 | 117,964 | 0.09 / 0.36 | S T M R | yes; open weight |

- Anthropic models on OpenRouter do not list `seed` on any route (Anthropic, Bedrock, Vertex, Azure); `anthropic/claude-opus-4.7` and later also drop `temperature`. — [catalogue](https://openrouter.ai/api/v1/models), [claude-sonnet-4.6 endpoints](https://openrouter.ai/api/v1/models/anthropic/claude-sonnet-4.6/endpoints)
- OpenAI GPT-5.x models do not list `temperature`; they list `seed` and (from 5.1 on) `max_tokens`. — [catalogue](https://openrouter.ai/api/v1/models)
- Reasoning is switched off with `reasoning: {effort: "none"}` or `enabled: false`, and its strength set with `effort` or `max_tokens` (one or the other). Models flagged `mandatory: true` in the catalogue reject `effort: "none"`. Reasoning tokens are billed as output even when excluded from the response. — [OpenRouter reasoning tokens](https://openrouter.ai/docs/guides/best-practices/reasoning-tokens)
- The catalogue embeds an Artificial Analysis `intelligence_index` for 275 entries. Values read today: Claude Fable 5.2 65, GPT-6.3 Astra 64, Gemini 4 Neon 62, Claude Opus 5 44, GPT-6 Sol 44, GLM-5.4 42, Claude Haiku 5.5 37, GPT-5.6 Terra 32, DeepSeek V4.1 Flash 32, GPT-5.6 Luna 24, DeepSeek V4 Pro 21, Claude Haiku 4.5 7, Gemini 3.1 Flash Lite Preview 6, Muse Glimmer 30B 6, Mistral Small 2603 4, Gemma 4 31B 4, gpt-oss-120b 4. No 2024 model has a value. — [catalogue](https://openrouter.ai/api/v1/models)

### Inferences
- On the catalogue's current index scale, a late-2025 mid-tier model such as Claude Haiku 4.5 scores 7 against 65 for the frontier, so models that were mid-tier a year ago now sit near the floor of that index. 2024 models are probably below the listed range; this supports treating late-2025 models as the lower-middle and mid-2026 models (GPT-5.6 Terra, GLM-5.3, DeepSeek V4.1 Flash, Haiku 5.5; index 30 to 37) as the true middle.
- Suggested middle anchors: one non-reasoning open-weight model (`deepseek/deepseek-chat-v3-0324` or `qwen/qwen3-235b-a22b-2507`), and one reasoning-capable model run with reasoning both off and on (`deepseek/deepseek-v3.2` cheaply, or `anthropic/claude-sonnet-4.6` / `google/gemini-3-flash-preview` as a known closed model). OpenAI 4.1/5/5.1 models are poor choices because of their shutdown dates.
- If exact repeatability matters, Anthropic (no `seed`) and GPT-5.x (no `temperature`) cannot both be fixed; open-weight models pinned to one provider can.

### Gaps
- The `intelligence_index` values are far lower than the Artificial Analysis numbers published for the same models in 2025, so the index has evidently been rescaled; I did not find or read the definition of the current version. Treat them as ordinal only.
- "Widely known" is my judgement; no usage ranking was read.

## Published results on hard reasoning benchmarks for the low-end candidates

### Takeaway
On benchmarks built in early 2025 the 2024 models sit close to the floor: 2.7% to 4.6% on Humanity's Last Exam for 2024 flagships, and near the random baseline on BIG-Bench Extra Hard for 8B models. Their scores rise steeply on easier items (40% to 80% on small ZebraLogic puzzles), so an easy level can lift them above 10 while hard levels leave them near zero.

### Cited Findings
- Humanity's Last Exam (2,500 questions), accuracy at release: GPT-4o 2.7%, Grok 2 3.0%, Claude 3.5 Sonnet 4.1%, Gemini 1.5 Pro 4.6%, Gemini 2.0 Flash Thinking 6.6%, o1 8.0%, DeepSeek R1 8.5% (text-only subset), o3-mini (high) 13.4% (text-only subset). Calibration error was 73% to 89% for all of them. — [HLE paper](https://arxiv.org/html/2501.14249)
- BIG-Bench Extra Hard, harmonic mean / micro average accuracy: random baseline 2.4 / 8.4; Qwen2.5 7B Instruct 3.0 / 12.5; Llama 3.1 8B Instruct 3.6 / 10.6; Gemma 2 27B 4.0 / 14.8; Gemma 3 4B 3.4 / 11.0; Gemma 3 12B 4.5 / 16.3; Gemma 3 27B 4.9 / 18.8; GPT-4o 6.0 / 22.3; Gemini 2.0 Flash-Lite 8.0 / 19.7; Gemini 2.0 Flash 9.8 / 23.9; DeepSeek R1 6.8 / 34.9; o3-mini (high) 44.8 / 54.2. — [BBEH paper](https://arxiv.org/html/2502.19187)
- ZebraLogic puzzle accuracy, overall (small / medium / large / x-large): o1 81.0 (97.2 / 92.1 / 78.0 / 42.5); DeepSeek R1 78.7 (98.4 / 95.7 / 73.5 / 28.5); Claude 3.5 Sonnet 36.2 (84.7 / 28.9 / 4.0 / 1.0); Llama 3.1 405B 32.6; GPT-4o 31.7 (80.0 / 19.6 / 2.5 / 0.5); Gemini 1.5 Pro 30.5; Mistral Large 2 29.0; Qwen2.5 72B 26.6 (72.5 / 12.1 / 0.0 / 0.0); Llama 3.1 70B 24.9 (67.8 / 10.4 / 1.5 / 0.0); DeepSeek V2.5 22.1; GPT-4o mini 20.1 (58.8 / 4.6 / 0.0 / 0.0); Gemma 2 27B 16.3 (46.6 / 5.0 / 0.0 / 0.0); Llama 3.1 8B 12.8 (39.4 / 0.7 / 0.0 / 0.0); Phi-3.5 mini 6.4 (19.4 / 0.7 / 0.0 / 0.0). — [ZebraLogic paper](https://arxiv.org/html/2502.01100)

### Inferences
- BBEH micro average is the closest published analogue to an overall score out of 100: Llama 3.1 8B at 10.6 is barely above the 8.4 random baseline, Gemma 2 27B is at 14.8 and GPT-4o at 22.3. A benchmark whose easiest level is as hard as BBEH would put an 8B 2024 model at or below the 10/100 target once chance is removed; the easy level needs to be nearer ZebraLogic "small" difficulty, where the same model gets about 40%.
- ZebraLogic shows the shape wanted for a five-level scale: non-reasoning 2024 models fall from 40% to 85% on the smallest puzzles to about zero on large ones, while reasoning models hold 28% to 42% at the hardest size. A 2024 8B model scoring roughly 40 / 1 / 0 / 0 across four sizes averages about 10 overall, which matches the stated target.
- Among 2024 models still served, the published ordering is consistent across the three benchmarks: GPT-4o > Qwen2.5 72B ≈ Llama 3.1 70B > GPT-4o mini > Gemma 2 27B > Llama 3.1 8B.

### Gaps
- No LiveBench reasoning figures could be confirmed: the search returned only aggregator tables without readable column headers, and the leaderboard itself was not read. The benchmark is described in [the LiveBench paper](https://arxiv.org/pdf/2406.19314).
- No published HLE, BBEH or ZebraLogic numbers were found this session for Mistral Nemo, Llama 3.3 70B, Phi-4, DeepSeek V3 or Command R; the papers above did not test them.
- The fetched HLE and BBEH pages were read only to 100,000 characters; later tables (for example models added after release) were not seen. Current-frontier scores on these benchmarks were not collected, so the gap is stated relative to early-2025 reasoning models, not to December 2026 models.

## Are any of the 12 named open-weight models also served on OpenRouter?

### Takeaway
Of the eight named models only gpt-oss-20b is served, and it has a bf16 route (DeepInfra) alongside many fp4 routes. The catalogue searches match Muse Glimmer 30B ("glimmer", bf16 routes), four Thinking Machines Inkling models ("inkling", fp4/nvfp4 only) and Ricursive Ripple 65B Preview ("ripple", Together, description says BF16); "xing" matches nothing.

### Cited Findings
- `openai/gpt-oss-20b` (Hugging Face `openai/gpt-oss-20b`; 131,072 context; reasoning mandatory; catalogue price 0.03 / 0.13). Endpoints: DeepInfra bf16 (0.03 / 0.14, and a flex tier at 0.024 / 0.112), Darkbloom fp4 (0.017 / 0.085), AkashML fp4, CoreWeave fp4, Parasail fp4, PrimeIntellect fp4, SiliconFlow fp8 (max out 8,192, no seed), Amazon Bedrock unknown (no seed), Groq unknown (0.17 / 0.36, max out 65,536). — [endpoints](https://openrouter.ai/api/v1/models/openai/gpt-oss-20b/endpoints), [catalogue](https://openrouter.ai/api/v1/models)
- "glimmer": `meta/muse-glimmer-30b` (Hugging Face `meta-models/Muse-Glimmer-30B`; described as a dense open-weight multimodal model distilled from Muse Spark; 131,072 context; reasoning mandatory; catalogue price 0.30 / 1.20; listed 2026-08-09). Endpoints: ModelRun bf16 (0.25 / 1.10, no seed), DeepInfra bf16 (0.30 / 1.20, max out 16,384, S T M), Together unknown (0.35 / 1.50 and a US route at 0.4375 / 1.875, no seed). — [endpoints](https://openrouter.ai/api/v1/models/meta/muse-glimmer-30b/endpoints), [catalogue](https://openrouter.ai/api/v1/models)
- "inkling": four Thinking Machines models, all mixture-of-experts. `thinkingmachines/inkling-2-mini` (3.4B active of 26.4B total; 0.06 / 0.24; nine endpoints, all fp4 or nvfp4: Chutes, Darkbloom, PrimeIntellect, NextBit, DeepInfra, Io Net, Inferact vLLM). `thinkingmachines/inkling-2-small` (17B active of 594B; 0.30 / 1.00; reasoning mandatory; fp4/nvfp4 or unknown). `thinkingmachines/inkling-small` (12B active of 276B; 0.45 / 1.20; DeepInfra fp4 only). `thinkingmachines/inkling` (41B active of 975B; 1.20 / 5.00; Modal nvfp4; the Together route showed 0% uptime). — [inkling-2-mini endpoints](https://openrouter.ai/api/v1/models/thinkingmachines/inkling-2-mini/endpoints), [inkling-2-small endpoints](https://openrouter.ai/api/v1/models/thinkingmachines/inkling-2-small/endpoints), [inkling-small endpoints](https://openrouter.ai/api/v1/models/thinkingmachines/inkling-small/endpoints), [inkling endpoints](https://openrouter.ai/api/v1/models/thinkingmachines/inkling/endpoints), [catalogue](https://openrouter.ai/api/v1/models)
- "ripple": `ricursiveai/ripple-65b-preview` (Hugging Face `ricursiveAI/Ripple-65B-Preview`; description: "a 65B model with native tool calling, served in BF16"; 131,072 context; 0.20 / 0.60; no seed; listed 2026-11-04). Single endpoint: Together, quantisation field "unknown", no recent uptime figure. — [endpoints](https://openrouter.ai/api/v1/models/ricursiveai/ripple-65b-preview/endpoints), [catalogue](https://openrouter.ai/api/v1/models)
- "xing": no id, name or Hugging Face id in the catalogue contains it. — [catalogue](https://openrouter.ai/api/v1/models)
- Not in the catalogue under any id containing "olmo", "jamba", "ai21", "trinity", "arcee", "falcon", "seed-oss", "horizon", "k2-" (other than Kimi) or "nanbeige". The only ByteDance open-weight entry is `bytedance/ui-tars-1.5-7b`; the `bytedance-seed/seed-2.0-*` entries are closed API models. — [catalogue](https://openrouter.ai/api/v1/models)
- Older relatives are known to OpenRouter but have no endpoints now: `ai21/jamba-mini-1.7`, `arcee-ai/trinity-mini` and `allenai/olmo-3.1-32b-think` each return a model record with an empty endpoint list. — [jamba-mini-1.7](https://openrouter.ai/api/v1/models/ai21/jamba-mini-1.7/endpoints), [trinity-mini](https://openrouter.ai/api/v1/models/arcee-ai/trinity-mini/endpoints), [olmo-3.1-32b-think](https://openrouter.ai/api/v1/models/allenai/olmo-3.1-32b-think/endpoints)

### Inferences
- A hosted full-precision versus local 4-bit comparison is possible today for gpt-oss-20b (pin DeepInfra bf16) and Muse Glimmer 30B (pin DeepInfra or ModelRun bf16), and probably for Ripple 65B Preview (the description says BF16 but the endpoint field does not confirm it).
- gpt-oss-20b also allows a hosted-fp4 versus local-4-bit check (several fp4 providers), which separates the effect of quantisation from the effect of the serving stack.
- Whether the "inkling" match is the intended model depends on which Inkling is in the local set; Inkling 2 Mini (26.4B total) is the only one in a locally runnable size class, and it is served only at 4-bit, so it offers no full-precision comparison.
- Arcee Trinity Mini and Olmo 3.1 32B were hosted once (in the "Think" variant for Olmo) and have been withdrawn; they cannot be compared now.

### Gaps
- I could not confirm that the catalogue's Muse Glimmer 30B, Inkling and Ripple 65B Preview are the same models as the four unnamed ones on the local list; only the search-term matches are established.
- Jamba2 Mini, Falcon-H1 34B, Seed-OSS 36B, K2 Horizon 32B and Nanbeige 4.3 33B were checked by catalogue string search only; I did not probe guessed ids for retired records.

## Rough cost of one calibration run per model

### Takeaway
At 450 requests with 5,000 input tokens each (2.25M input tokens) and 2,000 to 8,000 output tokens each (0.9M to 3.6M output tokens), every low-end open-weight candidate costs under 5 USD per run and most under 1 USD; mid anchors range from about 1 USD (DeepSeek V3.2) to 20 to 60 USD (Claude Sonnet 4.6, GPT-5.4).

### Cited Findings

Computed from catalogue headline prices read 2026-12-13 ([catalogue](https://openrouter.ai/api/v1/models)): cost = 2.25 × input price + (0.9 to 3.6) × output price.

| Model | Low (2k out) USD | High (8k out) USD | Caveat |
|---|---|---|---|
| `mistralai/mistral-nemo` | 0.09 | 0.17 | |
| `meta-llama/llama-3.1-8b-instruct` | 0.18 | 0.40 | |
| `meta-llama/llama-3.2-3b-instruct` | 0.41 | 1.30 | |
| `cohere/command-r7b-12-2024` | 0.22 | 0.62 | output capped at 4,000 |
| `amazon/nova-micro-v1` | 0.20 | 0.58 | output capped at 5,120 |
| `amazon/nova-lite-v1` | 0.35 | 1.00 | output capped at 5,120 |
| `microsoft/phi-4` | 0.28 | 0.66 | 16,384 context; expires 2026-12-31 |
| `openai/gpt-4o-mini` | 0.88 | 2.50 | shutdown 2027-01-14 |
| `cohere/command-r-08-2024` | 0.88 | 2.50 | output capped at 4,000 |
| `qwen/qwen-2.5-72b-instruct` | 1.17 | 2.25 | 32,768 context |
| `deepseek/deepseek-chat` (V3) | 1.52 | 3.92 | |
| `meta-llama/llama-3.3-70b-instruct` | 2.04 | 4.17 | 0.94 to 1.38 on the DeepInfra fp8 route |
| `google/gemma-2-27b-it` | 2.05 | 3.80 | cannot fit: 8,192 context, 2,048 out |
| `meta-llama/llama-3.1-70b-instruct` | 2.27 | 4.21 | output capped at 8,192 |
| `amazon/nova-pro-v1` | 4.68 | 13.32 | output capped at 5,120 |
| `openai/gpt-4o` | 14.62 | 41.62 | shutdown 2027-01-14 |
| `cohere/command-r-plus-08-2024` | 14.62 | 41.62 | output capped at 4,000 |
| `mistralai/mistral-small-24b-instruct-2501` | 0.18 | 0.40 | |
| `google/gemma-3-12b-it` | 0.25 | 0.65 | |
| `google/gemma-3-27b-it` | 0.32 | 0.76 | |
| `openai/gpt-oss-20b` | 0.18 | 0.54 | reasoning mandatory |
| `openai/gpt-oss-120b` | 0.53 | 1.50 | reasoning mandatory |
| `thinkingmachines/inkling-2-mini` | 0.35 | 1.00 | |
| `ricursiveai/ripple-65b-preview` | 0.99 | 2.61 | |
| `meta/muse-glimmer-30b` | 1.75 | 4.99 | reasoning mandatory |
| `mistralai/mistral-small-3.2-24b-instruct` | 0.35 | 0.89 | |
| `deepseek/deepseek-v4-flash` | 0.36 | 0.85 | |
| `qwen/qwen3-32b` | 0.43 | 1.19 | |
| `google/gemini-2.5-flash-lite` | 0.58 | 1.67 | |
| `qwen/qwen3-235b-a22b-2507` | 0.70 | 2.18 | |
| `deepseek/deepseek-v3.2` | 1.01 | 2.14 | |
| `deepseek/deepseek-chat-v3-0324` | 1.46 | 4.16 | |
| `meta-llama/llama-4-maverick` | 1.69 | 4.39 | |
| `google/gemini-3.1-flash-lite` | 1.91 | 5.96 | |
| `openai/gpt-4.1-mini` | 2.34 | 6.66 | shutdown 2027-01-14 |
| `z-ai/glm-4.7` | 2.47 | 7.20 | |
| `mistralai/mistral-large-2512` | 2.48 | 6.53 | |
| `z-ai/glm-4.6` | 2.92 | 8.32 | |
| `deepseek/deepseek-r1-0528` | 3.06 | 8.87 | reasoning mandatory |
| `moonshotai/kimi-k2.5` | 3.38 | 10.12 | |
| `google/gemini-3-flash-preview` | 3.83 | 11.93 | |
| `x-ai/grok-4.20` | 5.06 | 11.81 | |
| `openai/gpt-5.4-mini` | 5.74 | 17.89 | |
| `anthropic/claude-haiku-4.5` | 6.75 | 20.25 | |
| `openai/gpt-4.1` | 11.70 | 33.30 | shutdown 2027-01-14 |
| `openai/gpt-5.1` | 11.81 | 38.81 | shutdown 2027-04-01 |
| `openai/gpt-5.2` | 16.54 | 54.34 | |
| `openai/gpt-5.4` | 19.12 | 59.62 | |
| `anthropic/claude-sonnet-4.5` / `4.6` | 20.25 | 60.75 | |
| `anthropic/claude-opus-4.5` | 33.75 | 101.25 | |

- Reasoning tokens are billed as output tokens. — [OpenRouter reasoning tokens](https://openrouter.ai/docs/guides/best-practices/reasoning-tokens)

### Inferences
- A set of three low-end models (Mistral Nemo, Llama 3.1 8B, Llama 3.3 70B) plus two mid anchors (DeepSeek V3-0324 non-reasoning, DeepSeek V3.2 with reasoning) costs about 5 to 12 USD per calibration run in total at headline prices; replacing a mid anchor with Claude Sonnet 4.6 adds 20 to 61 USD.
- For reasoning models the 8,000-token figure should be treated as the realistic case, not the ceiling, since thinking counts as output.
- Pinning a specific provider or quantisation changes the price: for example Llama 3.1 8B is 0.02 / 0.04 at fp8 (DeepInfra) and 0.22 / 0.22 at bf16 (CoreWeave), about five to ten times more.

### Gaps
- Costs use the catalogue headline price (the top provider's), not a pinned provider's, and ignore cached-input discounts, batch variants and retries.
- Actual token counts are the brief's estimates; nothing was run and no API key was used.
