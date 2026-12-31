# Synthesizer checkpoint candidates (24B-70B class, one per lineage)

Looked up 2026-12-12 from the Hugging Face hub (`HfApi.model_info(..., files_metadata=True)`, model-card READMEs). No weights downloaded.

## Summary

| Lineage | Recommended repo | Stored params | Type | Licence / gated | GGUF (4-bit file, size) | Blocker / caveat |
|---|---|---|---|---|---|---|
| Qwen | `Qwen/Qwen3.5-27B` (same generation as the 9B); newest is `Qwen/Qwen3.8-27B` | 27.78B (both) | dense, image+text | apache-2.0 / no | No official GGUF. 3.5: `unsloth/Qwen3.5-27B-GGUF` `Qwen3.5-27B-Q4_K_M.gguf` 16.74 GB. 3.8: `unsloth/Qwen3.8-27B-GGUF` `Qwen3.8-27B-UD-Q4_K_M.gguf` 16.56 GB | Thinking on by default (3.8 card); disable with `enable_thinking=False` |
| Gemma 4 | `google/gemma-4-31B-it` | 31.27B | dense, image+text | apache-2.0 (card links Gemma 4 licence page) / no | Official `google/gemma-4-31B-it-qat-q4_0-gguf` `gemma-4-31B_q4_0-it.gguf` 17.65 GB | None found. Thinking is opt-in |
| Granite 4.x | `ibm-granite/granite-4.1-30b` | 28.87B | dense, text | apache-2.0 / no | Official `ibm-granite/granite-4.1-30b-GGUF` `granite-4.1-30b-Q4_K_M.gguf` 17.49 GB | None found. Newer 4.2-30b thinks by default |
| Mistral | `mistralai/Mistral-Small-3.2-24B-Instruct-2506` | 24.01B | dense, image+text | apache-2.0 / no | No official GGUF. `unsloth/Mistral-Small-3.2-24B-Instruct-2506-GGUF` `...-Q4_K_M.gguf` 14.33 GB | Not a Ministral 3 sibling (Ministral 3 stops at 14B); sits at the bottom edge of the band |
| llm-jp | `llm-jp/llm-jp-4-33b-thinking` | 33.22B | dense, text | apache-2.0 / no | Official `llm-jp/llm-jp-4-33b-thinking-gguf` `llm-jp-4-33b-thinking-Q4_K_M.gguf` 20.16 GB | No `-instruct` model in band, only `-thinking`; ja/en; custom tokenizer code; 4.1 GGUF card requires a llama.cpp fork |
| GLM | `zai-org/GLM-4-32B-0414` | 32.57B | dense, text | mit / no | No official GGUF. `unsloth/GLM-4-32B-0414-GGUF` `GLM-4-32B-0414-Q4_K_M.gguf` 19.68 GB | None found. zh/en focus |
| Nemotron | `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16` (not the v2 generation) | 31.58B (hub total, see note) | MoE (A3B), text | OpenMDW-1.1 / no | `ggml-org/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GGUF` `...-Q4_0.gguf` 18.90 GB (no Q4_K_M there; bartowski Q4_K_M is 25.48 GB) | Nothing in band from the Nano-v2 generation; thinking on by default; non-standard licence |

Lineages with no in-band model of the same generation as the small model: **Mistral** (Ministral 3 tops out at 14B; next up is 119B) and **Nemotron** (v2 generation is 9B and 12B only). Both have in-band models from adjacent generations, listed above. **llm-jp** has in-band models but none is an `-instruct` variant.

All Q4 files above are 14-26 GB, and all BF16 safetensors sets are 52-100 GB, so memory on a 128 GB machine is not the constraint for any of them.

## What is and is not verified

Verified from the hub API today: repo ids, main revision shas, `created_at` dates, gated flag, licence tag, safetensors parameter totals, architecture class, `custom_code` tag, GGUF file names and sizes, download counts used to pick the community GGUF repo.

Read from model cards (not independently tested): thinking-mode defaults, language lists, context lengths, the llama.cpp fork requirement for llm-jp-4.1.

