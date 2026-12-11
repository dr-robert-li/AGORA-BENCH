# Exhaustive sweep, part 1 of 4 ("01-ai" to "d9021001"): eligible-model profiles

Checked 2026-12-12. 213 input rows; verdicts are in `triage_part1.csv`. No model was run. Hub facts (sha, parameter totals, gating, licence tags, file sizes) were read from the Hugging Face API on 2026-12-12; "card" means the repo's own README; "config" means `config.json`. Anything not checked is marked "not verified".

How rows were read: each input row is the earliest repo with a given parameter count, so a row stands for every repo with that count. Where the row repo is a base checkpoint, a re-upload or a same-lab quantised build, and the lab's chat/instruct release has the identical count, the row is marked ELIGIBLE and the candidate repo is named. Rows above 70B got NEAR_MISS_ABOVE only when they would otherwise have been eligible; other rows above 70B carry their more specific verdict.

## Summary table

| Lab (country) | Candidate repo | Input row(s) that reach it | Stored params, type | Licence, gating | Released | In existing notes? |
|---|---|---|---|---|---|---|
| Barcelona Supercomputing Center (Spain) | `BSC-LT/ALIA-40b-instruct-2606` | `BSC-LT/ALIA-40b` | 40.43B dense | Apache-2.0, open | 2026-06-30 | **No (new)** |
| AI9Stars (country not verified) | `ai9stars/G9v3-39A5B` | same | 38.97B MoE, ~5B active | Apache-2.0, open | 2026-07-21 (hub) | **No (new)** |
| Sber (Russia) | `ai-sage/GigaChat4-37B-A4B-bf16`; older `ai-sage/GigaChat-20B-A3B-instruct-v1.5` | `ai-sage/GigaChat4-37B-A4B-base`; `ai-sage/GigaChat-20B-A3B-instruct-bf16` | 38.26B MoE, 4B active; 20.59B MoE, 3B active | GigaChat Noncommercial 1.0; MIT | 2026-11; 2024-12 / 2025-01 | GigaChat4 yes (asian); 20B listed there as unusable, which is wrong |
| Allen Institute for AI (US) | `allenai/Olmo-3.1-32B-Instruct` | `allenai/Olmo-3-1125-32B`, `allenai/OLMo-2-0325-32B`, `allenai/BAR-5x7B` | 32.23B dense | Apache-2.0, open | 2025-12 | Yes (western) |
| AI21 Labs (Israel) | `ai21labs/AI21-Jamba2-Mini` | `ai21labs/Jamba-v0.1`, `ai21labs/AI21-Jamba-Mini-1.7-FP8` | 51.57B hybrid SSM MoE, 12B active | Apache-2.0, open | 2026-01 | Yes (both) |
| Arcee AI (US) | `arcee-ai/Trinity-Mini` | same | 26.12B MoE, 3B active | OpenMDW-1.1, open | 2025-12 | Yes (western) |
| ByteDance Seed (China) | `ByteDance-Seed/Seed-OSS-36B-Instruct` | `ByteDance-Seed/Seed-OSS-36B-Base-woSyn` | 36.15B dense | Apache-2.0, open | 2025-08 | Yes (asian) |
| IFM at MBZUAI (UAE) | `IFM/K2-Horizon-MoVA-36B-A4B` (family candidate is `IFM/K2-Horizon-32B`, in another part) | `btan2/mova-36b-bfloat16-safetensors` | 37.44B MoE, "A4B" | Apache-2.0, open | 2026-09 | Yes (asian) |
| Baidu (China) | `baidu/ERNIE-4.5-21B-A3B-PT` (or `-Thinking`) | `baidu/ERNIE-4.5-21B-A3B-PT`, `-Base-PT`, `ERNIE-4.5-VL-28B-A3B-Paddle`, `ERNIE-4.5-VL-28B-A3B-Thinking` | 21.95B MoE, 3B active (VL: 29.4B / 29.66B) | Apache-2.0, open | 2025-06 to 2025-11 | Yes (asian); VL-Thinking not mentioned |
| Cohere (Canada) | `CohereLabs/c4ai-command-r-08-2024` | same, plus `c4ai-command-r-v01`, `aya-vision-32b` | 32.30B dense | CC-BY-NC 4.0 + AUP, gated auto | 2024-08 | Yes (western) |
| 01.AI (China) | `01-ai/Yi-1.5-34B-Chat-16K` | `01-ai/Yi-34B`, `01-ai/Yi-34B-Chat-8bits` | 34.39B dense | Apache-2.0, open | 2024-05 | Yes (asian) |
| CyberAgent (Japan) | `cyberagent/calm3-22b-chat` | same | 22.54B dense | Apache-2.0, open | 2024-07 | Yes (asian) |
| Near miss: Aleph Alpha (Germany) | `Aleph-Alpha/Bienenelfe-1.1` | same | 75.11B MoE | Apache-2.0, open | 2026-11 | Yes (western) |
| Near miss: Covenant AI (decentralised) | `1Covenant/Covenant-72B-Chat` | `1Covenant/Covenant-72B` | 72.75B dense | Apache-2.0, open | 2026-02 | No |
| Near miss: Baidu | `baidu/Qianfan-VL-70B` | same | 71.84B VLM | MIT, open | 2025-09 | No |

