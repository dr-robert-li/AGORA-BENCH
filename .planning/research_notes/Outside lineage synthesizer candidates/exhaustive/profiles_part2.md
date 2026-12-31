# Exhaustive sweep, part 2 of 4 ("dahwinsingularity" to "Letemoin"): profiles of eligible models

Checked 2026-12-12 against the Hugging Face hub API (`model_info`, config.json, README, LICENSE). No model was run. Labels: **[hub]** read from the hub today; **[vendor]** the lab's card; **[inference]** my reasoning. "Not verified" means I could not check it. Verdicts for all 214 rows are in `triage_part2.csv`.

Result in one line: this part adds **one new usable candidate lab (Kuaishou, Klear-46B-A2.5B-Instruct)** and four models that are eligible on paper but stale or too short in context; the other eligible rows are already in the notes files.

## Summary table

| Candidate (row that carries it) | Lab, country | Stored params, type | Licence, gating | Context | Released | Status |
|---|---|---|---|---|---|---|
| `Kwai-Klear/Klear-46B-A2.5B-Instruct` (row: `...-Base`) | Kuaishou, China | 46.21B MoE, 2.5B active | apache-2.0, open | 65,536 | 2025-09 | **New, not in either notes file.** Needs custom code and the lab's vLLM fork; no GGUF found |
| `IFM/K2-Horizon-32B` | IFM / MBZUAI, UAE | 34.78B dense | apache-2.0, open | 524,288 | 2026-09 | already profiled in asian_and_other_labs.md |
| `KRAFTON/Raon-1-mini` (and row `Raon-1-mini-preview`) | KRAFTON, Korea | 28.78B MoE | apache-2.0, open | 262,144 | 2026-11 | already profiled in asian_and_other_labs.md |
| `jdopensource/JoyAI-LLM-Flash` (row: `...-Base`) | JD, China | 49.29B MoE | MIT per card text, open | 131,072 | 2026-02 | already profiled in asian_and_other_labs.md |
| `kakaocorp/kanana-2-30b-a3b-instruct-2601` (row: `...-base-2601`) | Kakao, Korea | 30.67B MoE, 3B active | kanana-license, open | 32,768 | 2026-01 | already profiled in asian_and_other_labs.md |
| `inception42/jais-family-30b-16k-chat` (row: `...-8k-chat`) | Inception / MBZUAI, UAE | 30.82B dense | apache-2.0, gated auto | 16,384 | 2024-08 | eligible on paper; pre-2025, 16K context, same lab family as K2-Horizon |
| `IFM/K2-Chat` (row: `IFM/K2`) | IFM / MBZUAI (LLM360), UAE | 65.29B dense | apache-2.0, open | 8,192 | 2024-05 (updated 2024-10) | eligible on paper; pre-2025, 8K context, same lab family as K2-Horizon |
| `infly/INF-34B-Chat` (row: `...-Base`) | INF Technology, China | 34.80B dense | custom INF licence (permissive), open | card 32K; config 4,096 | 2024-07 | eligible on paper; pre-2025, 33 downloads, no GGUF |
| `deepseek-ai/deepseek-vl2` | DeepSeek, China | 27.48B MoE vision-language | DeepSeek model licence, open | 4,096 | 2024-12 | eligible on paper; 4K context rules it out for the role |

Near misses above 70B from a real lab: `IFM/K2-Think-V2` (72.55B), `inception42/Jais-2-70B-Chat` (72.04B), Huawei Pangu Pro MoE via `IntervitensInc/pangu-pro-moe-model` (71.99B). Brief entries at the end.

Rows where the base model carries the verdict: when an instruct or chat sibling has the identical parameter count it has no row of its own in the sweep, so the base row is marked ELIGIBLE and the sibling is named as the candidate.

## 1. Kuaishou: `Kwai-Klear/Klear-46B-A2.5B-Instruct` (candidate; new)