Not verified: that any of these GGUFs load in the llama.cpp build on the target machine, or that the safetensors load in the installed vLLM; the full text of the non-standard licences (OpenMDW-1.1, NVIDIA Open Model License); whether transformers loading of the llm-jp repos needs `trust_remote_code` (they ship `.py` tokenizer files but carry no `custom_code` tag). "Official" for a GGUF repo means only that it sits under the lab's hub organisation.

Dates are hub repo creation dates. Model cards sometimes give a later public release date (noted where seen).

## 1. Qwen

No `Qwen/*-GGUF` repo exists for Qwen3.5-27B or Qwen3.8-27B (`Qwen/Qwen3.8-27B-GGUF` and `Qwen/Qwen3.5-27B-GGUF` both return 404; the org listing shows only FP8 and GPTQ-Int4 variants). The known Qwen3.8-27B GGUFs are community repos.

| Repo | Revision | Created | Params | Type | Licence |
|---|---|---|---|---|---|
| `Qwen/Qwen3.5-27B` | `81a287ca484a5e71148f5beb7f367bb5286d70f9` | 2026-02-24 | 27,781,427,952 | dense, image-text-to-text | apache-2.0, not gated |
| `Qwen/Qwen3.6-27B` | `1cda14dd71a3f47115850eb790f416f165da1cb5` | 2026-04-21 | 27,781,427,952 | dense, image-text-to-text | apache-2.0, not gated |
| `Qwen/Qwen3.8-27B` | `37561816e66b5b9153b1b64c10968c18c1e6f4a0` | 2026-08-05 | 27,781,427,952 | dense, image-text-to-text | apache-2.0, not gated |
| `Qwen/Qwen3.5-35B-A3B` | `2508b2437e382c605eb0fc52b83f5545960f6b4a` | 2026-02-24 | 35,951,822,704 | MoE, image-text-to-text | apache-2.0, not gated |
| `Qwen/Qwen3.6-35B-A3B` | `345d467b117d1fd5eda9b879a5988de9ae5f47a7` | 2026-04-15 | 35,951,822,704 | MoE, image-text-to-text | apache-2.0, not gated |

- All three 27B models use `Qwen3_5ForConditionalGeneration` (`model_type: qwen3_5`), no `custom_code` tag. BF16 safetensors 55.56 GB (27B), 71.90 GB (35B-A3B).
- Multimodal: text-only serving works without the mmproj file in llama.cpp.
- Qwen3.8 card: thinking mode on by default, `reasoning_effort` xhigh by default; disable with `chat_template_kwargs: {"enable_thinking": false}`. Native context 262,144.
- GGUF, community only:
  - `unsloth/Qwen3.8-27B-GGUF` @ `4af51b3542f775b0a8e4b310bfb3f17e01c306c9` (9.2M downloads, most downloaded): `Qwen3.8-27B-UD-Q4_K_M.gguf` 16.56 GB, `Qwen3.8-27B-Q4_0.gguf` 16.06 GB. There is no plain `Q4_K_M` file, only the `UD-` variant.
  - `bartowski/Qwen3.8-27B-GGUF` @ `87410e7b9a5c21e6ca70c0c9cc5237de909fe621`: `Qwen3.8-27B-Q4_K_M.gguf` 17.44 GB.
  - `unsloth/Qwen3.5-27B-GGUF` @ `3221f178a6b842d04f1fb42f1c413534adcc0a6a`: `Qwen3.5-27B-Q4_K_M.gguf` 16.74 GB.
  - `unsloth/Qwen3.6-27B-GGUF` @ `82d411acf4a06cfb8d9b073a5211bf410bfc29bf`: `Qwen3.6-27B-Q4_K_M.gguf` 16.82 GB.
  - `unsloth/Qwen3.5-35B-A3B-GGUF` @ `bc014a17be43adabd7066b7a86075ff935c6a4e2`: `Qwen3.5-35B-A3B-Q4_K_M.gguf` 22.02 GB.
  - `unsloth/Qwen3.6-35B-A3B-GGUF` @ `a483e9e6cbd595906af30beda3187c2663a1118c`: `Qwen3.6-35B-A3B-UD-Q4_K_M.gguf` 22.13 GB.