Two models are new relative to `western_labs.md` and `asian_and_other_labs.md`: **ALIA-40b-instruct-2606** and **G9v3-39A5B**. ALIA is the more important find: it is a dense, Apache-2.0, non-thinking, from-scratch 40B model in a stock architecture class with an official GGUF.

---

## 1. Barcelona Supercomputing Center: `BSC-LT/ALIA-40b-instruct-2606` (NEW)

- **Repo and revision:** `BSC-LT/ALIA-40b-instruct-2606`, main sha `70c037ff3ef449f6716be15d4a9fea49d27b32cd`. Lab: BSC-CNS Language Technologies unit, Spain (public research organisation; ALIA project). Hub created 2026-06-30. [hub](https://huggingface.co/BSC-LT/ALIA-40b-instruct-2606)
- **Family at the same count (40,433,885,184):** `BSC-LT/ALIA-40b` (base, 2024-12-09, the input row), `ALIA-40b-instruct-2601`, `-instruct-2605`, `-instruct-2606` (latest instruct), and function-calling variants `ALIA-40b-fc-2605`, `-fc-2606`, `-fc-2607` (the last is gated auto). **Candidate: `-instruct-2606`**; test `ALIA-40b-fc-2606` alongside it if tool-call formatting matters.
- **Size and type:** 40.43B stored parameters (BF16), dense, text only. Card architecture table: 48 layers, hidden 8192, 64 heads, vocabulary 256,000. Config class `LlamaForCausalLM`, no custom code.
- **Context:** 163,840 tokens (card table and config `max_position_embeddings`); extended from 4k through a long-context continued-pre-training stage (2B tokens to 32k, 36.8B tokens to 160k).
- **Licence and gating:** Apache-2.0, not gated. Card: "intended for research and development purposes as a general-purpose multilingual assistant", provided "as-is". No separate acceptable-use policy found on the card.
- **Lineage independence:** explicit. Card: base model "pre-trained from scratch on 9.83 trillion tokens of carefully curated data spanning 35 European languages (including code)". `base_model` tag is the lab's own `BSC-LT/ALIA-40b`.
- **Synthetic-data exposure (flag, not an exclusion):** SFT conversations were generated with DeepSeek-V3-0324; one SFT component (`projecte-aina/RAG_Multilingual`) is described as "Synthetic QA dataset generated with Mixtral8x7b" (Mistral family); DPO preference pairs were generated by earlier ALIA checkpoints and rated by DeepSeek-V3-0324; WildChat prompts were re-answered by DeepSeek-V3-0324.
- **Thinking:** none. Non-reasoning instruct model; the card lists "Reasoning & Math: ... not guaranteed to perform robust chain-of-thought reasoning" as a limitation.
- **GGUF:** official `BSC-LT/ALIA-40b-instruct-2606-GGUF` (sha `e66ec27c74bc6b737d69caa534d1f77badfde125`) holds one file, `ALIA-40b-instruct-2606-Q8_0.gguf` 42.97 GB (card marks the repo "Work In Progress"). `mradermacher/ALIA-40b-instruct-2606-GGUF` (sha `3dbd6fd9a229450991aaf7a3893d04a4eb0ef21d`): `ALIA-40b-instruct-2606.Q4_K_M.gguf` 24.59 GB, `ALIA-40b-instruct-2606.Q8_0.gguf` 42.97 GB. `mradermacher/ALIA-40b-instruct-2606-i1-GGUF` (sha `c2fc8b60f205f8aae32796fc26b16ca8491596b3`): i1-Q4_K_M 24.59 GB.
- **llama.cpp / vLLM:** stock Llama architecture class, so no fork or `trust_remote_code`. Card: "`vllm` works well for deploying the full unquantized version of the model, whereas `llama.cpp` is appropriate for the quantized (GGUF) version"; it "strongly discourage[s] using ollama". Minimum versions not stated; vLLM v0.35.0 not verified.
- **Vendor sampling advice:** temperature 0 to 0.2 and no repetition penalty.
- **Role-relevant evidence (all vendor; judge was gpt-oss-120b):** AdvancedIF instruction following 69.22 (LLM judge), 86.0 (human); format following on FoFo-style tasks, benchmark score JSON 62.29, YAML 77.77, CSV 59.57, XML 25.53; multi-turn AdvancedIF 59.33 (judge), 97.0 (human); MT-Bench-101 79.50; When2Call 79.68. Red-team attack success rate 4.5% (DeepSeek-V3 as moderator). No IFEval, IFBench, GPQA, MMLU or long-context benchmark number on the card. No independent evaluation found by web search.
- **Known problems / limits (vendor):** "No Function Calling" in the instruct model (use the `-fc-` variant); "does not have agentive or autonomous action capabilities"; post-training "concentrated primarily on Spanish, Catalan, Basque, Galician, and English"; the 2606 release says safety alignment was improved, "reducing the likelihood of generating responses related to sensitive or restricted topics".
- **Risks to test:** (a) refusal or deflection on political and policy content, given the stated tightening on "sensitive or restricted topics"; (b) JSON-schema validity: the vendor's own JSON format score is 62.29, so constrained decoding will carry the load; (c) quality at 20K-60K tokens, since the long context comes from a short adaptation stage and no long-context score is published; (d) reasoning depth for the audit role in a non-reasoning model with no GPQA-class number; (e) English long-form quality in a model tuned mainly for Iberian languages; (f) Q4_K_M comes only from a community repo.
- **Correction to existing notes:** `western_labs.md` section 3 says BSC has "Salamandra at 2B and 7B only". That is wrong: the ALIA-40b family (seven repos at 40.43B) is on the hub.

## 2. AI9Stars: `ai9stars/G9v3-39A5B` (NEW)

- **Repo and revision:** `ai9stars/G9v3-39A5B`, main sha `70213b14ea559298507e46e36e53d9c4c76144fc`. Hub created 2026-07-21; Artificial Analysis gives a release date of 2026-08-20. Lab: "the AI9Stars team"; country and institutional affiliation not verified (card languages are English and Chinese). The org also publishes `ai9stars/G9v3-3B`. [hub](https://huggingface.co/ai9stars/G9v3-39A5B); [Artificial Analysis](https://artificialanalysis.ai/models/g9v3-39a5b)
- **Size and type:** 38,967,481,920 stored parameters (BF16), MoE, card "39B total parameters and 5B activated per token". Config: 38 layers, hidden 2048, 320 routed experts with 32 per token plus 1 shared, vocabulary 130,560, `use_gated_attention: true`. Text only.
- **Context:** 131,072 (card and config).
- **Licence and gating:** Apache-2.0, not gated. Labelled a "preview release" whose "behavior may change between versions".
- **Lineage independence:** **undocumented.** The card names no parent, teacher, token count or training data. Structural evidence only: the config (vocab 130,560, 320 experts / 32 active, 38 layers) matches none of the seven lineages' published shapes that I know of, and there is no `base_model` tag. Web search found no description of the training process.
- **Thinking:** switchable. `enable_thinking=True` (temperature 1.0, top_p 0.95) or `enable_thinking=False` (temperature 0.7, top_p 0.95) on the same checkpoint.
- **GGUF:** no official GGUF. `linuxid10t/G9v3-39A5B-GGUF` (sha `a6956c38a55abdbc22a120c51f735cd87af17b61`): `G9v3-39A5B-Q4_K_M.gguf` 23.56 GB, `G9v3-39A5B-Q8_0.gguf` 41.48 GB.
- **llama.cpp / vLLM:** **fork required for llama.cpp.** The GGUF card says the files need the converter's `feature/g9v3-support` branch and "Until G9v3 support is merged upstream, standard llama.cpp builds will not load this model"; upstream status on 2026-12-12 not verified. The vendor card gives `vllm>=0.21` with a plain `vllm serve` line and `sglang>=0.5.12`; transformers needs `>=5.6` and the repo ships custom modelling code (`custom_code` tag), so `trust_remote_code` is likely needed outside vLLM. vLLM v0.35.0 not verified.
- **Role-relevant evidence:** the vendor card has no benchmark table. Independent, from the Artificial Analysis model page (fetched 2026-12-12): AA-LCR v1.1 65.3%, GPQA Diamond 80.5%, tau3-Banking 22.1%, Terminal-Bench 2.1 32.6%, Humanity's Last Exam 17.5%, SciCode 36.8% ("under review"); no overall Intelligence Index score yet. No IFEval, IFBench, BFCL or structured-output number found.
- **Known problems:** none documented; no hub-discussion or issue search was done. No political-content evidence.
- **Risks to test:** (a) provenance: ask the team or compare tokenizer and weights against known models before relying on "outside the seven lineages"; (b) llama.cpp fork dependency, so vLLM may be the only practical path; (c) schema adherence and constraint following are unmeasured; (d) a 5B-active MoE on long structured input; (e) preview status, so pin the revision; (f) refusal and stance behaviour on policy topics is unknown.

## 3. Sber (Russia): GigaChat family

- **`ai-sage/GigaChat4-37B-A4B-bf16`** (reached through the row `ai-sage/GigaChat4-37B-A4B-base`, same 38.258B count): already profiled in `asian_and_other_labs.md` (inventory table, sections 2 to 5). Nothing found wrong. Hub also lists `ai-sage/GigaChat4-37B-A4B` (same count, `base_model` tag pointing at the bf16 repo), and the official GGUF repo's files sit in sub-folders: `GigaChat4-37B-A4B-Q4_K_M/GigaChat4-37B-A4B-Q4_K_M.gguf` 23.25 GB and `GigaChat4-37B-A4B-Q8_0/GigaChat4-37B-A4B-Q8_0.gguf` 40.74 GB.
- **`ai-sage/GigaChat-20B-A3B-instruct` family** (row `ai-sage/GigaChat-20B-A3B-instruct-bf16`, sha `bc459c960c6b332cdca981620eae4efdf08745e6`, 20,589,299,712 params, created 2024-12-13). **`asian_and_other_labs.md` lists it under "obsolete or unusable: 4K-8K context, custom licence"; both reasons are wrong for this model.** Verified: licence tag `mit`, not gated, card "supports a context length of 131,000 tokens", config `max_position_embeddings` 131072.
  - Candidate variant: `ai-sage/GigaChat-20B-A3B-instruct-v1.5` (sha `8a6075316cd6d41269f7892caf046f7d5aa274a4`, 2025-01-30, improved alignment; no safetensors parameter metadata on the hub) or its `-bf16` build (sha `d40cfaba66b9e9be50aa2c03fd82bc9fa9d01d35`).
  - Type: MoE, config 28 layers, hidden 2048, 64 routed experts, 6 per token ("A3B"); text only; languages ru and en. Config class `DeepseekForCausalLM` with custom code (`trust_remote_code=True` in the card's examples).
  - Lineage: own base `ai-sage/GigaChat-20B-A3B-base` (no `base_model` tag on the base); paper "GigaChat Family: Efficient Russian Language Modeling Through Mixture of Experts Architecture" (arXiv 2506.09440). A "from scratch" sentence was not read; the architecture code is DeepSeek-MoE style, which is code reuse, and the 20.59B total matches no DeepSeek release.
  - Thinking: none.
  - GGUF (official): `ai-sage/GigaChat-20B-A3B-instruct-v1.5-GGUF` (sha `3eeb456eec6f91c2ad9ade015df413527d64cbc6`): `GigaChat-20B-A3B-instruct-v1.5-q4_K_M.gguf` 12.49 GB, `...-q8_0.gguf` 21.89 GB. Same sizes in `ai-sage/GigaChat-20B-A3B-instruct-GGUF` (sha `b08ab4a6973dcf47239348e3fd5d256865d91a06`). llama.cpp minimum build not verified.
  - Evidence (vendor): IFEval 0-shot 0.411, MMLU EN 5-shot 0.648, MMLU-Pro EN 0.348, GSM8K 0.763.
  - Flags: released before 2025 and clearly outclassed; the vendor IFEval of 0.411 is the weakest instruction-following number of any eligible model in this part; Russian-first. Same lab as GigaChat4, so it is not a separate pick. Risks if used anyway: constraint adherence, English long-form quality, stance on Russia-related policy content.

## 4. Allen Institute for AI (US)

- **`allenai/Olmo-3.1-32B-Instruct`** (reached through the base row `allenai/Olmo-3-1125-32B`): already profiled in `western_labs.md`. Nothing found wrong.
- **`allenai/OLMo-2-0325-32B-Instruct`** (reached through the base row `allenai/OLMo-2-0325-32B`; sha `6be039a1d9a088cf7f1b835cf1f570d0eac956f8`, 32,234,279,936 params, 2025-03-12, Apache-2.0, open): previous generation, not mentioned in `western_labs.md`. Config `max_position_embeddings` is **4096**, so it cannot take the role's inputs. GGUF: official `allenai/OLMo-2-0325-32B-Instruct-GGUF` (Q8_0 34.26 GB), `unsloth/OLMo-2-0325-32B-Instruct-GGUF` (Q4_K_M 19.48 GB, Q8_0 34.26 GB). Superseded by Olmo 3.1.
- **`allenai/BAR-5x7B`** (sha `2e1b57d2e22fbf9c1a08a71298b53abcfdf827ad`, 24,612,753,408 params, 2026-04-19, Apache-2.0, open; not mentioned in `western_labs.md`): a 5-expert MoE "built on top of Olmo 2 7B" by the Branch-Adapt-Route method, with every expert active per token (config `num_experts_per_tok` 5), post-trained for chat, maths, code, tool use and safety. Config class `FlexOlmoForCausalLM`, `max_position_embeddings` 65536 (card context not verified). Card: "intended for research and educational use in accordance with Ai2's Responsible Use Guidelines". Only one community GGUF (`Hob-forge/BAR-5x7B-GGUF`, Q4_K_M 14.96 GB); llama.cpp support for the FlexOlmo class not verified. It is a research composition of 7B experts and not a stronger option than Olmo 3.1 32B Instruct.
- `allenai/FlexOlmo-7x7B-1T` is BASE_ONLY (pre-trained experts, no chat tuning). Other Ai2 in-band repos seen while checking the org are Llama or Qwen derivatives (Tulu 70B, `SERA-32B`, `molmoweb2_27B_stage1`, `Molmo-72B`).

## 5. AI21 Labs (Israel): `ai21labs/AI21-Jamba2-Mini`

Already profiled in `western_labs.md` and `asian_and_other_labs.md`. Reached here through `ai21labs/Jamba-v0.1` (2024 base model; same 51,570,323,328 count as Jamba Mini 1.5, 1.6, 1.7 and Jamba2-Mini) and `ai21labs/AI21-Jamba-Mini-1.7-FP8` (51.579B; the same count as `ai21labs/AI21-Jamba2-Mini-FP8`, the lab's own FP8 build of the candidate, Apache-2.0, open, 2026-01-06). The 1.5 to 1.7 releases are gated auto under the Jamba Open Model License; only Jamba2 is Apache-2.0. Addition to the notes: `mradermacher/AI21-Jamba2-Mini-GGUF` has a single-file `AI21-Jamba2-Mini.Q8_0.gguf` of 54.81 GB and `Q4_K_M` 31.16 GB.

## 6. Arcee AI (US): `arcee-ai/Trinity-Mini`

Already profiled in `western_labs.md`. Addition: the base chain is `Trinity-Mini-Base-Pre-Anneal` -> `Trinity-Mini-Base` -> `Trinity-Mini`, all the lab's own and all 26.124B; the lab also ships `arcee-ai/Trinity-Mini-FP8-Block`. Every other in-band Arcee repo is a Qwen, Mistral, GLM or Llama derivative (Virtuoso, Arcee-Blitz, Caller, GLM-4-32B-Base-32K, SuperNova).

## 7. ByteDance Seed (China): `ByteDance-Seed/Seed-OSS-36B-Instruct`

Already profiled in `asian_and_other_labs.md`. Reached here through `ByteDance-Seed/Seed-OSS-36B-Base-woSyn` (same 36,151,104,512 count as `-Base` and `-Instruct`). Nothing found wrong. Derivatives in this part: `AngelSlim/Seed-OSS-36B-Instruct-FP8-Static`, `Chungus817/seed-oss-36b-chat`.

## 8. IFM at MBZUAI (UAE): `IFM/K2-Horizon-MoVA-36B-A4B`

Already listed in `asian_and_other_labs.md` (inventory table; MoE sibling of `IFM/K2-Horizon-32B`, which is the family's candidate and belongs to another part of the sweep). Reached here because a community re-upload, `btan2/mova-36b-bfloat16-safetensors` (created 2026-08-31, one day before the official repo's hub creation date of 2026-09-01), is the earliest repo with the count 37,444,792,020. Official sha `3fb5edfa484350459fb6b7461f80b5701b7dd6b4`.

## 9. Baidu (China): ERNIE 4.5

- `baidu/ERNIE-4.5-21B-A3B-PT` and `baidu/ERNIE-4.5-21B-A3B-Thinking`: already profiled in `asian_and_other_labs.md`. The Thinking model shares its count (21,825,437,888) with `ERNIE-4.5-21B-A3B-Base-PT`, which is why the base row is marked ELIGIBLE. `ERNIE-4.5-21B-A3B-Base-Paddle` (22.08B) is BASE_ONLY.
- `baidu/ERNIE-4.5-VL-28B-A3B-PT` (29,399,294,336; row `-Paddle`): in the notes' inventory table and then set aside there as a vision-language model. Under this sweep's criteria (multimodal is acceptable if text chat works) it is eligible, but it is the same lab as the 21B model and has custom code.
- `baidu/ERNIE-4.5-VL-28B-A3B-Thinking` (sha `e7487b6ff5e726e21bb8bcf9af83b34a82fcdaae`, 29,664,059,776 params, 2025-11-07, Apache-2.0, open): **not in the notes.** A reasoning upgrade of the VL model aimed at visual reasoning and grounding; multimodal chat with custom code. GGUF only from `ERNIE-Community` in F16 / ternary formats, no Q4_K_M or Q8_0 found. Not a better text candidate than the 21B model.

## 10. Cohere (Canada)

- `CohereLabs/c4ai-command-r-08-2024`: already profiled in `western_labs.md`. `CohereLabs/aya-expanse-32b` (sha `b306ea27e360683b50c005d7fcbad6a242317910`, 2024-10-23) has the identical 32,296,476,672 count, the same CC-BY-NC 4.0 licence and gate, and GGUFs of the same size (`bartowski/aya-expanse-32b-GGUF` Q4_K_M 19.80 GB, Q8_0 34.33 GB); the notes mention it only in passing.
- `CohereLabs/c4ai-command-r-v01` (sha `760ddb6c203d87ebdbe3c9785b49570e1bf95585`, 34,980,831,232 params, 2024-03-11, CC-BY-NC 4.0, gated auto; `CohereLabs/aya-23-35B` has the same count): first Command R, superseded by 08-2024. GGUF e.g. `second-state/C4AI-Command-R-v01-GGUF` Q4_K_M 21.53 GB, Q8_0 37.18 GB. Released before 2025.
- `CohereLabs/aya-vision-32b` (sha `0554d66834922fc0f2e5f47a12f78464f4a98533`, 33,137,896,688 params, 2025-03-02, CC-BY-NC 4.0, gated auto): vision-language research release "optimized for a variety of vision-language use cases"; text chat works but nothing recommends it over Command R 08-2024 for a text-only role. The language tower's origin was not read off this card.
- `CohereLabs/North-Mini-Code-1.0` is TASK_SPECIFIC (coding), as already recorded in `western_labs.md`.

## 11. 01.AI (China): `01-ai/Yi-1.5-34B-Chat-16K`

Already profiled in `asian_and_other_labs.md` (fallback tier). The chat repos (`Yi-34B-Chat`, `Yi-1.5-34B-Chat`, `Yi-1.5-34B-Chat-16K`) all have the count 34,388,917,248; the lab's 8-bit build is 34.393B. Released 2024; 16K context. Nothing found wrong.

## 12. CyberAgent (Japan): `cyberagent/calm3-22b-chat`

Already profiled in `asian_and_other_labs.md` (fallback tier). Addition: `cyberagent/calm3-22b-chat-selfimprove-experimental` (2025-02-10, same count, Apache-2.0) is a later same-lab variant that the notes do not mention; its card was not read.

---

## Near misses above 70B (real labs)

- **`Aleph-Alpha/Bienenelfe-1.1`** (75,112,665,344): already profiled in `western_labs.md`. Nothing found wrong.
- **`1Covenant/Covenant-72B-Chat`** (sha `2427638753d1ae6fdf231630e4eeb340e2c6c154`, 72,747,327,488 params stored F32, 2026-02-09; base `1Covenant/Covenant-72B` sha `f6655e76f9fc45a29a43cbb211876609275bf86e`, 2025-10-01). Apache-2.0, open, `LlamaForCausalLM`, dense, 80 layers, hidden 8192, vocabulary 262,144. Card: "trained entirely from scratch at the 72 billion parameter scale on 1.1 trillion tokens of English text" by "20+ globally distributed participants coordinated via decentralized infrastructure on the Bittensor blockchain"; the chat model is SFT on top. Config `max_position_embeddings` **8192**. Vendor: IFEval 64.70, MMLU-Pro 40.91, MMLU 67.35. GGUF: `mradermacher/Covenant72B-ChatML-bf16-GGUF` Q4_K_M 44.04 GB (a ChatML conversion, not verified to be the same weights as the official chat repo). Above the ceiling, and too weak and too short in context for the role in any case.
- **`baidu/Qianfan-VL-70B`** (sha `ac32d68631a40a50d9347a35cb28769c85893638`, 71,839,363,072 params, 2025-09-16, MIT, open, custom code): "general-purpose multimodal large language models enhanced for enterprise-level multimodal applications" with OCR and document focus. Card: language model "Based on Llama 3.1 architecture" for the 8B and 70B sizes; whether Llama 3.1 weights were reused is not stated. Not a candidate on three counts: above 70B, document-oriented, and possibly Llama-derived.

## Originals named by derivative rows that the sweep cannot see

These lab originals have no safetensors parameter metadata on the hub, so no part of the sweep will list them. All are 2023 models with short contexts and none is a serious candidate, but they are recorded for completeness: `BAAI/AquilaChat2-34B` and `BAAI/AquilaChat2-34B-16K` (chat siblings of the BASE_ONLY row `BAAI/Aquila2-34B`; BAAI Aquila licence), `tiiuae/falcon-40b-instruct` (Apache-2.0), `internlm/internlm-chat-20b` (Apache-2.0), `inceptionai/jais-30b-chat-v1` and `-v3` (gated auto), `ai-sage/GigaChat-20B-A3B-instruct-v1.5`. `mosaicml/mpt-30b-instruct` returned 404.

## Rows that look like independent labs but are not

- `Agnes-AI/Agnes-3.0-Flash` (33.09B, Apache-2.0, vendor IFBench 74.2): marked DERIVATIVE_SEVEN on structural evidence. Its `merges.txt` and `vocab.json` are byte-identical (same blob hashes) to `Qwen/Qwen3.8-27B`, its text config matches Qwen3.8-27B field for field apart from 72 layers instead of 64 and an added parallel feed-forward branch, and its SGLang patch modifies `qwen3_5.py`. The card names no parent. This is an inference from structure, not a vendor statement.
- `Blockway/Agens-Volundr-32B-Preview` (32.69B): the repo's NOTICE says the weights are "derived from Qwen3.8-27B", expanded from 64 to 72 blocks. The same recipe as Agnes, here disclosed.
- `AI45Research/ReSI-Safin-1-35B-A3B`: Qwen3.5-MoE configuration (vocab 248,320, 256 experts, `qwen3_5_moe` vision config).
- `alibayram/magibu-melez` (34.29B): hidden size 5376 and Gemma token-id maps; the card describes converting an attention-based original into Mamba-3 layers by distillation.
- `ATH-MaaS/Ovis2-34B`, `ATH-MaaS/Ovis2.6-30B-A3B` (re-uploads of Alibaba AIDC models on Qwen2.5-32B and Qwen3-30B-A3B), `bytedance-research/Valley3-32B-Instruct` (Qwen3-VL), `akhooli/AceGPT-v2-32B-Chat-bnb-4bit` (Qwen1.5-32B), `ALmonster/MATH-LLM-72B` (Qwen 72B token ids).
- `CMSManhattan/JiRackGlimmer_38b` and `_70b`: modified Meta Muse Glimmer weights under a proprietary licence.
