# Off-hub and no-metadata sweep for outside-lineage synthesizer candidates (2026-12-12)

Status: COMPLETE (2026-12-12). Final list in section 5; coverage and limits in sections 2 to 4.

Scope: the two blind spots of the exhaustive parameter-count sweep (`sweep2.py`):
(A) Hugging Face repos with no published parameter count; (B) open-weight models not on Hugging Face.

Scripts and raw outputs (scratch, not tracked): `/tmp/claude-1000/s/551374223957/scratchpad/triage/offhub/`
- `sweepA.py` : HF sweep, by organisation and by top-N per pipeline tag, keeping repos with no safetensors
  parameter total and at least one weight-like file, then `model_info(files_metadata=True)` for file sizes.
- `ms_crawl.py` : ModelScope public API (`https://modelscope.cn/openapi/v1/models`) crawl by task, search term and author.
  The API returns `file_size` and `params` per repo. It caps every query at 3,000 results and has no parameter filter,
  so the 305,897-model index cannot be listed whole; it was sliced by task x sort, by size-string search ("20B".."76B")
  and by author.

## Method notes

- Size estimates: total weight bytes / 2 = parameters for bf16/fp16, / 4 for fp32. Every such figure below is marked "estimated".
- ModelScope `params` is the hub-parsed value where present (0 when not parsed); `file_size` is the whole repo.

## 1. Finds (interim, written while sweeps were still running; final list in section 5)

Sources: [hub] = Hugging Face API (`model_info(files_metadata=True)`, `config.json`), [ms] = ModelScope openapi / repo files API,
[card] = the model card text. All parameter counts marked "estimated" are computed from weight bytes and dtype or from config dimensions.

### 1a. `IFM/K2-V2-Instruct` (MBZUAI Institute of Foundation Models / LLM360, UAE). NEAR-MISS (about 72.5B). Blind spot (A).

- Where: https://huggingface.co/IFM/K2-V2-Instruct (weights as `.bin` shards, 290.2 GB, `torch_dtype float32`, no safetensors
  metadata, so invisible to the parameter sweep) [hub]. Base checkpoint `IFM/K2-V2` (same size) [hub]. Card snippets load it as `LLM360/K2-V2-Instruct`.
- Released: repo created 2025-12-03, last modified 2026-01-27 [hub]. Tech report arXiv 2512.06201.
- Parameters: card says "70B-parameter dense transformer". Estimated 72.5B from config (80 layers, hidden 8192, FFN 28672,
  64 heads / 8 KV heads, vocab 250112, untied embeddings) and from 290.2 GB / 4 bytes [hub]. A third-party fp8 copy
  (`kaitchup/K2-V2-Instruct-fp8-dynamic`) publishes 72.56B, and `IFM/K2-Think-V2` (already noted in asian_and_other_labs.md) publishes 72.55B [hub].
- Dense. Licence Apache-2.0 [card, hub tag]. Language: English only [card].
- Lineage: trained from scratch by the lab ("360-open": pretraining data TxT360, midtraining data TxT360-Midas, SFT data
  TxT360-3efforts and training code are all published) [card]. `LlamaForCausalLM` is the architecture class only; vocab 250112 and
  the 8192/28672 shape do not match any Meta Llama checkpoint. Not one of the seven lineages.
- Thinking: chat template takes `reasoning_effort` = low / medium / high; no documented "off" [card]. Treat as always-thinking until tested.
- Context: `max_position_embeddings` 524288; card table "Post-training Seq Length 524,288" (pretraining 8,192) [hub, card].
- GGUF: `cturan/K2-V2-Instruct-GGUF` (2025-12-08, third party, 72 downloads) and `benjaminradio/K2-Think-V2-GGUF` exist [hub].
  Architecture is plain Llama-style, so upstream llama.cpp conversion should work; whether the chat template's
  `reasoning_effort` kwarg works under llama.cpp `--jinja` is UNVERIFIED.