- **Repo and revision [hub]:** `Kwai-Klear/Klear-46B-A2.5B-Instruct`, main sha `ebb784451bc3981a46ea3c6a865c4eb2a6cf63d6`, created 2025-09-05, 160 downloads. Base sibling `Kwai-Klear/Klear-46B-A2.5B-Base`, sha `ffbbb37654c817052a9c0903747b6fdba1678dc9`, created 2025-09-04. Instruct is tagged `base_model: Kwai-Klear/Klear-46B-A2.5B-Base`.
- **Lab:** the Kwai-Klear team at Kuaishou, China [vendor].
- **Size and type [hub/vendor]:** 46,214,690,880 stored parameters (BF16). MoE: 256 experts, 8 routed plus 1 shared per layer, 32 layers, hidden 2048; card states 46B total / 2.5B active. Text only.
- **Context:** 65,536 (config `max_position_embeddings`; card "64K").
- **Licence and gating [hub]:** apache-2.0, not gated. No acceptable-use policy on the card.
- **Lineage independence: vendor names its own training, no "from scratch" phrase.** Card: "trained on over 22 trillion tokens using a three-stage progressive curriculum" (12T general, 8T maths/code/STEM, 2T "synthetic and reasoning-intensive data"); Instruct is "instruction-tuned ... with DPO". Structural evidence: architecture class `KlearMoeForCausalLM` with a shape (32 layers, 256 experts, `moe_intermediate_size` 896) that matches no Qwen release. **Flag:** `vocab_size` is 151,936, the Qwen tokenizer's vocabulary size, and the repo ships `vocab.json` / `merges.txt`, so the tokenizer is very likely Qwen's; that is tokenizer reuse, not weight derivation [inference]. The generator of the 2T synthetic tokens is not named. The same org's other repos (`Klear-Reasoner-8B`, `GoLongRL-30B-A3B` at 30.53B, `qwen2.5-math-rlep`) are Qwen fine-tunes; this one is not tagged as such.
- **Thinking:** none. The card says "a reasoning-enhanced variant is also in training"; no such repo exists in the org today [hub].
- **GGUF:** none found. Hub search returns only `mlx-community/Klear-46B-A2.5B-Instruct-3bit` and `-4bit` (MLX format). No Q4_K_M or Q8_0 file exists anywhere I could find.
- **llama.cpp:** no evidence of support (custom architecture, no GGUF, a web search found no PR). Treat as unsupported until shown otherwise. **vLLM:** the card says to install the lab's fork (`github.com/Kwai-Klear/vllm`) and pass `--trust-remote-code`; support in stock vLLM v0.35.0 not verified. Transformers needs `>= 4.56.0` with `trust_remote_code=True`.
- **Role evidence [vendor only]:** IF-Eval 81.89, Multi-IF (en+zh) 78.46, MMLU-Pro 63.61, GPQA-Diamond 49.12, LiveBench-1125 50, MT-Bench 8.42. In the same table Qwen3-30B-A3B-2507 scores MMLU-Pro 78.22 and GPQA-Diamond 71.21, so the vendor's own comparison puts Klear well behind the Qwen model of similar active size. No function-calling, structured-output or long-context number on the card. No independent evaluation found.
- **Known problems:** none documented; no refusal or political-content measurement found. Card languages are zh and en; usage examples are in Chinese.
- **Risks to test:** (a) there is no llama.cpp path, so it can only run through the vLLM fork or Transformers, which conflicts with the one-model-at-a-time GGUF plan; (b) 2.5B active parameters on inputs of tens of thousands of tokens; (c) English long-form quality and schema adherence, both unmeasured; (d) China-topic and policy-content behaviour, unmeasured; (e) confirm the tokenizer origin and ask about the synthetic-data generator before calling it Qwen-independent in a report.
- **My read:** eligible and a genuinely different lab, but weak published numbers and the lack of a GGUF make it a low-priority candidate.

## 2. Already profiled (one line each, plus corrections)