- Choice: Qwen3.5-27B is the exact generation match for Qwen3.5-9B; Qwen3.8-27B is the newest and same architecture class and size. Out-of-band neighbours: Qwen3.5-9B below, Qwen3.5-122B-A10B above.

Sources: https://huggingface.co/Qwen/Qwen3.5-27B , https://huggingface.co/Qwen/Qwen3.8-27B , https://huggingface.co/unsloth/Qwen3.8-27B-GGUF , https://huggingface.co/bartowski/Qwen3.8-27B-GGUF , https://huggingface.co/unsloth/Qwen3.5-27B-GGUF

## 2. Google Gemma 4

| Repo | Revision | Created | Params | Type | Licence |
|---|---|---|---|---|---|
| `google/gemma-4-31B-it` | `842da3794eaa0b77d5f08bae87a17459d91ff475` | 2026-03-11 | 31,273,088,876 | dense, image-text-to-text | apache-2.0, not gated |
| `google/gemma-4-26B-A4B-it` | `4d7ae4984b7db7de8f8457170b3f1a419ee76d52` | 2026-03-11 | 25,805,936,206 | MoE, image-text-to-text | apache-2.0, not gated |

- Licence tag is `apache-2.0` with `license_link` https://ai.google.dev/gemma/docs/gemma_4_license . Not gated (unlike earlier Gemma generations).
- `Gemma4ForConditionalGeneration`, no `custom_code`. BF16 safetensors 62.55 GB (31B), 51.61 GB (26B-A4B). Context 256K per card.
- Thinking is opt-in (`<|think|>` token in the system prompt / `enable_thinking=True`). Card notes that with thinking off the 26B/31B models still emit an empty thought block.
- Official GGUF (QAT, Q4_0 only):
  - `google/gemma-4-31B-it-qat-q4_0-gguf` @ `59dde24573e7e61570dba08b18a2e1fe246955ed`: `gemma-4-31B_q4_0-it.gguf` 17.65 GB (+ `gemma-4-31B-it-mmproj.gguf` 1.20 GB).
  - `google/gemma-4-26B-A4B-it-qat-q4_0-gguf` @ `d1c082be9cf3c8a514acf63b8761f4b41935842e`: `gemma-4-26B_q4_0-it.gguf` 14.44 GB.
  - These are quantised from the separate QAT checkpoints (`...-qat-q4_0-unquantized`), not from the main `-it` repo.
- Community Q4_K_M (quantised from the main `-it` weights):
  - `unsloth/gemma-4-31B-it-GGUF` @ `c1ac76e99d5513b141e8adde7288b85c3f9c32ec`: `gemma-4-31B-it-Q4_K_M.gguf` 18.32 GB.
  - `unsloth/gemma-4-26B-A4B-it-GGUF` @ `c099eb48e663fd284577b04978a94ffccb261841`: `gemma-4-26B-A4B-it-UD-Q4_K_M.gguf` 16.95 GB.

Sources: https://huggingface.co/google/gemma-4-31B-it , https://huggingface.co/google/gemma-4-26B-A4B-it , https://huggingface.co/google/gemma-4-31B-it-qat-q4_0-gguf , https://huggingface.co/unsloth/gemma-4-31B-it-GGUF

## 3. IBM Granite 4.x

| Repo | Revision | Created | Params | Type | Licence |
|---|---|---|---|---|---|
| `ibm-granite/granite-4.1-30b` | `4fae6278f7132abf5e971f9de49ebbad09c54cce` | 2026-04-06 (card: released 2026-04-29) | 28,865,728,512 | dense, text | apache-2.0, not gated |
| `ibm-granite/granite-4.2-30b` | `9e668ce1c538387ef24d3644e9b0606647762636` | 2026-08-07 (card: released 2026-08-25) | 29,276,770,304 | dense, text | apache-2.0, not gated |
| `ibm-granite/granite-4.0-h-small` | `b8c0982bab7fde4eb48110f5a069527c008fab39` | 2025-09-16 | 32,207,337,984 | MoE hybrid (`GraniteMoeHybridForCausalLM`), text | apache-2.0, not gated |

