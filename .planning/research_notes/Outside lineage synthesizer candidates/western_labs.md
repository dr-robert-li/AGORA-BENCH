# Outside-lineage synthesizer candidates: Western labs (North America, Europe, Israel, Australasia)

Research date 2026-12-12. Band used: **20B-70B stored parameters** (relaxed from 24B-70B by the coordinator mid-task). No model was run; nothing here is a measurement on the target machine.

Evidence labels used throughout:
- **[hub]** read from the Hugging Face hub API on 2026-12-12 (repo id, main sha, created date, safetensors parameter total, licence tag, gating, base_model tag, architecture class, GGUF file names and sizes).
- **[vendor]** the lab's own card, blog or paper.
- **[independent]** a third party ran it.
- **[community]** one operator, forum post, blog or issue report; unverified.
- **[inference]** my reasoning.

"Seven lineages" = Qwen, Gemma, Granite, Mistral, llm-jp, GLM, Nemotron.

---

## 1. The three requester-named candidates: Muse Glimmer, gpt-oss-20b, Inkling 2 Mini

### Takeaway
All three exist as open-weight releases, all three are inside the 20B-70B band, come from three different labs (Meta, OpenAI, Thinking Machines Lab), and none is derived from the weights of any of the seven citizen lineages. The shared operational catch is that **none of the three can have reasoning fully switched off**, and each has its own llama.cpp structured-output wrinkle (a fixed json_schema bug for Muse Glimmer, Harmony channels for gpt-oss, open grammar and reasoning-budget bugs for Inkling 2 Mini).

### Cited Findings

