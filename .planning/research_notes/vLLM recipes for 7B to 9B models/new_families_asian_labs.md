# New open-weight families from East Asian and South Asian labs with a 7B-9B text chat/instruct model (state as of 2026-12-10)

Method note (applies to every section). All facts below were pulled on 2026-12-10 from primary sources: the Hugging Face Hub API (`https://huggingface.co/api/models/<repo>` for creation date, gating, licence tag, safetensors parameter total, architecture class, `auto_map`), each repo's `config.json` and `README.md`, licence files in the repos, the `huggingface/transformers` `src/transformers/models` directory listing on `main`, and `vllm/model_executor/models/registry.py` on vLLM `main`. "Release date" = Hub repo `createdAt` (a proxy; a lab blog date may differ by a day or two). "Exact params" = safetensors total reported by the Hub API, which counts every tensor in the repo (vision/audio towers included). README facts come from a keyword scan of the raw README (vllm, sglang, trust_remote_code, lora, peft, fine-tune, licence, architecture), not a full read, so "no mention found" means "not in the scanned lines". No roundup articles or web search were used; discovery was by listing each lab's Hub org (most recent 40-400 repos) and filtering names for 7B-14B sizes.

## 1. Repo id, release date, exact parameter count, base / instruct / reasoning

### Takeaway
Among the big Chinese labs, none shipped a new 7B-9B general chat model in the Qwen 3.6 / 3.8 / 4, DeepSeek V4, GLM-5, Kimi K3, MiniMax M3, ERNIE 5.5, Step-3.x or MiMo-V2.x generations; those lines are all 27B+ dense or 35B-2.8T MoE. The genuinely new, lineage-independent 7B-9B text chat models in 2026 are few: **llm-jp-4 / 4.1 8B** (NII, Japan), **PLaMo-3 8B** (Preferred Networks), **RWKV-7 G1 7.2B** (monthly refreshes), plus diffusion LMs (iLLaDA-8B, Trida-7B, Stable-DiffCoder-8B). Most other 2026 "8B/9B" releases from Asian labs are fine-tunes of Qwen3-8B or Qwen3.5-9B. Several 2025 families remain the current small model of their lab (MiniCPM4.1-8B, Hunyuan-7B, GLM-4-9B-0414, InternLM3-8B, EXAONE 3.5/Deep 7.8B, Kanana-1.5-8B, A.X-3.1-Light, Tri-7B, MiMo-7B, openPangu-Embedded-7B).

### Cited Findings

**A. New in 2026, 7B-9B, lineage independent of Qwen / Mistral / Gemma / Nemotron**