- 4.1-30b is the generation match for granite-4.1-8b and is a plain instruct model. `GraniteForCausalLM`, no `custom_code`. BF16 safetensors 57.73 GB. Languages: en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh.
- 4.2-30b is finetuned from `granite-4.1-30b-base`; the card calls it a reasoning model with thinking on by default (`enable_thinking=False` gives non-thinking mode). The repo ships `granite_thinking_parser.py` (a serving-side parser, no `custom_code` tag). BF16 58.55 GB.
- Official GGUF:
  - `ibm-granite/granite-4.1-30b-GGUF` @ `26a44ffe9923eea39af3ad811b56c9b0071e4347`: `granite-4.1-30b-Q4_K_M.gguf` 17.49 GB.
  - `ibm-granite/granite-4.2-30b-GGUF` @ `b9528693a048ec5dd5a93a5ffd08595e71aa66b7`: `granite-4.2-30b-Q4_K_M.gguf` 17.72 GB.
  - `ibm-granite/granite-4.0-h-small-GGUF` @ `6522095069a86fc3186b8632850e4373dd850cac`: `granite-4.0-h-small-Q4_K_M.gguf` 19.48 GB.
- Also in the org: `granite-switch-4.1-30b` (2026-10-14), not examined.

Sources: https://huggingface.co/ibm-granite/granite-4.1-30b , https://huggingface.co/ibm-granite/granite-4.2-30b , https://huggingface.co/ibm-granite/granite-4.1-30b-GGUF , https://huggingface.co/ibm-granite/granite-4.2-30b-GGUF

## 4. Mistral

The Ministral 3 (2512) family ships nothing in 24B-70B: its sizes are 3B, 8B and 14B. Nearest below: `mistralai/Ministral-3-14B-Instruct-2512` (13,945,031,680 params, rev `d5c22c88d8d86ab6a1eb7a0a804720a111810dee`). Nearest above in the current general line: `mistralai/Mistral-Small-4-119B-2603` (119,401,317,376 params, rev `7ecb947bde3885a67436a956c76681660eb32456`, created 2026-01-23, apache-2.0).

In-band models from the same lab are all the 24B "Small 3.x" base, at the bottom edge of the band:

| Repo | Revision | Created | Params | Type | Licence |
|---|---|---|---|---|---|
| `mistralai/Mistral-Small-3.2-24B-Instruct-2506` | `95a6d26c4bfb886c58daf9d3f7332c857cb27b43` | 2025-06-19 | 24,011,361,280 | dense, image+text | apache-2.0, not gated |
| `mistralai/Devstral-Small-2-24B-Instruct-2512` | `d9ff3a2e073c5593f4d4fef4513eb067e862839f` | 2025-11-28 | 24,011,361,280 | dense, image+text, coding-tuned | apache-2.0, not gated |
| `mistralai/Magistral-Small-2509` | `a31cc96ab10cf19bc42c628fedf1e359e0853c49` | 2025-09-12 | 24,011,361,280 | dense, image+text, reasoning-tuned | apache-2.0, not gated |

- All `Mistral3ForConditionalGeneration`, no `custom_code`. Mistral-Small-3.2 is the general chat/instruct one; it predates Ministral 3 by about five months.
- Devstral-Small-2 shares the 2512 release with Ministral 3 but is a coding model, and its main repo stores most weights as FP8 (`F8_E4M3` 22.2B of 24.0B params).
- The Mistral-Small-3.2 repo holds 96.05 GB of safetensors for a 24.0B BF16 model (about 48 GB expected), so it evidently contains two copies of the weights; filter files if pulling safetensors.
- Card asks for vLLM >= 0.9.1 for safetensors serving.
- GGUF: no official repo for Mistral-Small-3.2.
  - `unsloth/Mistral-Small-3.2-24B-Instruct-2506-GGUF` @ `b750ec2299225e492f1bd27cab88a0a595fa848f` (most downloaded): `Mistral-Small-3.2-24B-Instruct-2506-Q4_K_M.gguf` 14.33 GB.
  - `bartowski/mistralai_Mistral-Small-3.2-24B-Instruct-2506-GGUF` @ `b3592d09be469bedab6be51f577824b3b6b76ba1`: `mistralai_Mistral-Small-3.2-24B-Instruct-2506-Q4_K_M.gguf` 14.33 GB.
  - Official for the reasoning variant: `mistralai/Magistral-Small-2509-GGUF` @ `429b90d8a8f0037241db6fab46a20b0f90859b03`: `Magistral-Small-2509-Q4_K_M.gguf` 14.33 GB.
  - `unsloth/Devstral-Small-2-24B-Instruct-2512-GGUF` @ `6e458b8add42681bfd023de5eab93637694aaf82`: `Devstral-Small-2-24B-Instruct-2512-Q4_K_M.gguf` 14.33 GB.