- `IFM/K2-Horizon-32B`: already profiled in asian_and_other_labs.md. Hub facts re-checked today and unchanged (sha `ddf8fe2bf05b403790061f7d458cb31f22d9761f`, 34,779,304,960 params, apache-2.0, open, custom_code tag).
- `KRAFTON/Raon-1-mini`: already profiled in asian_and_other_labs.md (sha `cbb5887d8e04eb8f24b587f23e4947abb8f9bb9c`, 28,783,231,202 params). Addition: `KRAFTON/Raon-1-mini-preview` (sha `1397fd82fa2a526f3a7150c3728f72944c4e4269`, created 2026-10-21, 28,783,218,402 params) is the superseded preview with the same card text; it is the same family, not a second candidate.
- `jdopensource/JoyAI-LLM-Flash`: already profiled in asian_and_other_labs.md. The sweep row is `JoyAI-LLM-Flash-Base` (sha `a0d7225fdab0675e4751f8e5d08f92abf3fd634c`), which has the identical count 49,286,094,592; the candidate remains the non-Base repo.
- `kakaocorp/kanana-2-30b-a3b-instruct-2601`: already profiled in asian_and_other_labs.md. The sweep rows are the two base repos (`-base`, Dec 2025, sha `c88f896db0ffd69ba4eeb406db9da83afaa59f90`; `-base-2601`, sha `0d31365acf656e5f9a593cacc4913e9c0d36cb1c`); all three have 30,670,815,104 params.
- Corrections to the notes files that this part turned up:
  - asian_and_other_labs.md files `IFM/K2` under "base models without an instruct/chat variant". A chat variant exists: `IFM/K2-Chat` (section 4 below). It has no safetensors metadata, which is why parameter-based sweeps miss it.
  - asian_and_other_labs.md calls `infly/INF-34B-Chat` "custom licence". The licence text grants use, reproduction, derivatives and sale; it is permissive (section 5).
  - western_labs.md says the Barcelona Supercomputing Center has "Salamandra at 2B and 7B only". `BSC-LT/ALIA-40b-instruct-2606` (40.43B) exists; it surfaced here through a quantised copy (section 7).
  - asian_and_other_labs.md covers China Telecom only through `Tele-AI/TeleChat3-36B-Thinking`. The newer `XingChen-AGI/Xing4.0-29B-A4B` (31.2B) is under a different org and is not in either file (section 7).

## 3. Inception / MBZUAI: `inception42/jais-family-30b-16k-chat` (eligible on paper)

- **Repo and revision [hub]:** candidate `inception42/jais-family-30b-16k-chat`, sha `369f88eeee4d313155f1b1dca4ebec90f9f9f2a4`, created 2024-08-02. Sweep row `inception42/jais-family-30b-8k-chat`, sha `dab185164dd3b79ec9201d7f4cf878ce91ae7e14`. Both 30,817,712,120 params (F32).
- **Lab:** Inception (G42) with MBZUAI, UAE. Same lab family as K2-Horizon-32B and Jais-3, so it cannot be a separate pick beside them.
- **Type:** dense, text only, `JAISLMHeadModel` with custom code (`trust_remote_code`), ALiBi positions. Context 16,384 (8,192 for the 8k variant) [vendor].
- **Licence and gating:** apache-2.0, **gated auto** (config.json could not be downloaded without accepting the gate).
- **Lineage: explicit.** Card: `jais-family-*` models are "pre-trained from scratch"; the 30b-16k base saw 1,666B tokens (980B English, 490B Arabic, 196B code). The `jais-adapted-*` models are Llama-2 and are excluded as such.
- **Thinking:** none.
- **GGUF [hub]:** community `mradermacher/jais-family-30b-16k-chat-GGUF` (sha `c293bf1148d842df394150065080f403e1b2d6e7`): `jais-family-30b-16k-chat.Q4_K_M.gguf` 27.89 GB; no Q8_0 matched my filter. The Q4 size is large for a 30.8B model; cause not checked. llama.cpp support for the Jais architecture is implied by the GGUF's existence, not verified. vLLM not verified.
- **Role evidence:** none relevant (2024 Arabic/English benchmarks only). **Flag: released before 2025, likely outclassed**; 16K context is below the stated input sizes.
- **Risks:** context too short; Arabic-first tuning; the card prescribes a fixed long system prompt.

## 4. IFM / MBZUAI (LLM360): `IFM/K2-Chat` (eligible on paper)