- Role evidence (all lab-reported, [card]): IFEval 73.2 / 82.7 / 90.0 at low / medium / high effort; LongBench v2 40.7 / 41.3 / 42.6;
  GPQA-Diamond 48.5 / 60.6 / 69.3; tool-calling supported through the hermes parser in vLLM. No published structured-output benchmark.
- Problems: IFEval at low effort (73.2) is weak; LongBench v2 trails the 32B Olmo 3 Think in the same table (47.1); English only is fine for the role.
- To verify before testing: exact parameter count; GGUF quality (third-party quant, low downloads) or convert from the fp32 weights
  (290 GB download); template behaviour under llama.cpp; real usable context on a 128 GB machine (Q4_K_M of 72.5B is roughly 44 GB, estimated).
- Relation to existing notes: `IFM/K2-Think-V2` (72.55B) is listed there as out of band; the Instruct sibling was not listed.

### 1b. `TeleAI/TeleChat2-39B-A12B` (China Telecom AI Research Institute, China). In band. Blind spot (B): ModelScope only.

- Where: https://modelscope.cn/models/TeleAI/TeleChat2-39B-A12B (157.3 GB `.bin`) [ms]. `Tele-AI/TeleChat2-39B-A12B` returns 404 on Hugging Face [hub].
- Released 2025-03-12 [ms]. MoE, 39B total / 12B active by name; config: 30 layers, hidden 4096, 16 experts, vocab 131072 [ms config].
  157.3 GB / 39B is about 4 bytes per parameter, so the weights are probably fp32 (dtype not stated; estimate).
- Licence: "TeleChat model community licence" (custom; card says commercial use needs an emailed application; research use
  permitted; PDF not opened, terms on publishing outputs UNVERIFIED) [card]. ModelScope licence field is empty.
- Lineage: card says trained by the lab on domestic compute with 5T tokens of Chinese and English text; own `TeleChatForCausalLM` architecture [card].
- Thinking: none (2025 pre-reasoning generation). Context: `seq_length` 32768, training length 8192 [ms config].
- GGUF / llama.cpp: no GGUF found; custom `modeling_telechat2.py` with `trust_remote_code`; no upstream llama.cpp support known (UNVERIFIED).
- Role evidence: lab table only (GSM8K 83.5, below the 35B dense sibling at 91) [card]. No English instruction-following or JSON evidence.
- Verdict: a genuine off-hub model but superseded by the same lab's `TeleChat3-36B-Thinking` (already profiled) and by
  `XingChen-AGI/Xing4.0-29B-A4B` (31.22B, on Hugging Face with metadata, so in the other triage). Low priority.
- Same lab, also off-hub or without metadata: `TeleAI/TeleChat2-35B` (ModelScope only, 70.9 GB, 2024-10, dense, hidden 6144 x 64 layers,
  `seq_length` 8192; its later builds `TeleChat2.5-35B` and `T1-35B` are on HF with 35.44B) and `Tele-AI/TeleChat-52B`
  (on HF as `.bin`, 105.7 GB bf16, estimated 52B, 2024-05, `n_positions` 4096, no licence tag) [ms, hub].

### 1c. Legacy lab-trained chat models on Hugging Face with no parameter metadata (blind spot (A)), all 2023 to early 2025

All verified by [hub] file sizes and `config.json`; parameter counts are estimates from bytes / dtype. None has thinking.
None is a strong fit for long structured inputs (context 2K to 16K), but each meets the stated eligibility rules.