Sources: https://huggingface.co/mistralai/Mistral-Small-3.2-24B-Instruct-2506 , https://huggingface.co/mistralai/Devstral-Small-2-24B-Instruct-2512 , https://huggingface.co/mistralai/Magistral-Small-2509 , https://huggingface.co/mistralai/Mistral-Small-4-119B-2603 , https://huggingface.co/unsloth/Mistral-Small-3.2-24B-Instruct-2506-GGUF

## 5. NII llm-jp

There is no `-instruct` checkpoint in band. `llm-jp-4-8b-instruct` is the only instruct model in the llm-jp-4 generation; the larger llm-jp-4 and 4.1 models are `-thinking` (reasoning, Harmony-style chat template with `reasoning_effort` low/medium/high) or `-base`.

| Repo | Revision | Created | Params | Type | Licence |
|---|---|---|---|---|---|
| `llm-jp/llm-jp-4-33b-thinking` | `9e6928628594b205bd3ccd93c2813064aa53fe97` | 2026-08-14 | 33,219,548,160 | dense (`LlamaForCausalLM`), text | apache-2.0, not gated |
| `llm-jp/llm-jp-4.1-33b-thinking` | `de581ee4353568c480d47129948d1be99f02f4ff` | 2026-09-16 | 33,219,548,160 | dense (`LlamaForCausalLM`), text | apache-2.0, not gated |
| `llm-jp/llm-jp-4-32b-a3b-thinking` | `30b90b28539c2d02f23b732a10c846b814730a50` | 2026-03-16 | 32,139,028,992 | MoE (`Qwen3MoeForCausalLM`, 3.8B active), text | apache-2.0, not gated |
| `llm-jp/llm-jp-4.1-32b-a3b-thinking` | `cda260706786758045e5e96bf4d738bbc01155b5` | 2026-09-16 | 32,139,028,992 | MoE, text | apache-2.0, not gated |