- **Repo and revision [hub]:** candidate `IFM/K2-Chat`, sha `fe59027d74499e1053bc78d3a568271f8e649b3b`, created 2024-05-22, card says last model update 2024-10-31; no safetensors metadata on the hub. Sweep row `IFM/K2` (base), sha `400af6cd7de09fc9349cc6b5b24db20f778d5b72`, 65,286,184,960 params (F16).
- **Type:** dense, text only, `LlamaForCausalLM` format (80 layers, hidden 8192, vocab 32032), context 8,192. apache-2.0, open. Same lab family as K2-Horizon.
- **Lineage: explicit.** Card: "K2: a fully-reproducible large language model", code, data and checkpoints open-sourced by LLM360; K2-Chat "is finetuned from K2-65B". Chat tuning data include BAAI Infinity-Instruct and glaive function-calling data.
- **Thinking:** none. **Function calling:** trained for it (`<tool_call>` format); vendor JSON-Mode-Eval 90.09, MT-Bench 7.55, MMLU 69.14.
- **GGUF [hub]:** `bartowski/K2-Chat-GGUF` (sha `28c5e76b7cd97d14b6551785604b3c796746e260`): `K2-Chat-Q4_K_M.gguf` 39.35 GB; Q8_0 split in two, 42.81 + 26.56 GB. Most downloaded is `legraphista/K2-Chat-IMat-GGUF` (Q8_0 in three parts). Stock Llama architecture, so llama.cpp and vLLM load it.
- **Flag: released before 2025, likely outclassed; 8K context cannot hold the role's inputs.**

## 5. INF Technology: `infly/INF-34B-Chat` (eligible on paper)

- **Repo and revision [hub]:** candidate `infly/INF-34B-Chat`, sha `2a66e88b43c8afb710f03314c499bb655e0561e7`, created 2024-07-17, 33 downloads. Sweep row `infly/INF-34B-Base`, sha `0a5f7fb5aad61e2898c97a6b17752d15f8d7e9df`. Both 34,801,729,536 params.
- **Lab:** INF Technology (Shanghai), China. Dense, text only, `INFLMForCausalLM` with custom code (Llama framework with LayerNorm), vocab 96,512, 48 layers.
- **Context:** card says 32K; config `max_position_embeddings` is 4,096. Conflict not resolved.
- **Licence:** custom "INF" licence, not gated. Text read: grants the right to use, reproduce, create derivatives, sell and distribute, subject to passing on the licence; PRC governing law. No research or output restriction seen.
- **Lineage: vendor describes own training** ("trained on about 3.5T well-processed tokens from English and Chinese bilingual corpus"); bespoke shape and vocab.
- **Thinking:** none. **GGUF:** none found; the lab ships GPTQ and AWQ only. llama.cpp support not verified (custom architecture, so probably absent).
- **Flag: released before 2025, likely outclassed; negligible uptake.** Practical value for the role is close to nil.

## 6. DeepSeek: `deepseek-ai/deepseek-vl2` (eligible on paper)

- **Repo and revision [hub]:** sha `f363772d1c47f4239dd844015b4bd53beb87951b`, created 2024-12-13, 27,480,134,248 params (BF16), not gated.
- **Type:** vision-language model on a DeepSeekMoE language model (`DeepseekV2ForCausalLM`, 72 routed experts, vocab 129,280). **Context 4,096** (`language_config.max_position_embeddings`).
- **Licence:** DeepSeek Model License; card: "DeepSeek-VL2 series supports commercial use".
- **Lineage:** DeepSeek's own language model; not one of the seven.
- **Thinking:** none. **GGUF:** none found. Needs the lab's `deepseek_vl2` Python package; llama.cpp and vLLM support not verified.
- **Flag: released before 2025; the 4K context alone disqualifies it for inputs of tens of thousands of tokens.** It is listed because it meets the five criteria as written. DeepSeek has no other general chat model in this band in this part of the sweep (`deepseek-coder-33b` is coding-only).

## 7. Candidates that surfaced only through derivative rows (not in either notes file; originals sit in other parts)

These are not rows of part 2, so they have no verdict here. They should be checked against the other parts' output.

