# vLLM LoRA serving and PEFT LoRA training compatibility for 7B-9B open-weight families (as of 2026-12-10)

Method note for the report writer. Almost everything below was read directly from source at pinned release tags, cloned on 2026-12-10:
vLLM `v0.35.0` (commit `4cc0dd4`, tagged 2026-12-07; it is the newest non-rc tag, so "v0.35.0" and "latest release" are the same thing), PEFT `v0.22.0` (commit `0ea6d96`, 2026-11-19), TRL `v1.20.0` (commit `dd872e1`, 2026-12-09).
Issue and PR data came from the unauthenticated GitHub REST API on 2026-12-10. Items I could not verify from a primary source are marked **[unverified]**.
"Version added" means the first release tag whose history contains the model file (`git log --diff-filter=A`, no rename following). It is the date the file appeared, not the date LoRA support was added to it.

## Which vLLM model classes implement SupportsLoRA as of v0.35.0 / latest, and which notable 7B-9B families do not?

### Takeaway
In v0.35.0 nearly every family with a 7B-9B chat model is LoRA-capable, including the hybrids (Nemotron-H, Granite 4 hybrid, Falcon-H1, LFM2/LFM3, Qwen3.5 GDN, OLMo-hybrid). The notable exceptions are pure-SSM and Zamba-style models (`Mamba2`, `Zamba2`, `Zaya`), Gemma 3n, classic Falcon, Kanana-V, and the Step / MiMo-V2 / Bailing-v2.5+ classes. Plain Mamba, Falcon-Mamba and Jamba were removed from vLLM entirely after v0.34.0.

### Cited Findings

**Structural facts**