| Repo | Lab, country | Created | Weights | Est. params | Type | Licence tag | Context (config) | Notes |
|---|---|---|---|---|---|---|---|---|
| `IFM/K2-Chat` | MBZUAI / LLM360, UAE | 2024-05-22 | 261.1 GB fp32 `.bin` | 65.3B | dense | apache-2.0 | 8192 | chat version of the `IFM/K2` base noted earlier; Llama-style |
| `xverse/XVERSE-65B-Chat` | XVERSE (Shenzhen Yuanxiang), China | 2023-12-13 | 132.8 GB bf16 | 66B | dense | apache-2.0 | 16384 | own `XverseForCausalLM`; official `XVERSE-65B-Chat-GGUF` exists (llama.cpp support for it UNVERIFIED) |
| `xverse/XVERSE-MoE-A4.2B-Chat` | XVERSE, China | 2024-04-26 | 51.6 GB bf16 | 25.8B | MoE 64 experts, top-6 | apache-2.0 | 8192 | 2025-12 successor `XVERSE-Ent-A4.2B` publishes 25.78B |
| `IEITYuan/Yuan2-M32-hf` | Inspur (IEIT), China | 2024-05-27 | 79.9 GB bf16 | 40B (card: 40B total, 3.7B active) | MoE 32 experts, top-2 | apache-2.0 plus Yuan 2.0 model agreement | card 16K; config max_pos 4096 / model_max_length 8192 | official `Yuan2-M32-gguf`; needs the lab's llama.cpp fork (UNVERIFIED upstream) |
| `IEITYuan/Yuan2-51B-hf` | Inspur, China | 2023-12-21 | 103.7 GB bf16 | 51B | dense | other (license-yuan) | 4096 | |
| `BAAI/AquilaChat2-34B-16K` (and `-34B`) | BAAI, China | 2023-10-13 | 67.4 GB bf16 | 34B | dense | other (BAAI Aquila licence) | 16384 | `BAAI/Aquila2-34B` base already noted |
| `BAAI/AquilaChat2-70B-Expr` | BAAI, China | 2023-11-27 | 140.2 GB bf16 | 70B | dense | other | 4096 | "experimental" release |
| `Tele-AI/TeleChat-52B` | China Telecom, China | 2024-05-19 | 105.7 GB bf16 | 52B | dense | none tagged (TeleChat community licence per card) | 4096 | |
| `ai-sage/GigaChat-20B-A3B-instruct-v1.5-bf16` | Sber, Russia | 2025-01-30 | 41.2 GB bf16 | 20.6B | MoE | mit | 131072 | update of the 2024 `GigaChat-20B-A3B-instruct` already noted; `DeepseekForCausalLM` class |
| `inception42/jais-30b-chat-v3` | Inception / G42, UAE | 2024-02-14 | 123.3 GB (dtype hidden, gated auto) | about 30.8B if fp32 | dense | not shown (gated) | not readable (gated) | sibling `jais-family-30b-8k-chat` publishes 30.82B |
| `Writer/palmyra-20b-chat` | Writer, US | 2023-08-23 | 40.5 GB fp16 | 20B | dense GPT-2 style | apache-2.0 | 2048 | |
| `internlm/internlm-chat-20b` | Shanghai AI Lab, China | 2023-09 | 40 GB | about 20B (successor publishes 19.86B) | dense | apache-2.0 [ms] | not checked | at or just under the 20B floor |

Seen and rejected in the same sweep (no chat variant or not lab-original): `wenge-research/yayi2-30b` (base, 4K), `OrionStarAI/Orion-MoE8x7B`
(base, 48B est., 8K), `sbintuitions/sarashina1-65b` (base), `OrionZheng/openmoe-34b-200B` (research base), `nvidia/retro-48b-instruct-4k`
(NVIDIA, 2023, 4K, excluded by organisation), `lightonai/alfred-40b-*` and `h2oai/*falcon-40b*` (Falcon-40B fine-tunes),
`utter-project/EuroLLM-22B-Preview` (superseded by the profiled 2512 release), `allenai/OLMo-2-0325-32B-SFT/-DPO` (stages of
`OLMo-2-0325-32B-Instruct`, which publishes 32.23B, context 4096), `deepseek-ai/deepseek-llm-67b-chat` (already noted), Llama / Yi / Qwen fine-tunes.

### 1d. `YuanLabAI/Yuan3.0-Flash` (YuanLab.ai, the Inspur / IEIT "Yuan" team, China). IN BAND (about 40B). Blind spot (A). Best new find.

- Where: https://huggingface.co/YuanLabAI/Yuan3.0-Flash (81.2 GB safetensors, bf16, but the hub publishes no parameter total and no
  pipeline tag) [hub]; also https://modelscope.cn/models/Yuanlab/Yuan3.0-Flash and WiseModel `YuanLabAI/Yuan3.0-Flash` [card].