- **`XingChen-AGI/Xing4.0-29B-A4B`** (China Telecom) [hub]: sha `5da69480f442c90d452124f821a36c5ffe5f7fc8`, created 2026-09-16, 31,215,031,088 params, apache-2.0, not gated, custom_code. Card of the FlagOS port: 29B total / 4B active, "mHC+MLA+MTP architecture", native 256K context extendable to 512K, built on the TeleChat1-3 series, "fully trained on domestic computing power"; `enable_thinking` can be set false. Config: `Xing4_0ForCausalLM`, vocab 131,072, 40 layers, 64 experts. Official `XingChen-AGI/Xing4.0-29B-A4B-GGUF` (sha `b09c435cab35ea6c70cb68d85133bb900b2dceeb`) has `xing4_0-29b-q8_0.gguf` 34.16 GB; `bartowski` and `mradermacher` GGUFs exist (file sizes not read). Looks like a strong new candidate from a lab the notes cover only through TeleChat3. Surfaced via `FlagRelease/Xing4.0-29B-A4B-W4A8-arm-FlagOS`.
- **`BSC-LT/ALIA-40b-instruct-2606`** (Barcelona Supercomputing Center, Spain) [hub]: 40.43B, `LlamaForCausalLM` format; earlier dated versions (`-2512`, `-2601`, `-2605`) and a function-calling variant `ALIA-40b-fc-2606` exist; official GGUF repo `BSC-LT/ALIA-40b-instruct-2606-GGUF`. The `-2512` repo now returns 404. Licence, sha and context not read by me. Surfaced via `langtech-innovation/ALIA-40b-instruct-2512_nvfp4` (apache-2.0 tag on the quantised copy).
- **`open-athena/Grug-67B-A2B-*`** (Open Athena, Marin project) [hub]: 67,078,882,816 params, MoE with about 2B active, openmdw-1.1, context configured 262,144. The card calls it a "research artifact ... not properly tested or evaluated", SFT from an unpublished base checkpoint, and 54.8% of its SFT tokens come from `nemotron_sft_v3` with further GLM-5.2/5.3-generated sets (training-data exposure to two of the seven lineages, not weight derivation). Surfaced via the LAION RL checkpoint row.
- **`1Covenant/Covenant-72B`** and `-Chat`: 72,747,327,488 params, apache-2.0, Llama format with vocab 262,147 and `max_position_embeddings` 2,048 on the copy I read. Above the band; a near miss at most. Surfaced via `gradients-io-tournaments/Covenant-Base`.

## 8. Near misses above 70B (brief)

- **`IFM/K2-Think-V2`** [hub]: sha `f86e5d11c501ad19d3b26e66b0ac550fc134c628`, 72,550,195,200 params, apache-2.0, open, `base_model: LLM360/K2-V2-Instruct` (the lab's own model). Already listed in asian_and_other_labs.md. One community GGUF repo (`benjaminradio/K2-Think-V2-GGUF`, files not read).
- **`inception42/Jais-2-70B-Chat`** [hub]: sha `8bcbd3a66b34e59424a0e5eb0329cf022df4482e`, 72,039,704,576 params, apache-2.0, gated auto, `Jais2ForCausalLM`; card: developed by MBZUAI, Inception and Cerebras, "trained from scratch on Arabic and English". Already listed in asian_and_other_labs.md. Official `inception42/Jais-2-70B-Chat-GGUF` exists (files not read).
- **Huawei Pangu Pro MoE 72B** via `IntervitensInc/pangu-pro-moe-model` [hub]: sha `de0cda650ed01675fbe689f9a525b6a8767981d5`, created 2025-07-01, 71,988,781,056 params; community re-upload of the gitcode release (no official Huawei hub repo found). MoE with 64 routed experts in 8 groups plus 4 shared, 48 layers, vocab 153,376, card "72B total, 16B active"; config context 131,072; custom code, card examples target Ascend NPUs. **Pangu Model License 1.0 forbids any use "within the European Union"**; other terms not read. No GGUF found. Not in the notes (they mention only `openPangu-R-72B-2512`, 76.78B).