- `llm-jp/llm-jp-4-8b-instruct` — created 2026-03-30; 8,590,200,832 params (BF16); instruct (SFT + DPO). README table: 8B = 32 layers, hidden 4096, 32 heads, context 65,536, 805,306,368 embedding + 7,784,894,464 non-embedding params; pre-training + mid-training on 11.7T tokens. — [HF](https://huggingface.co/llm-jp/llm-jp-4-8b-instruct)
- `llm-jp/llm-jp-4-8b-thinking` — created 2026-03-16; 8,590,200,832 params; reasoning variant (benchmarked at `reasoning_effort` low/medium/high). — [HF](https://huggingface.co/llm-jp/llm-jp-4-8b-thinking)
- `llm-jp/llm-jp-4-8b-base` — created 2026-03-15; base ("Base models are trained with pre-training and mid-training only"). Param count not separately probed. — [HF](https://huggingface.co/llm-jp/llm-jp-4-8b-base)
- `llm-jp/llm-jp-4.1-8b-thinking` — created 2026-09-15 (modified 2026-09-28); 8,590,200,832 params; reasoning. Further `-thinking-sft` and `-thinking-interleaved-sft` repos created 2026-11-25. — [HF](https://huggingface.co/llm-jp/llm-jp-4.1-8b-thinking)
- `pfnet/plamo-3-8b-fin-instruct` — created 2026-11-08; 8,531,750,912 params (BF16); instruct, finance-domain (continued pre-training on financial corpora, then SFT and DPO), Japanese; base model `pfnet/plamo-3-nict-8b-base`. — [HF](https://huggingface.co/pfnet/plamo-3-8b-fin-instruct)
- `pfnet/plamo-3-nict-8b-base` — created 2025-10-24, modified 2026-10-08; 8,091,348,992 params; base; gated (`auto`), config and README returned HTTP 401 without login. — [HF](https://huggingface.co/pfnet/plamo-3-nict-8b-base)
- `pfnet/plamo-3-translate-8b` — created 2026-10-27; translation model (pipeline tag `translation`), not a chat model. — [HF](https://huggingface.co/pfnet/plamo-3-translate-8b)
- `RWKV/RWKV7-G1m-7.2B-20261130` — created 2026-12-01; 7,199,141,888 params (BF16); chat-capable with think / fake-think prompt modes. Earlier monthly checkpoints exist: G1l 2026-10-31, G1k 2026-09-30, G1j 2026-08-31. — [HF](https://huggingface.co/RWKV/RWKV7-G1m-7.2B-20261130)
- `GSAI-ML/iLLaDA-8B-Instruct` — created 2026-06-15; 8,250,462,208 params in safetensors; README table gives total 8.02B / non-embedding 6.98B (the second column; first column 7.62B, presumably Base). Instruct. — [HF](https://huggingface.co/GSAI-ML/iLLaDA-8B-Instruct)
- `trillionlabs/Trida-7B` — created 2026-01-19; safetensors 7,526,944,768 params; README says "Number of Parameters: 7.76B" (conflict with the safetensors total, unresolved). Diffusion chat model, Korean/English/Japanese. — [HF](https://huggingface.co/trillionlabs/Trida-7B)
- `ByteDance-Seed/Stable-DiffCoder-8B-Instruct` — created 2026-01-15; 8,250,462,208 params; code instruct model, base is `ByteDance-Seed/Stable-DiffCoder-8B-Base`. — [HF](https://huggingface.co/ByteDance-Seed/Stable-DiffCoder-8B-Instruct)
- `FreedomIntelligence/HuatuoGPT-3-7B-Pangu` — created 2026-03-21; 8,030,887,936 params; medical, thinking mode by default; built on `FreedomIntelligence/openPangu-Embedded-7B` (Huawei). — [HF](https://huggingface.co/FreedomIntelligence/HuatuoGPT-3-7B-Pangu)
- `openbmb/NOSA-8B` — created 2026-01-04; 8,185,270,336 params; research artefact for a sparse-attention paper (README text says "weights for the NOSA-3B model", an apparent copy error). — [HF](https://huggingface.co/openbmb/NOSA-8B)
- `openbmb/BitCPM-CANN-8B` — created 2026-05-15; ternary (1.58-bit) QAT model based on `openbmb/MiniCPM4-8B`; no safetensors total reported. — [HF](https://huggingface.co/openbmb/BitCPM-CANN-8B)
- `tencent/HiLS-Attention-7B` — created 2026-07-09; 7,314,825,216 params; research model, base `allenai/Olmo-3-1025-7B` (continued pre-training with sparse attention); English only; not a chat release. — [HF](https://huggingface.co/tencent/HiLS-Attention-7B)

**B. New in 2026, 7B-9B, derived from Qwen (not lineage independent)**

- `cyberagent/CAT-Thinking-8B` (2026-05-28) and `cyberagent/CAT-Paws-8B` (2026-06-23) — 8,190,735,360 params each; base `tokyotech-llm/Qwen3-Swallow-8B-CPT-v0.2` ← `Qwen/Qwen3-8B`. — [HF](https://huggingface.co/cyberagent/CAT-Thinking-8B), [HF](https://huggingface.co/cyberagent/CAT-Paws-8B)
- `tokyotech-llm/Qwen3-Swallow-8B-SFT-v0.2` (2026-01-01) and `-RL-v0.2` (2026-01-24) — Qwen3-8B continual pre-training line. — [HF org listing](https://huggingface.co/tokyotech-llm)
- `FreedomIntelligence/HuatuoGPT-3-8B` — 2026-03-20; 8,190,735,360 params; base `Qwen/Qwen3-8B-Base`. — [HF](https://huggingface.co/FreedomIntelligence/HuatuoGPT-3-8B)
- `FreedomIntelligence/HuatuoGPT-3-9B` — 2026-09-17; 9,409,813,744 params; base `Qwen/Qwen3.5-9B`. — [HF](https://huggingface.co/FreedomIntelligence/HuatuoGPT-3-9B)
- `XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B` — 2026-09-21; 9,409,813,744 params; SFT of Qwen3.5-9B on MiMo-generated data. — [HF](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B)
- `dnotitia/DNA3.0-9B` — 2026-04-08; 9,409,813,744 params; base `Qwen/Qwen3.5-9B`. — [HF](https://huggingface.co/dnotitia/DNA3.0-9B)
- `tencent/WeMM-Ecom-9B` — 2026-11-18; 9,409,813,744 params; base `Qwen/Qwen3.5-9B`; e-commerce. Siblings `tencent/WeMM-Decision-9B` (2026-11-20), `tencent/WeMM-Video-9B` (2026-11-17), `tencent/UI-Mate-9B` (2026-08-14). — [HF](https://huggingface.co/tencent/WeMM-Ecom-9B)
- `tencent/ContextPilot-8B` — 2026-08-27; 8,190,735,360 params; base `Qwen/Qwen3-8B`. — [HF](https://huggingface.co/tencent/ContextPilot-8B)
- `Qwen/WebWorld-8B` — 2026-02-13; 8,190,735,360 params; fine-tune of Qwen3-8B (web world-model simulator, not general chat). — [HF](https://huggingface.co/Qwen/WebWorld-8B)
- `karakuri-ai/karakuri-vl-2-8b-thinking-2603` — 2026-03-27; 8,767,123,696 params; fine-tuned from `Qwen/Qwen3-VL-8B-Thinking`. — [HF](https://huggingface.co/karakuri-ai/karakuri-vl-2-8b-thinking-2603)
- `aisingapore/Qwen-SEA-LION-v5-9B` — 2026-11-13; 9,653,104,368 params; base Qwen3.5-9B (Southeast Asia, listed for completeness). — [HF](https://huggingface.co/aisingapore/Qwen-SEA-LION-v5-9B)
- `tencent/WeDLM-8B-Instruct` — 2025-12-25 (modified 2026-01-01); 8,190,735,360 params; diffusion LM whose base WeDLM-8B "is based on Qwen3-8B-Base". — [HF](https://huggingface.co/tencent/WeDLM-8B-Instruct)
- `stepfun-ai/PaCoRe-8B` — 2025-12-09; 8,190,735,360 params; `Qwen3ForCausalLM` config (Qwen3-8B shape). — [HF](https://huggingface.co/stepfun-ai/PaCoRe-8B)

**C. Older families that are still the lab's current 7B-9B text model (no 2026 successor in this size found)**

- `openbmb/MiniCPM4.1-8B` — 2025-09-02; 8,185,253,888 params; hybrid reasoning ("deep reasoning mode and non-reasoning mode"). 2026 MiniCPM5 line is 2B and 15B-A2.5B only. — [HF](https://huggingface.co/openbmb/MiniCPM4.1-8B)
- `tencent/Hunyuan-7B-Instruct` — 2025-07-30; 7,504,568,320 params; instruct with slow/fast thinking; base `tencent/Hunyuan-7B-Pretrain`. — [HF](https://huggingface.co/tencent/Hunyuan-7B-Instruct)
- `zai-org/GLM-4-9B-0414` (2025-04-07, chat) and `zai-org/GLM-Z1-9B-0414` (2025-04-08, reasoning) — 9,400,279,040 params each. — [HF](https://huggingface.co/zai-org/GLM-4-9B-0414), [HF](https://huggingface.co/zai-org/GLM-Z1-9B-0414)
- `internlm/internlm3-8b-instruct` — 2025-01-13; 8,804,241,408 params; instruct. — [HF](https://huggingface.co/internlm/internlm3-8b-instruct)
- `internlm/Intern-S1-mini` — 2025-08-18 (modified 2026-03-29); 8,538,804,224 params; multimodal reasoning; text tower is `Qwen3ForCausalLM` (36 layers). — [HF](https://huggingface.co/internlm/Intern-S1-mini)
- `XiaomiMiMo/MiMo-7B-RL-0530` — 2025-05-30; 7,833,409,536 params; reasoning; "trained from scratch". — [HF](https://huggingface.co/XiaomiMiMo/MiMo-7B-RL-0530)
- `FreedomIntelligence/openPangu-Embedded-7B` (mirror of Huawei's GitCode release) — 2025-08-21; 8,030,890,112 params (7B non-embedding); "trained from scratch based on the Ascend NPU". — [HF](https://huggingface.co/FreedomIntelligence/openPangu-Embedded-7B)
- `LGAI-EXAONE/EXAONE-3.5-7.8B-Instruct` (2024-12-01, instruct) and `LGAI-EXAONE/EXAONE-Deep-7.8B` (2025-03-12, reasoning, fine-tune of the former) — 7,818,448,896 params each (6.98B without embeddings). LG's 2026 releases are EXAONE-4.5-33B (2026-04-04) and K-EXAONE-2.0-750B-A37B (2026-07-29). — [HF](https://huggingface.co/LGAI-EXAONE/EXAONE-3.5-7.8B-Instruct), [HF](https://huggingface.co/LGAI-EXAONE/EXAONE-Deep-7.8B), [org](https://huggingface.co/LGAI-EXAONE)
- `kakaocorp/kanana-1.5-8b-instruct-2505` — 2025-05-21; 8,030,285,824 params; instruct. Kanana-2 (2026) is 1.3b / 3b (2026-07-24) and 30b-a3b (2026-01-14). — [HF](https://huggingface.co/kakaocorp/kanana-1.5-8b-instruct-2505), [org](https://huggingface.co/kakaocorp)
- `skt/A.X-3.1-Light` — 2025-07-10; 7,264,800,768 params; "trained from scratch" on 1.65T tokens. `skt/A.X-4.0-Light` — 2025-07-02; 7,259,624,960 params; "Built on the open-source Qwen2.5". SKT's 2026 release is A.X-K2 (688B MoE, 2026-07-28). — [HF](https://huggingface.co/skt/A.X-3.1-Light), [HF](https://huggingface.co/skt/A.X-4.0-Light), [HF](https://huggingface.co/skt/A.X-K2)
- `trillionlabs/Tri-7B` — 2025-07-22; 7,526,944,768 params (README: 7.76B, 32 layers); instruct. — [HF](https://huggingface.co/trillionlabs/Tri-7B)
- `nc-ai-consortium/VAETKI-7B-A1B` — 2025-12-29 (modified 2026-08-30); 7,250,296,320 params total, 1.2B activated. — [HF](https://huggingface.co/nc-ai-consortium/VAETKI-7B-A1B)
- `bharatgenai/Param-1-7B` — 2025-12-19 (modified 2026-12-07); 6,672,999,936 params; gated (`auto`); Indic multilingual. — [HF](https://huggingface.co/bharatgenai/Param-1-7B)
- `inclusionAI/LLaDA-MoE-7B-A1B-Instruct` (Ant Group) — 2025-09-10; 7,356,880,896 params; MoE diffusion LM, 1.4B activated. — [HF](https://huggingface.co/inclusionAI/LLaDA-MoE-7B-A1B-Instruct)
- `llm-jp/llm-jp-3-7.2b-instruct3` — 2025-01-31; 7,292,063,744 params (superseded by llm-jp-4). — [HF](https://huggingface.co/llm-jp/llm-jp-3-7.2b-instruct3)
- `01-ai/Yi-1.5-9B-Chat` — 2024-05-10; 8,829,407,232 params; the 01-ai org listing shows no 7B-14B repo created since May 2024. — [HF](https://huggingface.co/01-ai/Yi-1.5-9B-Chat)
- `Rakuten/RakutenAI-7B-chat` — 2024-03-18; 7,372,804,096 params; `MistralForCausalLM` (Mistral-derived). Rakuten's 2026 model `Rakuten/RakutenAI-3.0.1` (2026-11-04) is a 671B / 37B-active `DeepseekV3ForCausalLM`. — [HF](https://huggingface.co/Rakuten/RakutenAI-7B-chat), [HF](https://huggingface.co/Rakuten/RakutenAI-3.0.1)
- `deepseek-ai/DeepSeek-R1-0528-Qwen3-8B` — 2025-05-29; 8,190,735,360 params; distilled onto Qwen3 8B Base. DeepSeek's 2026 Hub repos named with 4B-14B sizes are only speculative-decoding heads for Qwen3 / Gemma4 (`dspark_*`, `dflash_*`, `eagle3_*`, 2026-06-28). — [HF](https://huggingface.co/deepseek-ai/DeepSeek-R1-0528-Qwen3-8B), [org](https://huggingface.co/deepseek-ai)
- `Qwen/Qwen3-8B` — 2025-04-27; 8,190,735,360 params (8.2B, 36 layers). — [HF](https://huggingface.co/Qwen/Qwen3-8B)

**D. Qwen 3.6 / 3.8 / 4: no 7B-14B variant found**

- The Qwen org's 2026 text repos are: Qwen3.5-9B (2026-02-27) and Qwen3.5-9B-Base (2026-02-26); Qwen3.6-35B-A3B (2026-04-15) and Qwen3.6-27B (2026-04-21); Qwen3.8-27B (2026-08-05), Qwen3.8-2.4T-A95B (2026-08-08), Qwen3.8-Flash-Next (2026-08-24; "125B with 6B activated, plus 51B n-gram embedding and 4B MTP"); Qwen4-35B-A3B (2026-12-03; "35B with 3B activated, plus 20B n-gram embedding and 2B MTP", safetensors 56,823,261,843). No Qwen3.6 / 3.8 / 4 repo with a 7B-14B name appears in the 400 most recent Qwen repos. — [Qwen org](https://huggingface.co/Qwen), [Qwen3.8-Flash-Next](https://huggingface.co/Qwen/Qwen3.8-Flash-Next), [Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)

**E. Labs whose 2026 open-weight releases contain no 7B-14B chat model (sizes from safetensors / cards)**

- DeepSeek: V4 Flash/Pro (2026-04-22), V4.1-Flash (2026-09-10; "552B backbone parameters", MoE). — [HF](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash)
- Zhipu / Z.ai: GLM-5 (2026-02-11), 5.1, 5.2, 5.3 and GLM-5.3-Flash (2026-08-25; "320B total parameters and just 18B active"). — [HF](https://huggingface.co/zai-org/GLM-5.3-Flash)
- Moonshot: Kimi-K2.5 … Kimi-K3 (2026-06-13; "2.8T-parameter"), Kimi-K3.1-Pro (2026-11-02). — [HF](https://huggingface.co/moonshotai/Kimi-K3)
- MiniMax: M2.5, M2.7, M3, M3.1-Flash (2026-10-17; "Approximately 428B total; 23B activated"). — [HF](https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash)
- Baidu: ERNIE-5.5-Flash-Base (2026-10-21) and -Preview (2026-11-23; 280B MoE, 43 layers). — [HF](https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview)
- StepFun: Step-3.5-Flash, Step-3.7-Flash (198B MoE), Step-5-Preview; only small one is Step3-VL-10B (see section 7). — [HF](https://huggingface.co/stepfun-ai/Step-3.7-Flash)
- Xiaomi: MiMo-V2.5 (310B total / 15B activated), V2.5-Pro, V2.6. — [HF](https://huggingface.co/XiaomiMiMo/MiMo-V2.5)
- Shanghai AI Lab: Intern-S2-Mobius (35B), Intern-S2-397B, Sage-* series; `internlm/Sage-S2.1-Flash` has the same 321,323,031,390-param `Glm5NextForConditionalGeneration` shape as GLM-5.3-Flash. — [HF](https://huggingface.co/internlm/Intern-S2-Mobius), [HF](https://huggingface.co/internlm/Sage-S2.1-Flash)
- Baichuan: only Baichuan-M3-235B (2026-01-13). — [org](https://huggingface.co/baichuan-inc)
- Upstage: Solar-Open2-250B (2026-07-22; 15B active). — [HF](https://huggingface.co/upstage/Solar-Open2-250B)
- Sarvam: sarvam-30b and sarvam-105b (2026-03-03; 30b = 32,152,650,368 params MoE). — [HF](https://huggingface.co/sarvamai/sarvam-30b)
- OpenBMB: MiniCPM5-15B-A2.5B (2026-11-18; 15,002,556,640 params, 2.5B active, 28 layers) and MiniCPM5-2B. — [HF](https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B)
- Sakana AI, Naver, Krutrim, Kakao (other than above): no 2026 chat model in 7B-14B in their org listings. — [SakanaAI](https://huggingface.co/SakanaAI), [naver-hyperclovax](https://huggingface.co/naver-hyperclovax), [krutrim-ai-labs](https://huggingface.co/krutrim-ai-labs)

**F. Already evaluated (listed for completeness only):** Qwen3.5-9B ([HF](https://huggingface.co/Qwen/Qwen3.5-9B), created 2026-02-27; derivatives report 9,409,813,744 params incl. vision tower), Ministral 3 8B, Gemma 4 12B, NVIDIA Nemotron Nano 9B v2 — not re-researched here.

### Inferences
- If the selection criterion is "new in 2026 + 7B-9B + text chat + not derived from Qwen/Mistral/Gemma/Nemotron + autoregressive", the candidate set reduces to llm-jp-4 / 4.1 8B (permissive, plain Llama class), PLaMo-3 8B (custom licence, finance-tuned instruct only) and RWKV-7 G1 7.2B (non-transformer, special runtime). Everything else new is either Qwen-derived, a diffusion LM, or a research artefact.
- The 2025 holdovers with independent lineage and clean licences (MiniCPM4.1-8B, GLM-4-9B-0414 / GLM-Z1-9B, InternLM3-8B, Kanana-1.5-8B, A.X-3.1-Light, Tri-7B, MiMo-7B) are the realistic pool if 2025 models are acceptable.
- Qwen4 small models may still appear: Qwen4-35B-A3B was created only on 2026-12-03, and the Qwen3.5 line shipped its small sizes weeks after the first sizes. This is speculation, not a sourced fact.

### Gaps
- iFlytek, NTT (tsuzumi) and Huawei's own org: no official Hub org with downloadable 7B-9B weights was found (`iFlytek`, `openPangu` org queries returned 0 models); ModelScope / GitCode were not checked.
- ModelScope-only releases were not searched, so a Chinese lab model published only there would be missed.
- `llm-jp-4-8b-base` param count and config not individually probed (assumed same shape as instruct; unverified).
- Trida-7B / Tri-7B card says 7.76B parameters while safetensors totals 7,526,944,768; unresolved.
- Ministral 3 8B, Gemma 4 12B and Nemotron Nano 9B v2 were not fetched.

## 2. Licence, research use, redistribution of derived LoRA adapters, gating, regional limits

### Takeaway
Apache-2.0 or MIT (no gating, no regional limits) covers llm-jp-4, RWKV-7 G1, MiniCPM4.1, GLM-4-9B-0414 / Z1, InternLM3, Kanana-1.5-8B, A.X Light, Tri-7B / Trida, MiMo-7B, VAETKI, iLLaDA and all the Qwen-derived fine-tunes except ContextPilot. The restricted ones are PLaMo (community licence, commercial use by contact), EXAONE 3.5 / Deep (research-only NC), Hunyuan-7B (not licensed in EU / UK / South Korea), openPangu (no use within the EU), HyperCLOVA X SEED (custom, redistribution with conditions), ContextPilot (research only) and two gated repos (plamo-3-nict-8b-base, Param-1-7B).

### Cited Findings
- Apache-2.0, ungated: llm-jp-4-8b-instruct / thinking / 4.1 ([HF](https://huggingface.co/llm-jp/llm-jp-4-8b-instruct)); RWKV7-G1m-7.2B ([HF](https://huggingface.co/RWKV/RWKV7-G1m-7.2B-20261130)); MiniCPM4.1-8B, NOSA-8B, BitCPM-CANN-8B ([HF](https://huggingface.co/openbmb/MiniCPM4.1-8B)); internlm3-8b-instruct ("Code and model weights are licensed under Apache-2.0") ([HF](https://huggingface.co/internlm/internlm3-8b-instruct)); kanana-1.5-8b-instruct-2505 ([HF](https://huggingface.co/kakaocorp/kanana-1.5-8b-instruct-2505)); A.X-3.1-Light and A.X-4.0-Light ([HF](https://huggingface.co/skt/A.X-3.1-Light)); Tri-7B and Trida-7B ([HF](https://huggingface.co/trillionlabs/Tri-7B)); iLLaDA-8B ([HF](https://huggingface.co/GSAI-ML/iLLaDA-8B-Instruct)); LLaDA-MoE-7B-A1B ([HF](https://huggingface.co/inclusionAI/LLaDA-MoE-7B-A1B-Instruct)); CAT-Thinking-8B / CAT-Paws-8B ([HF](https://huggingface.co/cyberagent/CAT-Thinking-8B)); HuatuoGPT-3-8B / -9B / -7B-Pangu (tagged apache-2.0) ([HF](https://huggingface.co/FreedomIntelligence/HuatuoGPT-3-7B-Pangu)); DNA3.0-9B ([HF](https://huggingface.co/dnotitia/DNA3.0-9B)); WeMM-Ecom-9B ([HF](https://huggingface.co/tencent/WeMM-Ecom-9B)); WeDLM-8B ([HF](https://huggingface.co/tencent/WeDLM-8B-Instruct)); Yi-1.5-9B-Chat ([HF](https://huggingface.co/01-ai/Yi-1.5-9B-Chat)); Intern-S1-mini ([HF](https://huggingface.co/internlm/Intern-S1-mini)).
- MIT, ungated: GLM-4-9B-0414 and GLM-Z1-9B-0414 ([HF](https://huggingface.co/zai-org/GLM-4-9B-0414)); MiMo-7B-RL-0530 and MiMo-V2.6-Distill-Qwen-9B ([HF](https://huggingface.co/XiaomiMiMo/MiMo-7B-RL-0530)); VAETKI-7B-A1B ("licensed under the MIT License. The use of VAETKI models is subject to the Model License") ([HF](https://huggingface.co/nc-ai-consortium/VAETKI-7B-A1B)); Stable-DiffCoder-8B ([HF](https://huggingface.co/ByteDance-Seed/Stable-DiffCoder-8B-Instruct)); PaCoRe-8B ([HF](https://huggingface.co/stepfun-ai/PaCoRe-8B)); DeepSeek-R1-0528-Qwen3-8B ("supports commercial use and distillation") ([HF](https://huggingface.co/deepseek-ai/DeepSeek-R1-0528-Qwen3-8B)); Midm-2.0-Base-Instruct ([HF](https://huggingface.co/K-intelligence/Midm-2.0-Base-Instruct)).
- PLaMo-3 8B: `license: other`, `plamo-community-license`; card says "Please review the PLaMo Community License and contact us via this form for commercial use". `plamo-3-nict-8b-base` and `plamo-2-8b` are gated (`auto`). — [HF](https://huggingface.co/pfnet/plamo-3-8b-fin-instruct), [HF](https://huggingface.co/pfnet/plamo-3-nict-8b-base)
- EXAONE 3.5 / Deep 7.8B: "EXAONE AI Model License Agreement 1.1 - NC"; licensee may "use the Model solely for research purposes", may create Derivatives "used exclusively for research purposes", and may "Distribute the Model and Derivatives in each case with a copy of this Agreement". — [LICENSE](https://huggingface.co/LGAI-EXAONE/EXAONE-3.5-7.8B-Instruct/blob/main/LICENSE)
- Hunyuan-7B: "TENCENT HUNYUAN COMMUNITY LICENSE AGREEMENT … DOES NOT APPLY IN THE EUROPEAN UNION, UNITED KINGDOM AND SOUTH KOREA"; Territory = worldwide excluding those; distribution of Model Derivatives allowed "exclusively in the Territory" with a Notice file; Hub licence tag is empty. — [LICENSE](https://huggingface.co/tencent/Hunyuan-7B-Instruct/blob/main/LICENSE)
- openPangu-Embedded-7B: "OPENPANGU MODEL LICENSE AGREEMENT VERSION 1.0"; "You … will not, access, download, install, run, deploy, integrate, modify, or otherwise use the Model, directly or indirectly, within the European Union"; redistribution of the Model or Derivative Model allowed with a copy of the agreement and notices. HuatuoGPT-3-7B-Pangu is tagged apache-2.0 despite being built on it. — [LICENSE](https://huggingface.co/FreedomIntelligence/openPangu-Embedded-7B/blob/main/LICENSE), [HF](https://huggingface.co/FreedomIntelligence/HuatuoGPT-3-7B-Pangu)
- HyperCLOVA X SEED Think 14B: custom "HyperCLOVA X SEED 14B Think Model License Agreement"; a Derivative Model includes models created "by transfer of patterns of the weights, parameters, operations, or Output"; redistribution of the Model or Derivative Models allowed if the Prohibited Use Policy is passed on and other listed conditions are met. — [LICENSE](https://huggingface.co/naver-hyperclovax/HyperCLOVAX-SEED-Think-14B/blob/main/LICENSE)
- ContextPilot-8B / -14B: `license: other`; Apache-2.0 text with a prepended clause 0: "made available solely for the purpose of scientific research and development. You shall not use it for any other purpose." — [LICENSE](https://huggingface.co/tencent/ContextPilot-8B/blob/main/LICENSE)
- Kanana-1.5-o-9.8B: "KANANA LICENSE AGREEMENT" (custom; redistribution of Kanana and Derivative Works allowed with a copy of the agreement); the Hub repo is an API doc without config/weights. — [HF](https://huggingface.co/kakaocorp/Kanana-1.5-o-9.8B-instruct-2602-API_Doc)
- Krutrim-2 (12B): `krutrim-community-license-agreement-version-1.0`. — [HF](https://huggingface.co/krutrim-ai-labs/Krutrim-2-instruct)
- Llama-Breeze2-8B-Instruct: `llama3.2` licence (Llama 3.2 Community License). — [HF](https://huggingface.co/MediaTek-Research/Llama-Breeze2-8B-Instruct)
- Param-1-7B: tagged apache-2.0 but gated (`auto`); config and README returned 401. — [HF](https://huggingface.co/bharatgenai/Param-1-7B)
- Qwen3.8-Flash-Next is not Apache: `qwen-community-1.0`, an MIT-style grant plus conditions for commercial products with more than 100,000,000 MAU or US$20,000,000 (revenue clause truncated in my fetch) and a separate-licence requirement for "Model as a Service or AI Work Assistant" businesses. Qwen4-35B-A3B is tagged apache-2.0. — [LICENSE](https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE), [HF](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- Other custom licences on large 2026 models: MiniMax-M3.1-Flash `minimax-community`; Kimi-K3 `kimi-k3`; Solar-Open2 `upstage-solar-license`. — [HF](https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash), [HF](https://huggingface.co/moonshotai/Kimi-K3), [HF](https://huggingface.co/upstage/Solar-Open2-250B)

### Inferences
- Research use and redistribution of LoRA adapters are unproblematic under Apache-2.0 / MIT (llm-jp-4, RWKV-7, MiniCPM4.1, GLM-4-9B-0414, InternLM3, Kanana-1.5-8B, A.X Light, Tri-7B, MiMo-7B).
- EXAONE 3.5 / Deep: research use and distributing a research-only LoRA (a "Derivative") with the agreement attached appear permitted; any commercial use is not. Interpretation, not legal advice.
- Hunyuan-7B and openPangu-Embedded-7B (and therefore, arguably, HuatuoGPT-3-7B-Pangu) carry regional exclusions (EU / UK / South Korea; EU) that matter if any user or host is in those regions.
- None of the scanned licence texts mention LoRA / adapters by name; adapter redistribution falls under each licence's general "derivative" clause.

### Gaps
- The PLaMo Community License page (`plamo.preferredai.jp/info/plamo-community-license-en`) could not be fetched as text (page returned only its title to both WebFetch and curl), so its commercial threshold, research-use and derivative-redistribution terms are not verified here.
- VAETKI's separate "Model License" referenced by the card was not located.
- Qwen3.6-27B / Qwen3.8-27B licence tags were not checked (not in the size range).
- Kanana-1.5-o-9.8B weights repo (as opposed to the API doc repo) was not located.

## 3. Architecture, depth and lineage

### Takeaway
The independent 2026 entrants are architecturally conservative (llm-jp-4: 32-layer dense Llama-class transformer; PLaMo-3: 32-layer dense transformer with its own class) or deliberately exotic (RWKV-7: recurrent, non-attention; iLLaDA / Trida / Stable-DiffCoder / WeDLM: diffusion LMs). Hybrid linear-attention (Gated DeltaNet) designs at 7B-9B exist only through Qwen3.5-9B and its fine-tunes.

### Cited Findings
- llm-jp-4-8b: `LlamaForCausalLM`, 32 layers, hidden 4096, 32 heads, intermediate 14336, vocab 196,608, max positions 65,536; own Unigram byte-fallback tokenizer; `base_model` none; pre-training + mid-training on 11.7T tokens from the lab's own corpus (llm-jp-corpus-v4.1); chat template "compatible with the OpenAI Harmony response format". — [HF](https://huggingface.co/llm-jp/llm-jp-4-8b-instruct)
- PLaMo-3 8B fin-instruct: `Plamo3ForCausalLM` (`plamo3`), 32 layers, hidden 4096, 32 heads, intermediate 16384, vocab 107,520, max positions 262,144; fine-tuned from `pfnet/plamo-3-nict-8b-base`. — [HF](https://huggingface.co/pfnet/plamo-3-8b-fin-instruct)
- RWKV7-G1m-7.2B: `RwkvForCausalLM` (`rwkv`), 32 layers, hidden 4096, vocab 65,536, configured context 65,536; `base_model` none; card points to `BlinkDL/rwkv7-g1` as the official source. 13.3B sibling has 61 layers. — [HF](https://huggingface.co/RWKV/RWKV7-G1m-7.2B-20261130), [HF](https://huggingface.co/RWKV/RWKV7-G1m-13.3B-20261130)
- iLLaDA-8B: "8B fully bidirectional masked diffusion language model trained from scratch with 12T pre-training tokens, an 8192-token context length"; 32 layers, 32 heads. — [HF](https://huggingface.co/GSAI-ML/iLLaDA-8B-Instruct)
- Trida-7B: "Block Diffusion Language Model"; "Transformer Decoder with RoPE, SwiGLU, RMSNorm", 32 layers; "developed through Continual Pre-training from … trillionlabs/Tri-7B"; max positions 4096. Tri-7B itself is `LlamaForCausalLM`, 32 layers, vocab 128,256, `base_model` none. — [HF](https://huggingface.co/trillionlabs/Trida-7B), [HF](https://huggingface.co/trillionlabs/Tri-7B)
- Stable-DiffCoder-8B: `StableDiffcoderForCausalLM` (model_type `llama`), 32 layers, vocab 155,136, max positions 8192; diffusion code model. — [HF](https://huggingface.co/ByteDance-Seed/Stable-DiffCoder-8B-Instruct)
- WeDLM-8B: diffusion LM "that performs parallel decoding under standard causal attention"; base "is based on Qwen3-8B-Base"; 36 layers. — [HF](https://huggingface.co/tencent/WeDLM-8B-Instruct)
- MiniCPM4.1-8B: `MiniCPMForCausalLM`, 32 layers, hidden 4096, vocab 73,448, max positions 65,536; "trainable sparse attention" (InfLLM v2) usable in dense or sparse mode; `base_model` none. — [HF](https://huggingface.co/openbmb/MiniCPM4.1-8B)
- Hunyuan-7B-Instruct: `HunYuanDenseV1ForCausalLM`, 32 layers, hidden 4096, vocab 128,167, GQA; base `tencent/Hunyuan-7B-Pretrain`. — [HF](https://huggingface.co/tencent/Hunyuan-7B-Instruct)
- GLM-4-9B-0414 / GLM-Z1-9B-0414: `Glm4ForCausalLM`, 40 layers, hidden 4096, vocab 151,552, max positions 32,768; `base_model` none. — [HF](https://huggingface.co/zai-org/GLM-4-9B-0414)
- internlm3-8b-instruct: `InternLM3ForCausalLM`, 48 layers, hidden 4096, vocab 128,512. — [HF](https://huggingface.co/internlm/internlm3-8b-instruct)
- MiMo-7B: `MiMoForCausalLM`, 36 layers, hidden 4096, vocab 151,680, plus MTP layers for speculative decoding; "trained from scratch". — [HF](https://huggingface.co/XiaomiMiMo/MiMo-7B-RL-0530)
- openPangu-Embedded-7B: dense, 34 layers, GQA (32 Q heads, 8 KV heads), vocab 153,376; "trained from scratch". — [HF](https://huggingface.co/FreedomIntelligence/openPangu-Embedded-7B)
- EXAONE 3.5 / Deep 7.8B: `ExaoneForCausalLM`, 32 layers, hidden 4096, vocab 102,400. — [HF](https://huggingface.co/LGAI-EXAONE/EXAONE-3.5-7.8B-Instruct)
- kanana-1.5-8b: `LlamaForCausalLM`, 32 layers, hidden 4096, intermediate 14336, vocab 128,259; `base_model` none. — [HF](https://huggingface.co/kakaocorp/kanana-1.5-8b-instruct-2505)
- A.X-3.1-Light: `LlamaForCausalLM`, 32 layers, hidden 4096, vocab 102,400, from scratch. A.X-4.0-Light: `Qwen2ForCausalLM`, 28 layers, hidden 3584 (Qwen2.5-7B shape) with a 102,400 vocab. — [HF](https://huggingface.co/skt/A.X-3.1-Light), [HF](https://huggingface.co/skt/A.X-4.0-Light)
- VAETKI-7B-A1B: MoE transformer, 24 layers, hidden 1536, 12 heads, `sliding_attention` layer types present, 7.25B total / 1.2B activated; trained with Megatron-Core. — [HF](https://huggingface.co/nc-ai-consortium/VAETKI-7B-A1B)
- LLaDA-MoE-7B-A1B: "first open-source Mixture-of-Experts (MoE) diffusion large language model, pre-trained from scratch on approximately 20 trillion tokens"; 16 layers, hidden 2048, 64 experts. — [HF](https://huggingface.co/inclusionAI/LLaDA-MoE-7B-A1B-Instruct)
- Param-1-7B: architecture class `Param1MoEForCausalLM` (MoE). — [HF](https://huggingface.co/bharatgenai/Param-1-7B)
- Qwen3.5-9B derivatives (HuatuoGPT-3-9B, DNA3.0-9B, WeMM-Ecom-9B, MiMo-V2.6-Distill-Qwen-9B, SEA-LION v5): `Qwen3_5ForConditionalGeneration`, text tower 32 layers / hidden 4096 with repeating `linear_attention ×3, full_attention` layer types, vision tower hidden 1152. DNA3.0 card calls it "Gated DeltaNet (linear attention) layers". — [HF](https://huggingface.co/FreedomIntelligence/HuatuoGPT-3-9B), [HF](https://huggingface.co/dnotitia/DNA3.0-9B)
- Qwen3-8B derivatives (CAT-*, HuatuoGPT-3-8B, ContextPilot-8B, WebWorld-8B, PaCoRe-8B, DeepSeek-R1-0528-Qwen3-8B): `Qwen3ForCausalLM`, 36 layers, hidden 4096, vocab 151,936. — [HF](https://huggingface.co/Qwen/Qwen3-8B)
- Yi-1.5-9B-Chat: `LlamaForCausalLM`, 48 layers, vocab 64,000, max positions 4096. — [HF](https://huggingface.co/01-ai/Yi-1.5-9B-Chat)
- Larger 2026 flagships are where the new hybrids are: Qwen4 ("hybrid of linear attention and sparse attention"), GLM-5.3-Flash (`linear_attention` + `deepseek_sparse_attention` layers), Solar-Open2 (three linear-attention layers per softmax-attention layer, NoPE), Kimi K3 (Kimi Delta Attention), Intern-S2-Mobius. — [HF](https://huggingface.co/Qwen/Qwen4-35B-A3B), [HF](https://huggingface.co/zai-org/GLM-5.3-Flash), [HF](https://huggingface.co/upstage/Solar-Open2-250B), [HF](https://huggingface.co/moonshotai/Kimi-K3)

### Inferences
- PLaMo-3's config exposes only standard attention fields (heads, intermediate size, positions) and the card scan found no Mamba / state-space wording, so it looks like a dense transformer rather than the Samba-style hybrid of PLaMo 2; not confirmed from an explicit statement.
- No Mamba / state-space hybrid in the 7B-9B range was found from these labs in 2026; the only non-transformer is RWKV-7.
- llm-jp-4-8b has the same block shape as Llama-3-8B (32 × 4096, FFN 14336) but a new 196,608-token vocabulary and no `base_model`, consistent with from-scratch training; the card does not use the words "from scratch" in the scanned lines.

### Gaps
- PLaMo-3 base architecture description (the base card is gated).
- Param-1-7B layer count and expert configuration (gated).
- Whether Hunyuan-7B, Kanana-1.5-8B and GLM-4-9B are fully from-scratch is not stated in the scanned card lines.

## 4. `trust_remote_code` versus native transformers class

### Takeaway
Native, no remote code: llm-jp-4 (plain `LlamaForCausalLM`), Kanana-1.5-8B, A.X Light, Tri-7B, GLM-4-9B-0414 / Z1 (`Glm4ForCausalLM`), Hunyuan-7B (`hunyuan_v1_dense`, transformers ≥ 4.56.0) and all Qwen3 / Qwen3.5 derivatives. Remote code required: PLaMo-3, MiniCPM4.1, MiMo-7B, openPangu, EXAONE 3.5 / Deep, InternLM3 (as shipped), VAETKI, and every diffusion LM. RWKV-7 G1 needs no remote code but does need a pinned transformers fork.

### Cited Findings
- transformers latest release is v5.27.0 (2026-12-07). Its `models/` directory on `main` contains, among others: `glm4`, `hunyuan_v1_dense`, `internlm3`, `exaone`, `exaone4`, `exaone4_5`, `hyperclovax`, `qwen3`, `qwen3_5`, `qwen4`, `rwkv`, `minicpm3`, `minicpm5_moe`, `axk2`, `solar_open`, `sarvam_moe`, `param2moe`, `olmo3`. It does not contain directories named plamo, mimo (only `mimo_v2_flash`), pangu, minicpm (v4), vaetki, llada, trida, wedlm or motif. — [transformers models dir](https://github.com/huggingface/transformers/tree/main/src/transformers/models), [releases](https://github.com/huggingface/transformers/releases/latest)
- llm-jp-4-8b: `auto_map` absent; `LlamaForCausalLM`; config saved with transformers 4.51.0. — [HF](https://huggingface.co/llm-jp/llm-jp-4-8b-instruct)
- PLaMo-3 8B: `auto_map` present; card pins `transformers==5.20.2` and uses `trust_remote_code=True` for tokenizer and model. — [HF](https://huggingface.co/pfnet/plamo-3-8b-fin-instruct)
- RWKV7-G1m: `auto_map` absent; "No trust_remote_code is required" but "Do not substitute stock Transformers"; install is a pinned fork `transformers[rwkv,chat_template] @ git+https://github.com/rwkv-rs/transformers-rwkv.git@9e0ba10…`; requires Linux, CUDA GPU (compute capability ≥ 8.0), C++20 compiler, Rust toolchain, Torch ≥ 2.11,<2.15; CPU offload unsupported. — [HF](https://huggingface.co/RWKV/RWKV7-G1m-7.2B-20261130)
- MiniCPM4.1-8B: `auto_map` present; "requires `transformers>=4.56`"; examples use `trust_remote_code=True`. — [HF](https://huggingface.co/openbmb/MiniCPM4.1-8B)
- Hunyuan-7B-Instruct: `auto_map` absent; `pip install "transformers>=4.56.0"`. — [HF](https://huggingface.co/tencent/Hunyuan-7B-Instruct)
- GLM-4-9B-0414: `auto_map` absent; `Glm4ForCausalLM`; config saved with 4.52.0.dev0. — [HF](https://huggingface.co/zai-org/GLM-4-9B-0414)
- internlm3-8b-instruct: `auto_map` present; card says `transformers >= 4.48` and uses `trust_remote_code=True`; an `internlm3` directory now exists in transformers `main`. — [HF](https://huggingface.co/internlm/internlm3-8b-instruct), [transformers models dir](https://github.com/huggingface/transformers/tree/main/src/transformers/models)
- EXAONE 3.5 / Deep 7.8B: `auto_map` present; "We recommend to use `transformers` v4.43 or later"; `trust_remote_code=True` in examples. — [HF](https://huggingface.co/LGAI-EXAONE/EXAONE-3.5-7.8B-Instruct)
- MiMo-7B: `auto_map` present; `trust_remote_code=True`. — [HF](https://huggingface.co/XiaomiMiMo/MiMo-7B-RL-0530)
- openPangu-Embedded-7B / HuatuoGPT-3-7B-Pangu: `auto_map` present; "the Pangu backbone requires `trust_remote_code=True` in Transformers, and `--trust_remote_code` when serving with vLLM". — [HF](https://huggingface.co/FreedomIntelligence/HuatuoGPT-3-7B-Pangu)
- kanana-1.5-8b, A.X-3.1-Light, Tri-7B, Yi-1.5-9B, llm-jp-3: `LlamaForCausalLM`, no `auto_map`. A.X Light cards require `transformers>=4.46.0`. — [HF](https://huggingface.co/kakaocorp/kanana-1.5-8b-instruct-2505), [HF](https://huggingface.co/skt/A.X-3.1-Light), [HF](https://huggingface.co/trillionlabs/Tri-7B)
- Diffusion LMs all need remote code: iLLaDA (`AutoModel…trust_remote_code=True`), Trida-7B, Stable-DiffCoder-8B, WeDLM-8B, LLaDA-MoE. — [HF](https://huggingface.co/GSAI-ML/iLLaDA-8B-Instruct), [HF](https://huggingface.co/trillionlabs/Trida-7B), [HF](https://huggingface.co/ByteDance-Seed/Stable-DiffCoder-8B-Instruct), [HF](https://huggingface.co/tencent/WeDLM-8B-Instruct)
- VAETKI-7B-A1B: `auto_map` present (`VaetkiForCausalLM`). Param-1-7B: tagged `custom_code`. — [HF](https://huggingface.co/nc-ai-consortium/VAETKI-7B-A1B), [HF](https://huggingface.co/bharatgenai/Param-1-7B)
- HiLS-Attention-7B: "cannot be loaded directly via the standard `transformers` `AutoModel` API"; needs the HiLS-Attention codebase. — [HF](https://huggingface.co/tencent/HiLS-Attention-7B)
- Qwen3.5-9B derivatives: no `auto_map`; HuatuoGPT-3-9B card says "`transformers>=5.4.0`" for Qwen3.5 support, WeMM-Ecom-9B says "`transformers>=5.2.0`" (the two cards disagree on the minimum). — [HF](https://huggingface.co/FreedomIntelligence/HuatuoGPT-3-9B), [HF](https://huggingface.co/tencent/WeMM-Ecom-9B)

### Inferences
- InternLM3 can probably be loaded natively on current transformers (class directory exists) even though the Hub repo still ships `auto_map`; not tested.
- EXAONE 3.5's `ExaoneForCausalLM`: an `exaone` directory exists in transformers `main`, so native loading may now work, but the 7.8B repo's config still carries `auto_map` and the card still shows `trust_remote_code=True`; not tested.

### Gaps
- The transformers version in which each class was first added was not looked up (release notes were not read); only presence on `main` at v5.27.0 was checked.
- Whether stock transformers' `rwkv` directory covers RWKV-7 is unclear; the model card explicitly says not to use stock Transformers.

## 5. Model-card statements on vLLM serving and on LoRA / PEFT fine-tuning

### Takeaway
Cards with an explicit vLLM path: Tri-7B, A.X Light, Hunyuan-7B, MiniCPM4.1 (dense mode only), InternLM3, MiMo-7B (fork or loader shim), openPangu / HuatuoGPT-Pangu, Intern-S1-mini, Midm-2.0 and all Qwen-derived models. The three new independent autoregressive families say nothing about vLLM on their cards (llm-jp-4, PLaMo-3 fin-instruct, RWKV-7 G1), although vLLM's registry does list `Plamo3ForCausalLM`, and llm-jp-4 is a plain Llama class. Explicit LoRA / PEFT guidance is rare; only Hunyuan-7B documents a fine-tuning recipe (LLaMA-Factory).

### Cited Findings
- vLLM latest release is v0.35.0 (2026-12-08). Its registry on `main` lists (text-generation section): `Plamo3ForCausalLM`, `PanguEmbeddedForCausalLM`, `MiMoForCausalLM`, `MiniCPMForCausalLM`, `MiniCPM3ForCausalLM`, `MiniCPM5MoEForCausalLM`, `Glm4ForCausalLM`, `HyperCLOVAXForCausalLM`, `HCXVisionV2ForCausalLM`, `Exaone4ForCausalLM`, `ExaoneMoeForCausalLM`, `Qwen3ForCausalLM`, `Qwen3_5ForCausalLM`, `InternLM2ForCausalLM`. My filtered grep did not show entries for `ExaoneForCausalLM` (3.5), `InternLM3ForCausalLM`, any RWKV class, or LLaDA / Trida / WeDLM / VAETKI / Motif classes. — [vLLM registry](https://github.com/vllm-project/vllm/blob/main/vllm/model_executor/models/registry.py), [vLLM releases](https://github.com/vllm-project/vllm/releases/latest)
- llm-jp-4-8b-instruct: no vLLM, LoRA or PEFT mention found in the card scan. — [HF](https://huggingface.co/llm-jp/llm-jp-4-8b-instruct)
- PLaMo-3 8B fin-instruct: no vLLM, LoRA or PEFT mention found in the card scan. — [HF](https://huggingface.co/pfnet/plamo-3-8b-fin-instruct)
- RWKV7-G1m: no vLLM mention; runtime is the pinned transformers fork with FlashRWKV2 (see section 4). — [HF](https://huggingface.co/RWKV/RWKV7-G1m-7.2B-20261130)
- Tri-7B: "`vllm serve trillionlabs/Tri-7B --dtype bfloat16 --max-model-len 32768`"; also SGLang. — [HF](https://huggingface.co/trillionlabs/Tri-7B)
- A.X-3.1-Light / A.X-4.0-Light: "`vllm>=v0.6.4.post1` or the latest version is required to use tool-use feature"; `vllm serve skt/A.X-3.1-Light --enable-auto-tool-choice --tool-call-parser hermes`. — [HF](https://huggingface.co/skt/A.X-3.1-Light)
- Hunyuan-7B-Instruct: "Please use vLLM version v0.10.0 or higher for inference"; `python3 -m vllm.entrypoints.openai.api_server … --trust_remote_code`; also TensorRT-LLM and SGLang. Fine-tuning: "Train with LLaMA-Factory" section with `llamafactory-cli train examples/hunyuan/hunyuan_full.yaml` (a full fine-tune config is the one named). — [HF](https://huggingface.co/tencent/Hunyuan-7B-Instruct)
- MiniCPM4.1-8B: usable with "Huggingface Transformers, SGLang, vLLM, and CPM.cu"; "vLLM and SGLang currently only support dense inference mode"; an "Inference with vLLM" section exists; speculative-decoding heads published in vLLM format (`MiniCPM4-8B-Eagle-vLLM`). — [HF](https://huggingface.co/openbmb/MiniCPM4.1-8B)
- internlm3-8b-instruct: vLLM section says install "the latest code of vllm" via `pip install vllm --pre --extra-index-url https://wheels.vllm.ai/nightly` (January 2025 wording). — [HF](https://huggingface.co/internlm/internlm3-8b-instruct)
- MiMo-7B: "officially support inference with MiMo-MTP using our fork of vLLM" (based on vLLM 0.7.3), or "register a vLLM loader for MiMo without loading MTP parameters" via `registry/register_mimo_in_vllm.py`; SGLang mainline supports it with `--trust-remote-code`. — [HF](https://huggingface.co/XiaomiMiMo/MiMo-7B-RL-0530)
- openPangu-Embedded-7B: `vllm serve FreedomIntelligence/openPangu-Embedded-7B --port 8818 --trust_remote_code --served-model-name openPangu-Embedded-7B`; HuatuoGPT-3-7B-Pangu gives the same pattern. — [HF](https://huggingface.co/FreedomIntelligence/openPangu-Embedded-7B), [HF](https://huggingface.co/FreedomIntelligence/HuatuoGPT-3-7B-Pangu)
- GLM-4-9B-0414: tool calling "via HuggingFace Transformers, vLLM, or sgLang"; no version stated in scanned lines. — [HF](https://huggingface.co/zai-org/GLM-4-9B-0414)
- EXAONE-3.5-7.8B-Instruct: lists `vLLM` and `llama.cpp` among supported frameworks; no command or version in scanned lines. — [HF](https://huggingface.co/LGAI-EXAONE/EXAONE-3.5-7.8B-Instruct)
- Intern-S1-mini: "vllm (>=0.10.1)": `vllm serve internlm/Intern-S1-mini --trust-remote-code`; card has a "Fine-tuning" section. — [HF](https://huggingface.co/internlm/Intern-S1-mini)
- Qwen3-8B reference line: "`sglang>=0.4.6.post1` or `vllm>=0.8.5`"; `vllm serve Qwen/Qwen3-8B --enable-reasoning --reasoning-parser deepseek_r1`. HuatuoGPT-3-8B: "use … in the same way as `Qwen3-8B`", deploy with vLLM or SGLang. PaCoRe-8B: "directly use `vllm serve`". — [HF](https://huggingface.co/Qwen/Qwen3-8B), [HF](https://huggingface.co/FreedomIntelligence/HuatuoGPT-3-8B), [HF](https://huggingface.co/stepfun-ai/PaCoRe-8B)
- Qwen3.5-9B derivatives: WeMM-Ecom-9B installs `"vllm>=0.31.0"` and uses `vllm serve "$MODEL"` with a 32,768-token serving context (native 262,144); DNA3.0-9B and SEA-LION v5 give `vllm serve <repo>` commands. — [HF](https://huggingface.co/tencent/WeMM-Ecom-9B), [HF](https://huggingface.co/dnotitia/DNA3.0-9B), [HF](https://huggingface.co/aisingapore/Qwen-SEA-LION-v5-9B)
- Diffusion LMs: WeDLM benchmarks itself against "vLLM-optimized Qwen3-8B" (i.e. not served by vLLM); iLLaDA, Trida and Stable-DiffCoder cards show only transformers remote-code inference. — [HF](https://huggingface.co/tencent/WeDLM-8B-Instruct), [HF](https://huggingface.co/GSAI-ML/iLLaDA-8B-Instruct)
- HiLS-Attention-7B: "SGLang inference support is on the roadmap"; no vLLM. — [HF](https://huggingface.co/tencent/HiLS-Attention-7B)
- 10B-14B: Midm-2.0-Base-Instruct: "vLLM (`>=0.8.0`)", `vllm serve K-intelligence/Midm-2.0-Base-Instruct`, custom tool parser added 2025-10-29. Motif-2-12.7B: vLLM support PR #27396 "currently under review", use the lab's container image meanwhile. Step3-VL-10B: "vLLM integration is now officially supported" (PR #32329). GLM-4.6V-Flash: `vllm>=0.12.0`, `transformers>=5.0.0rc0`. — [HF](https://huggingface.co/K-intelligence/Midm-2.0-Base-Instruct), [HF](https://huggingface.co/Motif-Technologies/Motif-2-12.7B-Instruct), [HF](https://huggingface.co/stepfun-ai/Step3-VL-10B), [HF](https://huggingface.co/zai-org/GLM-4.6V-Flash)
- LoRA mentions: CAT-Thinking-8B / CAT-Paws-8B describe using LoRA in one of their own training phases. No scanned card gives a PEFT / LoRA recipe for end users. — [HF](https://huggingface.co/cyberagent/CAT-Thinking-8B)

### Inferences
- llm-jp-4-8b should serve on stock vLLM as a Llama-architecture model (no registry entry needed beyond `LlamaForCausalLM`) and work with standard PEFT LoRA target modules; this is an inference from its class, not a card statement. Its Harmony-style chat template with a non-Harmony tokenizer is the likely friction point (reasoning / tool parsers).
- PLaMo-3 appears servable on vLLM because `Plamo3ForCausalLM` is registered, despite the card's silence; the minimum vLLM version is unknown.
- RWKV-7 G1 is not servable on vLLM as of the registry check and needs a bespoke CUDA runtime, which makes it a poor fit for a vLLM + PEFT pipeline regardless of licence.
- EXAONE 3.5 / Deep 7.8B and InternLM3 are not in the registry lines I saw; they would rely on older or fallback paths. Treat as unverified.

### Gaps
- The registry grep was filtered by keyword and truncated at 60 lines (multimodal section cut off), so absence claims for `HunYuanDenseV1ForCausalLM`, `ExaoneForCausalLM` and `InternLM3ForCausalLM` are not conclusive; the vLLM supported-models doc page was not read.
- recipes.vllm.ai was not checked for any of the 7B-9B models (cards for GLM-5.3-Flash, MiniMax-M3.1-Flash and Qwen4-35B-A3B link to recipes there).
- No end-to-end test of vLLM serving or PEFT training was run for any model.
- Card scans were capped (14-34 matched lines per README); a LoRA mention further down a long card could have been missed.

## 6. Multimodality (is a vision / audio tower inside the parameter total?)

### Takeaway
All the independent text candidates are text-only. Every Qwen3.5-9B derivative is image-text-to-text with the vision tower inside the 9.41B total. Several "8B/9B" names from Asian labs are multimodal, with the tower counted in the total.

### Cited Findings
- Text-only (pipeline `text-generation`, no vision / audio config): llm-jp-4-8b-*, plamo-3-8b-fin-instruct, RWKV7-G1m-7.2B, MiniCPM4.1-8B, Hunyuan-7B-Instruct, GLM-4-9B-0414, GLM-Z1-9B-0414, internlm3-8b-instruct, MiMo-7B-RL-0530, openPangu-Embedded-7B, EXAONE-3.5 / Deep 7.8B, kanana-1.5-8b, A.X-3.1 / 4.0-Light, Tri-7B, VAETKI-7B-A1B, iLLaDA-8B, Trida-7B, Qwen3-8B and its fine-tunes. — per-repo pages linked in section 1, e.g. [llm-jp-4-8b-instruct](https://huggingface.co/llm-jp/llm-jp-4-8b-instruct), [MiniCPM4.1-8B](https://huggingface.co/openbmb/MiniCPM4.1-8B)
- Qwen3.5-9B derivatives: `Qwen3_5ForConditionalGeneration` with `vision_config` (hidden 1152); total 9,409,813,744 includes the vision tower. — [HF](https://huggingface.co/FreedomIntelligence/HuatuoGPT-3-9B)
- `llm-jp/llm-jp-4-vl-9b` (2026-08-15): 9,054,667,200 params = llm-jp-4-8b-thinking LLM + SigLIP vision encoder (27 layers, hidden 1152) + projector; needs `trust_remote_code`; Apache-2.0. — [HF](https://huggingface.co/llm-jp/llm-jp-4-vl-9b)
- `pfnet/plamo-3-8b-fin-omni-exp1` (2026-12-09) and `pfnet/plamo-2.1-8b-vl` (2026-03-31): image-text-to-text variants. — [pfnet org](https://huggingface.co/pfnet)
- `naver-hyperclovax/HyperCLOVAX-SEED-Omni-8B` (2025-12-23): 10,741,664,520 params total; text tower `LlamaForCausalLM` 36 layers, vision config `qwen2_5_vl` (`Qwen2_5_VisionTransformerPretrainedModel`), plus audio; "unified multimodal model that brings text, vision, and speech together"; licence `hyperclovax`. — [HF](https://huggingface.co/naver-hyperclovax/HyperCLOVAX-SEED-Omni-8B)
- `internlm/Intern-S1-mini`: 8,538,804,224 total with InternViT vision tower (24 layers) over a Qwen3 36-layer LLM. — [HF](https://huggingface.co/internlm/Intern-S1-mini)
- `karakuri-ai/karakuri-vl-2-8b-thinking-2603`: 8,767,123,696 total, Qwen3-VL. — [HF](https://huggingface.co/karakuri-ai/karakuri-vl-2-8b-thinking-2603)
- `MediaTek-Research/Llama-Breeze2-8B-Instruct` (2025-01-23): 8,367,844,352 total; `InternVLChatModel` with Llama 3.2 LLM + InternViT; remote code. — [HF](https://huggingface.co/MediaTek-Research/Llama-Breeze2-8B-Instruct)
- `zai-org/GLM-4.6V-Flash` (2025-12-07): 10,292,777,472 total including vision tower over a 40-layer GLM text tower. — [HF](https://huggingface.co/zai-org/GLM-4.6V-Flash)
- `stepfun-ai/Step3-VL-10B`: 10,171,750,144 total = Qwen3 36-layer text tower + "PE-lang … 1.8B parameters" visual encoder. — [HF](https://huggingface.co/stepfun-ai/Step3-VL-10B)
- Other multimodal 8B-9B repos seen in listings (not text chat models): SenseNova-U1/U1.5/U1.6-8B-MoT (any-to-any), SenseNova-Loop-9B, KRAFTON Raon-Speech-9B, inclusionAI UI-Venus-2-9B / ZwZ2-9B / VISTA-9B, meituan-longcat VGR-Searcher-9B, OpenGVLab InternVL3_5-8B. — [sensenova](https://huggingface.co/sensenova), [inclusionAI](https://huggingface.co/inclusionAI), [KRAFTON](https://huggingface.co/KRAFTON), [OpenGVLab](https://huggingface.co/OpenGVLab)

### Inferences
- For a text-only 7B-9B comparison, the Qwen3.5-9B family's "9B" is inflated by the vision tower relative to text-only peers such as llm-jp-4-8b (8.59B) or GLM-4-9B (9.40B).

### Gaps
- Vision-tower parameter counts were not separated from text-tower counts for any model (only totals are reported by the Hub API).

## 7. 10B-14B variants (noted separately)

### Takeaway
The 10B-14B band from these labs is thin and mostly 2025 vintage; the only 2026 lineage-independent entries are RWKV-7 G1 13.3B and, just above the band, MiniCPM5-15B-A2.5B.

### Cited Findings
- `RWKV/RWKV7-G1m-13.3B-20261130` — 2026-12-01; 13,269,245,952 params; 61 layers; Apache-2.0. — [HF](https://huggingface.co/RWKV/RWKV7-G1m-13.3B-20261130)
- `Motif-Technologies/Motif-2-12.7B-Instruct` — 2025-10-30 (modified 2026-03-10); 12,703,860,896 params; `MotifForCausalLM`, 40 layers, remote code; Apache-2.0; `-Reasoning` variant 2025-11-28. — [HF](https://huggingface.co/Motif-Technologies/Motif-2-12.7B-Instruct)
- `K-intelligence/Midm-2.0-Base-Instruct` (KT) — 2025-07-03; 11,545,677,824 params; `LlamaForCausalLM`, 48 layers; MIT; "derived from the Base model through pruning and distillation". — [HF](https://huggingface.co/K-intelligence/Midm-2.0-Base-Instruct)
- `naver-hyperclovax/HyperCLOVAX-SEED-Think-14B` — 2025-07-21 (modified 2026-05-28); 14,748,112,896 params; 38 layers, hidden 6144; reasoning; custom licence; described as a "pruned, knowledge-distilled model". — [HF](https://huggingface.co/naver-hyperclovax/HyperCLOVAX-SEED-Think-14B)
- `llm-jp/llm-jp-3.1-13b-instruct4` — 2025-05-23; 13,707,924,480 params; 40 layers; Apache-2.0. — [HF](https://huggingface.co/llm-jp/llm-jp-3.1-13b-instruct4)
- `krutrim-ai-labs/Krutrim-2-instruct` — 2025-02-02; "12B parameter language model … built on the Mistral-NeMo 12B architecture" (`MistralForCausalLM`, 40 layers); Krutrim community licence. — [HF](https://huggingface.co/krutrim-ai-labs/Krutrim-2-instruct)
- `stepfun-ai/Step3-VL-10B` — 2026-01-13; 10,171,750,144 params; multimodal on a Qwen3 text tower; Apache-2.0. — [HF](https://huggingface.co/stepfun-ai/Step3-VL-10B)
- `zai-org/GLM-4.6V-Flash` — 2025-12-07; 10,292,777,472 params; multimodal; MIT. — [HF](https://huggingface.co/zai-org/GLM-4.6V-Flash)
- `naver-hyperclovax/HyperCLOVAX-SEED-Omni-8B` — 10,741,664,520 params total despite the "8B" name. — [HF](https://huggingface.co/naver-hyperclovax/HyperCLOVAX-SEED-Omni-8B)
- Qwen-derived 14B: `dnotitia/DNA-2.1-14B` (2025-09-26; 14,768,307,200; Qwen3-14B fine-tune), `tencent/ContextPilot-14B` (2026-08-27; research-only), `Qwen/WebWorld-14B` (2026-02-13), `abeja/ABEJA-Qwen3-14B-Agentic-256k-v0.1` (2026-02-04). — [HF](https://huggingface.co/dnotitia/DNA-2.1-14B), [HF](https://huggingface.co/tencent/ContextPilot-14B), [Qwen org](https://huggingface.co/Qwen), [abeja org](https://huggingface.co/abeja)
- Gemma-derived 12B: `taide/Gemma-3-TAIDE-12b-Chat-2602` (2026-02-13). — [taide org](https://huggingface.co/taide)
- Just outside the band: `openbmb/MiniCPM5-15B-A2.5B` (2026-11-18; 15.0B total, 2.5B active MoE, native `minicpm5_moe` class, Apache-2.0, in vLLM registry). — [HF](https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B)
- Kanana-1.5-o-9.8B (2026-03-04) is an omni model "Built on kanana-1.5-9.8B-instruct"; the Hub repo found is an API doc without weights. — [HF](https://huggingface.co/kakaocorp/Kanana-1.5-o-9.8B-instruct-2602-API_Doc)

### Inferences
- No lab in scope released a new dense 10B-14B transformer chat model in 2026; the size class has been displaced by small-active MoE models (15B-A2.5B, 16B-A3B, 30B-A3B, 35B-A3B).

### Gaps
- `kanana-1.5-9.8b-instruct` text weights: existence as a downloadable repo not confirmed.
- trillionlabs Gravity-16B-A3B and Tri-21B-Think (2026) sit above the band and were not probed.