- LoRA is gated on the `SupportsLoRA` protocol; enabling LoRA on any other class raises `"LoRA is not supported for {architecture} ... Supported models implement the SupportsLoRA interface"` at config validation. — [vllm/config/lora.py @ v0.35.0](https://github.com/vllm-project/vllm/blob/v0.35.0/vllm/config/lora.py), [interfaces.py](https://github.com/vllm-project/vllm/blob/v0.35.0/vllm/model_executor/models/interfaces.py)
- In v0.35.0 the architectures `LlamaForCausalLM`, `Qwen2ForCausalLM`, `Phi3ForCausalLM`, `PhiForCausalLM`, `GemmaForCausalLM` (Gemma 1), `GlmForCausalLM`, `Ernie4_5ForCausalLM` (dense), `ExaoneForCausalLM` (EXAONE 3.x), `HunYuanDenseV1ForCausalLM`, `InternLM3ForCausalLM`, `SmolLM3ForCausalLM`, `Olmo/Olmo2/Olmo3ForCausalLM`, `SeedOssForCausalLM`, `StableLmForCausalLM` are no longer native vLLM model files: the registry maps them to the Transformers modeling backend class `TransformersForCausalLM` (`_TRANSFORMERS_SUPPORTED_MODELS`). — [registry.py @ v0.35.0](https://github.com/vllm-project/vllm/blob/v0.35.0/vllm/model_executor/models/registry.py)
- The Transformers backend base class lists `SupportsLoRA` among its bases, so all of those architectures are LoRA-capable; it builds `packed_modules_mapping` and `embedding_modules` dynamically. — [transformers/base.py @ v0.35.0](https://github.com/vllm-project/vllm/blob/v0.35.0/vllm/model_executor/models/transformers/base.py)
- `llama.py` still exists and `LlamaForCausalLM` (the Python class) is still the parent of `MistralForCausalLM` (registered for both `MistralForCausalLM` and `Ministral3ForCausalLM`) and `Llama4ForCausalLM`; these inherit LoRA support. — [registry.py](https://github.com/vllm-project/vllm/blob/v0.35.0/vllm/model_executor/models/registry.py), [mistral.py](https://github.com/vllm-project/vllm/blob/v0.35.0/vllm/model_executor/models/mistral.py)
- Newer flagship models live in a second package `vllm/models/<name>/{nvidia,amd,xpu,cpu}/model.py` with per-vendor implementations. Qwen3.5 is there: `Qwen3_5ForCausalLM`, `Qwen3_5MoeForCausalLM`, `Qwen3_5ForConditionalGeneration` all implement `SupportsLoRA` in the nvidia, amd and xpu variants. LoRA support is not uniform across vendors for other models (e.g. `DeepseekV4ForCausalLM` has `SupportsLoRA` in nvidia and xpu but not amd or cpu; `Step5ForCausalLM` in nvidia but not amd). — [vllm/models @ v0.35.0](https://github.com/vllm-project/vllm/tree/v0.35.0/vllm/models)
- `_PREVIOUSLY_SUPPORTED_MODELS` records the last version that supported a removed architecture: `MambaForCausalLM`, `FalconMambaForCausalLM`, `JambaForCausalLM`, `DbrxForCausalLM`, `TeleChat2/3ForCausalLM`, `TeleFLMForCausalLM` → last supported 0.34.0; `Plamo2` → 0.26.0; `BambaForCausalLM`, `QWenLMHeadModel`, `BaichuanForCausalLM`, `InternLMForCausalLM`, `XverseForCausalLM` → 0.23.0; `Phi4FlashForCausalLM` → 0.10.2. — [registry.py @ v0.35.0](https://github.com/vllm-project/vllm/blob/v0.35.0/vllm/model_executor/models/registry.py)

**Compatibility matrix (text-generation classes relevant to 7B-9B families).** All rows from [registry.py](https://github.com/vllm-project/vllm/blob/v0.35.0/vllm/model_executor/models/registry.py) plus the named model file under [vllm/model_executor/models/](https://github.com/vllm-project/vllm/tree/v0.35.0/vllm/model_executor/models) at v0.35.0; test column from [tests/lora/](https://github.com/vllm-project/vllm/tree/v0.35.0/tests/lora). "Direct" = `SupportsLoRA` is in the class's own base list; "inherited" = via a parent class.

| Family (7B-9B examples) | Registered architecture → vLLM class (file) | SupportsLoRA | Dedicated test in `tests/lora/` | File first in release |
|---|---|---|---|---|
| Llama 3.x 8B, Falcon3, Solar-pro-style Llama derivatives, DeepSeek-R1 Llama distills | `LlamaForCausalLM` → `TransformersForCausalLM` (transformers/) | Yes (backend base) | `test_llama_tp.py` (Llama-3.2-3B), `test_transformers_model.py` | llama.py v0.1.0; backend test file v0.4.0 |
| Qwen2 / Qwen2.5 7B, DeepSeek-R1 Qwen distills | `Qwen2ForCausalLM` → `TransformersForCausalLM` | Yes (backend base) | none specific to Qwen2 text (Qwen2-VL tests exist: `test_qwenvl.py`) | n/a |
| Qwen3 8B | `Qwen3ForCausalLM` (qwen3.py) | Yes, direct | `test_qwen3_with_multi_loras.py`, `test_quant_model.py`, `test_add_lora.py` (all Qwen3-0.6B) | v0.8.4 |
| Qwen3.5 9B (GDN hybrid) | `Qwen3_5ForCausalLM` / `Qwen3_5ForConditionalGeneration` (vllm/models/qwen3_5/{nvidia,amd,xpu}/model.py) | Yes, direct | `test_qwen35_densemodel_lora.py` (Qwen3.5-4B; adapters `qwen35-4b-all-linear-pokemon-lora`, `qwen35-4b-text-only-sql-lora`; TP=1 and TP=4, `max_loras=2`) | v0.17.0; test v0.19.0 |
| Qwen3-Next (GDN hybrid MoE) | `Qwen3NextForCausalLM` (qwen3_next.py) | Yes, direct | none | v0.10.2 |
| Phi-3 / Phi-4 (dense) | `Phi3ForCausalLM` → `TransformersForCausalLM` | Yes (backend base) | none specific (`test_default_mm_loras.py` covers Phi-4-multimodal) | n/a |
| Phi-3.5-MoE | `PhiMoEForCausalLM` (phimoe.py) | Yes, direct | none | not determined |
| Mistral 7B, Ministral 8B, Ministral 3 8B | `MistralForCausalLM` / `Ministral3ForCausalLM` → `MistralForCausalLM` (mistral.py) | Yes, inherited from `LlamaForCausalLM` | none specific (`test_mixtral.py` is Mixtral) | not determined |
| Gemma 2 9B | `Gemma2ForCausalLM` (gemma2.py) | Yes, direct | none | not determined |
| Gemma 3 | `Gemma3ForCausalLM` (gemma3.py); mm: `Gemma3ForConditionalGeneration` | Yes, direct | none | v0.8.0 |
| Gemma 3n | `Gemma3nForCausalLM` (gemma3n.py); mm `Gemma3nForConditionalGeneration` | **No** | none | v0.9.2 |
| Gemma 4 | `Gemma4ForCausalLM` (gemma4.py); mm `Gemma4ForConditionalGeneration` | Yes, direct | `test_gemma4_tp.py` (gemma-4-E2B-it) | v0.20.0; test v0.28.0 |
| Granite 3.x 8B / Granite 4 dense | `GraniteForCausalLM` (granite.py) | Yes, direct | none (Granite Speech used in docs for default-mm-LoRA) | v0.6.0 |
| Granite 4 hybrid (Mamba-2 + attention) | `GraniteMoeHybridForCausalLM` (granitemoehybrid.py) | Yes, direct | none | v0.9.0 |
| Nemotron-H / Nemotron Nano 9B v2 / Nemotron 3 | `NemotronHForCausalLM` (nemotron_h.py) | Yes, direct | no end-to-end test; unit-level references only in `test_lora_manager.py` and `test_layers.py` | v0.9.1 |
| Nemotron (non-hybrid), Nemotron-NAS/DeciLM | `NemotronForCausalLM` (nemotron.py), `DeciLMForCausalLM` (nemotron_nas.py) | Yes, direct | none | not determined |
| Falcon-H1 (Mamba + attention) | `FalconH1ForCausalLM` (falcon_h1.py) | Yes, direct | none | v0.9.0 |
| Falcon classic (7B) | `FalconForCausalLM` (falcon.py) | **No** | none | not determined |
| LFM2 / LFM2-MoE (Liquid) | `Lfm2ForCausalLM` (lfm2.py), `Lfm2MoeForCausalLM` | Yes, direct | none | v0.10.2 (LoRA added by PR #34921, Feb 2026) |
| LFM3 (Liquid) | `Lfm3ForCausalLM` (lfm3.py) | Yes, direct | none | v0.34.0 |
| LFM3-VL / LFM3-Omni / LFM3-Audio | `Lfm3VlForConditionalGeneration` etc. | **No in v0.35.0** (PR #71736 "Support language-backbone LoRA for LFM3-VL" closed 2026-12-04; class does not have it at the v0.35.0 tag) | none | v0.34.0 or later |
| Mamba-2 (pure SSM) | `Mamba2ForCausalLM` (mamba2.py) | **No** | none | v0.6.3 |
| Mamba v1, Falcon-Mamba, Jamba | removed; last supported 0.34.0 | n/a | n/a | removed |
| Zamba2 | `Zamba2ForCausalLM` (zamba2.py) | **No** | none | v0.8.1 |
| Zaya (hybrid) | `ZayaForCausalLM` (zaya.py) | **No** | none | v0.34.0 |
| OLMo hybrid | `OlmoHybridForCausalLM` (olmo_hybrid.py) | Yes, direct | none | v0.18.0 |
| DeepSeek V2/V3 (MLA MoE) | `DeepseekV2ForCausalLM` / `DeepseekV3ForCausalLM` (deepseek_v2.py) | Yes (V3 inherited) | `test_deepseekv2_tp.py` (DeepSeek-V2-Lite-Chat) | not determined |
| GLM-4 9B (hf format) | `Glm4ForCausalLM` (glm4.py) | Yes, direct | none | v0.8.4 |
| ChatGLM3 / GLM-4 legacy | `ChatGLMModel` → `ChatGLMForCausalLM` (chatglm.py) | Yes, direct | `test_chatglm3_tp.py` | not determined |
| GLM (`GlmForCausalLM`) | → `TransformersForCausalLM` | Yes (backend base) | none | n/a |
| Hunyuan dense (7B) | `HunYuanDenseV1ForCausalLM` → `TransformersForCausalLM` | Yes (backend base) | none | n/a |
| Hunyuan v3 | `HYV3ForCausalLM` (hy_v3.py) | Yes, direct | none | v0.20.0 |
| ERNIE 4.5 dense | `Ernie4_5ForCausalLM` → `TransformersForCausalLM` | Yes (backend base) | none | n/a |
| ERNIE 4.5 MoE | `Ernie4_5_MoeForCausalLM` (ernie45_moe.py) | Yes, direct | none | v0.9.2 |
| InternLM2 / 2.5 7B | `InternLM2ForCausalLM` (internlm2.py) | Yes, direct | none | v0.3.1 |
| InternLM3 8B | `InternLM3ForCausalLM` → `TransformersForCausalLM` | Yes (backend base) | none | n/a |
| MiniCPM / MiniCPM3 (text) | `MiniCPMForCausalLM` (minicpm.py), `MiniCPM3ForCausalLM` (minicpm3.py) | Yes (MiniCPM3 inherited) | none for text; `test_minicpmv_tp.py` covers MiniCPM-Llama3-V-2.5 | not determined |
| MiniCPM-V / -o | `MiniCPMV`, `MiniCPMO`, `MiniCPMV4_6/4_7` | Yes | `test_minicpmv_tp.py` | not determined |
| EXAONE 3.x 7.8B | `ExaoneForCausalLM` → `TransformersForCausalLM` | Yes (backend base) | none | n/a |
| EXAONE 4.0 | `Exaone4ForCausalLM` (exaone4.py) | Yes, direct | none | v0.10.0 |
| EXAONE MoE | `ExaoneMoeForCausalLM` (exaone_moe.py) | Yes, direct | none | not determined |
| HyperCLOVA X (text) | `HyperCLOVAXForCausalLM` (hyperclovax.py) | Yes, direct | none | v0.18.0 |
| HyperCLOVA X Vision v2 | `HCXVisionV2ForCausalLM` | **No** | none | not determined |
| Kanana-V (multimodal) | `KananaVForConditionalGeneration` (kanana_v.py) | **No** | none | v0.14.0 |
| Kanana text | no `Kanana*` text entry in the registry | see Gaps | n/a | n/a |
| Solar | `SolarForCausalLM` (solar.py) | Yes, direct | none | v0.6.2 |
| Apertus | `ApertusForCausalLM` (apertus.py) | Yes, direct | none | v0.10.2 |
| RNJ-1 (8B) | `Rnj1ForCausalLM` (rnj1.py) | Yes, direct | none | v0.20.0 |
| PLaMo 3 | `Plamo3ForCausalLM` (plamo3.py) | Yes, direct | none | v0.12.0 |
| GPT-OSS 20B | `GptOssForCausalLM` (gpt_oss.py) | Yes, direct | `test_gptoss_tp.py` | not determined |
| Command-R / Cohere2 | `CohereForCausalLM` (commandr.py) | Yes, direct | none | not determined |
| Step-1 / Step-3 / Step-3.5 text | `Step1ForCausalLM`, `Step3TextForCausalLM`, `Step3p5ForCausalLM` | **No** | none | not determined |
| MiMo v2 | `MiMoV2FlashForCausalLM`, `MiMoV2ForCausalLM` | **No** (MiMo v1 inherits from Qwen3 → Yes) | none | not determined |
| Bailing MoE v2.5 / v3 (linear-attention hybrid) | `BailingMoeV25ForCausalLM`, `BailingMoeV3ForCausalLM` | **No** (Bailing v1/v2 → Yes) | none | not determined |
| Orion, Bloom, GPT-2, Domyn Edge, Dory, HRM-Text, IQuest LoopCoder, Ricursive, Cohere2-MoE, Nemotron Labs Diffusion | respective files | **No** | none | not determined |

**Other classes added in 2026 that implement SupportsLoRA** (from the same registry/file scan; sizes not checked): `AliceAIForCausalLM` (hybrid, v0.33.0), `K2HorizonForCausalLM`, `LagunaForCausalLM`, `LongcatFlashForCausalLM`, `MiniMaxM2ForCausalLM`, `MuseGlimmerForCausalLM`, `Param2MoEForCausalLM`, `AfmoeForCausalLM`, `Glm4MoeLiteForCausalLM`, and in `vllm/models/`: `HYV4ForCausalLM`, `Qwen4ExpForCausalLM`, `MiniCPM5MoEForCausalLM`, `MuseSparkForCausalLM`, `DeepseekV41LLMForCausalLM`, `Inkling*`, `Step5ForCausalLM` (nvidia only). — [registry.py](https://github.com/vllm-project/vllm/blob/v0.35.0/vllm/model_executor/models/registry.py), [vllm/models](https://github.com/vllm-project/vllm/tree/v0.35.0/vllm/models)

**Adapter-format limits that apply to every architecture**

- vLLM rejects adapters with `use_dora=True` ("vLLM does not yet support DoRA"), `lora_bias=True`, `bias != "none"`, and `modules_to_save` other than `classifier`/`score`. rsLoRA is accepted. — [vllm/lora/peft_helper.py @ v0.35.0](https://github.com/vllm-project/vllm/blob/v0.35.0/vllm/lora/peft_helper.py)
- LoRA on input embeddings and `lm_head` is skipped by default; if an adapter contains them vLLM logs a warning, skips those weights and applies the rest. `--enable-lora-embedding-modules` turns them on, and enabling `lm_head` LoRA disables `prompt_logprobs` for the whole deployment. — [docs/features/lora.md @ v0.35.0](https://github.com/vllm-project/vllm/blob/v0.35.0/docs/features/lora.md)
- For multimodal models LoRA applies to the language backbone only by default; tower/connector LoRA is experimental (`enable_tower_connector_lora`) and "currently only supports some MM models such as the Qwen VL series". — [vllm/config/lora.py](https://github.com/vllm-project/vllm/blob/v0.35.0/vllm/config/lora.py), [docs/features/README.md](https://github.com/vllm-project/vllm/blob/v0.35.0/docs/features/README.md)
- The feature matrix marks LoRA x speculative decoding as not supported (❌); open PR #69126 (2026-11-21) proposes marking it "partial" and adds a Qwen3.5 MTP + LoRA test. — [docs/features/README.md](https://github.com/vllm-project/vllm/blob/v0.35.0/docs/features/README.md), [PR #69126](https://github.com/vllm-project/vllm/pull/69126)

**Open and closed issues per architecture (GitHub API, 2026-12-10)**

- Qwen3.5 / 3.6 GDN, wrong outputs (LoRA silently not applied): issue #49354 (opened 2026-07-21, closed 2026-10-20). vLLM `enable_lora` produced generations identical to base while HF PEFT changed them; reporter measured `vLLM base↔lora == 1.000` vs `HF base↔lora ≈ 0.62-0.73`, including a q/k/v/o-only adapter. A commenter attributed it to an adapter key-prefix mismatch (PEFT saves `model.layers.N.*` under `Qwen3_5ForCausalLM`; vLLM serves `Qwen3_5ForConditionalGeneration` with the LM under `language_model`), fixed by PR #62224 merged 2026-10-19, "the first release after v0.32.1rc0"; a contributor confirmed the fix. Workaround at the time: `merge_and_unload` and serve the merged checkpoint. — [issue #49354](https://github.com/vllm-project/vllm/issues/49354)
- Qwen3.5-9B GDN, NaN / all-`!` output on long prompts: issue #52568 (opened 2026-08-17, closed 2026-12-01). Adapter r=64 from Unsloth targeting q/k/v/o, `in_proj_qkv`, `in_proj_z`, `out_proj`, gate/up/down; vLLM v0.27.0 on H20; prompts over ~400 tokens returned token id 0. A contributor comment attributes it to a Triton `lora_expand` kernel bug on SM90 with fp32 inputs at rank ≥ 64 (same as #48590), fixed by #61906 on 2026-10-16, "in v0.33.0 but not in v0.32.0 or earlier", and says it did not reproduce on other GPUs. — [issue #52568](https://github.com/vllm-project/vllm/issues/52568)
- Qwen3.5 / 3.6 GDN, partial adapter crash: issue #47639 (opened 2026-07-05, closed 2026-08-19). An adapter that targets `in_proj_qkv` but not `in_proj_z` crashed in `expand_packed_lora`; regression from v0.21.0 through v0.24.0; fixed by PR #47640. — [issue #47639](https://github.com/vllm-project/vllm/issues/47639), [PR #47640](https://github.com/vllm-project/vllm/pull/47640)
- Qwen3.5 other closed items: #40869 "Qwen3.5-27B fails to mount LoRA" (2026-04-25), #42583 "Qwen3.5 + --enable-lora + TP=4 fails at startup" (2026-05-14), #65811 "Qwen3.5-122B + LoRA crashes at startup: `_inject_lora_into_fused_moe` asserts TritonExperts" (2026-11-05), PR #38917 shared-expert LoRA activation fix, PR #41384 PEFT 0.18+ `target_parameters` loading for 3D MoE experts. Titles only; bodies not read. — [issue search](https://github.com/vllm-project/vllm/issues?q=lora+qwen3.5+in%3Atitle)
- Hybrid models + LoRA, startup failure: issue #49064 (open, 2026-07-19). `ValueError: max_num_seqs (256) exceeds available Mamba cache blocks (243)`; reported with Qwen3.5-4B W4A16 + `enable_lora=True` on a 48 GB L40S (vLLM 0.24.0). Workaround: set `max_num_seqs` ≤ available blocks (they use 64). — [issue #49064](https://github.com/vllm-project/vllm/issues/49064)
- LFM2: PR #34921 "[Models] LFM2: Support LoRA" (closed 2026-02-20). States that before it "LoRA adapters for LFM models can be mis-targeted or skipped, especially on fused MLP and short-conv paths"; renames fused MLP `w1`→`w13` and maps HF `.conv.` to `.short_conv.`. The PR says unit tests were not run locally. — [PR #34921](https://github.com/vllm-project/vllm/pull/34921)
- LFM3-VL: PR #71736 (closed 2026-12-04, fixes #71658) enables language-backbone LoRA and notes "With fully sharded LoRA and default targets, the existing wrapper skips `short_conv.in_proj`". Whether it merged is not established from the API fields I read; the class lacks `SupportsLoRA` at v0.35.0. — [PR #71736](https://github.com/vllm-project/vllm/pull/71736)
- Gemma 4: closed issue #53470 "LoRA on MoE Gemma 4 fails at startup — Gemma4 models do not implement get_expert_mapping" (2026-08-22); #49354 reports Gemma 4 LoRA passing parity with HF after PR #39816 while v0.22.0 had `lora≡base` for all models (#39815). — [issue #53470](https://github.com/vllm-project/vllm/issues/53470), [issue #49354](https://github.com/vllm-project/vllm/issues/49354)
- Nemotron: open PR #58658 adds tower/connector LoRA for Nemotron Nano/Omni VL (2026-09-25). I found no issue titled as a LoRA correctness bug on Nemotron-H text models. — [PR #58658](https://github.com/vllm-project/vllm/pull/58658)
- Cross-architecture open bugs: #67774 "LoRA adapter with rank > max_lora_rank kills the engine (EngineDeadError) instead of failing the request" (2026-11-15); #50602 "LoRA linear path (lora_shrink/lora_expand) nondeterministic in serving" (2026-07-31); #59270 "FilesystemResolver loads adapters outside VLLM_LORA_RESOLVER_CACHE_DIR (path traversal via LoRA name)" (2026-09-29); #54839 `/v1/unload_lora_adapter` never removes the adapter from the engine (referenced in PR #67715). Titles only. — [issue search](https://github.com/vllm-project/vllm/issues?q=lora+in%3Atitle+is%3Aissue+is%3Aopen), [PR #67715](https://github.com/vllm-project/vllm/pull/67715)

### Inferences
- Because Llama, Qwen2, Phi-3/4, InternLM3, EXAONE 3.x, Hunyuan dense and ERNIE dense all go through one generic backend class, a LoRA regression there would hit all of them at once; only Llama has a named end-to-end LoRA test.
- Test coverage is thin for exactly the hybrids of interest: only Qwen3.5 (4B) has an end-to-end LoRA test. Nemotron-H, Granite hybrid, Falcon-H1, LFM2 and LFM3 declare support with no end-to-end LoRA test in `tests/lora/`.
- The Qwen3.5 fixes landed late (key-prefix fix after v0.32.x, SM90 kernel fix in v0.33.0), so any Qwen3.5 LoRA result from vLLM older than v0.33.0 should be treated as suspect.

### Gaps
- Kanana text models: there is no `Kanana*` text architecture in the registry. Which architecture string their `config.json` declares (and hence which vLLM class serves them) was not checked.
- "File first in release" is "not determined" where I did not run the history query; for classes served by the Transformers backend the date the architecture moved to that backend was not determined.
- I did not read the bodies of the title-only issues listed above, and did not confirm merge status of PRs #62224, #61906, #47640 or #71736 beyond what issue comments and the `closed` state say.
- No per-architecture list of supported LoRA target modules is documented; it is derived at runtime from the model's linear layers.

## For hybrid architectures, does vLLM apply LoRA on the non-attention mixer layers, or only on attention and MLP linears?

### Takeaway
vLLM does not restrict LoRA to attention and MLP: any module that is a vLLM `LinearBase` (or MoE runner) is a LoRA target, and the hybrid model files explicitly register the mixer projections (GDN `in_proj_qkvz`/`in_proj_ba`, Mamba/short-conv `in_proj`). The failure history is about adapters silently not applying or crashing on these layers, not about a design decision to ignore them.

### Cited Findings
- `get_supported_lora_modules` carries the docstring "In vLLM, all linear layers support LoRA" and collects the last name component of every `LinearBase` or `MoERunner` module, plus declared embedding modules. — [vllm/lora/utils.py @ v0.35.0](https://github.com/vllm-project/vllm/blob/v0.35.0/vllm/lora/utils.py)
- Qwen3.5 (nvidia variant) declares `packed_modules_mapping` entries `"in_proj_qkvz": ["in_proj_qkv", "in_proj_z"]` and `"in_proj_ba": ["in_proj_b", "in_proj_a"]` with the comment "GDN fused projections", alongside `qkv_proj` and `gate_up_proj`; it also maps PEFT `embed_tokens`/`lm_head` targets. — [vllm/models/qwen3_5/nvidia/model.py @ v0.35.0](https://github.com/vllm-project/vllm/blob/v0.35.0/vllm/models/qwen3_5/nvidia/model.py)
- Qwen3-Next declares `in_proj_qkvz` and `in_proj_ba`; OLMo-hybrid declares `"in_proj_qkvz": ["q_proj", "k_proj", "v_proj", "g_proj"]`. — [qwen3_next.py](https://github.com/vllm-project/vllm/blob/v0.35.0/vllm/model_executor/models/qwen3_next.py), [olmo_hybrid.py](https://github.com/vllm-project/vllm/blob/v0.35.0/vllm/model_executor/models/olmo_hybrid.py)
- Granite hybrid declares `"conv1d": ["conv1d"]`, `"in_proj": ["in_proj"]`, `"input_linear": ["input_linear"]` in `packed_modules_mapping` in addition to `qkv_proj`. — [granitemoehybrid.py @ v0.35.0](https://github.com/vllm-project/vllm/blob/v0.35.0/vllm/model_executor/models/granitemoehybrid.py)
- LFM2 and LFM3 declare `"in_proj": ["in_proj"]` and `"w13": ["w1", "w3"]`; the short-conv block's `conv`, `in_proj` and `out_proj` are vLLM parallel-linear layers, and the container is renamed `.conv.`→`.short_conv.` "to avoid LoRA regex collision with the inner .conv.conv child". — [lfm2.py](https://github.com/vllm-project/vllm/blob/v0.35.0/vllm/model_executor/models/lfm2.py), [lfm3.py](https://github.com/vllm-project/vllm/blob/v0.35.0/vllm/model_executor/models/lfm3.py)
- The shared Mamba-2 mixer builds `in_proj` and `conv1d` as `MergedColumnParallelLinear` (or `ColumnParallelLinear` when `n_groups == 1`) and `out_proj` as `RowParallelLinear`, i.e. all three are `LinearBase` modules. — [layers/mamba/mamba_mixer2.py @ v0.35.0](https://github.com/vllm-project/vllm/blob/v0.35.0/vllm/model_executor/layers/mamba/mamba_mixer2.py)
- Nemotron-H's `packed_modules_mapping` contains only `qkv_proj`; it sets `lora_skip_prefixes = ["mtp."]`. Falcon-H1's contains `qkv_proj` and `gate_up_proj` only. — [nemotron_h.py](https://github.com/vllm-project/vllm/blob/v0.35.0/vllm/model_executor/models/nemotron_h.py), [falcon_h1.py](https://github.com/vllm-project/vllm/blob/v0.35.0/vllm/model_executor/models/falcon_h1.py)
- The generic column-parallel LoRA wrapper accepts a `MergedColumnParallelLinear` only with exactly one packed sub-module and fewer than 3 output sizes; layers with 3+ output sizes are routed to `MergedColumnParallelLinearVariableSliceWithLoRA`. — [vllm/lora/layers/column_parallel_linear.py @ v0.35.0](https://github.com/vllm-project/vllm/blob/v0.35.0/vllm/lora/layers/column_parallel_linear.py)
- A layer whose name matches but which no wrapper can replace is skipped with the warning "LoRA target module ... matched the deployment configuration but could not be wrapped by any LoRA layer implementation. It will be ignored"; it becomes a hard `ValueError` only when `--lora-target-modules` is set explicitly. — [vllm/lora/model_manager.py @ v0.35.0](https://github.com/vllm-project/vllm/blob/v0.35.0/vllm/lora/model_manager.py)
- If an adapter carries weights for a module that is not in the model's supported set, loading raises a `ValueError` listing the unexpected modules. — [vllm/lora/lora_model.py @ v0.35.0](https://github.com/vllm-project/vllm/blob/v0.35.0/vllm/lora/lora_model.py)
- Non-gated MoE routers are excluded: a code comment notes PEFT errors with "Target module NemotronHTopkRouter() is not supported" and that the working Nemotron-H adapter was made with `LoraConfig(target_modules="all-linear")`. — [vllm/lora/model_manager.py](https://github.com/vllm-project/vllm/blob/v0.35.0/vllm/lora/model_manager.py)
- Real-world evidence on GDN layers: the adapter in #52568 targeted `in_proj_qkv`, `in_proj_z` and `out_proj` of `linear_attn` and loaded and ran (the bug was a kernel numerical fault, not the layers being ignored); #47639 shows GDN partial-group adapters are a supported case that regressed and was fixed. — [issue #52568](https://github.com/vllm-project/vllm/issues/52568), [issue #47639](https://github.com/vllm-project/vllm/issues/47639)
- Inkling (not Inkling2) is the one documented case of a fast path that "bypasses the LoRA-wrapped ... layers on decode-sized batches, silently dropping their LoRA"; vLLM refuses to start LoRA there unless `INKLING_MULTIMEM_AR=0`. — [vllm/config/lora.py @ v0.35.0](https://github.com/vllm-project/vllm/blob/v0.35.0/vllm/config/lora.py)

### Inferences
- For Qwen3.5, Qwen3-Next, OLMo-hybrid, Granite hybrid, LFM2 and LFM3 the mixer projections are first-class LoRA targets in v0.35.0. This matches the hands-on Qwen3.5-9B result.
- For Nemotron-H and Falcon-H1 the Mamba `out_proj` (a plain `RowParallelLinear`) should be wrappable, but the Mamba `in_proj` is a 5-slice merged layer with no `packed_modules_mapping` entry in those two model files, so whether it is wrapped or skipped with a warning is not settled by what I read. Since PEFT refuses `out_proj`/`conv1d` on these model types anyway (next section), a PEFT-trained Nemotron-H or Falcon-H1 adapter can at most carry Mamba `in_proj` weights, which is the uncertain case.
- The practical risk on hybrids is silent partial application. vLLM's default behaviour for an unwrappable layer is a one-time warning, so parity against HF PEFT (or against a merged checkpoint) is the only reliable check; issue #49354 was found exactly that way.

### Gaps
- I did not trace `MergedColumnParallelLinearVariableSliceWithLoRA.can_replace_layer`, so I cannot state whether Mamba `in_proj` LoRA is applied on Nemotron-H, Falcon-H1 or Granite hybrid. `tests/lora/test_layers.py` has a "nemotron-h style" single-packed-module case that I did not read.
- No issue or PR was found that states "Mamba mixer LoRA weights are ignored" for Nemotron-H; absence of a report is not evidence it works.
- LoRA on true convolution weights: vLLM models Mamba `conv1d` and LFM `conv` as linear layers; whether a PEFT `Conv1d` LoRA (different tensor shape) can be loaded onto them was not checked.

## What are vLLM's documented limits and costs for multi-LoRA serving in 2026?

### Takeaway
GPU cost is set at startup: `max_loras` slots are all pre-allocated at `max_lora_rank`, in every wrapped layer, whether or not adapters are loaded; one measured data point puts 8 slots at rank 64 on a 7B model at about 2.4 GiB. The number of distinct adapters is bounded by the CPU LRU cache (`max_cpu_loras`), not by `max_loras`, and adapters beyond the cache are re-read from disk; no official throughput figures for tens to hundreds of adapters were found.

### Cited Findings

**Flags and defaults (v0.35.0)**

- `--max-loras`: default 1; "Max number of LoRAs in a single batch". — [vllm/config/lora.py @ v0.35.0](https://github.com/vllm-project/vllm/blob/v0.35.0/vllm/config/lora.py)
- `--max-lora-rank`: default 16; allowed values are the literal set 1, 8, 16, 32, 64, 128, 256, 320, 512. — [vllm/config/lora.py](https://github.com/vllm-project/vllm/blob/v0.35.0/vllm/config/lora.py)
- `--max-cpu-loras`: "Maximum number of LoRAs to store in CPU memory. Must be >= than `max_loras`"; defaults to `max_loras` when unset. — [vllm/config/lora.py](https://github.com/vllm-project/vllm/blob/v0.35.0/vllm/config/lora.py)
- `--lora-dtype`: `auto` (base model dtype), `float16` or `bfloat16`. — [vllm/config/lora.py](https://github.com/vllm-project/vllm/blob/v0.35.0/vllm/config/lora.py)
- `--lora-target-modules`: deployment-time allowlist of module suffixes (e.g. `o_proj qkv_proj down_proj`), documented as "useful for performance tuning when you only need LoRA on specific layers". — [docs/features/lora.md @ v0.35.0](https://github.com/vllm-project/vllm/blob/v0.35.0/docs/features/lora.md)
- `--max-expert-lora-rank`: separate slot rank for routed MoE experts, must be ≤ `max_lora_rank`. `--enable-mixed-moe-lora-format`, `enable_moe_shared_loras`: MoE-only. — [vllm/config/lora.py](https://github.com/vllm-project/vllm/blob/v0.35.0/vllm/config/lora.py), [docs/features/lora.md](https://github.com/vllm-project/vllm/blob/v0.35.0/docs/features/lora.md)
- `--fully-sharded-loras`: shards both LoRA halves under tensor parallelism; "At high sequence length, max rank or tensor parallel size, this is likely faster". — [vllm/config/lora.py](https://github.com/vllm-project/vllm/blob/v0.35.0/vllm/config/lora.py)
- `--specialize-active-lora`: captures separate CUDA graphs per active-adapter count (powers of 2 up to `max_loras`), "at the cost of increased startup time and memory usage". Without it a single graph for `max_loras + 1` is captured. — [vllm/config/lora.py](https://github.com/vllm-project/vllm/blob/v0.35.0/vllm/config/lora.py), [vllm/lora/utils.py](https://github.com/vllm-project/vllm/blob/v0.35.0/vllm/lora/utils.py)
- `--lora-split-k-reduction {atomic,kernel}`: determinism control for the Triton LoRA shrink kernel; `VLLM_BATCH_INVARIANT=1` selects `kernel`. — [vllm/config/lora.py](https://github.com/vllm-project/vllm/blob/v0.35.0/vllm/config/lora.py)
- `--max-lora-cls-labels`: for batching classification-head adapters with different label counts. — [docs/features/lora.md](https://github.com/vllm-project/vllm/blob/v0.35.0/docs/features/lora.md)

**Memory**

- Docs guidance: set `--max-lora-rank` to the maximum rank actually used; "using a value much larger than needed wastes memory and can cause performance issues". — [docs/features/lora.md @ v0.35.0](https://github.com/vllm-project/vllm/blob/v0.35.0/docs/features/lora.md)
- An open RFC (#69811, 2026-11-25) states that all `max_loras` GPU slots are sized uniformly to `max_lora_rank` across linear and MoE layers, and gives measurements for Qwen2.5-7B-Instruct BF16 on a 24 GiB GPU with 8 slots, `gpu_memory_utilization=0.90`, `max_model_len=32768`: rank 8 → 0.3008 GiB of LoRA buffers (KV blocks 7,549 → 7,065); rank 64 → 2.4062 GiB (4,363 KV blocks, −38.2% KV capacity); rank 128 → 4.8125 GiB and startup OOM. These are the RFC author's numbers, not vLLM documentation. — [issue #69811](https://github.com/vllm-project/vllm/issues/69811)
- The same RFC states uniform padding "wastes up to 8x–16x adapter HBM on the small slots and directly eats KV-cache capacity"; companion open PR #69809 adds per-adapter-rank early exit in the Triton shrink/expand kernels (compute only, storage unchanged). — [issue #69811](https://github.com/vllm-project/vllm/issues/69811), [PR #69809](https://github.com/vllm-project/vllm/pull/69809)
- On hybrid models the LoRA buffers also reduce Mamba/GDN state-cache blocks, which can make startup fail at the default `max_num_seqs=256` (#49064). — [issue #49064](https://github.com/vllm-project/vllm/issues/49064)

**Adapter caching, eviction and loading**

- The manager keeps two LRU caches: registered adapters (capacity `max_cpu_loras`, CPU memory) and active adapters (capacity `max_loras`, GPU slots); activating with no free slot raises "No free lora slots". — [vllm/lora/model_manager.py @ v0.35.0](https://github.com/vllm-project/vllm/blob/v0.35.0/vllm/lora/model_manager.py)
- Open PR #67715 (2026-11-15) documents current behaviour on main: an adapter evicted from the CPU cache is read from disk again inside `execute_model`, and if that read fails "the engine dies, taking every in-flight request with it"; also, loading an adapter can evict one a running request is using. Not merged as of 2026-12-10 (state: open). — [PR #67715](https://github.com/vllm-project/vllm/pull/67715)
- Runtime load/unload: `POST /v1/load_lora_adapter` and `/v1/unload_lora_adapter`, enabled by `VLLM_ALLOW_RUNTIME_LORA_UPDATING=True`; docs warn "It should not be used in production unless it is an isolated, fully trusted environment". — [docs/features/lora.md @ v0.35.0](https://github.com/vllm-project/vllm/blob/v0.35.0/docs/features/lora.md)
- In-place reload: `"load_inplace": true` on `/v1/load_lora_adapter` replaces an adapter under the same name; documented use case is "asynchronous reinforcement learning setups, where adapters are continuously updated and swapped in without interrupting ongoing inference". — [docs/features/lora.md](https://github.com/vllm-project/vllm/blob/v0.35.0/docs/features/lora.md)
- Per-request adapters by name: `LoRAResolver` plugins resolve an unknown model name to an adapter on first request; built-ins are `lora_filesystem_resolver` (`VLLM_LORA_RESOLVER_CACHE_DIR`) and `lora_hf_hub_resolver` (`VLLM_LORA_RESOLVER_HF_REPO_LIST`). — [docs/features/lora.md](https://github.com/vllm-project/vllm/blob/v0.35.0/docs/features/lora.md)
- One adapter per prompt: "we currently only support one lora adapter per prompt". — [vllm/config/lora.py](https://github.com/vllm-project/vllm/blob/v0.35.0/vllm/config/lora.py)
- PR #31941 "LoRA Per Request Loading Pipelining Support" (opened 2026-01-08, closed 2026-12-08) overlaps adapter CPU→GPU loading with prefill on a second CUDA stream and claims "E2E TTFT to be nearly ~28% lower" for prompts over 1,000 tokens, benchmarked with gpt-oss-20b, `--max-loras 1 --max-cpu-loras 8`. The config has a matching `VLLM_LORA_ENABLE_DUAL_STREAM` env switch (CUDA only, incompatible with `fully_sharded_loras`). — [PR #31941](https://github.com/vllm-project/vllm/pull/31941), [vllm/config/lora.py](https://github.com/vllm-project/vllm/blob/v0.35.0/vllm/config/lora.py)

**Quantized and FP8 bases**

- `tests/lora/` contains `test_punica_ops_fp8.py` (first in v0.18.0) and `test_quant_model.py`, which uses `vllm/Qwen3-0.6B-AWQ` and `vllm/Qwen3-0.6B-GPTQ-Int4`. — [tests/lora @ v0.35.0](https://github.com/vllm-project/vllm/tree/v0.35.0/tests/lora)
- LoRA is rejected with MegaMoE backends: "LoRA is not supported with moe_backend=...". — [vllm/config/lora.py](https://github.com/vllm-project/vllm/blob/v0.35.0/vllm/config/lora.py)
- Open quantization + LoRA problems: #48862 "LoRA Triton kernel crashes with NVFP4 (modelopt_fp4) quantization - CUDA illegal memory access" (open, 2026-07-16); #73155 "FP8 MoE + --enable-lora + --data-parallel-size 2: start-up crash" (open, 2026-12-09); PRs #34421 and #63024 for LoRA with NVFP4 MoE are still open; RFC #67330 proposes kernel-owned LoRA fusion for quantized linears. Titles only. — [issue #48862](https://github.com/vllm-project/vllm/issues/48862), [issue #73155](https://github.com/vllm-project/vllm/issues/73155), [issue #67330](https://github.com/vllm-project/vllm/issues/67330)

**Other 2026 work in progress**

- Open RFC/feature items: #70525 "[RFC][Tracking]: LoRA for RL post-training"; #52733 "Support per-request dynamic LoRA scale"; #72283 "[Performance]: LoRA mapping updates can wait behind KV restores"; #72992 LoRA adapters for speculative-decoding draft models; #71668 unified HTTP LoRA weight updates via WeightTransferEngine. Titles only. — [issue search](https://github.com/vllm-project/vllm/issues?q=lora+in%3Atitle+is%3Aopen)

### Inferences
- Scaling the RFC's 7B numbers linearly (about 0.3 GiB per slot at rank 64, about 0.04 GiB per slot at rank 8, all-linear targets on a 7B model), a 7B-9B model with `--max-loras 32 --max-lora-rank 16` would reserve on the order of 2-3 GiB before any adapter is loaded. This is my extrapolation from one third-party data point; measure it on the actual model.
- With hundreds of distinct adapters and a small `max_loras`, cost shifts from GPU memory to slot swapping and, past `max_cpu_loras`, disk reads on the request path. Raising `max_cpu_loras` to cover the whole adapter set avoids the disk path; CPU cost is the adapter file size each.
- `--lora-target-modules` is the documented lever to cut both slot memory and per-token overhead if adapters only touch a subset of layers.
- `load_inplace` plus the resolver plugins are the supported route for "many adapters, few active at once"; both sit behind `VLLM_ALLOW_RUNTIME_LORA_UPDATING`, which the docs flag as unsafe outside a trusted environment.

### Gaps
- No vLLM-published throughput or latency numbers for tens to hundreds of concurrently used adapters were found in the v0.35.0 docs. The only quantitative figures located are the third-party ones in #69811 and #31941.
- No documented formula for memory per slot; the per-layer allocation is in `vllm/lora/layers/base_linear.py` (`create_lora_weights`), which I read only partially.
- I did not read the v0.33-v0.35 release notes pages, so "what changed in which release" for LoRA is taken from file history and issue comments only.
- LoRA with FP8 dense (non-MoE) bases: a kernel test exists, but I found no doc statement of support and did not read the test.

## Which of these architectures does PEFT refuse or special-case for LoRA, which need extra packages or trust_remote_code, and does TRL's DPOTrainer have known problems?

### Takeaway
PEFT 0.22.0 has exactly one architecture-specific refusal: LoRA-family adapters on `out_proj` or `conv1d` for model types `falcon_h1`, `mamba`, `mamba2`, `falcon_mamba`, `nemotron_h`. Qwen3.5 GDN, LFM2/LFM3 and Granite hybrid are not in that list. TRL 1.20.0's DPOTrainer has no hybrid-specific guard; its PEFT special-casing is all about MoE target modules and adapter dtype.

### Cited Findings

**PEFT 0.22.0 (released 2026-11-19 per tag commit date)**

- `_check_lora_target_modules_mamba` raises `ValueError` "Module '{target_name}' is incompatible with Mamba-based models ... Please remove it from `target_modules`" when `peft_type` is one of `LORA`, `ADALORA`, `XLORA`, `RANDLORA`, the target name is `out_proj` or `conv1d`, and `model.config.model_type` is one of `falcon_h1`, `mamba`, `mamba2`, `falcon_mamba`, `nemotron_h`. — [peft/tuners/tuners_utils.py @ v0.22.0](https://github.com/huggingface/peft/blob/v0.22.0/src/peft/tuners/tuners_utils.py)
- The check matches on the exact target name, so Mamba `in_proj` is not blocked, and model types not in the list (for example Granite hybrid, Qwen3.5, LFM2) are not checked at all. — [peft/tuners/tuners_utils.py @ v0.22.0](https://github.com/huggingface/peft/blob/v0.22.0/src/peft/tuners/tuners_utils.py)
- PEFT's default LoRA target modules for `nemotron_h` are `["q_proj", "k_proj", "v_proj", "o_proj"]`; for `gemma4` a regex restricted to the language model, `.*language_model\..*\.(q_proj|v_proj)`; for `qwen3` `["q_proj", "v_proj"]`. A grep of the constants file for `qwen3_5`, `lfm`, `granite` and `mamba` returned no default-target entries. — [peft/utils/constants.py @ v0.22.0](https://github.com/huggingface/peft/blob/v0.22.0/src/peft/utils/constants.py)
- LoRA can wrap only `torch.nn.Linear`, `Embedding`, `Conv1d`, `Conv2d`, `Conv3d`, `transformers.pytorch_utils.Conv1D` and `MultiheadAttention`; any other module type raises "Target module ... is not supported". — [peft/tuners/lora/model.py @ v0.22.0](https://github.com/huggingface/peft/blob/v0.22.0/src/peft/tuners/lora/model.py)
- PEFT's troubleshooting guide warns that on "hybrid architectures such as Mamba, Jamba, or NemotronH, which use different layer names than standard Transformer models", non-matching `target_modules` entries "are silently skipped — there is no warning. A large fraction of the model can remain frozen without any indication", and recommends `model.print_healthcheck()`. — [docs/source/developer_guides/troubleshooting.md @ v0.22.0](https://github.com/huggingface/peft/blob/v0.22.0/docs/source/developer_guides/troubleshooting.md)
- vLLM-side corroboration that PEFT cannot target Nemotron-H's MoE router: "Target module NemotronHTopkRouter() is not supported", with `target_modules="all-linear"` as the working recipe. — [vllm/lora/model_manager.py @ v0.35.0](https://github.com/vllm-project/vllm/blob/v0.35.0/vllm/lora/model_manager.py)
- PEFT version sensitivity for MoE targets, as recorded in TRL: with transformers v5, PEFT < 0.19 does not apply `target_modules` to fused MoE routed experts; PEFT 0.19-0.21 skips the MoE dense and shared layers; PEFT < 0.22 "remaps MoE LoRA target_modules only for Mixtral and models mapped to it or to Qwen2-MoE". — [trl/trainer/dpo_trainer.py @ v1.20.0](https://github.com/huggingface/trl/blob/v1.20.0/trl/trainer/dpo_trainer.py)
- Adapter key naming depends on the HF class used for training: with transformers 5.x `AutoModelForCausalLM` loads Qwen3.5 as `Qwen3_5ForCausalLM` and PEFT saves keys as `model.layers.N.*`, without `language_model`; this was the trigger for vLLM issue #49354 (statement from an issue comment, not from PEFT docs). — [vLLM issue #49354](https://github.com/vllm-project/vllm/issues/49354)

**Extra packages and trust_remote_code**

- vLLM does not use the `mamba-ssm` or `causal-conv1d` packages; it has its own Triton Mamba ops (statement in an issue body, consistent with the `layers/mamba/ops/` directory). — [vLLM issue #37431](https://github.com/vllm-project/vllm/issues/37431), [layers/mamba @ v0.35.0](https://github.com/vllm-project/vllm/tree/v0.35.0/vllm/model_executor/layers/mamba)
- On the training side, a closed TRL issue shows `mamba_ssm` is an optional kernel dependency that itself needs `einops`: "CI fails without optional dependencies: ImportError: Kernel module mamba_ssm requires Python dependency einops" (#8721, closed 2026-12-02). Title only. — [TRL issue #8721](https://github.com/huggingface/trl/issues/8721)
- `DPOConfig` exposes a `trust_remote_code` option (default `False`). — [trl/trainer/dpo_config.py @ v1.20.0](https://github.com/huggingface/trl/blob/v1.20.0/trl/trainer/dpo_config.py)

**TRL 1.20.0 DPOTrainer (tag dated 2026-12-09)**

- `ref_model` cannot be a `PeftModel`; to train with PEFT you pass the `PeftModel` (or `peft_config`) as `model` and omit `ref_model`. `model` and `ref_model` cannot be the same object. — [trl/trainer/dpo_trainer.py @ v1.20.0](https://github.com/huggingface/trl/blob/v1.20.0/trl/trainer/dpo_trainer.py)
- When given a `PeftModel` with a pretrained adapter and no `ref_model`, the trainer creates a frozen `"ref"` adapter copy for reference log-probs; with PEFT < 0.20.0 and `target_parameters` it falls back to computing reference log-probs with adapters disabled. — [trl/trainer/dpo_trainer.py @ v1.20.0](https://github.com/huggingface/trl/blob/v1.20.0/trl/trainer/dpo_trainer.py)
- The trainer passes `autocast_adapter_dtype=False` in a documented case to keep LoRA params in the base dtype (bf16) rather than PEFT's default fp32 upcast. — [trl/trainer/dpo_trainer.py @ v1.20.0](https://github.com/huggingface/trl/blob/v1.20.0/trl/trainer/dpo_trainer.py)
- `sync_ref_model` (TR-DPO) is documented as not usable with PEFT or `precompute_ref_log_probs=True`; `precompute_ref_log_probs` exists to avoid holding the reference model in memory. — [trl/trainer/dpo_config.py @ v1.20.0](https://github.com/huggingface/trl/blob/v1.20.0/trl/trainer/dpo_config.py)
- Open DPO issues touching these families (2026-12-10): #8873 "DPO and KTO never update the linear attention convolutions of GLM-5.3-Flash" (2026-12-08; root cause given as transformers leaving merged conv weights in bf16 when loading an FP8 checkpoint); #8769 "SFT, DPO and GRPO crash on Llama 4" (2026-12-03); #7897 "DPO reuses stale reference scores when a custom collator's sequence limit changes"; #7245 "DPO and KTO skip DDP gradient synchronization with use_liger_kernel=True". — [TRL issue #8873](https://github.com/huggingface/trl/issues/8873), [TRL issue search](https://github.com/huggingface/trl/issues?q=DPO+in%3Atitle+is%3Aissue+is%3Aopen)
- Related, not DPO: #8499 "AsyncDistillation carries gated DeltaNet state across packed samples (wrong Qwen3.5 student log-probs, no warning)" (open, 2026-11-20). — [TRL issue #8499](https://github.com/huggingface/trl/issues/8499)

### Inferences
- A PEFT adapter for Nemotron-H or Falcon-H1 can include attention, MLP and Mamba `in_proj`, but never Mamba `out_proj` or `conv1d`; `target_modules="all-linear"` on these models would hit the refusal unless those names are excluded. This matches the hands-on Nemotron Nano 9B v2 result.
- Granite 4 hybrid is Mamba-2 based but its `model_type` is not in PEFT's blocklist, so PEFT 0.22 will not stop `out_proj`/`conv1d` LoRA there. vLLM's Granite hybrid file does register `conv1d` and `in_proj` as LoRA-capable, so this path may work end to end, but neither side has a test for it.
- For Qwen3.5 the HF GDN projections are ordinary `nn.Linear`, so PEFT applies LoRA with no special handling; the risks are on the serving side (key prefix, partial groups), which were fixed by v0.33.0.
- The #8499 report (GDN state carried across packed samples) suggests that sample packing / padding-free collation deserves a check with stateful hybrids in any TRL trainer, including DPO's `padding_free` option; no DPO-specific report of this exists.

### Gaps
- The PEFT issue search returned no results from the unauthenticated API (`total_count` null, likely rate limiting), so I have no list of open PEFT issues for Nemotron-H, Qwen3.5, LFM2 or Gemma 4. Not filled from memory.
- I did not verify which Hugging Face checkpoints in these families require `trust_remote_code=True` or which need `mamba_ssm`, `causal_conv1d` or `flash-linear-attention` at training time under transformers 5.x. This needs each model card or the transformers source, neither of which I fetched.
- PEFT and TRL release notes were not read; the PEFT version in which the Mamba check and `nemotron_h` entries were introduced is not determined.
- No DPOTrainer issue specific to Nemotron-H, Qwen3.5 GDN, LFM2 or Gemma 4 was found; the issue search was title-based and limited to the first page.

## Is there anything documented about running vLLM with LoRA on aarch64 / NVIDIA DGX Spark?

### Takeaway
Nothing LoRA-specific for DGX Spark was found in vLLM's docs or issue tracker. What is documented is general: aarch64 CUDA images exist, the docs name DGX Spark (GB10) as a case where `gpu_memory_utilization` should be set below 1.0, and there are open SM121-specific bugs, one of which affects Mamba-2 kernels used by Nemotron-H.

### Cited Findings
- The optimization guide lists "Unified-memory devices, such as DGX Spark (GB10) or Jetson, where the CPU and the operating system share the same memory" as a reason to set `gpu_memory_utilization` below 1.0; on CUDA it otherwise defaults to 1.0 with the extensible KV cache sizing itself from free memory after warmup. — [docs/configuration/optimization.md @ v0.35.0](https://github.com/vllm-project/vllm/blob/v0.35.0/docs/configuration/optimization.md)
- Installation docs describe per-arch image tags (`latest-aarch64`, `v<version>-aarch64`) and building the Docker image for "aarch64 systems such as the Nvidia Grace-Hopper and Grace-Blackwell" using a `pytorch/manylinuxaarch64-builder:cuda13.2-...` base image. — [docs/getting_started/installation/gpu.cuda.inc.md @ v0.35.0](https://github.com/vllm-project/vllm/blob/v0.35.0/docs/getting_started/installation/gpu.cuda.inc.md)
- b12x kernels (attention, linear, MoE) target "NVIDIA SM120 and SM121 GPUs" and ship with `flashinfer-python>=0.7.2`. — [docs/features/quantization/b12x.md @ v0.35.0](https://github.com/vllm-project/vllm/blob/v0.35.0/docs/features/quantization/b12x.md), [docs/design/attention_backends.md](https://github.com/vllm-project/vllm/blob/v0.35.0/docs/design/attention_backends.md)
- The feature x hardware table marks LoRA as supported on every listed hardware column (Volta through Hopper, CPU, AMD, Intel GPU); it has no Blackwell or SM121 column. — [docs/features/README.md @ v0.35.0](https://github.com/vllm-project/vllm/blob/v0.35.0/docs/features/README.md)
- Open PR #38484 "[Build] Add SM121 (DGX Spark / GB10) to published build targets" (2026-03-29) is still open. Title only. — [PR #38484](https://github.com/vllm-project/vllm/pull/38484)
- Open issue #37431 (2026-03-18): "Mamba-2 Triton kernels crash with illegal instruction on SM121 (DGX Spark) without CUDA_LAUNCH_BLOCKING=1", on a NemotronH model, vLLM 0.17.2rc1 from community `eugr/spark-vllm-docker` wheels; the workaround costs about 37% throughput (~14 → ~8.8 tok/s). Still open as of 2026-12-10; whether it reproduces on v0.35.0 is not stated in what I read. — [issue #37431](https://github.com/vllm-project/vllm/issues/37431)
- Open issue #56824 (2026-09-14): engine startup on DGX Spark (121.7 GiB unified memory, driver 580.173.02, CUDA 13.0, vLLM 0.29.0) "collapses host memory — NV_ERR_NO_MEMORY while MemAvailable reports ~22 GiB" during KV-cache / graph-capture with `--gpu-memory-utilization 0.70`. — [issue #56824](https://github.com/vllm-project/vllm/issues/56824)
- Other open SM121 items (titles only): #59770 NVFP4 decode ~16% slower on DGX Spark since v0.29.0; #59606 `--moe-backend b12x` illegal memory access on SM121; #50707 attention autoselect device-assert for DFlash on SM121; #37754 FlashInfer + MTP crash on SM121. None mention LoRA. — [issue search](https://github.com/vllm-project/vllm/issues?q=in%3Atitle+%22DGX+Spark%22+OR+GB10+OR+sm121)
- A web search for vLLM + DGX Spark + LoRA returned only general LoRA documentation (NVIDIA Dynamo's LoRA pages) and an NVIDIA developer-forum thread "Run VLLM in Spark" that recommends the community Docker setup; the search summary reported no LoRA-specific content in it. I did not open the thread. — [NVIDIA forum thread](https://forums.developer.nvidia.com/t/run-vllm-in-spark/348862), [NVIDIA Dynamo LoRA docs](https://docs.nvidia.com/dynamo/dev/features/lora/README.html)

### Inferences
- LoRA slot buffers are allocated from the same unified pool as weights, KV cache and host memory on GB10, so the startup-time reservation described in the previous section competes directly with the OS; the docs' advice to cap `gpu_memory_utilization` applies with more force when `max_loras` and `max_lora_rank` are high.
- The LoRA kernels are Triton, as are the Mamba ops that crash in #37431. The one confirmed Triton LoRA miscompute in 2026 was GPU-family specific (SM90, #52568). Together these make a parity check against a merged checkpoint on the GB10 itself worthwhile; nothing documents the LoRA kernels as validated on SM121.

### Gaps
- No primary source states that vLLM LoRA has been tested on SM121 / aarch64, and none states that it fails.
- I did not check whether the published `v0.35.0-aarch64` image includes SM121 kernels, nor read the NVIDIA forum thread or the community Docker repository.
- No NVIDIA blog or documentation page on vLLM LoRA on DGX Spark was found; the search was a single query.

## Do SGLang or other servers offer materially better multi-LoRA support for any of these families?

### Takeaway
SGLang has a comparable feature set (S-LoRA/Punica-style batching, dynamic load/unload, LRU or FIFO eviction, pinned adapters, two kernel backends), but its documentation does not say which architectures or layer types are supported and does not mention hybrid or Mamba models, so there is no documented advantage for the hybrid families.

### Cited Findings
- SGLang's LoRA page (fetched 2026-12-10): `--max-loras-per-batch` default 8, counting GPU pool slots "including one for base-model requests"; `--max-loaded-loras` must be ≥ `max-loras-per-batch`; `--lora-eviction-policy` default `lru` (alternative `fifo`); `--lora-backend` options `triton` and `csgmv`; `--max-lora-rank` and `--lora-target-modules` are inferred from `--lora-paths` if unset (`all` is accepted); `--max-lora-chunk-size` default 16 for `csgmv`. — [SGLang LoRA docs](https://docs.sglang.io/docs/advanced_features/lora.md)
- SGLang dynamic `/load_lora_adapter` and `/unload_lora_adapter` are admin endpoints (HTTP 403 without an admin key); dynamically loaded adapters "should match the initial shape or be smaller". At most `max-loras-per-batch - 1` adapters can be pinned. — [SGLang LoRA docs](https://docs.sglang.io/docs/advanced_features/lora.md)
- The page "does not list supported or unsupported base model architectures" and does not mention MoE, Mamba or hybrid models; example target modules are `q_proj`, `k_proj`, `gate_proj`, `up_proj`; embedding-layer LoRA, unified paging and a Cutlass backend are listed as still in development. (Summary of the fetched page by the fetch tool; the page itself is the source.) — [SGLang LoRA docs](https://docs.sglang.io/docs/advanced_features/lora.md)
- vLLM, by contrast, registers hybrid mixer projections as LoRA targets in source and has optional embedding / `lm_head` LoRA. — [vllm/models/qwen3_5/nvidia/model.py @ v0.35.0](https://github.com/vllm-project/vllm/blob/v0.35.0/vllm/models/qwen3_5/nvidia/model.py), [docs/features/lora.md](https://github.com/vllm-project/vllm/blob/v0.35.0/docs/features/lora.md)
- NVIDIA Dynamo exposes its own LoRA management endpoints (`POST /v1/loras`, `DELETE /v1/loras/{lora_name}`) on top of a vLLM worker started with `--enable-lora --max-lora-rank`; it is a wrapper, not a separate LoRA implementation (from a search-result summary; page not opened). — [NVIDIA Dynamo LoRA docs](https://docs.nvidia.com/dynamo/dev/features/lora/README.html)

### Inferences
- For dense Llama/Qwen/Mistral-style 7B-9B models the two servers look roughly equivalent on paper. SGLang's defaults are friendlier for many adapters (8 slots by default, rank and targets inferred from the adapters, explicit eviction policy and pinning), where vLLM defaults to 1 slot at rank 16.
- For the hybrid families, vLLM is the only one of the two with source-level evidence of mixer-layer LoRA support, so switching servers would trade a known quantity for an undocumented one.

### Gaps
- SGLang's source was not inspected, so whether it supports LoRA on Qwen3.5 GDN, Nemotron-H, Granite hybrid or LFM2 is unknown.
- No head-to-head multi-LoRA throughput benchmark between vLLM and SGLang from 2026 was found (not searched in depth; this question was scoped as brief).
- Other servers (TGI, llama.cpp, LoRAX, Triton/TensorRT-LLM) were not researched.