- Languages en and ja; context 65,536 (card). BF16 safetensors 66.44 GB (33b), 64.28 GB (32b-a3b).
- Repos ship `llmjp4_tokenizer.py` (and `llmjp4_harmony.py` on all but `llm-jp-4-33b-thinking`). No `custom_code` tag; whether transformers/vLLM loading needs `trust_remote_code` is not verified. The card says the tokenizer is not the one the `openai-harmony` library assumes and points to https://github.com/llm-jp/llm-jp-4-cookbook .
- Cards describe these as research and development models "not intended for direct use in production services". Licence itself is apache-2.0 with no research-use restriction.
- Whether thinking can be switched fully off is not stated in the cards read; only `reasoning_effort` levels are mentioned.
- Official GGUF (each repo has only BF16 and Q4_K_M):
  - `llm-jp/llm-jp-4-33b-thinking-gguf` @ `5cc3036af53ec184bf862a30ef2961e880aeb81f`: `llm-jp-4-33b-thinking-Q4_K_M.gguf` 20.16 GB. Its card does not mention a fork.
  - `llm-jp/llm-jp-4.1-33b-thinking-gguf` @ `f91445c4ac24e9b75357681017f955e7e14bbca2`: `llm-jp-4.1-33b-thinking-Q4_K_M.gguf` 20.41 GB. Card: running with llama.cpp "currently requires a fork" (https://github.com/llm-jp/llama.cpp/tree/llmjp-harmony-handler); upstream chat parsing fails.
  - `llm-jp/llm-jp-4-32b-a3b-thinking-gguf` @ `5ada7661ce60f4c27d3f008127ebfb8d738d5dff`: `llm-jp-4-32b-a3b-thinking-Q4_K_M.gguf` 21.40 GB.
  - `llm-jp/llm-jp-4.1-32b-a3b-thinking-gguf` @ `6feaa2826eb1db59605323945c281a4de764e77d`: `llm-jp-4.1-32b-a3b-thinking-Q4_K_M.gguf` 21.52 GB.
- Older instruct alternatives are both out of band: `llm-jp/llm-jp-3.1-13b-instruct4` (13,707,924,480, rev `da86a55d7a754d1a45bc2d860f8548841a84f42f`) below, and `llm-jp/llm-jp-3.1-8x13b-instruct4` (73,163,822,080, Mixtral-style MoE, rev `d1ee76f9439f045e4499551c4dd686e9b4001c8f`, created 2025-05-23, apache-2.0) just above 70B. No GGUF looked up for these.
- Recommendation is `llm-jp-4-33b-thinking` because it is the llm-jp-4 generation (matching the 8b-instruct) and its GGUF card carries no fork requirement. This should be tested on upstream llama.cpp before relying on it, since the 4.1 fork note is about tokenizer handling that the two generations appear to share.

Sources: https://huggingface.co/llm-jp/llm-jp-4-33b-thinking , https://huggingface.co/llm-jp/llm-jp-4.1-33b-thinking , https://huggingface.co/llm-jp/llm-jp-4-33b-thinking-gguf , https://huggingface.co/llm-jp/llm-jp-4.1-33b-thinking-gguf , https://huggingface.co/llm-jp/llm-jp-4-32b-a3b-thinking

## 6. Zhipu / Z.ai GLM

The org is now `zai-org` (GLM-4-9B-0414 lives at `zai-org/GLM-4-9B-0414`, rev `645b8482494e31b6b752272bf7f7f273ef0f3caf`, 9,400,279,040 params).

| Repo | Revision | Created | Params | Type | Licence |
|---|---|---|---|---|---|
| `zai-org/GLM-4-32B-0414` | `077b5c2f5c43bd3239fd605a0600229e8facbd4a` | 2025-04-07 | 32,566,081,536 | dense (`Glm4ForCausalLM`), text | mit, not gated |
| `zai-org/GLM-Z1-32B-0414` | `8eb2858992c1f749e2a6d4075455decc2484722d` | 2025-04-08 | 32,566,081,536 | dense, text, reasoning variant | mit, not gated |
| `zai-org/GLM-4.7-Flash` | `7dd20894a642a0aa287e9827cb1a1f7f91386b67` | 2026-01-19 | 31,221,488,576 | MoE 30B-A3B (`Glm4MoeLiteForCausalLM`), text | mit, not gated |

- GLM-4-32B-0414 is the exact generation and architecture match for GLM-4-9B-0414. No `custom_code`. BF16 safetensors 65.13 GB. Languages zh, en.
- GLM-4.7-Flash is the newest in-band GLM. Its card installs vLLM nightly and transformers from git, so it needs recent serving stacks; it has a thinking mode.
- Later GLM releases are out of band: `GLM-4.5-Air` 110.5B, `GLM-5.3-Flash` 321.3B.
- GGUF: no official repo.
  - `unsloth/GLM-4-32B-0414-GGUF` @ `13abb7e80567c1c28bbea7f04eb386b7bf10f99b` (most downloaded): `GLM-4-32B-0414-Q4_K_M.gguf` 19.68 GB.
  - `bartowski/THUDM_GLM-4-32B-0414-GGUF` also exists (not inspected).
  - `unsloth/GLM-4.7-Flash-GGUF` @ `0d32489ecb9db6d2a4fc93bd27ef01519f95474d`: `GLM-4.7-Flash-Q4_K_M.gguf` 18.31 GB.

Sources: https://huggingface.co/zai-org/GLM-4-32B-0414 , https://huggingface.co/zai-org/GLM-4.7-Flash , https://huggingface.co/unsloth/GLM-4-32B-0414-GGUF , https://huggingface.co/unsloth/GLM-4.7-Flash-GGUF

## 7. NVIDIA Nemotron

The Nano v2 generation ships nothing in band: it is `NVIDIA-Nemotron-Nano-9B-v2` (8,888,227,328 params, rev `6533e8de2c68e4536bf7c411d7a3ce5734111476`) and `NVIDIA-Nemotron-Nano-12B-v2` (12,310,001,152 params, rev `f428df0ec725fed457b89cfca54dc26500fb88c1`, the 9B's parent). Later generations and an earlier Llama-derived model are in band:

| Repo | Revision | Created | Params | Type | Licence |
|---|---|---|---|---|---|
| `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16` | `a9904d24bcc1d289a1950fa9d2b978c47cf903b9` | 2026-08-01 | 31,577,937,344 (hub total) | MoE A3B (`NemotronHForCausalLM`), text | `other`: OpenMDW-1.1, not gated |
| `nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16` | `bf77c3174f68ad409e1c2aa60daeb46e32d1c606` | 2025-12-04 | 31,577,937,344 | MoE A3B (`NemotronHForCausalLM`), text | `other`: NVIDIA Nemotron Open Model License, not gated |
| `nvidia/Llama-3_3-Nemotron-Super-49B-v1_5` | `420ba7d28211abf116b8b103ab700d92619daf98` | 2025-07-25 | 49,867,145,216 | dense (`DeciLMForCausalLM`, NAS-pruned Llama 3.3 70B), text | `other`: NVIDIA Open Model License, not gated |

- 3.5-Lightning: same `nemotron_h` architecture family as Nano-9B-v2; no `custom_code` tag (loads with stock transformers). Hub metadata is internally inconsistent: `total` is 31,577,937,344 but the per-dtype breakdown sums to 32,913,266,240 (probably the MTP layers; not resolved). BF16 safetensors 65.83 GB. Thinking configurable, `enable_thinking=True/False`. Card says the BF16 release is "intended primarily for customization and post-training rather than direct production inference" and names vLLM v0.27.1. Languages en, es, fr, de, it, ja. Card states ready for commercial use.
- 3-Nano-30B-A3B: tagged `custom_code` with `auto_map` to `modeling_nemotron_h.py`, so transformers loading needs `trust_remote_code`; thinking on by default. BF16 63.16 GB.
- Super-49B-v1_5: tagged `custom_code` (`modeling_decilm.py`), English only, reasoning on by default (`/no_think` in system prompt turns it off), Llama 3.3 derivative so Meta's Llama licence terms may also apply (not checked). BF16 99.73 GB.
- Just above band: `nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16` (74,885,081,096 params, multimodal, `custom_code`, rev `e09a4cedb1787db1760375ee5539f222cae0c672`), with an official GGUF `nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB-GGUF` (`NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB.gguf` 22.02 GB, rev `e0fecb69cb3e5e4c5e8a056fa2aec98c78e91246`).
- GGUF: no `nvidia/` GGUF repo for the three in-band models.
  - `ggml-org/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GGUF` @ `75d8aba6a80eb9481ae3802f39ed8abb06d6e2e0` (most downloaded, llama.cpp maintainers' org): `NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Q4_0.gguf` 18.90 GB. No Q4_K_M file in this repo.
  - `bartowski/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GGUF` @ `f0eec2267ae843d9eb21ea3926ab0046da0a8628`: `...-Q4_K_M.gguf` 25.48 GB, `...-Q4_0.gguf` 19.06 GB.
  - `unsloth/Nemotron-3-Nano-30B-A3B-GGUF` @ `9ad8b366c308f931b2a96b9306f0b41aef9cd405`: `Nemotron-3-Nano-30B-A3B-Q4_K_M.gguf` 24.57 GB, `...-Q4_0.gguf` 18.21 GB.
  - `unsloth/Llama-3_3-Nemotron-Super-49B-v1_5-GGUF` @ `cae8fb480126298d35cac575f77d68e3d4fc26a8`: `Llama-3_3-Nemotron-Super-49B-v1_5-Q4_K_M.gguf` 30.22 GB.
  - The Q4_K_M files for the A3B models are about 6 GB larger than Q4_0, unlike every other model here; use Q4_0 if a 4-bit footprint is wanted.

Sources: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 , https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 , https://huggingface.co/nvidia/Llama-3_3-Nemotron-Super-49B-v1_5 , https://huggingface.co/ggml-org/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GGUF , https://openmdw.ai/license/1-1/