- Released 2025-12-29/30 [hub, card]. Paper arXiv 2601.01718 (per the GGUF repo card; not opened).
- Parameters: card states 40B total, about 3.7B active; ModelScope's parsed count is 40.6B [card, ms]. 81.2 GB / 2 bytes = 40.6B (estimate agrees).
- MoE. The third-party GGUF card says 256 experts, 8 active plus 1 shared (UNVERIFIED against config; the HF `config.json`
  top level only shows `YuanVLChatModel` / `yuanvl`).
- Multimodal general model (text, image, table, document inputs), positioned by the lab for enterprise RAG, document and table
  understanding and summarisation [card]. It is a general chat model, not a task-specific one.
- Licence: custom "Yuan 3.0 Flash licence agreement" (Chinese text, dated 2025-12-30; LICENSE file seen in the GGUF repo;
  no licence tag on the hub). Terms on research use and publishing outputs NOT READ IN FULL: UNVERIFIED. (The older Yuan 2.0
  agreement allowed commercial use without application.)
- Lineage: own stack. Repo ships `modeling_yuanlm2.py` (the lab's Yuan language model, successor of Yuan2-M32, see 1c) plus
  `modeling_intern_vit.py` (an InternViT vision encoder, Shanghai AI Lab lineage, vision tower only) [hub file list]. No Qwen, Gemma,
  Granite, Mistral, llm-jp, GLM or Nemotron component is visible. Language-tower initialisation is not documented beyond that: UNVERIFIED.
- Thinking: a reasoning model trained with an RL method (RAPO / RIRM) whose stated purpose is to cut redundant reasoning tokens
  (AIME 2024 47.92% at 7,505 average output tokens; MATH-500 89.47% at 1,777) [card]. Whether thinking can be turned off: UNVERIFIED.
- Context: 128K stated; "100% needle in a haystack" claimed [card].
- GGUF: `mkit/Yuan3.0-Flash-GGUF` (third party, 2026-03-22; Q4_K_M 24.4 GB, f16 in 3 shards, mmproj 0.8 GB) [hub]. Its card says the
  GGUF "requires a custom llama.cpp build with Yuan3.0 support. Not yet in mainstream llama.cpp" (branch `QaDeS/llama.cpp` `yuan3_0`).
  So upstream llama.cpp does NOT support it as of that card; current upstream status UNVERIFIED.
- Role evidence (lab-reported [card]): ChatRAG average 64.47 over 10 tasks including long-context and structured-context sets
  (vs 50.47 DeepSeek-V3, 46.10 GPT-5.1 in the lab's table); SummEval and MMTab (table understanding) leads claimed. No independent
  replication found, no JSON-schema or instruction-following benchmark, English-vs-Chinese quality split not reported.
- Problems: 45 downloads on HF (1,096 on ModelScope), so almost no community testing; needs a llama.cpp fork or
  transformers with `trust_remote_code`; licence unread; benchmark table compares against oddly weak baselines.
- To verify before testing: licence text; whether upstream llama.cpp (or vLLM) can load it on aarch64; thinking control;
  English output quality; text-only operation without the vision tower.

### 1e. `JiuTian-AI/JIUTIAN-139MoE-chat` (China Mobile Jiutian, China). In band (38.8B). Blind spot (B): ModelScope only.

- Where: https://modelscope.cn/models/JiuTian-AI/JIUTIAN-139MoE-chat (77.8 GB safetensors) [ms]. No `JiuTian-AI` organisation and no
  "JIUTIAN" / "139MoE" search hit on Hugging Face [hub].
- Released 2024-07-03 [ms]. Parameters 38.8B total, 13B active (card table); ModelScope parsed 38.9B [card, ms]. MoE with 7-8 experts
  ("a pair of twin experts and six small experts"), 40 layers, hidden 5120.
- Licence: Apache-2.0 plus "JIUTIAN Large Model Community License Agreement" (PDF in repo, not opened: UNVERIFIED) [card].
- Lineage: card describes own pretraining on English and Chinese data on the lab's platform; own `modeling_jiutian.py` [card, ms file list].
- Thinking: none. Context: sequence length 4096 [card]. GGUF: none found; custom architecture, no llama.cpp support known (UNVERIFIED).
- Verdict: eligible by the rules, unusable for the role in practice (4K context, 2024, custom code). Listed for coverage.

### 1f. Leads examined and not counted as finds

- `shisen/jiutian-75b-relay` (ModelScope only, personal account, 2026-11-13): 151 GB safetensors in 32 shards, ModelScope-parsed 75.6B,
  `JiutianForCausalLM`, hidden 8192, FFN 29184, `max_position_embeddings` 8192, internal path in `_name_or_path`, deployment scripts,
  NO model card; the "Apache License 2.0" tag is the ModelScope default template [ms]. It looks like an internal China Mobile Jiutian 75B
  checkpoint uploaded by an individual. Provenance and licence are UNVERIFIED and no official release was found (web search found
  only press mentions of a "Jiutian 35B" with no open-weight confirmation). Do not treat as an open-weight release. Would be a 70B-76B near-miss if it were.
- `openpangu/openPangu-R-72B-2512` (Huawei; official HF org, synced from AtomGit `ascend-tribe`; also on ModelScope `openpangu` and Modelers.cn `openPangu`):
  the hub publishes 76.78B, so it sits just ABOVE the 76B cap of the parameter sweep and nobody else will see it. Card (per web search,
  not opened by me) says 74B total, 15B active MoE, 128K context. Existing notes knew it only through a `FreedomIntelligence` mirror.
  Out of band by the published count; recorded so the gap is visible. Licence not checked.
- `XingChen-AGI/Xing4.0-29B-A4B` (China Telecom, 2026-09-16, 31.22B, successor line to TeleChat): on HF WITH metadata and present in
  `input_part*.csv`, so it belongs to the other triage. Mentioned because it supersedes the TeleChat finds here.
- `seven008/yuanjing-34b-new`, `seven008/unicom-34B` (ModelScope, personal account, 69 GB, no card, no readable config): possibly China Unicom
  "Yuanjing" checkpoints; size equals Yi-34B. UNVERIFIED, not counted. Official `UnicomAI` repos in band are all Qwen2.5-32B, DeepSeek-distill or Llama fine-tunes.
- `Fengyupeng/Hymba-hgrn-swa-70B-SFT-chat`, `FAndromedA/hymeta-70B` (ModelScope, personal accounts, 155 GB, 2025-08, empty cards and no config): unidentifiable. Not counted.
- `Joyboy15894/YuLan-MoE-Base` (ModelScope, personal, 34B): config is `Qwen3NextForCausalLM` code; base only. Excluded.
- `OsaurusAI/Raptor-V1-26B-A4B-*` (Modelers.cn and HF): its card credits Google DeepMind for the weights (Gemma 4 26B-A4B repack). Excluded.
- `interfaze-ai/interfaze-1-lite`: card lists Qwen3.8-27B as its reasoning core. Excluded.
- `inclusionAI/Duo-1.x-causal-base` (73B, audio-visual world model initialised from MiniMax H3), `FlagRelease/Innata-0-*` (BAAI embodied world model, 57B),
  `SenseNova-Realita`, `IndexTeam/Index-Translate-*` (translation), `ScienceOne-AI/S1-*` (science / image), `ai4science/Sage-S2.1-*` (GLM-5 architecture),
  `AdventistsAI/Sophon-Realtime-*` (realtime speech stack; siblings on HF carry the Qwen 32.76B total): task-specific or excluded lineages.
- `openeurollm/complex-kda-ladder` (127 GB): 114 small research models in one repo. Not a model in band.
- KT `Mi:dm K 2.5 Pro` (32B, arXiv 2603.18788) and `Mi:dm K 3.0 Pro` (120B): no weights found on HF or ModelScope (`K-intelligence` has only the 2.3B and 11.5B models). Not open as far as I could see.
- iFlytek: open releases are Spark X1 13B domain models, `Spark-Formalizer-X1-7B`, and Spark X2.5 / X2.6 at 1.7B and 4B (HF, ModelScope `iflytek`, Modelers `SparkLLM`). The 293B cloud model is proprietary per press coverage. Nothing in band.
- Peng Cheng Lab `PengCheng.Mind`: 7B (downloadable) and 200B (201.1B, 4K context) on OpenI per web search; nothing in band; OpenI API needs login, not crawled.
- GPT-NL (TNO, Netherlands): no release found.

## 2. Coverage for (A): Hugging Face repos with no published parameter count

Method actually run (all on 2026-12-12, authenticated `huggingface_hub`):

1. Organisation sweep: 645 distinct organisation names queried (`orgs.txt` 497 names plus `orgs2.txt` 164 names, 16 overlapping; 425 name hits returned at least one model).
   Every repo with no `safetensors.total` and at least one weight-like file (`.bin .pt .pth .ckpt .safetensors .npz .msgpack .h5 .pdparams .mindir ...`)
   had its file sizes fetched: 10,871 + 1,145 repos.
2. Top-N sweep: top 3,000 repos per (pipeline tag x sort) for text-generation, image-text-to-text, any-to-any, text2text-generation,
   question-answering (sorts: likes, downloads, created_at, trending) plus top 3,000 of all models by likes; 9,831 further repos sized.
3. 713 size lookups failed on rate limits and were re-run (699 non-quant ids, 0 errors on retry).
4. Kept: weight bytes 35 GB to 330 GB, text-like or missing pipeline tag, not a quant / adapter repo, not one of the seven lineages by
   name, architecture or `base_model` tag; then read by hand.

Gated repos: all 710 gated repos met in these sweeps exposed their file list and, where present, their safetensors totals
(for example `inception42/jais-family-30b-8k-chat` publishes 30.82B while gated). Gating alone does not hide a repo from the parameter sweep.
The only gated in-band no-metadata originals found were the 2023-2024 `inception42/jais-30b-*` `.bin` repos.

Organisations with nothing new in band among no-metadata repos (their in-band no-metadata repos, if any, were fine-tunes, base-only,
non-text or out of band): 01-ai, AI21, ai-forever, aisingapore, Aleph-Alpha, allenai (OLMo-2 32B stages only), amazon, apple, arcee-ai,
baidu (ERNIE-4.5-300B Paddle quants only), bigcode, bigscience, BSC-LT, ByteDance-Seed, bytedance-research, CohereLabs, cyberagent,
deepseek-ai (67B already noted), dicta-il, elyza, EleutherAI, EssentialAI, facebook / meta-llama / meta-models, google, h2oai (Falcon and
NeoX fine-tunes), HuggingFaceH4/TB/M4, ibm-granite, inclusionAI, internlm / OpenGVLab (20B legacy only), kakaocorp, KRAFTON, LGAI-EXAONE,
lightonai (Falcon-40B fine-tunes), LiquidAI, LumiOpen, microsoft, MiniMaxAI, mistralai, moonshotai, Motif-Technologies (12.7B), naver-hyperclovax,
NousResearch (Llama / Yi fine-tunes), nvidia (retro-48b, NVLM-D-72B), openai, openbmb (Llama fine-tunes, CPM 10B), openeurollm, pfnet, Qwen,
Rakuten, RekaAI, rinna, Salesforce, sarvamai, sbintuitions (65B base), ServiceNow-AI (15B supernets), skt, stabilityai, stepfun-ai, stockmark,
swiss-ai, tencent, thinkingmachines, tiiuae (Falcon-40B base, research ckpts), tokyotech-llm (Llama), trillionlabs, upstage (Llama-2 70B),
utter-project (22B preview), xai-org (grok-1 318 GB is about 314B), XiaomiMiMo, yandex (YaLM-100B), zai-org, Zyphra, plus the European,
Indian, South-East Asian, Korean, Japanese, Russian, Turkish, Arabic and Latin American organisation names in the two org files.

Organisation names that returned zero models on HF (misspelt, renamed or absent; not chased further unless found another way):
`THUDM`, `cognitivecomputations`, `AIDC-AI` (first pass), `iflytek`, `Tencent`, `xiaomi`, `Huawei`, `ascend-tribe`, `JDCloud`, `kingsoft`,
`ChinaTelecom`, `chinamobile`, `JiuTian-AI`, `unicom`, `OPPO`, `vivo`, `Inspur`, `PengChengLab`, `LLM360`, `YuanLab`, `sdaia`, `core42`,
`navercorp`, `nttdata`, `ricoh-jp`, `scb10x`, `Sberbank`, `PLLuM`, and about 200 others listed in `orgs.json.counts.json` / `orgs2.json.counts.json`.

## 3. Coverage for (B): hosts other than Hugging Face

- ModelScope (modelscope.cn): 72,452 distinct repos read out of 305,897 (the API caps any query at 3,000 results).
  Slices: 8 task filters x 4 sorts; 57 size strings "20B" to "76B" x 2 sorts; 22 generic terms (chat, instruct, thinking, A3B..A8B, MoE,
  LLM, three Chinese terms, preview, turbo, flash, lite, pro, max, mini, plus, reason); 324 author names (97 returned models, list in
  `ms_authors.json`). 12,177 repos were in band by parsed params or by size; after dropping quants (6,484), seven-lineage names (1,942),
  repos whose parameter count equals a count already published on HF (1,946), non-text tasks and obvious derivatives, 645 were read by name
  and the unfamiliar ones opened. ModelScope-only finds: TeleChat2-39B-A12B, TeleChat2-35B, JIUTIAN-139MoE-chat (sections 1b, 1e).
  Authors with models and nothing new in band: iflytek, baichuan-inc (M2-32B is Qwen; M3 is 235B), UnicomAI, 360zhinao (all Qwen 32B),
  Shanghai_AI_Laboratory / OpenGVLab, XiaomiMiMo, OPPO, vivo, meituan-longcat, KwaiVGI / Kwaipilot, stepfun-ai, MiniMax, moonshotai,
  PaddlePaddle / baidu, Tencent-Hunyuan, BAAI, nanbeige, OrionStarAI, Duxiaoman-DI, wenge-research, SenseNova, Skywork, TigerResearch, HIT-SCIR,
  OpenMOSS, langboat, 01ai, deepseek-ai, netease-youdao, IndexTeam, inclusionAI, infly, FreedomIntelligence, openbmb, ZhejiangLab, Fengshenbang, IFM.
  Author names that returned nothing on ModelScope: Kingsoft / WPS, xiaomi, Huawei (the org is `openpangu`), JDCloud / jdopensource, kuaishou,
  Tencent, ByteDance / ByteDance-Seed, inspur (the orgs are `IEITYuan` and `Yuanlab`), PengChengLab / pcl, JiutianAI / CMCC (the org is `JiuTian-AI`),
  SenseTime, CETC, zidongtaichu / CASIA, ZTE, NetEase, Unisound, 4paradigm, cloudwalk, university names, and the rest of the 227 empty names.
- Modelers.cn (the Huawei / China Telecom backed community): full index crawled, 74,450 repos (names, owners, licences; no sizes).
  193 size-named non-quant repos whose names are not among HF's 20B-76B models were read: all were mirrors, quant formats of HF models,
  or the TeleAI / openPangu / XingChen-AGI repos already covered. Nothing new.
- GitCode / AtomGit (`ascend-tribe`, Huawei): org page is a JS app and the API returned 404; coverage is by web search and by the HF
  `openpangu` mirror (19 repos: 1B, 7B, 72B-class, 2.0-Flash 100B, 2.0-Pro 541B, Ultra 734B). Nothing in 20B-76B by published count.
- Web searches (generic model and lab names only): iFlytek, China Telecom, China Unicom, China Mobile, Huawei, Peng Cheng Lab, 360,
  Baichuan, SenseTime, Kingsoft, Inspur, Yandex, Sber, T-Bank, KT, NTT / NICT / Fujitsu / SoftBank / Samsung, GPT-NL, and generic
  "ModelScope only / not on Hugging Face / own site" queries. They produced no in-band model beyond those above.

## 4. What I could not check

- ModelScope beyond the slices above: about 233,000 repos were never listed. An in-band model with no size string in its name, outside
  the top 3,000 of its task by downloads / likes / recency, from an author not in `ms_authors.txt`, would be missed.
- WiseModel, OpenXLab, Gitee AI, OpenI: no usable public API found (404 / 500 / 301 / 401). Not crawled; only reached through web search
  and through cards that link to them (Yuan3.0-Flash lists WiseModel as a third host).
- GitCode / AtomGit model listings were not enumerated directly.
- Labs that host weights on their own websites, GitHub releases, torrents or cloud drives: covered only by web search, which is weak
  evidence of absence, especially for Korean, Japanese, Indian, Middle Eastern and Russian-language announcements.
- HF repos whose weights use a file extension outside my list or no extension at all (for example `xai-org/grok-1` style `tensor00000` shards)
  were not sized unless another weight-like file was present. HF repos outside the 645 organisation names AND outside the top 3,000 per pipeline / sort were not seen.
- HF repos with NO pipeline tag and few likes are only covered through the organisation sweep (Yuan3.0-Flash was caught that way, after ModelScope pointed to it).
- Licence texts for Yuan 3.0 Flash, TeleChat, JIUTIAN, Yuan 2.0, Aquila and Jais were not read in full. Thinking on/off behaviour and
  llama.cpp loadability were not tested for any model (no downloads, no GPU, by instruction).
- Paper and third-party claims (openPangu-R card figures, Yuan3.0 arXiv id, K2-V2 tech report) were taken from cards or search snippets, not opened.

## 5. Final list

Worth a real look for the role:

| Rank | Model | Lab | Size | Host | Why eligible | Main blocker |
|---|---|---|---|---|---|---|
| 1 | `YuanLabAI/Yuan3.0-Flash` | YuanLab.ai (Inspur Yuan team), China | 40B MoE, about 3.7B active (card; 40.6B est.) | HF (no metadata), ModelScope, WiseModel | lab-trained, own Yuan LM, general multimodal chat, 128K, reasoning, RAG / table / summarisation focus, 2025-12 | custom licence unread; GGUF needs a llama.cpp fork; almost untested by the community |
| 2 (near-miss) | `IFM/K2-V2-Instruct` | MBZUAI IFM / LLM360, UAE | about 72.5B dense (est.; card says 70B) | HF (`.bin` fp32, no metadata) | fully open from-scratch model, Apache-2.0, English, 512K positions, reasoning effort low / medium / high, tool calling, 2025-12 | over 70B; third-party GGUF only; lab-reported IFEval 73 to 90 depending on effort |

Eligible by the rules but weak for the role (old, short context, custom code): `TeleAI/TeleChat2-39B-A12B` (ModelScope only, 39B MoE, 32K, 2025-03),
`TeleAI/TeleChat2-35B` (ModelScope only, 35B, 8K), `JiuTian-AI/JIUTIAN-139MoE-chat` (ModelScope only, 38.8B MoE, 4K, 2024-07),
`IEITYuan/Yuan2-M32-hf` (40B MoE, 2024-05), `IEITYuan/Yuan2-51B-hf`, `xverse/XVERSE-65B-Chat` (16K, 2023-12), `xverse/XVERSE-MoE-A4.2B-Chat` (25.8B),
`IFM/K2-Chat` (65B, 8K, 2024-05), `BAAI/AquilaChat2-34B-16K`, `BAAI/AquilaChat2-70B-Expr`, `Tele-AI/TeleChat-52B` (4K),
`ai-sage/GigaChat-20B-A3B-instruct-v1.5` (20.6B, 131K positions, MIT, 2025-01; the most usable of this group), `inception42/jais-30b-chat-v3` (gated),
`Writer/palmyra-20b-chat` (2K), `internlm/internlm-chat-20b` (about 20B).

Out of band but invisible to the sweep: `openpangu/openPangu-R-72B-2512` (76.78B published, just over the 76B cap).
Unverifiable: `shisen/jiutian-75b-relay` (unofficial upload, no card).