#### 1a. Muse Glimmer -> `meta-models/Muse-Glimmer-30B` (Meta Superintelligence Lab). IN BAND.
- Identification: the name is unambiguous on the hub. Official org is `meta-models` (not `meta-llama`, which has nothing newer than April 2025). Card: "Authors: Meta Superintelligence Lab", release August 2026 [vendor] — [card](https://huggingface.co/meta-models/Muse-Glimmer-30B)
- [hub] sha `1297fd7dfeac4598948a5d15886968435c81c2b7`; created 2026-08-09; **29,776,626,688** params (BF16); licence tag apache-2.0; **not gated**; no base_model tag; architecture `MuseGlimmerForConditionalGeneration` (model_type `muse_glimmer`), no custom_code tag — [hub page](https://huggingface.co/meta-models/Muse-Glimmer-30B)
- Type [vendor]: **dense** causal transformer, 52 layers, hidden 6656, attention pattern [local, local, local, global] with sliding window 2048; ~29.6B including a ~1.8B ViT-G/14 perception encoder; input text + image, output text; context "131,072+"; knowledge cutoff 2026-01-04 — [card](https://huggingface.co/meta-models/Muse-Glimmer-30B)
- Licence terms [vendor]: Apache 2.0, "intended for commercial and research use"; a separate USAGE_POLICY.md is linked from the card (text not read). The card lists "Synthetic data generation" and "LLM-as-a-judge evaluation" as intended uses — [card](https://huggingface.co/meta-models/Muse-Glimmer-30B)
- Lineage [vendor]: "distilled from Muse Spark", Meta's own larger model (the open sibling is `meta-models/Muse-Spark-Open-816B-A42B`, 822B, gated manual [hub]). No third-party weights or outputs are named on the card or in the Hugging Face launch post — [card](https://huggingface.co/meta-models/Muse-Glimmer-30B); [HF blog](https://huggingface.co/blog/muse-glimmer)
- GGUF [hub]:
  - official `meta-models/Muse-Glimmer-30B-GGUF` (sha `b44f1072cf75e918a1b82a3a17b45c4389b076e7`): `Muse-Glimmer-30B-KQuant-17GB-Q4_K_M.gguf` 16.76 GB; card also lists `Muse-Glimmer-30B-KQuant-Dynamic-Q4_K_XL.gguf` 19.7 GB; **no Q8_0 and no BF16 in the official repo** — [repo](https://huggingface.co/meta-models/Muse-Glimmer-30B-GGUF)
  - `ggml-org/Muse-Glimmer-30B-GGUF` (sha `96ecc700c116fd2f173427a0518b0ad053666da0`): `Muse-Glimmer-30B-Q4_K_M.gguf` 19.25 GB, `Muse-Glimmer-30B-Q8_0.gguf` 29.61 GB — [repo](https://huggingface.co/ggml-org/Muse-Glimmer-30B-GGUF)
  - `bartowski/Muse-Glimmer-30B-GGUF` (sha `01e1b7c30e19e1823ee9a73dec51d12f59ec4857`): `Muse-Glimmer-30B-Q4_K_M.gguf` 17.31 GB, `Muse-Glimmer-30B-Q8_0.gguf` 29.61 GB — [repo](https://huggingface.co/bartowski/Muse-Glimmer-30B-GGUF)
  - most downloaded is `unsloth/Muse-Glimmer-30B-GGUF` (sha `faa5b025c584459c13febfa5c59883516710ae39`), which has Q8_0 29.61 GB but no plain Q4_K_M — [repo](https://huggingface.co/unsloth/Muse-Glimmer-30B-GGUF)
- llama.cpp: upstream. PR #26841 "model: Muse Glimmer Support" merged 2026-08-10 (GitHub API, checked 2026-12-12); official GGUF card says build `b10353` or newer is required and `--jinja` "is not optional" [vendor] — [PR](https://github.com/ggml-org/llama.cpp/pull/26841); [GGUF card](https://huggingface.co/meta-models/Muse-Glimmer-30B-GGUF)
- vLLM [vendor/third-party]: the HF launch post gives only `--model-impl transformers` for vLLM; no minimum version stated — [HF blog](https://huggingface.co/blog/muse-glimmer)
- Thinking [vendor]: **"Reasoning cannot be switched off. The template opens the thinking channel unconditionally, so `--reasoning off`, `--reasoning on` and `"reasoning_effort": "none"` all have no effect."** Control is `reasoning_strength` = low / medium / high / xhigh, default high, via `--chat-template-kwargs` or a system-prompt line; `--reasoning-budget N` hard-caps thinking tokens; thinking is routed to `reasoning_content` — [GGUF card](https://huggingface.co/meta-models/Muse-Glimmer-30B-GGUF)
- Template quirks [vendor]: stop tokens are two ids (200001, 200008); one marks end-of-message, not end-of-turn. "Nothing errors when a generation runs out of context: the request simply produces no answer", and `llama-server` divides `-c` across `-np` slots — [GGUF card](https://huggingface.co/meta-models/Muse-Glimmer-30B-GGUF)
- Role evidence [vendor, "High Reasoning", against Gemma4-31B thinking / Qwen3.6-27B thinking]: IFBench 77.0 / 76.0 / 70.8; AA-LCR 80.0 / 68.3 / 73.3; Beam128K 65.1 / 58.2 / 63.0; GPQA Diamond 83.5 / 85.7 / 84.2; MCP Atlas 75.5 / 54.2 / 62.5; tau3-Banking 23.5 / 15.1 / 16.7. Vendor quantization loss: 0.2% (K-Quant-Dynamic) and 1.0% (K-Quant-17GB) averaged over 15 benchmarks — [card](https://huggingface.co/meta-models/Muse-Glimmer-30B)
- Cross-vendor numbers for Muse Glimmer: Thinking Machines' table gives it LongBench v2 33.1%, ComplexConstraints v1.1 35.6% (highest in that row), AA-Omniscience non-hallucination rate 16.4%, internal "Misbehavior" 46.4% [competitor-run] — [Inkling 2 Mini card](https://huggingface.co/thinkingmachines/Inkling-2-Mini)
- Known problems:
  - llama.cpp issue #29613 "Muse Glimmer ignores response_format json_schema with --jinja" (closed; fix PR #29615 closed). Merge date of the fix not checked, so the pinned build must postdate it [community/GitHub] — [issue](https://github.com/ggml-org/llama.cpp/issues/29613)
  - open llama.cpp items: #27475 "set Muse Glimmer thinking tags in common_chat_params", #26873 memory growth after mmproj use, #32425 convert script failure [GitHub issue search, 2026-12-12] — [issues](https://github.com/ggml-org/llama.cpp/issues?q=glimmer)
  - Vendor safety table: CI Memories violation 26.4 (Gemma 12.1), Siren AgentDojo attack success 28.4 [vendor] — [card](https://huggingface.co/meta-models/Muse-Glimmer-30B)
- Larger in-band sibling: none. The only other Meta 2026 open LLM is the 822B Muse Spark Open [hub] — [org](https://huggingface.co/meta-models)

#### 1b. "GPT OSS 20B" -> `openai/gpt-oss-20b` (OpenAI). IN BAND under the relaxed 20B floor (20.91B).
- Identification: unambiguous. No successor of that size exists on the hub: the `openai` org's only open LLMs are `gpt-oss-20b`, `gpt-oss-120b` (both 2025-08-04) and the two `gpt-oss-safeguard` classifiers (2025-09-18) [hub] — [org](https://huggingface.co/openai)
- [hub] sha `6cee5e81ee83917806bbde320786a8fb61efebee`; created 2025-08-04; **20,914,757,184** params (hub total; MoE weights stored MXFP4); apache-2.0; not gated; no base_model; `GptOssForCausalLM`, no custom code — [hub page](https://huggingface.co/openai/gpt-oss-20b)
- Type [vendor]: **MoE**, 20.91B total / 3.61B active, 24 layers, 32 experts top-4; text only; context 131,072; knowledge cutoff June 2024 — [model card paper](https://arxiv.org/html/2508.10925v1)
- Licence: Apache 2.0, no output restrictions stated on the card [vendor] — [card](https://huggingface.co/openai/gpt-oss-20b)
- Lineage [vendor]: OpenAI's own pretraining plus "CoT RL similar to OpenAI o3"; the abstract says "trained using large-scale distillation and reinforcement learning" (teacher not named; no other lab's model is mentioned) — [arXiv 2508.10925](https://arxiv.org/abs/2508.10925)
- GGUF [hub]:
  - `unsloth/gpt-oss-20b-GGUF` (sha `d449b42d93e1c2c7bda5312f5c25c8fb91dfa9b4`): `gpt-oss-20b-Q4_K_M.gguf` 11.62 GB, `gpt-oss-20b-Q8_0.gguf` 12.11 GB, `gpt-oss-20b-F16.gguf` 13.79 GB — [repo](https://huggingface.co/unsloth/gpt-oss-20b-GGUF)
  - `ggml-org/gpt-oss-20b-GGUF` (sha `41e8a94d15d62070b36cf4553a0250717ecf46b8`) is the most downloaded (638K); its main MXFP4 file name and size were not captured by my filter and should be read off the repo — [repo](https://huggingface.co/ggml-org/gpt-oss-20b-GGUF)
  - [inference] Q4 to Q8 sizes differ by under 0.5 GB because the MoE weights are natively 4-bit; "Q8_0" buys almost nothing for this model.
- llama.cpp: upstream support since August 2025 (ggml-org GGUF repo created 2025-08-02 [hub]); vLLM: card pins a `0.10.1+gptoss` wheel, i.e. supported well before v0.35.0 [vendor] — [card](https://huggingface.co/openai/gpt-oss-20b)
- Thinking [vendor]: reasoning levels low / medium / high set in the system prompt ("Reasoning: high"); **no off level is documented**. Must be used with the Harmony response format ("will not work correctly otherwise"); output is split into analysis and final channels — [card](https://huggingface.co/openai/gpt-oss-20b)
- Role evidence [vendor, low / medium / high]: GPQA Diamond no tools 56.8 / 66.0 / 71.5; Tau-Bench Retail 35.0 / 47.3 / 54.8; MMLU 80.4 / 84.0 / 85.3; instruction-hierarchy prompt-injection hijacking 0.639; SimpleQA hallucination rate 0.914, PersonQA 0.532; BBQ ambiguous 0.79. "Structured Outputs: Supported". No IFEval, IFBench, BFCL or long-context number is in the model card — [model card paper](https://arxiv.org/html/2508.10925v1)
- Third-party numbers: Arcee reports Trinity Mini beating gpt-oss on BFCL V3 (59.67) and SimpleQA [competitor claim via press] — [VentureBeat](https://venturebeat.com/ai/arcee-aims-to-reboot-u-s-open-source-ai-with-new-trinity-models-released). Artificial Analysis listed gpt-oss-20B (high) at about 24 on its April 2026 index, against 37 for Qwen3.5 35B-A3B [independent, read from search snippet] — [Artificial Analysis](https://artificialanalysis.ai/articles/sub-32b-open-weights)
- Known problems:
  - llama.cpp grammar and Harmony: a user found "grammar is applied before llama.cpp skips some of the harmony tags" and had to model the channel tokens in the grammar [community] — [llama.cpp discussion 15341](https://github.com/ggml-org/llama.cpp/discussions/15341). Users report being unable to turn reasoning off [community] — [discussion 12204](https://github.com/ggml-org/llama.cpp/discussions/12204)
  - Ollama write-ups report gpt-oss:20b frequently failing strict JSON [community] — [glukhov.org](https://www.glukhov.org/post/2025/10/ollama-gpt-oss-structured-output-issues/)
  - Over-refusal on government/policy questions: a blog experiment found gpt-oss-20b refusing often, with reasoning traces citing an invented policy about political content; the finding is contested in its own comments (forced yes/no format) [community] — [Substack](https://msukhareva.substack.com/p/another-big-problem-of-gpt-oss-erratic)
  - Refusal behaviour shifts with framing and language; inconsistent assistance in 13% of matched pairs [independent paper] — [arXiv 2510.01259](https://arxiv.org/html/2510.01259v1)
  - Vendor: chain of thought is unrestricted and "can contain hallucinated content" [vendor] — [model card paper](https://arxiv.org/html/2508.10925v1)
- Larger sibling: `openai/gpt-oss-120b`, sha `b5c939de8f754692c1647ca79fbf85e8c1e70f8a`, 116,829,156,672 params, 5.1B active: **above the band**. `ggml-org/gpt-oss-120b-GGUF` `gpt-oss-120b-MXFP4.gguf` is 63.39 GB; `unsloth` Q4_K_M is 62.77 GB in two parts [hub] — [repo](https://huggingface.co/ggml-org/gpt-oss-120b-GGUF). Nothing from OpenAI sits between 21B and 117B.

#### 1c. Inkling 2 Mini -> `thinkingmachines/Inkling-2-Mini` (Thinking Machines Lab, Inc., US). IN BAND.
- Identification: unambiguous. A research variant `thinkingmachines/TML-d24-varloop-research` (26.39B, variable loop count) also exists and is not the candidate [hub] — [org](https://huggingface.co/thinkingmachines)
- [hub] sha `fcd43a4241eb71e9f56f5f4d4bb125438cc613d9`; created 2026-11-17 (card: released 2026-11-20); hub total **26,388,646,440** (mixed NVFP4 / MXFP8 checkpoint, so the hub count is of packed tensors; card states 26.4B); apache-2.0; not gated; no base_model; `Inkling2LoopForConditionalGeneration`, no custom_code tag — [hub page](https://huggingface.co/thinkingmachines/Inkling-2-Mini)
- Type [vendor]: **MoE, looped**: 24 layers, middle 12 run three times with shared weights (48 layer applications), 8 of 128 experts per token; 26.4B total, 3.4B active, "5.4B effective active parameters per token"; text + image in, text out; context "up to 1M tokens" — [card](https://huggingface.co/thinkingmachines/Inkling-2-Mini)
- Licence: Apache 2.0 plus a linked Model Acceptable Use Policy (text not read) [vendor] — [card](https://huggingface.co/thinkingmachines/Inkling-2-Mini)
- Lineage [vendor]: "derived from our mainline predictive scaling ladder"; experts pruned from 384 at mid-training, then trained on "1T tokens distilled from a larger internal Inkling model"; alignment by on-policy distillation. No other lab's model is named. Training data "generated internally, or synthetically generated or augmented" (generator not named) — [TML post](https://thinkingmachines.ai/news/inkling-2-mini/); [card](https://huggingface.co/thinkingmachines/Inkling-2-Mini)
- GGUF [hub]:
  - `ggml-org/Inkling-2-Mini-GGUF` (linked from the vendor card; sha `0bdc580634ceac4c4d921f452777bf44228de9af`): `Inkling-2-Mini-Q8_0.gguf` 27.82 GB, `Inkling-2-Mini-BF16.gguf` 52.23 GB; a 4-bit `IQ4_NL` file (17.63 GB per a community article) exists but there is **no Q4_K_M in this repo** — [repo](https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF)
  - `lmstudio-community/Inkling-2-Mini-GGUF` (sha `23c938b028945d4b0fa9f71fb603b5cd1a683e71`): `Inkling-2-Mini-Q4_K_M.gguf` 17.48 GB, `Inkling-2-Mini-Q8_0.gguf` 27.82 GB — [repo](https://huggingface.co/lmstudio-community/Inkling-2-Mini-GGUF)
  - most downloaded `unsloth/Inkling-2-Mini-GGUF` (7.45M; sha `8078d149286eec7193795413b9e0643da6d11fa1`): `Inkling-2-Mini-UD-Q4_K_M.gguf` 16.61 GB — [repo](https://huggingface.co/unsloth/Inkling-2-Mini-GGUF)
- llama.cpp: upstream but three weeks old. PR #32694 "Inkling 2 Mini" merged 2026-11-20; loop fix PR #32704 merged 2026-11-21 (GitHub API). A community CPU test found Unsloth "mainline" files gave perplexity 28.40 before #32704 and 2.91 after, and that Unsloth's repository-root files fail on mainline with a missing-tensor error (they target Unsloth's fork) [community] — [PR 32694](https://github.com/ggml-org/llama.cpp/pull/32694); [PR 32704](https://github.com/ggml-org/llama.cpp/pull/32704); [computingforgeeks](https://computingforgeeks.com/?p=193191)
- vLLM [vendor]: card links a vLLM recipe; minimum version not stated in anything I read — [card](https://huggingface.co/thinkingmachines/Inkling-2-Mini)
- Thinking [vendor]: `reasoning_effort` named levels none (0.0), minimal (0.1), low (0.2), medium (0.7), high (0.9, default), xhigh / max (0.99), or a number; the template injects the number as a system message. **"Setting reasoning effort to its minimum does not fully disable reasoning."** — [HF blog](https://huggingface.co/blog/inkling2mini); [card](https://huggingface.co/thinkingmachines/Inkling-2-Mini)
- Role evidence [vendor; columns Inkling 2 Mini / Gemma 4 31B / Muse Glimmer / Qwen3.8-27B / Nemotron 3.5 Super VL]: ComplexConstraints v1.1 33.4 / 31.6 / 35.6 / 30.1 / 30.1; LongBench v2 66.9 / 52.9 / 33.1 / 52.3 / 62.1; GraphWalks BFS 256K 69.7 / - / - / 50.4 / 63.3; MRCR v2 8-needle 256K-512K 46.4 / - / - / 38.0 / 5.7; MCP Atlas 82.7 / 54.2 / 75.5 / 77.3 / 67.7; AA-Omniscience non-hallucination 63.4 / 14.5 / 16.4 / 71.4 / 69.5; FORTRESS benign 96.4 — [card](https://huggingface.co/thinkingmachines/Inkling-2-Mini)
- Vendor's own caveat, directly on the role: **"Inkling 2 Mini is not the strongest small model for multi-turn chat or for instructions with many constraints."** MultiChallenge 50.0%, trailing Qwen3.8-27B [vendor] — [TML post](https://thinkingmachines.ai/news/inkling-2-mini/)
- Independent: Artificial Analysis placed it at 20 on its Intelligence Index [independent, search snippet; index version differs from the April article] — [Artificial Analysis](https://artificialanalysis.ai/models/open-source/small)
- Known problems:
  - Vendor: "the model sometimes became stuck in long reasoning loops ... We recommend setting limits on output tokens and agent turns"; over-caution on mental-health topics; lower quality outside English — [card](https://huggingface.co/thinkingmachines/Inkling-2-Mini)
  - Open llama.cpp issues (2026-12-12): #32836 "--reasoning-budget re-arms on each new thinking block, Inkling 2 can think forever"; #33785 "chat: fix inkling grammar for tool_choice required and none" (open PR); #32966 tool_choice=auto calls an undeclared tool; #32785 KV cache locality — [issues](https://github.com/ggml-org/llama.cpp/issues?q=inkling)
  - Community CPU test: about 70 of 375 generated tokens were answer, the rest reasoning, at default effort [community] — [computingforgeeks](https://computingforgeeks.com/?p=193191)
- Larger siblings: `thinkingmachines/Inkling-Small` 266B, `Inkling-2-Small` 594B, `Inkling` 952B: all far above the band [hub] — [org](https://huggingface.co/thinkingmachines)

### Inferences
- The three are lab-independent of each other and of the seven citizen lineages by weights. Residual relatedness is of the ordinary kind (shared public training data; unnamed synthetic-data generators for Inkling).
- Because none can stop thinking, the "thinking-off plus bounded rationale field" pattern recommended in the earlier report does not apply to any of them. The battery's Stage 0.3 (what does each model emit under a grammar with thinking on) becomes a gate for all three, and `--reasoning-budget` behaviour needs a direct test (it is reported broken for Inkling).
- Muse Glimmer is the only dense model of the three and the only one with vendor IFBench and AA-LCR numbers; its weak cross-vendor LongBench v2 (33.1% in TML's table against Meta's own AA-LCR 80.0) is a conflict between vendors that only a local long-input test resolves.
- gpt-oss-20b is the smallest (3.6B active) and oldest (knowledge cutoff June 2024); published evidence puts it clearly below 27-31B 2026 models on general capability. It will be fast.
- Inkling 2 Mini's vendor statement about many-constraint instructions is the single most role-relevant negative statement found for any candidate.

### Gaps
- No JSON-schema or structured-output benchmark result for any of the three.
- No independent political-lean, sycophancy or policy-refusal measurement for Muse Glimmer or Inkling 2 Mini. For gpt-oss-20b only a contested blog post and one framing-sensitivity paper.
- USAGE_POLICY.md (Meta) and the Thinking Machines Acceptable Use Policy were not read.
- Whether llama.cpp delays a grammar until after the thinking channel for these architectures is not established by any primary source I found.
- vLLM v0.35.0 support for Muse Glimmer (native, as opposed to `--model-impl transformers`) and for Inkling 2 Mini was not verified.

---

## 2. Inventory of other eligible candidates from Western labs (20B-70B)

### Takeaway
Beyond the three named models there are five further lineage-clean general-purpose candidates worth shortlisting (Olmo 3.1 32B Instruct, Jamba2 Mini, LFM2.5-24B-A2B, Trinity Mini, Llama 3.3 70B) and a second tier that is eligible but weak, old, licence-restricted or coding-tuned. The strongest near-miss is Aleph Alpha's Bienenelfe 1.1 at 75.1B, 7% over the ceiling.

### Cited Findings

#### Allen Institute for AI: `allenai/Olmo-3.1-32B-Instruct`
- [hub] sha `ac0587e4a7744a551c059d8cd17ba220bc940dae`; created 2025-12-10; 32,233,522,176 params; apache-2.0; not gated; base_model is its own DPO stage; `Olmo3ForCausalLM`, no custom code — [hub](https://huggingface.co/allenai/Olmo-3.1-32B-Instruct)
- Dense, text-only; config `max_position_embeddings` 65536 [hub config]; knowledge cutoff Dec 2024; "intended for research and educational use in accordance with Ai2's Responsible Use Guidelines" [vendor] — [card](https://huggingface.co/allenai/Olmo-3.1-32B-Instruct)
- Lineage [vendor]: pretrained by Ai2 on Dolma 3, post-trained on Dolci (SFT, DPO, RLVR); all stages released. **Flag (synthetic-data exposure):** the official Dolci Instruct SFT dataset card lists WildChat with responses regenerated by GPT-4.1; a third-party mirror says the Dolci Think SFT traces were generated by **QwQ-32B** (Alibaba, Qwen family) for math/code and DeepSeek R1 for chat/safety [unverified against the paper]. The 32B Instruct card lists both Dolci-Think-SFT and Dolci-Instruct-SFT under its SFT stage — [Dolci Instruct SFT card](https://huggingface.co/datasets/allenai/Dolci-Instruct-SFT-7B/blob/main/README.md); [mirror](https://books-1k9.pages.dev/en/olmo-3/dolci-dataset); [card](https://huggingface.co/allenai/Olmo-3.1-32B-Instruct)
- GGUF [hub]: `bartowski/allenai_Olmo-3.1-32B-Instruct-GGUF` (sha `9333dd15d3493f228eccc9723f67cb6cdb77fb6d`): `allenai_Olmo-3.1-32B-Instruct-Q4_K_M.gguf` 19.48 GB, `...-Q8_0.gguf` 34.25 GB. Most downloaded is `mradermacher/Olmo-3.1-32B-Instruct-i1-GGUF` (Q4_K_M 19.48 GB, no Q8_0). No official GGUF — [repo](https://huggingface.co/bartowski/allenai_Olmo-3.1-32B-Instruct-GGUF)
- Thinking: none in the Instruct model; a separate `allenai/Olmo-3.1-32B-Think` (sha `97ade57a9cc55ed48bcd76be4b7a3b6fee61b80d`, same size) always thinks [hub/vendor] — [Think](https://huggingface.co/allenai/Olmo-3.1-32B-Think)
- Role evidence [vendor]: IFEval 88.8, IFBench 39.7, GPQA 48.6, MMLU 80.9, AlpacaEval 2 LC 59.8, "Safety" 89.5; the same table gives Qwen 3 32B no-think IFEval 87.5 / IFBench 31.3 and Gemma 3 27B 85.4 / 31.3. Instruct SFT includes a 227,579-prompt tool-use set — [card](https://huggingface.co/allenai/Olmo-3.1-32B-Instruct); [Dolci card](https://huggingface.co/datasets/allenai/Dolci-Instruct-SFT-7B/blob/main/README.md)

#### AI21 Labs (Israel): `ai21labs/AI21-Jamba2-Mini`
- [hub] sha `24cbbd23e3df170f254aa601d907cdf416ffd344`; created 2026-01-06; 51,570,323,328 params; apache-2.0; not gated; no base_model; `JambaForCausalLM`, no custom code — [hub](https://huggingface.co/ai21labs/AI21-Jamba2-Mini)
- [vendor] Hybrid SSM-Transformer (Mamba + attention) **MoE**, 52B total / 12B active (config: 16 experts, 2 per token); text only; 256K context; no reasoning mode ("without the computational overhead of reasoning models") — [card](https://huggingface.co/ai21labs/AI21-Jamba2-Mini)
- Lineage [vendor]: "post-training pipeline starting from Jamba 1.5 pre-training", AI21's own; mid-training on 500B tokens; RL with "verifiable and model-based rewards" (reward model not named) — [card](https://huggingface.co/ai21labs/AI21-Jamba2-Mini)
- GGUF [hub]: `bartowski/ai21labs_AI21-Jamba2-Mini-GGUF` (sha `867828fd45f0c97816d26b27ca14d9b40ee12f91`): `ai21labs_AI21-Jamba2-Mini-Q4_K_M.gguf` 31.18 GB; Q8_0 is split in two parts, 39.14 + 15.67 GB. The most-downloaded Jamba2 GGUF is an "uncensored" derivative, not the original. No official GGUF — [repo](https://huggingface.co/bartowski/ai21labs_AI21-Jamba2-Mini-GGUF)
- vLLM [vendor]: needs 0.12.0+, launch line uses `--mamba-ssm-cache-dtype float32 ... --quantization experts_int8`, hermes tool parser — [card](https://huggingface.co/ai21labs/AI21-Jamba2-Mini)
- Role evidence [vendor]: claims to "excel" on IFBench, IFEval, Collie and FACTS and to hold throughput at 100K+ tokens, **but numbers are only in chart images**; human side-by-side was against Ministral3 14B only — [AI21 blog](https://www.ai21.com/blog/introducing-jamba2/)

#### Liquid AI (US): `LiquidAI/LFM2.5-24B-A2B` (in band only under the relaxed floor)
- [hub] sha `3dc4cd09c9a2a99e1e819693e79d3aba5e9bb4f2`; created 2026-10-12; 23,971,585,280 params; licence tag `other` / `lfm1.0` (LFM Open License v1.0; **licence text not read**, flag for commercial-use threshold and any output terms); not gated; base_model is its own Base; `Lfm2MoeForCausalLM`, no custom code — [hub](https://huggingface.co/LiquidAI/LFM2.5-24B-A2B)
- [vendor] MoE with convolution + attention blocks, 24.0B total / 2.45B active, 64 experts top-4; text only; 131,072 context; **"a pure reasoning model that always thinks before it answers"**; default tool calls are Pythonic lists, not JSON; recommended temperature 0.1 with repetition_penalty 1.05 — [card](https://huggingface.co/LiquidAI/LFM2.5-24B-A2B)
- Lineage [vendor]: own pretraining (36T tokens); post-training includes "teacher specialization, two multi-domain on-policy distillation stages" with **teacher not named** — [card](https://huggingface.co/LiquidAI/LFM2.5-24B-A2B)
- GGUF [hub], official `LiquidAI/LFM2.5-24B-A2B-GGUF` (sha `d790f111166905bfb36a81e12a403701ac23a1ca`): `LFM2.5-24B-A2B-Q4_K_M.gguf` 14.53 GB, `LFM2.5-24B-A2B-Q8_0.gguf` 25.49 GB — [repo](https://huggingface.co/LiquidAI/LFM2.5-24B-A2B-GGUF)
- Role evidence [vendor, vs Qwen3.6-35B-A3B / Gemma-4-26B-A4B / Nemotron 3.5 Lightning]: IFEval 96.75 / 93.06 / 92.00 / 94.19; IFBench 74.69 / 64.21 / 47.44 / 71.67; Multi-IF 84.38; BFCLv4 65.01 / 65.00 / 57.09 / 53.78; GPQA Diamond 74.42 / 83.69 — [card](https://huggingface.co/LiquidAI/LFM2.5-24B-A2B)
- Older sibling `LiquidAI/LFM2-24B-A2B` (sha `20052c41d2a7ccca3d5325331dd54de0c4d9021e`, 23.84B, 2026-02-24): no reasoning, but **32,768 context**, too small for the role; official GGUF Q4_K_M 14.42 GB, Q8_0 25.35 GB [hub/vendor] — [card](https://huggingface.co/LiquidAI/LFM2-24B-A2B)

#### Arcee AI (US): `arcee-ai/Trinity-Mini`
- [hub] sha `e7fa016763d03089ab547c9ee19044980073669b`; created 2025-12-01; 26,123,974,400 params; licence `other` / openmdw-1.1; not gated; base_model its own `Trinity-Mini-Base`; `AfmoeForCausalLM` with **custom_code tag** (transformers needs trust_remote_code) — [hub](https://huggingface.co/arcee-ai/Trinity-Mini)
- [vendor] MoE 26B / 3B active (128 experts, 8 active, 1 shared); text only; 128K context; "tuned for reasoning"; vLLM 0.11.1+ with `--reasoning-parser deepseek_r1`; "Supported in llama.cpp release b7061"; recommended temperature 0.15 — [card](https://huggingface.co/arcee-ai/Trinity-Mini)
- Lineage [vendor]: trained on 10T tokens curated with DatologyAI on 512 H200s; own architecture. An explicit "from scratch" sentence was not found on the card — [card](https://huggingface.co/arcee-ai/Trinity-Mini)
- GGUF [hub], official `arcee-ai/Trinity-Mini-GGUF` (sha `a11737ef4b6f89d958d3f6ab670a9aa26e4b8ad7`): `Trinity-Mini-Q4_K_M.gguf` 15.94 GB, `Trinity-Mini-Q8_0.gguf` 27.79 GB. Most downloaded is `MaziyarPanahi/Trinity-Mini-GGUF` (Q4_K_M 15.82 GB, no Q8_0) — [repo](https://huggingface.co/arcee-ai/Trinity-Mini-GGUF)
- Role evidence [vendor via press]: BFCL V3 59.67, MMLU 84.95, GPQA-Diamond 58.55; card benchmarks are an image. A search result notes the GGUF card and press say Apache 2.0 while the main card says OpenMDW-1.1 [conflict, not resolved] — [VentureBeat](https://venturebeat.com/ai/arcee-aims-to-reboot-u-s-open-source-ai-with-new-trinity-models-released)

#### Meta, older generation: `meta-llama/Llama-3.3-70B-Instruct` (band edge)
- [hub] sha `6f6073b423013f6a7d4d9f39144961bfbfbc386b`; created 2024-11-26; **70,553,706,496** params (0.8% over a literal 70B ceiling; nominal 70B class); licence `llama3.3`; **gated: manual**; base_model Llama-3.1-70B (same lab) — [hub](https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct)
- [vendor] dense, text only, 128k context, no thinking, cutoff Dec 2023; IFEval 92.1; BFCL v2 77.3 — [card](https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct)
- GGUF [hub] `bartowski/Llama-3.3-70B-Instruct-GGUF` (sha `b6c5c9f176f3279204034e1d16d393105e95cb88`): `Llama-3.3-70B-Instruct-Q4_K_M.gguf` 42.52 GB; Q8_0 split 39.93 + 35.05 GB — [repo](https://huggingface.co/bartowski/Llama-3.3-70B-Instruct-GGUF)
- Same lab as Muse Glimmer, so it cannot be a second pick alongside it.

#### Swiss AI Initiative: Apertus
- `swiss-ai/Apertus-70B-Instruct-2509` [hub]: sha `0f2767662a013c0fb631079cea883155252bc3b6`; 2025-09-01; 70,599,864,480 params (band edge); apache-2.0 plus an Acceptable Use Policy with an indemnity clause in the gate prompt; hub reports gated False; `ApertusForCausalLM` — [hub](https://huggingface.co/swiss-ai/Apertus-70B-Instruct-2509)
- [vendor] dense, trained from scratch on 15T tokens; 65,536 context; tool use supported. Ai2's table gives Apertus 70B IFEval 70.4, IFBench 26.0, GPQA 27.9 [competitor-run] — [card](https://huggingface.co/swiss-ai/Apertus-70B-Instruct-2509); [Olmo card](https://huggingface.co/allenai/Olmo-3.1-32B-Instruct)
- GGUF [hub] `unsloth/Apertus-70B-Instruct-2509-GGUF` (sha `aff98136df0e7c01a23a2e706deb489895b86879`): Q4_K_M 43.72 GB; Q8_0 split 49.73 + 25.30 GB — [repo](https://huggingface.co/unsloth/Apertus-70B-Instruct-2509-GGUF)
- `swiss-ai/Apertus-v1.5-70B` [hub]: sha `b212ebf8758bcd8200cc26b83a3f14759a94aa56`; 2026-07-24; **72,005,819,139** params (near-miss above); apache-2.0 + AUP; **gated auto**; multimodal (image, audio, text); 262,144 context; optional thinking mode (tool calling unsupported in thinking mode). **Needs the lab's forks of vLLM and transformers**; only one small community text-only GGUF (`katya228/...`, Q4_K_M 43.72 GB) [hub/vendor] — [card](https://huggingface.co/swiss-ai/Apertus-v1.5-70B)

#### Second tier, eligible by lineage but weak for the role
- `utter-project/EuroLLM-22B-Instruct-2512` [hub]: sha `e689d865bb4ef02485e6f61a2035cbcd79592abe`; 2025-12-05; 22,637,328,384; apache-2.0; gated auto (contact-consent form); `LlamaForCausalLM`; dense; EU consortium, trained on 4T tokens on MareNostrum5; SFT config uses sequence_len 32768; no tool-calling or IF numbers on the card. GGUF `bartowski/utter-project_EuroLLM-22B-Instruct-2512-GGUF` (sha `1dbd312ffa10e83e5faa855e3727cbf4abc45f08`) Q4_K_M 13.66 GB, Q8_0 24.06 GB — [card](https://huggingface.co/utter-project/EuroLLM-22B-Instruct-2512)
- `OpenLLM-France/Luciole-23B-Instruct-1.1` [hub]: sha `5b9bd1d7ab3033bb80c35a9bf95143ffdb16463f`; 2026-07-07; 23,216,467,968; apache-2.0; own base. **Flag:** config architecture is `NemotronForCausalLM` / model_type `nemotron`, and the card thanks NVIDIA for technical guidance; the weights are tagged as the consortium's own base, but the architecture class is shared with a citizen lineage. Post-trained on 16,384-token sequences. Official GGUF Q4_K_M 14.47 GB, Q8_0 24.67 GB — [card](https://huggingface.co/OpenLLM-France/Luciole-23B-Instruct-1.1)
- `CohereLabs/c4ai-command-r-08-2024` [hub]: sha `dc835b893cd3fb8f14b24970dbc2a0a6d3c22ee3`; 2024-08-19; 32,296,476,672; **cc-by-nc-4.0 plus Cohere Labs Acceptable Use Policy; gated auto**; dense, 128K, no thinking, own weights. GGUF `bartowski/c4ai-command-r-08-2024-GGUF` (sha `0390adf30f4e73160774db7d8fcd1f6172a16e65`) Q4_K_M 19.80 GB, Q8_0 34.33 GB. Non-commercial is acceptable for research but must be flagged; the model is 28 months old — [card](https://huggingface.co/CohereLabs/c4ai-command-r-08-2024)
- `microsoft/Phi-3.5-MoE-instruct` [hub]: sha `43688451b462a3351d8580625ebe1931adb3986d`; 2024-08-17; 41,873,153,344 (6.6B active); mit; custom_code tag; old. GGUF `bartowski/Phi-3.5-MoE-instruct-GGUF` Q4_K_M 25.35 GB, Q8_0 44.50 GB — [card](https://huggingface.co/microsoft/Phi-3.5-MoE-instruct)
- `RekaAI/reka-flash-3.1` [hub]: sha `dcf8d6ee3219ca177b519cab47777d42864b54bd`; 2025-05-28; 20,905,482,240; apache-2.0; `LlamaForCausalLM` format, dense; reasoning model; "consider this an English only model"; non-standard `human:` / `assistant:` prompt format. GGUF `bartowski/RekaAI_reka-flash-3.1-GGUF` Q4_K_M 13.61 GB, Q8_0 22.22 GB. Whether it was trained from scratch is not stated on the 3.1 card — [card](https://huggingface.co/RekaAI/reka-flash-3.1)
- `deepgrove/maple-preview` [hub]: sha `ac1ddd79d2b5cb4406f5d2bebdf95406ce505a07`; 2026-08-04; 20,214,030,336; mit; custom_code; 20B / 1B-active ternary MoE; card says it "may underperform on agentic benchmarks" and its transformers code needs CUDA; GGUF repo exists but no Q4_K_M / Q8_0 files matched — [card](https://huggingface.co/deepgrove/maple-preview)

#### Coding-specialised, lineage-clean, in band (not recommended as policy drafters)
- `poolside/Laguna-XS-2.1` [hub]: sha `c5f36269bbdbd3f27fddc9a9f9dbae0cf2cf57db`; 2026-06-20; 33,442,617,088; openmdw-1.1; custom_code tag; MoE 33B / 3B active; 262,144 context; thinking on by default, `enable_thinking=False` supported. llama.cpp PR #25165 merged 2026-07-22. GGUF: official `poolside/Laguna-XS-2.1-GGUF` Q4_K_M 20.27 GB; `ggml-org/Laguna-XS-2.1-GGUF` Q4_K_M 19.56 GB, Q8_0 35.60 GB. Evidence is all SWE-bench / Terminal-Bench — [card](https://huggingface.co/poolside/Laguna-XS-2.1)
- `CohereLabs/North-Mini-Code-1.0` [hub]: sha `d11e61a842617a22dc328552fa5bb86231ee4f37`; 2026-06-05; 30,484,303,872; apache-2.0; not gated; MoE 30B / 3B active; 256K; "research release ... optimized for code generation". GGUF `unsloth/North-Mini-Code-1.0-GGUF` UD-Q4_K_M 19.20 GB, Q8_0 32.44 GB; `bartowski` Q4_K_M 18.74 GB — [card](https://huggingface.co/CohereLabs/North-Mini-Code-1.0)
- `RecursiveSI/flint-v1.1` [hub]: sha `db1fdc0fbffecf3b1df4fa2b0d44b75e5237e469`; 2026-12-02; 39,785,287,456; apache-2.0; MoE 39.8B / ~2.5B active; 262,144 context; "for coding agents"; card ships SGLang only ("Transformers modeling code is not included yet"); `ggml-org/Flint-v1.1-GGUF` Q4_K_M 23.39 GB, Q8_0 42.35 GB. Lab location not verified — [card](https://huggingface.co/RecursiveSI/flint-v1.1)

#### Near-misses just above 70B
- `Aleph-Alpha/Bienenelfe-1.1` (Germany) [hub]: sha `bedf8f6910453e42025b63ce207366ecd13b8609`; 2026-11-20; **75,112,665,344** (card: 75,128,393,984); apache-2.0; not gated; `Kolibri1_1ForCausalLM`, library tag vllm. [vendor] MoE 75B / 3.44B active; German + English; 262,144 native context; thinking with `reasoning_effort` low/medium/high and **can be disabled** (`none` or `enable_thinking=false`); vLLM needs the lab's `aleph-alpha-inference` plugin; official GGUF `Aleph-Alpha/Bienenelfe-1.1-GGUF` (sha `cb4221b53ebed8ef81fa90f2047cb909e7938d3c`) Q4_K_M 45.51 GB, Q8_0 79.95 GB. Vendor table: IFBench 82.7 (Qwen3.8 27B 80.9, Gemma 4 26B-A4B 80.1, GPT-OSS 120B 70.3), BFCL v4 62.7, GPQA Diamond EN 87.1. **Flag:** "Our model's training data also contains material generated with Chinese language models that are known to carry bias" (generators not named; the lab says it filtered and counter-trained) — [card](https://huggingface.co/Aleph-Alpha/Bienenelfe-1.1)
- `Zyphra/ZAYA1-74B-preview` [hub]: sha `bc8eb46689f826a195f25878093b6737568a6bc0`; 74,793,953,144; apache-2.0; "reasoning-base checkpoint which has not been tuned for chat"; needs Zyphra forks of vLLM and transformers — [card](https://huggingface.co/Zyphra/ZAYA1-74B-preview)
- `swiss-ai/Apertus-v1.5-70B` 72.0B (above), `openai/gpt-oss-120b` 116.8B (section 1b).

### Inferences
- Olmo 3.1 32B Instruct is the only candidate in the whole Western inventory that is dense, has no thinking mode, is Apache 2.0 and ungated, and uses a stock architecture; it is the low-friction option, analogous to Granite 4.1 in the earlier report, with the same weakness (GPQA 48.6). Its 65K context is adequate for inputs of tens of thousands of tokens but leaves the least headroom.
- The QwQ-32B exposure for Olmo applies most directly to the Think variant; for the Instruct variant it is indirect and unconfirmed. It is training-data exposure, not weight derivation, so it does not make Olmo a Qwen sibling in the sense of the exclusion rule, but it should be reported.
- Jamba2 Mini is the only in-band candidate with 12B active parameters, so it is the natural test of "does more active capacity help" from an Israeli lab; the cost is a hybrid Mamba architecture, a 31 GB Q4 file and no published numbers.
- LFM2.5's vendor IFEval / IFBench are the highest numeric instruction-following scores found among the Western MoE candidates, but with 2.45B active parameters, always-on thinking and a non-standard licence.
- Bienenelfe 1.1 would rank in the top three on vendor evidence if the ceiling were 76B; at Q4_K_M (45.5 GB) it fits the stated 71 GiB budget.

### Gaps
- Olmo 3 paper not read in full: QwQ / DeepSeek R1 attribution rests on a third-party mirror.
- Jamba2 Mini: no readable benchmark numbers; upstream llama.cpp support for the Jamba architecture inferred from the existence of community GGUFs, not verified against the llama.cpp source.
- LFM Open License v1.0, OpenMDW-1.1 as applied by Arcee and poolside, the Ai2 Responsible Use Guidelines and the Apertus AUPs were not read in full.
- No political-lean, sycophancy or policy-refusal evidence found for any model in this section. The Aleph Alpha China-framing study evaluated none of them (it used GPT-OSS 120B as prompt generator and judge) — [Aleph Alpha](https://aleph-alpha.com/en/blog/training-on-the-party-line/)

---

## 3. Labs checked that have nothing eligible in 20B-70B

### Takeaway
Most named labs have no original in-band chat model: their open releases are either far smaller, far larger, or fine-tunes of Qwen and other excluded families.

### Cited Findings
- **Meta `meta-llama`**: nothing since Llama 4 (April 2025). Llama 4 Scout is 108.6B, Maverick 401.6B [hub] — [org](https://huggingface.co/meta-llama). Meta's 2026 releases are under `meta-models` (section 1a).
- **Microsoft**: Phi tops out at `microsoft/phi-4` 14.66B and `Phi-4-reasoning-vision-15B` 15.12B; the only in-band original is the 2024 Phi-3.5-MoE. In-band 2026 Microsoft repos are derivatives: `Fara1.5-27B` (base Qwen/Qwen3.5-27B), `AesCode-32B` (base Qwen3-VL-32B-Instruct), `OptiMind-RL` 20.9B (base gpt-oss-20b), `MAI-DS-R1` 671B (DeepSeek) [hub] — [org](https://huggingface.co/microsoft)
- **OpenAI**: 20.9B and 116.8B only (section 1b).
- **Cohere**: current general models are out of band (`command-a-03-2025` 111B, `command-a-plus-05-2026` 218.75B, tiny-aya 3.35B); in band only Command R 08-2024 / aya-expanse-32b (2024, CC-BY-NC) and North-Mini-Code [hub] — [org](https://huggingface.co/CohereLabs)
- **AI21**: Jamba2-3B (3.03B), Jamba2-Mini (51.57B), Jamba Large 1.7 (398.6B, gated) [hub] — [org](https://huggingface.co/ai21labs)
- **Ai2**: Olmo 3 7B and 32B only; later 2026 releases are small (olmicro up to 2.7B, Olmo-Hybrid 7B) or Qwen fine-tunes [hub] — [org](https://huggingface.co/allenai)
- **Liquid AI**: LFM3 is 1.7B-2B; largest is the 24B-A2B pair [hub] — [org](https://huggingface.co/LiquidAI)
- **Essential AI**: rnj-1 / rnj-1.5 at 8.31B only [hub] — [org](https://huggingface.co/EssentialAI)
- **Apple**: only in-band repo `apple/SimpleSD-30B-instruct` is a Qwen3-30B-A3B fine-tune under apple-amlr [hub] — [repo](https://huggingface.co/apple/SimpleSD-30B-instruct)
- **xAI**: `xai-org/grok-1` and `grok-2` only; no safetensors parameter metadata on the hub; not in band by any public description [hub; sizes not verified] — [org](https://huggingface.co/xai-org)
- **Stability, Databricks**: no current LLM found by hub search [hub].
- **Reka**: reka-flash-3.1 at 20.9B (section 2); newer `reka-edge-2603` is 7.13B [hub] — [org](https://huggingface.co/RekaAI)
- **Salesforce**: xgen-small 4B and 9B only [hub] — [org](https://huggingface.co/Salesforce)
- **Aleph Alpha**: Bienenelfe-Mini-Base 11.92B (base only), Bienenelfe 1 78.1B, Bienenelfe 1.1 75.1B [hub] — [org](https://huggingface.co/Aleph-Alpha)
- **LightOn**: small models and Qwen3-8B variants only [hub] — [org](https://huggingface.co/lightonai)
- **Barcelona Supercomputing Center**: Salamandra at 2B and 7B only [hub] — [org](https://huggingface.co/BSC-LT)
- **OpenEuroLLM**: 9B "prelude" models and sub-1B test models [hub] — [org](https://huggingface.co/openeurollm)
- **Tilde (Latvia)**: `TildeAI/TildeOpen-30b` 30.68B, CC-BY-4.0, is a base model with no instruct variant [hub] — [repo](https://huggingface.co/TildeAI/TildeOpen-30b)
- **Nous Research**: no from-scratch model. Hermes-4.3-36B is a fine-tune of ByteDance Seed-OSS-36B; Hermes-4-70B is Llama [hub] — [repo](https://huggingface.co/NousResearch/Hermes-4.3-36B)
- **ServiceNow**: only in-band repo is `Apriel-Voice-27B-preview`, an audio model [hub] — [repo](https://huggingface.co/ServiceNow-AI/Apriel-Voice-27B-preview)
- **Israel, other**: `dicta-il/DictaLM-3.0-24B-Thinking` is `MistralForCausalLM` (Mistral lineage, excluded) [hub] — [repo](https://huggingface.co/dicta-il/DictaLM-3.0-24B-Thinking)
- **Australasia**: no in-band open-weight chat model from an Australian or New Zealand lab was found by hub search (`maincode` org returned nothing) [hub].

### Inferences
- The Western open-weight field in this band is thin on general-purpose dense models: Muse Glimmer and Olmo 3.1 are the only dense ones released since 2025.

### Gaps
- Org discovery relied on named orgs plus two parameter-range sweeps of the hub (top 300 per sort, per pipeline tag). An original in-band model with few downloads, no pipeline tag, or no safetensors metadata could have been missed (reka-flash-3.1 was caught only by name).

---

## 4. Ranked table, exclusions, and risks to test

### Takeaway
On published evidence and operability the order is Muse Glimmer, then a close group of gpt-oss-20b, Inkling 2 Mini and Olmo 3.1 32B Instruct, then Jamba2 Mini and LFM2.5. The ranking is my inference; the evidence is almost all vendor-reported, the vendors use different benchmarks, and none measures schema-valid multi-constraint drafting.

### Cited Findings

(1) Ranked eligible candidates. Sources are the hub pages cited in sections 1 and 2; "rank" is inference.

| Rank | Repo (lab) | Stored params, type | Licence / gating | Lineage check | 4-bit GGUF | 8-bit GGUF | Thinking | Context | Headline role evidence |
|---|---|---|---|---|---|---|---|---|---|
| 1 | `meta-models/Muse-Glimmer-30B` (Meta) | 29.78B dense, +image | Apache 2.0, open | Clean: distilled from Meta's own Muse Spark | official KQuant Q4_K_M 16.76 GB; ggml-org Q4_K_M 19.25 GB | ggml-org Q8_0 29.61 GB | always on, low-xhigh | 131K+ | vendor IFBench 77.0, AA-LCR 80.0 |
| 2 | `openai/gpt-oss-20b` (OpenAI) | 20.91B MoE, 3.6B active | Apache 2.0, open | Clean | unsloth Q4_K_M 11.62 GB | unsloth Q8_0 12.11 GB | always on, low-high, Harmony | 131K | vendor GPQA 71.5 (high); AA ~24 (Apr 2026) |
| 3 | `thinkingmachines/Inkling-2-Mini` (TML) | 26.4B looped MoE, 3.4B active (5.4B effective), +image | Apache 2.0 + AUP, open | Clean: distilled from internal Inkling | lmstudio-community Q4_K_M 17.48 GB | ggml-org Q8_0 27.82 GB | cannot be fully disabled; effort 0-0.99 | up to 1M | vendor LongBench v2 66.9, ComplexConstraints 33.4; AA 20 |
| 4 | `allenai/Olmo-3.1-32B-Instruct` (Ai2) | 32.23B dense | Apache 2.0, open | Clean weights; flag GPT-4.1 and possible QwQ-32B / DeepSeek R1 synthetic data | bartowski Q4_K_M 19.48 GB | bartowski Q8_0 34.25 GB | none | 65K | vendor IFEval 88.8, IFBench 39.7, GPQA 48.6 |
| 5 | `ai21labs/AI21-Jamba2-Mini` (AI21) | 51.57B hybrid Mamba MoE, 12B active | Apache 2.0, open | Clean | bartowski Q4_K_M 31.18 GB | bartowski Q8_0 39.14 + 15.67 GB | none | 256K | vendor claims only, no numbers |
| 6 | `LiquidAI/LFM2.5-24B-A2B` (Liquid) | 23.97B MoE, 2.45B active | LFM Open License v1.0 (flag) | Clean weights; unnamed distillation teacher | official Q4_K_M 14.53 GB | official Q8_0 25.49 GB | always on | 131K | vendor IFEval 96.75, IFBench 74.69, BFCLv4 65.01 |
| 7 | `arcee-ai/Trinity-Mini` (Arcee) | 26.12B MoE, 3B active | OpenMDW-1.1, open; custom code in transformers | Clean | official Q4_K_M 15.94 GB | official Q8_0 27.79 GB | reasoning-tuned; off switch not documented | 128K | vendor BFCL V3 59.67 |
| 8 | `meta-llama/Llama-3.3-70B-Instruct` (Meta) | 70.55B dense | Llama 3.3 licence, gated manual | Clean; same lab as rank 1 | bartowski Q4_K_M 42.52 GB | bartowski Q8_0 39.93 + 35.05 GB | none | 128K | vendor IFEval 92.1, BFCL v2 77.3 |
| 9 | `swiss-ai/Apertus-70B-Instruct-2509` (ETH/EPFL) | 70.60B dense | Apache 2.0 + AUP | Clean, fully open data | unsloth Q4_K_M 43.72 GB | unsloth Q8_0 49.73 + 25.30 GB | none | 65K | Ai2-run IFEval 70.4, IFBench 26.0 |
| 10 | `utter-project/EuroLLM-22B-Instruct-2512` | 22.64B dense | Apache 2.0, gated auto | Clean | bartowski Q4_K_M 13.66 GB | bartowski Q8_0 24.06 GB | none | 32K (SFT config) | none role-relevant |
| 11 | `CohereLabs/c4ai-command-r-08-2024` (Cohere) | 32.30B dense | CC-BY-NC 4.0 + AUP, gated | Clean | bartowski Q4_K_M 19.80 GB | bartowski Q8_0 34.33 GB | none | 128K | none recent |
| - | Near-miss: `Aleph-Alpha/Bienenelfe-1.1` | 75.11B MoE, 3.44B active | Apache 2.0, open | Clean weights; flag Chinese-model synthetic data | official Q4_K_M 45.51 GB | official Q8_0 79.95 GB | can be off | 262K | vendor IFBench 82.7, BFCL v4 62.7 |

Three-lab combinations that satisfy "three different labs, all outside the seven lineages": the requester's set (Meta, OpenAI, Thinking Machines) qualifies as it stands. Ai2 (Olmo), AI21 (Jamba2) and Liquid are the substitutes if one of the three fails Stage 0.

(2) Excluded, with reason (all [hub] unless stated)
- Derived from a citizen lineage: `microsoft/Fara1.5-27B` (Qwen3.5-27B); `microsoft/AesCode-32B` (Qwen3-VL-32B); `apple/SimpleSD-30B-instruct` and `perplexity-ai/browsesafe` (Qwen3-30B-A3B); `fastino/GLiDE-27B` (Qwen3_5 architecture class); `ornith-ai/Ornith-1.5-35B-A3B` ("developed on top of Qwen3.5 and Gemma4" per its card); `GrootTeam/Groot-19B-A3B-261023` ("starts from Qwen3.6-35B-A3B"); `JetBrains/Qwen3.8-3.6-27B-blend`; `deepcogito/cogito-v1-preview-qwen-32B`; `dicta-il/DictaLM-3.0-24B` (Mistral class); `MultiverseComputingCAI/Comet_60B_A12B` (Nemotron 3.5 Super VL).
- Derivative of another lab's model (counts as that lab's lineage, not independent): `NousResearch/Hermes-4.3-36B` (ByteDance Seed-OSS-36B); `NousResearch/Hermes-4-70B`, `deepcogito/cogito-v2-preview-llama-70B`, Writer Palmyra 70B (Llama); `MultiverseComputingCAI/Hypernova-60B-2605` and `amd/gpt-oss-120b-BF16-reap-50-llmcompressor` (compressed / pruned gpt-oss-120b, 58.7B and 59.5B: OpenAI lineage, a possible in-band route to gpt-oss-120b but not an independent lab); `microsoft/OptiMind-RL` (gpt-oss-20b).
- Out of band: Llama 4 Scout 108.6B; gpt-oss-120b 116.8B; Command A 111B; Jamba Large 398.6B; Trinity Large 398.6B; Laguna-S-2.1 117.6B; Inkling Small and larger; Muse Spark Open 822B; Bienenelfe 1 / 1.1 (78.1B / 75.1B); ZAYA1-74B; Apertus v1.5 70B (72.0B); phi-4 14.7B; EuroLLM-9B; rnj-1 8.3B; Salamandra 7B.
- Unusable or wrong type: `TildeAI/TildeOpen-30b` (base only); `Zyphra/ZAYA1-74B-preview` (not chat-tuned, forks required); `ServiceNow-AI/Apriel-Voice-27B-preview` (audio); `LiquidAI/LFM2-24B-A2B` (32K context); `deepgrove/maple-preview` (preview, CUDA-only code, no standard GGUF quants); `OpenLLM-France/Luciole-23B-Instruct-1.1` (16K post-training length and a Nemotron architecture class).
- Coding-specialised (eligible by lineage, wrong tuning): `poolside/Laguna-XS-2.1`, `CohereLabs/North-Mini-Code-1.0`, `RecursiveSI/flint-v1.1`.
- Outside my region, found in passing (for the other researcher): `maxwell-model/Maxwell-V1-Flash` 36.8B (Southeast-Asian-language focus, lab location unknown), `LGAI-EXAONE/EXAONE-4.5-33B`, `naver-hyperclovax/HyperCLOVAX-SEED-Think-32B`, `KRAFTON/Raon-1-mini`, `sarvamai/sarvam-30b`, `soketlabs/EKA-1`, `baidu/ERNIE-4.5-21B-A3B-Thinking`, `IFM/K2-Horizon-MoVA-36B-A4B`.

(3) Risks to test for each top candidate (inference, tied to the cited findings above)
- **Muse Glimmer**: (a) pin a llama.cpp build after the json_schema fix (#29615) and confirm `response_format` is honoured with `--jinja`; (b) what is emitted under a grammar when thinking cannot be disabled, and whether `--reasoning-budget` truncates cleanly; (c) silent empty answer when the slot context runs out, so set `-np 1`, an explicit `-c`, and treat an empty `content` as failure; (d) the two-token stop behaviour with a custom client; (e) thinking-token cost at `low` against `high` on a 20K-token input; (f) long-input fidelity, given the conflict between Meta's AA-LCR 80.0 and TML's LongBench v2 33.1; (g) official 4-bit file is a custom "KQuant" mix, so run 3.1 against the ggml-org Q8_0; (h) no neutrality evidence exists, so stance-symmetry and refusal tests carry full weight.
- **gpt-oss-20b**: (a) Harmony channel separation under the pinned llama.cpp, and whether the JSON grammar must model channel tokens; (b) strict schema validity unconstrained, given community reports of failures; (c) refusal or disclaimer rate on government and policy drafting prompts, including whether reasoning cites invented policies; (d) fabrication of provisions (vendor SimpleQA hallucination 0.914) under test 2.4; (e) all-red-lines-clean rate at production constraint counts with only 3.6B active parameters; (f) June 2024 knowledge cutoff where scenarios reference later facts; (g) Q8_0 gives almost no extra precision, so the quantization test is uninformative here.
- **Inkling 2 Mini**: (a) Stage 0 on the exact GGUF and build: mainline files against fork-only files, perplexity sanity check; (b) runaway reasoning and the open `--reasoning-budget` bug, so enforce `max_tokens`; (c) the open grammar PR (#33785) means constrained decoding may be wrong on the pinned build; (d) the vendor's own statement on many-constraint instructions makes test 2.2 (constraint-scaling curve) decisive; (e) seed variance; (f) throughput: three passes through 12 layers means compute per token exceeds what 3.4B active suggests; (g) behaviour at effort `none` / `minimal` against `high`; (h) three weeks old, so re-pin if upstream fixes land before the main run.
- **Olmo 3.1 32B Instruct**: (a) IFBench 39.7 suggests weak multi-constraint adherence, so test 2.2 early; (b) schema validity for a model with modest tool-use training; (c) 65K context against the largest realistic input plus four drafts; (d) capability ceiling as auditor (GPQA 48.6); (e) report the synthetic-data exposure and, if the crossed same-family design is run, check for any Qwen-favouring lift.
- **Jamba2 Mini**: (a) GGUF load and correctness for the Mamba hybrid on the pinned llama.cpp, and state-cache behaviour with prompt caching off; (b) memory of a 31 GB Q4 file plus a long context beside the vLLM server; (c) no published numbers, so every ranking metric is first evidence; (d) JSON validity without a reasoning phase.
- **LFM2.5-24B-A2B**: (a) read the LFM licence before use; (b) always-on thinking under grammar; (c) default Pythonic tool-call format leaking into JSON output; (d) vendor-recommended temperature 0.1 conflicts with running at a common production temperature; (e) 2.45B active parameters on long structured input.

### Inferences
- Rank 1 for Muse Glimmer rests on being dense, mainline-supported for four months, permissively licensed and having the best vendor IFBench / long-context numbers among Western candidates; it is not supported by any independent role-relevant measurement.
- Ranks 2 to 4 are close and depend on what is valued: gpt-oss-20b for maturity and speed, Inkling 2 Mini for vendor long-context results, Olmo for simplicity and no thinking. A reader who weights "can switch thinking off" heavily should move Olmo to rank 2.
- If the ceiling could be read as "70B class" plus about 7%, Bienenelfe 1.1 would be a top-three candidate and the only strong one with a documented thinking-off switch besides Olmo and Jamba2.

### Gaps
- No single source evaluates these candidates on one footing; cross-vendor tables disagree (for example Gemma 4 31B's AA index appears as 4.4 in TML's table, clearly a different index version from the April 2026 figure of 39).
- No structured-output benchmark, no political-neutrality benchmark, and no target-machine throughput figure was found for any candidate in this file.
- GGUF main-revision shas are given for the repos inspected; individual file hashes were not collected.
