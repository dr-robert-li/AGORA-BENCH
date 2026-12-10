# New open-weight 7B-9B model families from non-East-Asian labs (state as of 2026-12-10)

Method note (applies to every section). Everything below was read on 2026-12-10 from
three primary sources per repo: the Hugging Face model API
(`https://huggingface.co/api/models/<repo>`: `createdAt`, `gated`, licence metadata,
`safetensors.total`), the repo's `config.json`, and the repo's `README.md` (model card).
Discovery was done by listing every model of about 100 lab organisations through the
HF API sorted by creation date and filtering to 6.5B-14.9B parameters.

- "Created" = HF repo creation date (can precede the public release). "Released" is given
  only where the card states it.
- "Params" = exact `safetensors.total` from the HF API. Card marketing figures are quoted
  separately where they differ.
- NOT fetched: lab blog posts, the transformers release notes, vLLM docs / recipes, and
  full licence texts (except the LFM licence). No web search was run; no roundups were used.
  Anything that would need those is listed under Gaps.
- Gated repos return 401 for `config.json` without a token, so layer counts for those are
  marked unverified.

## 1. Which families have a 7B-9B text chat/instruct/reasoning variant (repo id, date, exact params, type)

### Takeaway
Eleven lab families that are not derived from an East-Asian model have a new or updated
7B-9B chat model in the window: IBM Granite 4.1/4.2 8B, Liquid LFM2.5-8B-A1B, Ai2 Olmo 3 7B
and Olmo Hybrid 7B, Zyphra ZAYA1-8B, Essential AI Rnj-1.5, NVIDIA Nemotron-Labs-Sigma-8B
(diffusion), Google Gemma 4 E4B (and NVIDIA's Bolt finetune of it), Swiss AI Apertus v1.5 8B,
EuroLLM 9B, BSC Salamandra 7B, OpenLLM-France Luciole 8B and TII Falcon-H1R 7B. Meta, Microsoft
(Phi), Mistral (beyond Ministral 3), Cohere, AI21, Stability, xAI, Writer and Hugging Face
(SmolLM) published no new 7B-9B text chat model in 2026.

### Cited Findings

Already evaluated, listed for completeness only (not re-researched): Qwen3.5-9B, Ministral 3 8B,
Gemma 4 12B, NVIDIA Nemotron Nano 9B v2.
- `mistralai/Ministral-3-8B-Instruct-2512` is 8.92B params, repo created 2025-10-31; a 14B sibling `mistralai/Ministral-3-14B-Instruct-2512` is 13.95B — [HF API listing, mistralai](https://huggingface.co/api/models?author=mistralai&sort=createdAt&direction=-1)
- `google/gemma-4-12B-it` is 11.96B params, repo created 2026-05-23 — [HF API listing, google](https://huggingface.co/api/models?author=google&sort=createdAt&direction=-1)

New or updated in the window, independent lineage, 7B-9B:
- `ibm-granite/granite-4.2-8b`: 8,791,592,960 params; created 2026-08-07, card "Release Date: August 25, 2026"; reasoning model (`<think>`), finetuned from `ibm-granite/granite-4.1-8b-base` — [card](https://huggingface.co/ibm-granite/granite-4.2-8b)
- `ibm-granite/granite-4.1-8b`: 8,791,592,960 params; created 2026-04-06, card "Release Date: April 29th, 2026"; instruct. Base is `ibm-granite/granite-4.1-8b-base` (8.381B) — [card](https://huggingface.co/ibm-granite/granite-4.1-8b)
- `LiquidAI/LFM2.5-8B-A1B`: 8,467,856,832 params (card says "8.3B total / 1.5B active"); created 2026-05-28; "reasoning-tuned general-purpose model"; base is `LiquidAI/LFM2.5-8B-A1B-Base` — [card](https://huggingface.co/LiquidAI/LFM2.5-8B-A1B)
- `allenai/Olmo-3-7B-Instruct`: 7,298,011,136 params; created 2025-11-19, last modified 2026-06-25; instruct. Sibling reasoning model `allenai/Olmo-3-7B-Think` (created 2025-11-18, 7.298B) — [card](https://huggingface.co/allenai/Olmo-3-7B-Instruct)
- `allenai/Olmo-Hybrid-Instruct-DPO-7B`: 7,430,870,688 params; created 2026-02-20; instruct (the card's table shows DPO is the last instruct stage; no RLVR "final" hybrid model is listed). Siblings: `allenai/Olmo-Hybrid-7B` (base, 2026-01-28), `allenai/Olmo-Hybrid-Instruct-SFT-7B` (2026-02-19), `allenai/Olmo-Hybrid-Think-SFT-7B` (reasoning, 2026-02-28) — [card](https://huggingface.co/allenai/Olmo-Hybrid-Instruct-DPO-7B)
- `Zyphra/ZAYA1-8B`: 8,840,488,784 params (card says "760M active parameters and 8.4B total"); created 2026-05-04; "post-trained reasoning version"; base is `Zyphra/ZAYA1-reasoning-base` — [card](https://huggingface.co/Zyphra/ZAYA1-8B)
- `EssentialAI/rnj-1.5-instruct`: 8,310,501,376 params; created 2026-04-22; instruct; base `EssentialAI/rnj-1` — [card](https://huggingface.co/EssentialAI/rnj-1.5-instruct). Predecessor `EssentialAI/rnj-1-instruct` (8,310,501,376; created 2025-12-04; card "Total Parameters 8.3B") — [card](https://huggingface.co/EssentialAI/rnj-1-instruct)
- `nvidia/Nemotron-Labs-Sigma-8B-instruct`: 8,492,044,322 params; created 2026-10-05, card "Release Date: Hugging Face 11/12/2026"; SFT instruct variant of base `nvidia/Nemotron-Labs-Sigma-8B`; a continuous diffusion LM, English only, 8,192-token context — [card](https://huggingface.co/nvidia/Nemotron-Labs-Sigma-8B-instruct)
- `google/gemma-4-E4B-it`: 7,996,156,490 params (card: "4.5B effective (8B with embeddings)"); created 2026-03-02; instruct, any-to-any — [card](https://huggingface.co/google/gemma-4-E4B-it)
- `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16`: 7,996,156,490 params; created 2026-10-05, card release date 10/23/2026; reasoning/chat, "post-trained on the Google Gemma 4 model" (`base_model: google/gemma-4-E4B-it`) — [card](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16)
- `swiss-ai/Apertus-v1.5-8B`: 8,903,547,555 params; created 2026-07-24; instruct with optional thinking mode, multimodal input. Stage checkpoints `-SFT`, `-DPO`, `-RL` (2026-08-22) and `swiss-ai/Apertus-v1.5-8B-base` (8.84B, 2026-09-23) also exist — [card](https://huggingface.co/swiss-ai/Apertus-v1.5-8B); [org listing](https://huggingface.co/api/models?author=swiss-ai&sort=createdAt&direction=-1)
- `utter-project/EuroLLM1.5-9B-SFT`: 9,152,319,488 params; created 2026-08-29; instruct (SFT); card header says "PREVIEW RELEASE". Base `utter-project/EuroLLM1.5-9B-Base` (2026-07-06) — [card](https://huggingface.co/utter-project/EuroLLM1.5-9B-SFT)
- `utter-project/EuroLLM-9B-Instruct-2512`: 9,152,319,488 params; created 2026-01-26; instruct; base `utter-project/EuroLLM-9B-2512` — [card](https://huggingface.co/utter-project/EuroLLM-9B-Instruct-2512)
- `BSC-LT/salamandra-7b-instruct-2606`: 7,768,117,248 params; created 2026-06-30; instruct; base `BSC-LT/salamandra-7b`. Function-calling variants `salamandra-7b-fc-2607` and `-fc-2610-evo` are gated — [card](https://huggingface.co/BSC-LT/salamandra-7b-instruct-2606); [org listing](https://huggingface.co/api/models?author=BSC-LT&sort=createdAt&direction=-1)
- `OpenLLM-France/Luciole-8B-Instruct-1.1`: 8,075,686,912 params; created 2026-07-07; instruct; base `OpenLLM-France/Luciole-8B-Base` (2026-02-17). Card calls it "only the first iteration of post-trained models" — [card](https://huggingface.co/OpenLLM-France/Luciole-8B-Instruct-1.1)
- `tiiuae/Falcon-H1R-7B`: 7,585,648,736 params; repo created 2025-10-29, last modified 2026-01-21, paper arXiv 2601.02346; reasoning model built on `tiiuae/Falcon-H1-7B-Base` — [card](https://huggingface.co/tiiuae/Falcon-H1R-7B)

New in the window, 7B-9B, but derived from another family (lineage not independent):
- `speakleash/Bielik-Minitron-7B-v3.0-Instruct`: 7,477,727,232 params (card: "compressed 7.35B parameter version of the Bielik 11B v3"); created 2026-01-22; instruct; pruned and distilled from Bielik 11B v3 — [card](https://huggingface.co/speakleash/Bielik-Minitron-7B-v3.0-Instruct)
- `t-tech/T-lite-it-2.1`: 8,188,711,936 params; created 2025-12-22; `base_model: Qwen/Qwen3-8B` — [card](https://huggingface.co/t-tech/T-lite-it-2.1)
- `yandex/Yandex-8B-WMT26`: 8,036,552,704 params; created 2026-10-27; translation model on `yandex/YandexGPT-5-Lite-8B-pretrain` — [card](https://huggingface.co/yandex/Yandex-8B-WMT26)
- `microsoft/UserLM-2.0`: 8,030,277,632 params; created 2026-10-01; `base_model: meta-llama/Llama-3.1-8B-Instruct`; a user simulator, not an assistant — [card](https://huggingface.co/microsoft/UserLM-2.0)
- `amazon/GDN-primed-HQwen3-8B-Instruct`: 8,497,885,056 params; created 2026-03-31; "primed from Qwen3-8B"; siblings `Mamba2-primed-`, `GKA-primed-`, `BMOJOF-primed-HQwen3-8B-Instruct` and `-Reasoner` variants — [card](https://huggingface.co/amazon/GDN-primed-HQwen3-8B-Instruct)
- `amazon/ALoDLM-8B`: 8,190,735,360 params; created 2026-10-02; diffusion LM "initialized from the corresponding Qwen3 backbones" — [card](https://huggingface.co/amazon/ALoDLM-8B)
- `apple/CADD-Base-7B`: 7,615,616,512 params; created 2026-04-23; `base_model: Qwen/Qwen2.5-Coder-7B-Instruct`, `DreamModel` diffusion class — [card](https://huggingface.co/apple/CADD-Base-7B)
- `togethercomputer/HybridAgent-8B-Agentic`: 8,188,564,480 params; created 2026-10-09; "built on Qwen3-8B-Base" — [card](https://huggingface.co/togethercomputer/HybridAgent-8B-Agentic)
- `allenai/BAR-7B`: 7,298,011,136 params; created 2026-04-19; "All BAR models are built on top of Olmo 2 7B" — [card](https://huggingface.co/allenai/BAR-7B)
- `LumiOpen/Llama-Poro-2-8B-Long-Instruct`: 8,030,261,248 params; created 2026-06-24; licence tag `llama3.3`, `LlamaForCausalLM` — [card](https://huggingface.co/LumiOpen/Llama-Poro-2-8B-Long-Instruct)
- `fdtn-ai/Foundation-Sec-1.1-8B-Instruct`: 8,030,326,784 params; card "Model Release Date: November 20, 2025"; security-domain, `LlamaForCausalLM` — [card](https://huggingface.co/fdtn-ai/Foundation-Sec-1.1-8B-Instruct)
- `aisingapore/Apertus-SEA-LION-v4-8B-IT` (8.053B, 2026-02-05), `aisingapore/Nemotron-SEA-LION-v5-E4B` (7.996B, 2026-11-14), `aisingapore/Qwen-SEA-LION-v5-9B` (9.653B, 2026-11-13) exist; names indicate Apertus / Gemma-4-E4B-via-Nemotron / Qwen bases — [org listing](https://huggingface.co/api/models?author=aisingapore&sort=createdAt&direction=-1)
- NVIDIA also has `nvidia/Nemotron-Labs-Diffusion-8B` (8.49B, 2026-03-18), `nvidia/Nemotron-Terminal-8B` (8.191B, 2026-02-17), `nvidia/Nemotron-Cascade-8B` and `-8B-Thinking` (8.191B, 2025-12), `nvidia/Nemotron-Orchestrator-8B` (8.191B, 2025-11-25), `nvidia/NVIDIA-Nemotron-Nano-9B-v2-Japanese` (8.888B, 2026-02-04) — [HF API listing, nvidia](https://huggingface.co/api/models?author=nvidia&sort=createdAt&direction=-1&limit=1000)

Just outside the 7B-9B band:
- `RekaAI/reka-edge-2603`: 7,128,509,568 params including a ConvNeXt vision tower; created 2026-03-11; multimodal VLM — [card](https://huggingface.co/RekaAI/reka-edge-2603)
- `arcee-ai/Trinity-Nano-Preview`: 6,120,003,328 params; created 2025-12-01; MoE (`AfmoeForCausalLM`) — [card](https://huggingface.co/arcee-ai/Trinity-Nano-Preview)
- `kyutai/Sequential_Helium_6B`: 6,295,916,544 params; created 2026-02-03; `LlamaForCausalLM`, 4,096 context — [card](https://huggingface.co/kyutai/Sequential_Helium_6B)
- `domyn/Domyn-Small-v1.0`: 9,815,334,912 params (card "~10B"); card "Released and last updated on: May 2026"; dual-mode reasoning — [card](https://huggingface.co/domyn/Domyn-Small-v1.0)

Labs with no new 7B-9B text chat model in 2026 (org listings checked):
- meta-llama: newest repo of any kind is dated 2025-04-28 — [org listing](https://huggingface.co/api/models?author=meta-llama&sort=createdAt&direction=-1)
- mistralai: 2026 repos are Mistral Small 4 (119B), Medium 3.5 (128B), Large 4, Leanstral, Shieldstral 3B; nothing between 4B and 24B after Ministral 3 — [org listing](https://huggingface.co/api/models?author=mistralai&sort=createdAt&direction=-1)
- microsoft: no Phi release in the 200 newest repos (back to 2025-03); 7B-9B repos are task finetunes (UserLM-2.0, HARC-*, Sentiment-Analysis-7B) or VLM/ASR models — [org listing](https://huggingface.co/api/models?author=microsoft&sort=createdAt&direction=-1)
- CohereLabs: 2026 open releases are tiny-aya (3.35B), command-a-plus-05-2026 (218.75B), North-Mini-Code-1.0 (30.48B) — [org listing](https://huggingface.co/api/models?author=CohereLabs&sort=createdAt&direction=-1)
- ai21labs: 2026 releases are AI21-Jamba2-3B (3.03B) and AI21-Jamba2-Mini (51.57B) — [org listing](https://huggingface.co/api/models?author=ai21labs&sort=createdAt&direction=-1)
- HuggingFaceTB: newest is a SmolLM3-3B finetune (2026-04) — [org listing](https://huggingface.co/api/models?author=HuggingFaceTB&sort=createdAt&direction=-1)
- xai-org (2 repos, newest 2025-08-22), Writer (newest 2025-09-10), stabilityai (no LLM in window), openai (no 7B-9B model) — [xai-org](https://huggingface.co/api/models?author=xai-org); [Writer](https://huggingface.co/api/models?author=Writer); [stabilityai](https://huggingface.co/api/models?author=stabilityai&sort=createdAt&direction=-1); [openai](https://huggingface.co/api/models?author=openai&sort=createdAt&direction=-1)
- Aleph-Alpha: 2026 releases are Bienenelfe-1 (78.1B), Bienenelfe-1.1 (75.11B) and Bienenelfe-Mini-Base (11.92B); no 7B-9B — [org listing](https://huggingface.co/api/models?author=Aleph-Alpha&sort=createdAt&direction=-1)

Older families still current (no successor at this size), metadata only:
- `meta-llama/Llama-3.1-8B-Instruct`: 8,030,261,248; created 2024-07-18; gated (manual); licence `llama3.1` — [card](https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct)
- `mistralai/Ministral-8B-Instruct-2410`: 8,019,808,256; 2024-10-15; licence `mrl` (Mistral Research License) — [card](https://huggingface.co/mistralai/Ministral-8B-Instruct-2410)
- `ibm-granite/granite-3.3-8b-instruct`: 8,170,864,640; 2025-04-09; Apache-2.0 — [card](https://huggingface.co/ibm-granite/granite-3.3-8b-instruct)
- `CohereLabs/c4ai-command-r7b-12-2024` and `CohereLabs/aya-expanse-8b`: both 8,028,033,024; gated (auto); CC-BY-NC-4.0 — [command-r7b](https://huggingface.co/CohereLabs/c4ai-command-r7b-12-2024); [aya-expanse-8b](https://huggingface.co/CohereLabs/aya-expanse-8b)
- `tiiuae/Falcon3-7B-Instruct`: 7,455,550,464; 2024-11-29; Falcon-LLM licence — [card](https://huggingface.co/tiiuae/Falcon3-7B-Instruct)
- `tiiuae/Falcon-H1-7B-Instruct`: 7,585,654,880; 2025-05-01; Falcon-LLM licence — [card](https://huggingface.co/tiiuae/Falcon-H1-7B-Instruct)
- `Zyphra/Zamba2-7B-Instruct`: 7,356,749,648; 2024-10-10; Apache-2.0 — [card](https://huggingface.co/Zyphra/Zamba2-7B-Instruct)
- `nvidia/Nemotron-H-8B-Reasoning-128K`: 8,100,852,736; 2025-06-05; "nvidia-internal-scientific-research-and-development-model-license" — [card](https://huggingface.co/nvidia/Nemotron-H-8B-Reasoning-128K)
- `nvidia/Llama-3.1-Nemotron-Nano-8B-v1`: 8,030,261,248; 2025-03-16; nvidia-open-model-license — [card](https://huggingface.co/nvidia/Llama-3.1-Nemotron-Nano-8B-v1)
- `deepcogito/cogito-v1-preview-llama-8B`: 8,030,261,248; 2025-03-31; `base_model: meta-llama/Llama-3.1-8B`; org's newest repo is 2025-10-25 — [card](https://huggingface.co/deepcogito/cogito-v1-preview-llama-8B)

### Inferences
- The `nvidia/Nemotron-Terminal-8B`, `Nemotron-Cascade-8B*` and `Nemotron-Orchestrator-8B` repos have 8.191B params, the same count as `Qwen/Qwen3-8B` derivatives elsewhere in this list (lightonai, t-tech), so they are very likely Qwen3-8B finetunes. Their cards were not read.
- For a lineage-independent, text-only, non-gated chat model in the 7B-9B band, the strongest 2026 candidates are Granite 4.2 8B, LFM2.5-8B-A1B, Olmo 3 7B, Olmo Hybrid 7B, ZAYA1-8B, Rnj-1.5 and Salamandra 7B.
- EuroLLM 9B (9.15B) and Domyn Small (9.82B) sit just above 9B total; whether they count depends on how strictly the 9B ceiling is applied.

### Gaps
- Public release dates are only stated on some cards (Granite, Nemotron Sigma, Bolt, Foundation-Sec, Domyn). For the rest only the repo creation date is known; blog posts were not fetched.
- Cards for `nvidia/Nemotron-Labs-Diffusion-8B`, `Nemotron-Terminal-8B`, `Nemotron-Cascade-8B`, `Nemotron-Orchestrator-8B`, the SEA-LION v5 models, `TildeAI/TildeOpen8B-*` and `openeurollm/prelude-*` (9.09B, no licence metadata, `Qwen3ForCausalLM` class in `prelude-long`) were not read; their base models and licences are unverified.
- Org names were guessed for discovery. Labs whose HF org name was wrong or returned nothing (for example `inceptionai`) were not covered, and community finetunes were out of scope.

## 2. Licence, gating, research use and redistribution of derived LoRA adapters

### Takeaway
Granite, Olmo, ZAYA1, Rnj, Salamandra, Luciole, Gemma 4 E4B, Apertus, EuroLLM-2512 and Bielik are
Apache-2.0 (Apertus, EuroLLM and Bielik are gated; Apertus adds an Acceptable Use Policy).
LFM2.5, Falcon, Nemotron Sigma, Bolt and Reka use custom licences. No card reviewed makes an
explicit statement about redistributing LoRA adapters.

### Cited Findings
- Granite 4.2 8B and 4.1 8B: `license: apache-2.0`, not gated; card: "Apache 2.0 Licensed: Fully open for commercial and research use" — [granite-4.2-8b](https://huggingface.co/ibm-granite/granite-4.2-8b); [granite-4.1-8b](https://huggingface.co/ibm-granite/granite-4.1-8b)
- LFM2.5-8B-A1B: `license: other`, `license_name: lfm1.0`, not gated. The LICENSE file is Apache-style (grants reproduction, derivative works and redistribution with notice conditions) plus section 5: commercial-use rights are "conditioned upon You or Your Legal Entity not exceeding the Threshold", where Threshold is "annual revenue of 10 million United States dollars"; the threshold does not apply to a qualified non-profit's non-commercial or research use — [LICENSE](https://huggingface.co/LiquidAI/LFM2.5-8B-A1B/blob/main/LICENSE)
- Olmo 3 7B and Olmo Hybrid 7B: `apache-2.0`, not gated; card: "intended for research and educational use in accordance with Ai2's Responsible Use Guidelines" — [Olmo-3-7B-Instruct](https://huggingface.co/allenai/Olmo-3-7B-Instruct); [Olmo-Hybrid-Instruct-DPO-7B](https://huggingface.co/allenai/Olmo-Hybrid-Instruct-DPO-7B)
- ZAYA1-8B: `apache-2.0`, not gated — [card](https://huggingface.co/Zyphra/ZAYA1-8B)
- Rnj-1.5 / Rnj-1: `apache-2.0`, not gated; "This repository and the model weights are licensed under the Apache License, Version 2.0" — [rnj-1.5-instruct](https://huggingface.co/EssentialAI/rnj-1.5-instruct)
- Nemotron-Labs-Sigma-8B-instruct: `license_name: nvidia-nemotron-open-model-license`, not gated; card: "ready for commercial or non-commercial use" — [card](https://huggingface.co/nvidia/Nemotron-Labs-Sigma-8B-instruct)
- Nemotron-3.5-Bolt-E4B: `license_name: openmdw-1.1` (OpenMDW License Agreement 1.1), not gated; underlying Gemma 4 "is governed by Apache License, Version 2.0" — [card](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16)
- Gemma 4 E4B: `license: apache-2.0` with `license_link` to the Gemma 4 licence page; not gated — [card](https://huggingface.co/google/gemma-4-E4B-it)
- Apertus v1.5 8B: `apache-2.0`, gated (auto-approve); the gate requires agreeing to "the Apache 2.0 license and the Acceptable Use Policy (AUP)" and a privacy policy; the card also asks users to re-download updated weights regularly to honour data-protection deletion requests — [card](https://huggingface.co/swiss-ai/Apertus-v1.5-8B)
- EuroLLM-9B-Instruct-2512: `apache-2.0`, gated (auto); the gate only asks an optional contact-consent checkbox — [card](https://huggingface.co/utter-project/EuroLLM-9B-Instruct-2512)
- EuroLLM1.5-9B-SFT: gated (auto); no licence in the card metadata and no licence line in the README; marked "PREVIEW RELEASE" — [card](https://huggingface.co/utter-project/EuroLLM1.5-9B-SFT)
- Salamandra 7B instruct 2606: `apache-2.0`, not gated — [card](https://huggingface.co/BSC-LT/salamandra-7b-instruct-2606)
- Luciole-8B-Instruct-1.1: `apache-2.0`, not gated, copyright LINAGORA SAS — [card](https://huggingface.co/OpenLLM-France/Luciole-8B-Instruct-1.1)
- Falcon-H1R-7B: `license_name: falcon-llm-license` (TII Falcon terms and conditions), not gated — [card](https://huggingface.co/tiiuae/Falcon-H1R-7B)
- Bielik-Minitron-7B-v3.0-Instruct and Bielik-11B-v3.2-Instruct: `apache-2.0`, gated (auto) — [Minitron](https://huggingface.co/speakleash/Bielik-Minitron-7B-v3.0-Instruct); [11B v3.2](https://huggingface.co/speakleash/Bielik-11B-v3.2-Instruct)
- Domyn-Small-v1.0: metadata `license: other`, `license_name: mit`, with a vendor licence link; card says "License: MIT"; not gated — [card](https://huggingface.co/domyn/Domyn-Small-v1.0)
- reka-edge-2603: `reka-edge-2603-license`; "the model can be used commercially if you make less than $1 million USD of revenue a year" — [card](https://huggingface.co/RekaAI/reka-edge-2603)
- Restrictive licences among derivatives: `amazon/ALoDLM-8B` is CC-BY-NC-4.0; `apple/CADD-Base-7B` is `apple-amlr`; `yandex/Yandex-8B-WMT26` uses a `yandexgpt-5-lite-8b` licence; `kyutai/Sequential_Helium_6B` is CC-BY-SA-4.0; `Salesforce/xgen-small-9B-instruct-r` is CC-BY-NC-4.0 — [ALoDLM-8B](https://huggingface.co/amazon/ALoDLM-8B); [CADD-Base-7B](https://huggingface.co/apple/CADD-Base-7B); [Yandex-8B-WMT26](https://huggingface.co/yandex/Yandex-8B-WMT26); [Sequential_Helium_6B](https://huggingface.co/kyutai/Sequential_Helium_6B); [xgen-small-9B](https://huggingface.co/Salesforce/xgen-small-9B-instruct-r)

### Inferences
- Apache-2.0 and MIT permit research use and redistribution of derivative works, so publishing LoRA adapters trained on Granite, Olmo, ZAYA1, Rnj, Salamandra, Luciole, Gemma 4 E4B and (after accepting the gate) Apertus, EuroLLM-2512 and Bielik should be unproblematic. This is a reading of the licence type, not a statement from the cards.
- The LFM 1.0 licence allows research use and redistribution of derivative works; only commercial use by entities with revenue of USD 10M or more is excluded. A research LoRA adapter looks permitted, with the licence copy and notices attached.
- For the Ai2 models the Apache-2.0 grant is not narrowed by the "intended for research and educational use" sentence, which reads as intended-use guidance rather than a licence condition.

### Gaps
- Not read: the texts of the NVIDIA Nemotron Open Model License, OpenMDW-1.1, the Falcon-LLM licence, the Reka licence, the Domyn vendor licence and the Apertus AUP. Whether each allows redistribution of adapters is unverified.
- EuroLLM1.5-9B-SFT licence is unstated on the card; unknown.
- No card states anything explicit about LoRA adapter redistribution.

## 3. Architecture, layer count and lineage independence

### Takeaway
The window produced several non-standard architectures at this size: LFM2.5 (conv + attention MoE),
Olmo Hybrid (linear-attention RNN layers + attention), ZAYA1 (MoE with CCA attention), Falcon-H1R and
Luciole (Mamba hybrids), Nemotron Sigma (continuous diffusion). Granite, Olmo 3, Rnj, Salamandra and
Domyn are dense transformers. All of these except Luciole's architecture recipe and the listed
derivatives are trained from the lab's own base.

### Cited Findings
- Granite 4.1/4.2 8B: "decoder-only dense transformer" (GQA with 32 heads / 8 KV heads, RoPE, SwiGLU, RMSNorm); config: 40 layers, hidden 4096, vocab 100,352, max positions 131,072. 4.2 is finetuned from Granite-4.1-8B-Base — [granite-4.2-8b](https://huggingface.co/ibm-granite/granite-4.2-8b); [config](https://huggingface.co/ibm-granite/granite-4.2-8b/blob/main/config.json)
- LFM2.5-8B-A1B: hybrid MoE; card "Number of layers: 24 (18 double-gated conv + 6 GQA)", 38T training tokens, context 128,000; config `model_type: lfm2_moe`, 32 experts, 4 per token, hidden 2048; "builds on the LFM2 architecture" — [card](https://huggingface.co/LiquidAI/LFM2.5-8B-A1B); [config](https://huggingface.co/LiquidAI/LFM2.5-8B-A1B/blob/main/config.json)
- Olmo 3 7B: dense transformer, 32 layers, hidden 4096, with 3 sliding-window attention layers per full-attention layer (`layer_types`), max positions 65,536; pre-trained on Dolma 3, post-trained on Dolci — [card](https://huggingface.co/allenai/Olmo-3-7B-Instruct); [config](https://huggingface.co/allenai/Olmo-3-7B-Instruct/blob/main/config.json)
- Olmo Hybrid 7B: "a new 7B hybrid RNN model"; 32 layers, hidden 3840, pattern of 3 `linear_attention` layers then 1 `full_attention` layer (24 linear + 8 full), max positions 32,768; card claims roughly 2x data efficiency over Olmo 3 — [card](https://huggingface.co/allenai/Olmo-Hybrid-Instruct-DPO-7B); [config](https://huggingface.co/allenai/Olmo-Hybrid-Instruct-DPO-7B/blob/main/config.json)
- ZAYA1-8B: "small mixture of experts language model ... trained end-to-end by Zyphra"; config `model_type: zaya`, 40 layers all of type `hybrid`, hidden 2048, 16 experts with 1 per token, vocab 262,272, max positions 131,072; the card refers to "CCA" attention — [card](https://huggingface.co/Zyphra/ZAYA1-8B); [config](https://huggingface.co/Zyphra/ZAYA1-8B/blob/main/config.json)
- Rnj-1 / Rnj-1.5: "8B parameter open-weight, dense models trained from scratch by Essential AI"; 32 layers, hidden 4096, `model_type: gemma3_text`. Rnj-1.5 interleaves block-local (`chunked_attention`) layers with full attention, max positions 163,840 — [rnj-1-instruct](https://huggingface.co/EssentialAI/rnj-1-instruct); [rnj-1.5 config](https://huggingface.co/EssentialAI/rnj-1.5-instruct/blob/main/config.json)
- Nemotron-Labs-Sigma-8B: continuous diffusion LM that denoises in a 16-D token-embedding space and decodes in parallel blocks (default 64 tokens); "Ministral-style decoder-only Transformer"; config 34 layers, hidden 4096, max positions 8,192; training described as about 1T tokens of "autoregressive initialization" followed by a diffusion phase — [card](https://huggingface.co/nvidia/Nemotron-Labs-Sigma-8B-instruct)
- Gemma 4 E4B (and Bolt): `Gemma4ForConditionalGeneration`; text decoder 42 layers, hidden 2560, mostly sliding-window attention with periodic full attention; plus a 16-layer vision encoder and 12-layer audio encoder — [config](https://huggingface.co/google/gemma-4-E4B-it/blob/main/config.json)
- Apertus v1.5 8B: "result of continued pretraining of Apertus 1.0, adding a multimodal mix of 4T tokens to the 8B model"; "decoder-only transformer with the xIELU activation function trained with the AdEMAMix optimizer"; context 262,144 — [card](https://huggingface.co/swiss-ai/Apertus-v1.5-8B)
- EuroLLM-9B-2512: "A 9B parameter multilingual transformer LLM", HF tags show the `llama` model type — [card](https://huggingface.co/utter-project/EuroLLM-9B-Instruct-2512)
- Salamandra 7B: `LlamaForCausalLM`, 32 layers, hidden 4096, vocab 256,000, max positions 163,840; base "pre-trained from scratch" on curated data spanning 35 European languages; the instruct model is built on a context-extended base — [card](https://huggingface.co/BSC-LT/salamandra-7b-instruct-2606)
- Luciole 8B: "hybrid Mamba-transformer architecture"; `NemotronHForCausalLM`, 52 layers, hidden 4096; "a custom adaptation of the NemotronH-8B recipe" — [Luciole-8B-Base](https://huggingface.co/OpenLLM-France/Luciole-8B-Base)
- Falcon-H1R-7B: "Hybrid (Transformers + Mamba2) architecture"; `FalconH1ForCausalLM`, 44 layers, hidden 3072, max positions 262,144; built on Falcon-H1-7B-Base with SFT on reasoning traces then GRPO — [card](https://huggingface.co/tiiuae/Falcon-H1R-7B)
- Bielik-Minitron-7B: two-stage structured pruning plus knowledge distillation from Bielik 11B v3, following NVIDIA's Minitron method — [card](https://huggingface.co/speakleash/Bielik-Minitron-7B-v3.0-Instruct)
- Domyn Small: `NemotronForCausalLM`, 40 layers, hidden 4096, 48 query heads / 8 KV heads, vocab 256,000; "Initialised from Italia 10B and continually pre-trained on 503B tokens" — [card](https://huggingface.co/domyn/Domyn-Small-v1.0)
- Amazon HQwen3: "50% Attention layers and 50% Gated DeltaNet (GDN) layers, primed from Qwen3-8B"; 36 layers — [card](https://huggingface.co/amazon/GDN-primed-HQwen3-8B-Instruct)
- reka-edge-2603: `Yasa2ForConditionalGeneration`; 32-layer text model (hidden 4096) plus ConvNeXt vision encoder — [config](https://huggingface.co/RekaAI/reka-edge-2603/blob/main/config.json)

### Inferences
- Lineage-independent of Qwen, Mistral, Gemma and Llama weights: Granite, LFM2.5, Olmo 3, Olmo Hybrid, ZAYA1, Rnj, Salamandra, Apertus, EuroLLM, Falcon-H1R. Each card describes its own pre-training.
- Rnj reuses the Gemma 3 text architecture class but states it is trained from scratch, so it shares code path, not weights, with Gemma.
- Luciole borrows NVIDIA's Nemotron-H architecture recipe; the card does not say it starts from NVIDIA weights, and the parameter count (8.076B) differs from Nemotron-H-8B (8.101B), which suggests independent training with a different vocabulary (128,000 vs 131,072).
- "Ministral-style" for Nemotron Sigma describes the architecture; the card does not say whether Ministral weights were used for the autoregressive initialisation. 34 layers differs from Ministral 8B's 36, which argues against direct weight reuse.
- Domyn Small's `NemotronForCausalLM` class name and its `nemotron` tag are unexplained; its stated base is the vendor's own Italia 10B.
- Olmo Hybrid's vLLM example sets `mamba_ssm_cache_dtype`, which implies vLLM treats its linear-attention layers as state-space layers.

### Gaps
- Layer counts for Apertus v1.5 8B, EuroLLM 9B and Bielik are unverified (gated `config.json`).
- The Olmo Hybrid card says "hybrid RNN" and the config says `linear_attention`; neither names Gated DeltaNet explicitly. The paper was not fetched.
- What "CCA" stands for in ZAYA1 and how its hybrid layers work was not confirmed; the technical report (arXiv 2605.05365) was not fetched.
- Whether Nemotron Sigma is initialised from Ministral weights is unknown.

## 4. `trust_remote_code` versus native transformers class

### Takeaway
Most new families load natively but several need a very recent transformers (5.x) or a fork.
Nemotron Sigma, Luciole and reka-edge need `trust_remote_code`. ZAYA1 and Apertus v1.5 need the
labs' own forks of transformers.

### Cited Findings
- Granite 4.x: native `GraniteForCausalLM`; no `auto_map`, no custom code; config saved with transformers 4.57.1 (4.2) and 4.53.3 (4.1) — [config](https://huggingface.co/ibm-granite/granite-4.2-8b/blob/main/config.json)
- LFM2.5-8B-A1B: native `Lfm2MoeForCausalLM`; card: "compatible with `transformers>=5.0.0`"; config saved with 5.9.0 — [card](https://huggingface.co/LiquidAI/LFM2.5-8B-A1B)
- Olmo 3: native `Olmo3ForCausalLM`; card: `pip install transformers>=4.57.0` — [card](https://huggingface.co/allenai/Olmo-3-7B-Instruct)
- Olmo Hybrid: native `OlmoHybridForCausalLM`; card: "supported in transformers 5.3.0 or higher" — [card](https://huggingface.co/allenai/Olmo-Hybrid-Instruct-DPO-7B)
- ZAYA1-8B: `ZayaForCausalLM`, no `auto_map`; card instructs installing `transformers @ git+https://github.com/Zyphra/transformers.git@zaya1`; the checkpoint "has been reshaped for transformers PR"; config saved with 5.10.0.dev0 — [card](https://huggingface.co/Zyphra/ZAYA1-8B)
- Rnj-1: native `Gemma3ForCausalLM` (transformers 4.51.2). Rnj-1.5 config names `Rnj1ForCausalLM` with `model_type: gemma3_text` and no `auto_map` — [rnj-1-instruct config](https://huggingface.co/EssentialAI/rnj-1-instruct/blob/main/config.json); [rnj-1.5-instruct config](https://huggingface.co/EssentialAI/rnj-1.5-instruct/blob/main/config.json)
- Nemotron-Labs-Sigma-8B: `trust_remote_code` required (`auto_map` to `modeling_nemotron_labs_sigma.py`, loaded with `AutoModel`); "Transformers (>= 4.55)"; CPU inference not supported — [card](https://huggingface.co/nvidia/Nemotron-Labs-Sigma-8B-instruct)
- Gemma 4 E4B / Bolt: native `Gemma4ForConditionalGeneration`; config saved with 5.5.0.dev0 — [config](https://huggingface.co/google/gemma-4-E4B-it/blob/main/config.json)
- Apertus v1.5: "The integration is not yet part of a released Transformers version (upstreaming is in progress)"; install from the swiss-ai transformers fork — [card](https://huggingface.co/swiss-ai/Apertus-v1.5-8B)
- Salamandra 7B: native `LlamaForCausalLM` (4.57.1) — [config](https://huggingface.co/BSC-LT/salamandra-7b-instruct-2606/blob/main/config.json)
- Luciole 8B: `trust_remote_code` required (`auto_map` to `modeling_nemotron_h.py`) — [config](https://huggingface.co/OpenLLM-France/Luciole-8B-Instruct-1.1/blob/main/config.json)
- Falcon-H1R-7B: `FalconH1ForCausalLM`, no `auto_map`; card says install latest transformers plus `mamba-ssm[causal-conv1d]` — [card](https://huggingface.co/tiiuae/Falcon-H1R-7B)
- Domyn Small: `NemotronForCausalLM`, no `auto_map`, config saved with 4.57.1 — [config](https://huggingface.co/domyn/Domyn-Small-v1.0/blob/main/config.json)
- reka-edge-2603: `trust_remote_code=True` required; pinned `transformers==4.57.3` — [card](https://huggingface.co/RekaAI/reka-edge-2603)
- Amazon HQwen3: `HybridQwen3ForCausalLM`, config saved with 5.3.0 — [config](https://huggingface.co/amazon/GDN-primed-HQwen3-8B-Instruct/blob/main/config.json)

### Inferences
- A stack pinned to transformers 4.x can load Granite, Olmo 3, Rnj-1, Salamandra, Falcon-H1R and Domyn Small, but not LFM2.5 (5.0+), Olmo Hybrid (5.3+), Gemma 4 E4B (5.5-era) or ZAYA1 (fork).
- `Rnj1ForCausalLM` and `NemotronForCausalLM` appear in configs without `auto_map`; because `model_type` resolves the class for Rnj-1.5 (`gemma3_text`), it probably loads as Gemma3 text. For Domyn (`model_type: nemotron`) a native `nemotron` class must exist in the transformers version used, which was not confirmed.

### Gaps
- The transformers release notes were not fetched, so the exact release that added `Lfm2Moe`, `OlmoHybrid`, `Olmo3`, `Granite`, `FalconH1`, `Gemma4`, `Zaya` and `Nemotron` classes is not confirmed beyond what the cards say.
- Whether the ZAYA1 transformers PR has merged upstream is unknown.
- Apertus v1.5, EuroLLM and Bielik class names are unverified (gated configs); tags show `apertus1p5` and `llama` model types.

## 5. Model-card statements on vLLM serving and LoRA / PEFT finetuning

### Takeaway
Almost every card gives a vLLM recipe, but ZAYA1 and Apertus v1.5 need forked vLLM builds and
Nemotron Sigma has no vLLM path at all. Only the LFM2.5 card documents LoRA finetuning.

### Cited Findings
- Granite 4.2 8B: "optimized for deployment with vLLM"; command `vllm serve ibm-granite/granite-4.2-8b --served-model-name granite-4.2-8b --dtype bfloat16 --max-model-len 131072 --reasoning-parser granite_thinking_parser --reasoning-parser-plugin ./granite_thinking_parser.py --tool-call-parser qwen3_coder --enable-auto-tool-choice`; the custom reasoning parser "requires vLLM v0.20+"; the built-in `nemotron_v3` parser also works. No LoRA / PEFT text on the card — [card](https://huggingface.co/ibm-granite/granite-4.2-8b)
- Granite 4.1 8B: no vLLM section matched on the card; it says users "may finetune Granite 4.1 models" for other languages — [card](https://huggingface.co/ibm-granite/granite-4.1-8b)
- LFM2.5-8B-A1B: "day-one support for llama.cpp, MLX, vLLM, and SGLang"; vLLM instructions are linked to docs.liquid.ai rather than given inline. Finetuning table lists "SFT (Unsloth): Supervised Fine-Tuning with LoRA", "SFT (TRL): Supervised Fine-Tuning with LoRA using TRL" and "DPO (TRL) ... with LoRA" — [card](https://huggingface.co/LiquidAI/LFM2.5-8B-A1B)
- Olmo 3 7B: Python example `from vllm import LLM, SamplingParams; llm = LLM(model="allenai/Olmo-3-7B-Instruct")` with temperature 0.6, top_p 0.95; no minimum version stated — [card](https://huggingface.co/allenai/Olmo-3-7B-Instruct)
- Olmo Hybrid 7B: same Python example with `LLM(model=..., mamba_ssm_cache_dtype="float32")`; no minimum vLLM version stated — [card](https://huggingface.co/allenai/Olmo-Hybrid-Instruct-DPO-7B)
- ZAYA1-8B: requires Zyphra's fork: `pip install "vllm @ git+https://github.com/Zyphra/vllm.git@zaya1-pr"` (full source build), then `vllm serve Zyphra/ZAYA1-8B --port 8010 --mamba-cache-dtype float32 --dtype bfloat16 --reasoning-parser qwen3 --enable-auto-tool-choice --tool-call-parser zaya_xml`; tensor parallelism for CCA is not supported in that branch — [card](https://huggingface.co/Zyphra/ZAYA1-8B)
- Rnj-1 / Rnj-1.5: `vllm serve EssentialAI/rnj-1-instruct`, tool calling with `--enable-auto-tool-choice --tool-call-parser hermes`; for Rnj-1.5 "We added support to vLLM in v0.20.0" (PR 39823), with block-local attention implemented in Triton — [rnj-1-instruct](https://huggingface.co/EssentialAI/rnj-1-instruct); [rnj-1.5-instruct](https://huggingface.co/EssentialAI/rnj-1.5-instruct)
- Nemotron-Labs-Sigma-8B-instruct: the card contains no mention of vLLM, LoRA or PEFT; runtime is PyTorch plus transformers with the repo's own sampler code — [card](https://huggingface.co/nvidia/Nemotron-Labs-Sigma-8B-instruct)
- Nemotron-3.5-Bolt-E4B: "Run it with vLLM! (vLLM v0.31.0: `vllm/vllm-openai:v0.31.0`)", `vllm serve "$MODEL" --dtype bfloat16 --tensor-parallel-size 1 --gpu-memory-utilization 0.85 --kv-cache-dtype auto --max-model-len 65536 ...`; the BF16 release is "intended primarily for customization and post-training". No LoRA / PEFT text matched — [card](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16)
- Apertus v1.5 8B: upstream vLLM support is in progress; meanwhile use the swiss-ai vLLM fork or the image `ghcr.io/swiss-ai/vllm_apertus_1.5_release:latest-amd64`; `vllm serve swiss-ai/Apertus-v1.5-8B --chat-template-content-format string --gpu-memory-utilization 0.6 --max-model-len 262144 --enable-auto-tool-choice --tool-call-parser apertus` — [card](https://huggingface.co/swiss-ai/Apertus-v1.5-8B)
- Salamandra 7B: "`vllm` works well for deploying the full unquantized version of the model"; warns to verify sampling parameters when using vLLM, Ollama or SGLang — [card](https://huggingface.co/BSC-LT/salamandra-7b-instruct-2606)
- Luciole-8B-Instruct-1.1: docker `vllm/vllm-openai:latest --model OpenLLM-France/Luciole-8B-Instruct-1.1 --enable-auto-tool-choice --tool-call-parser hermes` — [card](https://huggingface.co/OpenLLM-France/Luciole-8B-Instruct-1.1)
- Falcon-H1R-7B: `pip install "vllm>=0.11.0"`; `vllm serve tiiuae/Falcon-H1R-7B --tensor-parallel-size 1 --data-parallel-size 1 --reasoning-parser deepseek_r1`; reduce `--max-model-len` from the 262,144 default; tool calling with `--tool-call-parser hermes` — [card](https://huggingface.co/tiiuae/Falcon-H1R-7B)
- Domyn Small: "We recommend vLLM >= 0.9.2"; `vllm serve domyn/Domyn-Small-v1.0 --tensor-parallel-size 1 --dtype bfloat16 --max-model-len 32768 --max-num-seqs 256 --gpu-memory-utilization 0.9`; reasoning parser `olmo3` on vLLM < 0.21.0, vendor plugin on >= 0.21.0; card encourages finetuning — [card](https://huggingface.co/domyn/Domyn-Small-v1.0)
- reka-edge-2603: served through the `vllm-reka` plugin, not stock vLLM — [card](https://huggingface.co/RekaAI/reka-edge-2603)
- Bielik-11B-v3.2-Instruct: `vllm serve speakleash/Bielik-11B-v3.2-Instruct ...`; a "calibrated decisions" mode is documented with "vLLM 0.32.0" — [card](https://huggingface.co/speakleash/Bielik-11B-v3.2-Instruct)

### Inferences
- Stock-vLLM, no-plugin candidates per the cards: Granite 4.2 (0.20+ for the reasoning plugin), LFM2.5, Olmo 3, Olmo Hybrid, Rnj-1.5 (0.20.0+), Falcon-H1R (0.11.0+), Salamandra, Domyn Small, Bolt E4B (0.31.0).
- vLLM version numbers cited across cards (0.20, 0.21, 0.31, 0.32) imply the current vLLM release in December 2026 is at least 0.32.
- LoRA serving in vLLM for the hybrid and MoE architectures (LFM2.5 conv layers, Olmo Hybrid linear-attention layers, ZAYA1, Falcon-H1R Mamba layers) is not addressed on any card and would need a direct test.

### Gaps
- No card states a minimum vLLM version for LFM2.5 (docs page not fetched), Olmo 3 or Olmo Hybrid.
- No card other than LFM2.5 mentions LoRA or PEFT; PEFT target-module compatibility for the non-dense architectures is unknown.
- The EuroLLM cards contain no vLLM instructions in the text matched.
- vLLM's own supported-models list and recipes repo were not fetched.

## 6. Multimodality and whether towers are counted in the parameter total

### Takeaway
Among the 7B-9B candidates, Gemma 4 E4B, its NVIDIA Bolt finetune, Apertus v1.5 8B and reka-edge are
multimodal and their published totals include encoder weights. The rest are text-only.

### Cited Findings
- Gemma 4 E4B: any-to-any; the 7,996,156,490 total covers the text decoder plus a 16-layer vision encoder and a 12-layer audio encoder; the card gives "4.5B effective (8B with embeddings)" — [card](https://huggingface.co/google/gemma-4-E4B-it); [config](https://huggingface.co/google/gemma-4-E4B-it/blob/main/config.json)
- Nemotron-3.5-Bolt-E4B: same Gemma 4 config including vision and audio configs, but the card lists "Inputs / Outputs: Text / text" and "8B (4B effective)" — [card](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16)
- Apertus v1.5 8B: "takes images, audio, and text as input and generates text"; total 8,903,547,555 of which 8,609,083,456 is BF16 and 294,464,099 is F32 — [card](https://huggingface.co/swiss-ai/Apertus-v1.5-8B)
- reka-edge-2603: VLM; 7,128,509,568 total includes the ConvNeXt vision encoder — [card](https://huggingface.co/RekaAI/reka-edge-2603)
- LFM2.5-8B-A1B: "general-purpose text-only model" — [card](https://huggingface.co/LiquidAI/LFM2.5-8B-A1B)
- Domyn Small: "Input / Output: Text-only / Text-only" — [card](https://huggingface.co/domyn/Domyn-Small-v1.0)
- Nemotron-Labs-Sigma-8B: input type text, output type text — [card](https://huggingface.co/nvidia/Nemotron-Labs-Sigma-8B-instruct)
- Granite 4.x, Olmo 3, Olmo Hybrid, Rnj, Salamandra, Luciole instruct, Falcon-H1R, EuroLLM, Bielik: HF pipeline tag is `text-generation` and configs (where readable) have no vision or audio sub-config — [granite-4.2-8b](https://huggingface.co/ibm-granite/granite-4.2-8b); [Olmo-3-7B-Instruct](https://huggingface.co/allenai/Olmo-3-7B-Instruct); [Olmo-Hybrid](https://huggingface.co/allenai/Olmo-Hybrid-Instruct-DPO-7B); [rnj-1.5](https://huggingface.co/EssentialAI/rnj-1.5-instruct); [salamandra](https://huggingface.co/BSC-LT/salamandra-7b-instruct-2606); [Luciole](https://huggingface.co/OpenLLM-France/Luciole-8B-Instruct-1.1); [Falcon-H1R](https://huggingface.co/tiiuae/Falcon-H1R-7B)
- ZAYA1-8B is the text model (8.84B); a separate `Zyphra/ZAYA1-VL-8B` (9.72B, 2026-04-20) is the vision variant — [org listing](https://huggingface.co/api/models?author=Zyphra&sort=createdAt&direction=-1)
- Separate multimodal siblings exist and are not chat-LLM candidates: `OpenLLM-France/Luciole-8B-Audio-1.0` (8.689B), `BSC-LT/Salamandra-VL-7B-2512` (8.898B), `allenai/Molmo3-8B` (8.695B), `apple/LensVLM-9B` (9.41B), `microsoft/Fara1.5-9B` (9.41B) — [OpenLLM-France](https://huggingface.co/api/models?author=OpenLLM-France&sort=createdAt&direction=-1); [BSC-LT](https://huggingface.co/api/models?author=BSC-LT&sort=createdAt&direction=-1); [allenai](https://huggingface.co/api/models?author=allenai&sort=createdAt&direction=-1); [apple](https://huggingface.co/api/models?author=apple&sort=createdAt&direction=-1); [microsoft](https://huggingface.co/api/models?author=microsoft&sort=createdAt&direction=-1)

### Inferences
- Gemma 4 E4B's text-decoder capacity is closer to 4.5B "effective" than 8B; a large share of the 8B total is embedding tables and encoders, so it is not a like-for-like 8B dense text model.
- The 294M F32 tensors in Apertus v1.5 8B are probably the multimodal encoders/projectors; the text decoder is then about 8.6B. This split is inferred from dtype counts only.
- The 9.41B figure shared by several 2026 VLM repos (apple/LensVLM-9B, microsoft/Fara1.5-9B, microsoft/Sico-GUI-9B, nvidia/Halos-Safety-Reasoner, t-tech/T-Decision-1-9B) suggests a common base, plausibly Qwen3.5-9B with its vision tower; not verified.

### Gaps
- Exact encoder parameter counts for Gemma 4 E4B and Apertus v1.5 8B were not computed.
- Whether Bolt E4B's weights still include usable vision/audio towers (the card says text in, text out) is unclear.

## 7. 10B-14B variants (noted separately)

### Takeaway
The 10B-14B band has fewer independent new chat models: Bielik 11B v3.x (Polish, gated),
GigaChat 3.1 10B MoE (Russian), Domyn Small (9.8B, Italian vendor) and Ministral 3 14B. Aleph Alpha's
11.9B Bienenelfe-Mini exists only as a base model, and several others are research artefacts or
Gemma / Nemotron derivatives.

### Cited Findings
- `speakleash/Bielik-11B-v3.2-Instruct`: 11,168,796,672 params; created 2026-11-07; Apache-2.0; gated (auto); base `speakleash/Bielik-11B-v3-Base-20250730`. Earlier `Bielik-11B-v3.1-Instruct` (2026-10-26) and `Bielik-11B-v3.0-Instruct` (2025-11-07) — [card](https://huggingface.co/speakleash/Bielik-11B-v3.2-Instruct); [org listing](https://huggingface.co/api/models?author=speakleash&sort=createdAt&direction=-1)
- `ai-sage/GigaChat3.1-10B-A1.8B`: 11,480,403,068 params (weights mostly FP8 `F8_E4M3`; a `-bf16` repo exists); created 2026-03-21; MIT; MoE "10B total parameters and 1.8B active"; `DeepseekV3ForCausalLM`, 26 layers; card gives `vllm serve ai-sage/GigaChat3.1-10B-A1.8B` and benchmarks on vLLM 0.17.1rc1 — [card](https://huggingface.co/ai-sage/GigaChat3.1-10B-A1.8B)
- `ai-sage/GFusion-10B-A1.8B`: 10.673B; created 2026-07-02 — [org listing](https://huggingface.co/api/models?author=ai-sage&sort=createdAt&direction=-1)
- `Aleph-Alpha/Bienenelfe-Mini-Base`: 11,924,513,024 params; created 2026-11-27; Apache-2.0; base model only ("not trained with a chat template", "solely intended for research"); MoE with 384 experts, 6 per token, 50 layers, hidden 1024; requires `pip install 'aleph-alpha-inference>=3'` (a vLLM plugin), then `vllm serve Aleph-Alpha/Bienenelfe-Mini-Base` — [card](https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini-Base)
- `mistralai/Ministral-3-14B-Instruct-2512` and `-Reasoning-2512`: 13.95B; created 2025-10-31 — [org listing](https://huggingface.co/api/models?author=mistralai&sort=createdAt&direction=-1)
- `cjvt/GaMS3-12B-Instruct`: 11,766,034,176; created 2025-12-04; licence `gemma`; `base_model: google/gemma-3-12b-pt` — [card](https://huggingface.co/cjvt/GaMS3-12B-Instruct)
- `dicta-il/DictaLM-3.0-Nemotron-12B-Instruct`: 12,310,001,152; created 2025-12-01; nvidia-open-model-license; "originally initialized from NVIDIA-Nemotron-Nano-12B-v2-Base"; needs `--trust-remote-code` in vLLM — [card](https://huggingface.co/dicta-il/DictaLM-3.0-Nemotron-12B-Instruct)
- `PleIAs/Baguettotron-MoE`: 13,290,474,240; created 2026-04-30; Apache-2.0; "13B-total / 1B-active Mixture-of-Experts reasoning model trained from scratch on 50B tokens" of synthetic data; 2,048 max positions; needs `trust_remote_code`; "Tested with vLLM 0.24.0 and transformers 5.13.0" — [card](https://huggingface.co/PleIAs/Baguettotron-MoE)
- `allenai/EMO`: 13,568,641,024; created 2026-05-08; licence `other`; research MoE, 4,096 context, requires `trust_remote_code` and a transformers fork — [card](https://huggingface.co/allenai/EMO)
- `allenai/BAR-2x7B-*` (11.627B, 2026-04-19): built on Olmo 2 7B — [BAR-7B card](https://huggingface.co/allenai/BAR-7B)
- `HPLT/NorOLMo-13B`: 13,214,192,640; created 2026-01-21; Apache-2.0; `base_model: allenai/OLMo-2-1124-13B` — [card](https://huggingface.co/HPLT/NorOLMo-13B)
- `nvidia/Nemotron-Labs-Diffusion-14B` (13.506B, 2026-04-22), `nvidia/Nemotron-Terminal-14B` (14.768B, 2026-02-17), `nvidia/Nemotron-Cascade-14B-Thinking` (14.768B, 2025-12-08), `nvidia/Nemotron-Elastic-12B` (12.31B, 2025-11-10) — [HF API listing, nvidia](https://huggingface.co/api/models?author=nvidia&sort=createdAt&direction=-1&limit=1000)
- `google/translategemma-12b-it`: 12.187B; created 2026-01-12; gated (manual) — [org listing](https://huggingface.co/api/models?author=google&sort=createdAt&direction=-1)
- `NousResearch/moe-10b-a1b-8k-wsd-lr3e4-1t`: 10.489B; created 2026-03-06; no pipeline tag — [org listing](https://huggingface.co/api/models?author=NousResearch&sort=createdAt&direction=-1)
- Older and still current: `mistralai/Mistral-Nemo-Instruct-2407` (12,247,782,400; Apache-2.0), `tiiuae/Falcon3-10B-Instruct` (10,305,653,760; Falcon-LLM licence), `nvidia/NVIDIA-Nemotron-Nano-12B-v2` (12,310,001,152; nvidia-open-model-license; Mamba hybrid needing custom code), `Salesforce/xgen-small-9B-instruct-r` (10,653,904,896 despite the "9B" name; CC-BY-NC-4.0) — [Mistral-Nemo](https://huggingface.co/mistralai/Mistral-Nemo-Instruct-2407); [Falcon3-10B](https://huggingface.co/tiiuae/Falcon3-10B-Instruct); [Nemotron-Nano-12B-v2](https://huggingface.co/nvidia/NVIDIA-Nemotron-Nano-12B-v2); [xgen-small-9B](https://huggingface.co/Salesforce/xgen-small-9B-instruct-r)
- Just above 14B: `microsoft/phi-4` (14,659,507,200; MIT; created 2024-12-11) and `ServiceNow-AI/Apriel-1.6-15b-Thinker` (14.864B; 2025-11-28; multimodal) — [phi-4](https://huggingface.co/microsoft/phi-4); [ServiceNow-AI listing](https://huggingface.co/api/models?author=ServiceNow-AI&sort=createdAt&direction=-1)

### Inferences
- The only lineage-independent, instruct-tuned, new-in-window 10B-14B models found are Bielik 11B v3.x, GigaChat 3.1 10B-A1.8B and Ministral 3 14B. Bielik's own lineage was not checked here (from memory, not from a source fetched today, earlier Bielik generations were built on Mistral-family weights), so its independence from Mistral is unverified.
- An instruct version of Bienenelfe-Mini may follow, since the card says the release "publishes a model at each of its training stages"; no such repo existed on 2026-12-10.
- The 14.768B repos (Nemotron-Terminal-14B, Nemotron-Cascade-14B, microsoft/MagenticBrain, allenai/SERA-14B) match the Qwen3-14B parameter count and are probably Qwen3-14B finetunes.

### Gaps
- Cards for GFusion-10B-A1.8B, Nemotron-Labs-Diffusion-14B, Nemotron-Elastic-12B and the Nous MoE were not read.
- Bielik 11B base-model lineage and layer count are unverified (gated config; technical report arXiv 2601.11579 not fetched).
- GigaChat originates from a Russian lab; whether it fits the intended "non-East-Asian" scope for the project's purposes is a judgement call for the report writer.
