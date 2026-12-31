# Provenance of the Ornith model family (ornith-ai), with focus on Ornith-1.5-35B-A3B

Research date: 2026-12-18. All reads were public and unauthenticated (Hugging Face API and `resolve/main` for small text files, GitHub API, the publisher's blog pages). No weight files were downloaded; no weight-level comparison was run by me. Status markers: CONFIRMED (I opened the source and it says this), CORRECTED (the source says something different from the assumption in the brief or from another source), UNVERIFIABLE (not disclosed or I could not open a source for it).

Short answer: Ornith is not trained from scratch. The publisher states in its own model cards and blog posts that Ornith-1.0 was built on pretrained Qwen 3.5 (and Gemma 4) weights and that Ornith-1.5 extends Ornith-1.0. The Hugging Face metadata does not declare a base model, and the publisher does not say which exact Qwen checkpoint each size started from. Community weight comparisons say the 35B is a light post-train of Qwen3.6-35B-A3B rather than Qwen3.5-35B-A3B; the publisher has not confirmed or denied that.

## 1. Who is behind ornith-ai, and what do they say about how Ornith 1.0 and 1.5 were trained?

### Takeaway
ornith-ai is the Hugging Face organisation of the "DeepReinforce" team (formerly the `deepreinforce-ai` namespace, domain deep-reinforce.com, now ornith.ai). They state plainly that Ornith-1.0 was "post-trained on top of Gemma 4 and Qwen 3.5" and that Ornith-1.5 extends it with reinforcement-learning self-improvement. Country, legal entity, training data, compute and the exact starting checkpoints are not disclosed.

### Cited Findings
- CONFIRMED. The HF organisation is named "Ornith", type "company", website https://ornith.ai, 10 members, 36 models, plan "team", not verified (`isVerified: false`). Its profile text reads: "We're the DeepReinforce team, fascinated by everything that could lead us toward superintelligence. We recently raised a little bird named Ornith." — [HF org API](https://huggingface.co/api/organizations/ornith-ai/overview), [HF org page](https://huggingface.co/ornith-ai) (profile card).
- CONFIRMED. The old namespace `deepreinforce-ai` now redirects to `ornith-ai` (the API URL for `deepreinforce-ai/Ornith-1.0-35B` resolves to `ornith-ai/Ornith-1.0-35B`), and https://deep-reinforce.com/ redirects to https://ornith.ai/. The Ornith-1.0 cards still carry `deepreinforce-ai/...` in their code samples and `license_link`. — [HF API redirect](https://huggingface.co/api/models/deepreinforce-ai/Ornith-1.0-35B); [Ornith-1.0-35B README](https://huggingface.co/ornith-ai/Ornith-1.0-35B/blob/main/README.md) front matter and Quickstart.
- CONFIRMED. GitHub organisation `ornith-ai` ("Ornith"), created 2025-07-17, blog https://ornith.ai, contact address at ornith.ai, X handle `ornith_`, `location: null`, `company: null`. Its 13 public repositories include `Ornith-1` (2,185 stars, MIT), `CUDA-L1`, `CUDA-L2`, `CRINN`, `IterX-tutorials`. — [GitHub org API](https://api.github.com/orgs/ornith-ai), [repo list](https://api.github.com/orgs/ornith-ai/repos).
- UNVERIFIABLE. Country, legal entity, founders and funding. None of the HF org record, the GitHub org record, the two blog posts or the GitHub README states them. The site index at https://ornith.ai/ is a JavaScript app with no static text. An independent writer reported the same gap: "I couldn't find much information about DeepReinforce themselves. The earliest paper I could find ... was CUDA-L1 ... from June 2025." — [Simon Willison, 29 June 2026](https://simonwillison.net/2026/jun/29/ornith/).
- CONFIRMED. Ornith-1.0 model card, Highlights bullet 1: "Available in 9B-Dense, 31B-Dense, 35B-MoE, and 397B-MoE (post-trained on top of Gemma 4 and Qwen 3.5)". The same sentence is in the 1.0-9B and 1.0-397B cards. — [Ornith-1.0-35B README, line 19](https://huggingface.co/ornith-ai/Ornith-1.0-35B/blob/main/README.md).
- CONFIRMED. Ornith-1.0 launch post (June 2026), first paragraph: "Built on top of pretrained Gemma 4 and Qwen 3.5, it achieves state-of-the-art performance among open-source models of comparable size on coding benchmarks." — [Ornith-1.0 blog](https://ornith.ai/ornith_1_0.html) (also reached via https://deep-reinforce.com/ornith.html).
- CONFIRMED. Ornith-1.5 model card, second paragraph (identical wording in the 9B, 35B-A3B, 122B and 397B cards): "Ornith-1.5 extends Ornith-1.0 (which was developed on top of Qwen3.5 and Gemma4 with additional continued pretraining, mid-training, and post-training) by expanding the self-improvement loop from scaffold and rollout optimization to jointly optimizing task generation, scaffold construction, and solution rollouts." — [Ornith-1.5-35B-A3B README, line 19](https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B/blob/main/README.md).
- CONFIRMED. Ornith-1.5 launch post (Aug. 2026), second paragraph: "Ornith-1.5 spans three model scales: 397B MoE, 35B MoE, and 9B Dense. It extends Ornith-1.0, which was developed on top of Qwen3.5 and Gemma 4 with additional continued pretraining (CPT), mid-training, and post-training." — [Ornith-1.5 blog](https://ornith.ai/ornith_1_5.html).
- CONFIRMED. Training method as described: 1.0 uses RL in which the model writes both the task scaffold and the solution rollout, with a token-level GRPO loss and staleness weighting ("pipeline-RL"), a deterministic monitor and a frozen LLM judge against reward hacking. 1.5 adds self-generated tasks with a task reward (validity x frontier difficulty x novelty, target success rate p* = 0.2) and a harness reward. — [Ornith-1.0 blog](https://ornith.ai/ornith_1_0.html), sections "A Self-improving Strategy for LLM Training", "Addressing Reward Hacking", "Asynchronous RL Training"; [Ornith-1.5 blog](https://ornith.ai/ornith_1_5.html), sections "Task Reward", "Harness and Rollout Rewards".
- CONFIRMED. Both cards say the publisher modified "the Qwen chat template to ensure consistency between training and inference". — [Ornith-1.5-35B-A3B README](https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B/blob/main/README.md), benchmark footnote for Terminal-Bench 2.1.
- UNVERIFIABLE (not disclosed). Training data sources and sizes, token counts, compute, whether any teacher model or distillation was used, and which exact checkpoint (Qwen3.5 instruct, Qwen3.5 Base, or Qwen3.6) each size started from. Neither blog post, no card and not the GitHub README states these. A user asked for exactly this ("number of tokens and datasets used ... gpu spec and how long trained") and got no maintainer reply. — [Ornith-1.0-35B discussion 17](https://huggingface.co/ornith-ai/Ornith-1.0-35B/discussions/17).
- CONFIRMED. There is no paper or technical report. The citation entries point to the blog posts only (`url = https://ornith.ai/ornith_1_5.html`, author "Ornith Team"; the 1.0 card cites "DeepReinforce Team"). The GitHub repository `ornith-ai/Ornith-1` holds only README, LICENSE, images and badges; no training code. — [Ornith-1.5-35B-A3B README, Citation](https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B/blob/main/README.md); [GitHub tree](https://api.github.com/repos/ornith-ai/Ornith-1/git/trees/HEAD?recursive=1).

### Inferences
- By the publisher's own account Ornith is a continuation of third-party pretrained weights (continued pretraining, mid-training, RL post-training), not a from-scratch model that only reuses Qwen code.
- "Qwen3.5 and Gemma4" is a family-level statement. The Gemma 4 part most plausibly refers to the announced "31B-Dense" variant, which is not published in the org (see section 5); every published Ornith checkpoint I inspected uses a Qwen architecture.

### Gaps
- Country and legal entity of DeepReinforce/Ornith: not found in any primary source opened.
- No maintainer reply appears in any of the roughly 25 discussion threads I read; every comment came from an account with `isOrgMember: false`.

## 2. Is a base model stated in the card, a report, GitHub or the launch post? Does the Hugging Face model tree list one?

### Takeaway
The prose of the cards and blog posts names Qwen 3.5 (and Gemma 4) as the foundation, but the machine-readable metadata declares no base model, so the Hugging Face model tree shows none. The exact starting checkpoint is not named anywhere by the publisher.

### Cited Findings
- CONFIRMED. `cardData` for `ornith-ai/Ornith-1.5-35B-A3B` contains only `library_name: transformers`, `license: mit`, `license_link`, `pipeline_tag: text-generation`. There is no `base_model` field and no `base_model:*` tag; tags are `transformers, safetensors, qwen3_5_moe, image-text-to-text, text-generation, conversational, license:mit, eval-results, endpoints_compatible, region:us`. The same holds for Ornith-1.0-35B, 1.0-9B, 1.0-397B, 1.5-9B, 1.5-122B, 1.5-397B and the 1.5-35B-A3B GGUF repo. — [HF API, Ornith-1.5-35B-A3B](https://huggingface.co/api/models/ornith-ai/Ornith-1.5-35B-A3B), fields `cardData`, `tags`.
- CONFIRMED (contrast). Official `Qwen/Qwen3.5-35B-A3B` does declare its lineage: `base_model: Qwen/Qwen3.5-35B-A3B-Base`, tag `base_model:finetune:Qwen/Qwen3.5-35B-A3B-Base`. — [HF API, Qwen3.5-35B-A3B](https://huggingface.co/api/models/Qwen/Qwen3.5-35B-A3B).
- CONFIRMED. A query for models by author `ornith-ai` filtered on `base_model:Qwen/Qwen3.5-35B-A3B` returns an empty list. — [HF API query](https://huggingface.co/api/models?filter=base_model:Qwen/Qwen3.5-35B-A3B&author=ornith-ai).
- CONFIRMED. A Hugging Face staff-style pull request "add base_model metadata" on the GGUF repo (so the quant links to `ornith-ai/Ornith-1.5-35B-A3B`) has been open and unmerged since 2026-08-19. — [GGUF repo discussion 3](https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B-GGUF/discussions/3).
- CONFIRMED. A user thread titled "base model?" on the 1.5 repo (2026-08-22) has no maintainer answer. The only reply is from another user: "the base model is just qwen 3.6 35b". — [Ornith-1.5-35B-A3B discussion 19](https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B/discussions/19).
- CONFIRMED. The GitHub README (`ornith-ai/Ornith-1`) contains no mention of Qwen or Gemma as a base outside benchmark tables and serving flags; its only provenance-relevant line is "Both generations are MIT licensed, globally accessible, and free from regional limitations." — [GitHub README, line 21](https://github.com/ornith-ai/Ornith-1/blob/HEAD/README.md).

### Inferences
- Provenance is disclosed in prose at family level and undisclosed at checkpoint level. Anyone relying on the HF model tree or on `base_model` filters would wrongly see Ornith as a root model.

### Gaps
- Which of `Qwen3.5-35B-A3B`, `Qwen3.5-35B-A3B-Base` or `Qwen3.6-35B-A3B` the 35B started from is not stated by the publisher.

## 3. Field-by-field comparison of Ornith-1.5-35B-A3B with the closest official Qwen models

### Takeaway
An official `Qwen/Qwen3.5-35B-A3B` exists and Ornith-1.5-35B-A3B matches it in every architectural field, in total parameter count to the last parameter, in tensor names, and in byte-identical tokenizer files. It matches `Qwen/Qwen3.6-35B-A3B` equally well on architecture (Qwen3.6-35B-A3B itself uses `model_type: qwen3_5_moe`), so the config cannot tell which of the two was the starting point. The only differences are bookkeeping fields and the chat template.

### Cited Findings
All from files fetched on 2026-12-18: `config.json`, `tokenizer_config.json`, `chat_template.jinja`, `model.safetensors.index.json` of each repo, plus file hashes from `https://huggingface.co/api/models/<id>?blobs=true` (LFS sha256, or git blob id for small files).

Architecture (`config.json`), Ornith-1.5-35B-A3B vs Qwen3.5-35B-A3B vs Qwen3.6-35B-A3B — CONFIRMED identical in all three:

| Field | Value in all three |
|---|---|
| `model_type` / `architectures` | `qwen3_5_moe` / `Qwen3_5MoeForConditionalGeneration` |
| `text_config.hidden_size` | 2048 |
| `text_config.num_hidden_layers` | 40 |
| `text_config.num_attention_heads` / `num_key_value_heads` / `head_dim` | 16 / 2 / 256 |
| `text_config.num_experts` / `num_experts_per_tok` | 256 / 8 |
| `text_config.moe_intermediate_size` / `shared_expert_intermediate_size` | 512 / 512 |
| `text_config.layer_types`, `full_attention_interval` | 3 linear-attention then 1 full-attention, interval 4 |
| `text_config.linear_*` (key/value heads and dims, conv kernel) | 16 / 32 heads, 128 dims, kernel 4 |
| `text_config.vocab_size` | 248320 |
| `text_config.max_position_embeddings` | 262144 |
| `text_config.rope_parameters` | theta 10,000,000; mrope sections [11, 11, 10]; partial rotary 0.25 |
| `text_config.mtp_num_hidden_layers` | 1 |
| `vision_config` (depth, hidden, heads, patch, out_hidden) | 27, 1152, 16, 16, 2048 |
| token ids (`image_token_id`, `video_token_id`, vision start/end) | 248056, 248057, 248053, 248054 |

- CONFIRMED. Of 70 flattened config fields in Ornith-1.5-35B-A3B, 55 are identical to Qwen3.5-35B-A3B and 59 to Qwen3.6-35B-A3B. Every difference is non-architectural: `transformers_version` ("5.8.1" vs "4.57.0.dev0" / "4.57.1"); `text_config.router_aux_loss_coef` 0.0 vs 0.001; `text_config.use_cache` false vs true; `vision_config.model_type` "qwen3_5_moe_vision" vs "qwen3_5_moe"; and fields that Ornith writes out explicitly but Qwen leaves absent (`dtype`, top-level `hidden_size`, `eos_token_id` 248046, `pad_token_id` 248044, `bos_token_id`, `tie_word_embeddings`, `output_router_logits`, `partial_rotary_factor`). Qwen3.5 has an empty `mlp_only_layers` that Ornith lacks. — [Ornith config.json](https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B/blob/main/config.json); [Qwen3.5-35B-A3B config.json](https://huggingface.co/Qwen/Qwen3.5-35B-A3B/blob/main/config.json); [Qwen3.6-35B-A3B config.json](https://huggingface.co/Qwen/Qwen3.6-35B-A3B/blob/main/config.json).
- CONFIRMED. Ornith-1.5-35B-A3B and Ornith-1.0-35B configs are identical in all 70 shared fields; 1.0 has one extra top-level `use_cache: false`. — [Ornith-1.0-35B config.json](https://huggingface.co/ornith-ai/Ornith-1.0-35B/blob/main/config.json).
- CONFIRMED. Parameter counts (HF API `safetensors.parameters`): Ornith-1.5-35B-A3B 35,951,822,704 (BF16). Qwen3.5-35B-A3B 35,951,817,904 BF16 + 4,800 F32 = 35,951,822,704. Qwen3.6-35B-A3B 35,951,822,704. Exact equality with both. The brief's "about 36B parameters" is CONFIRMED. — [Ornith API](https://huggingface.co/api/models/ornith-ai/Ornith-1.5-35B-A3B); [Qwen3.5 API](https://huggingface.co/api/models/Qwen/Qwen3.5-35B-A3B); [Qwen3.6 API](https://huggingface.co/api/models/Qwen/Qwen3.6-35B-A3B).
- CONFIRMED. Ornith-1.0-35B has 35,107,181,936 parameters, 844,640,768 fewer than 1.5. (The API's `safetensors.total` for this repo reads 664,944, which is inconsistent with its own `parameters` field; I use `parameters`.) — [Ornith-1.0-35B API](https://huggingface.co/api/models/ornith-ai/Ornith-1.0-35B).
- CONFIRMED. Tensor names: the weight map of Ornith-1.5-35B-A3B has 1,811 tensor names (785 `mtp.*`, 333 visual) and the set is exactly equal to that of Qwen3.5-35B-A3B. Qwen3.6-35B-A3B has 1,045 names; the entire difference is the MTP head layout (Qwen3.6 stores fused `mtp.layers.0.mlp.experts.gate_up_proj` / `down_proj`; Ornith 1.5 and Qwen3.5 store per-expert `mtp.layers.0.mlp.experts.N.*`). — `model.safetensors.index.json` of [Ornith](https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B/blob/main/model.safetensors.index.json), [Qwen3.5](https://huggingface.co/Qwen/Qwen3.5-35B-A3B/blob/main/model.safetensors.index.json), [Qwen3.6](https://huggingface.co/Qwen/Qwen3.6-35B-A3B/blob/main/model.safetensors.index.json).
- CONFIRMED. Tokenizer files byte-identical (same hash and size) between Ornith-1.5-35B-A3B and both Qwen3.5-35B-A3B and Qwen3.6-35B-A3B: `tokenizer.json` (12,807,982 bytes), `vocab.json` (6,722,759), `merges.txt` (3,353,259), `preprocessor_config.json` (390), `video_preprocessor_config.json` (385). — HF API `?blobs=true` for the three repos, `siblings[].lfs.sha256` / `blobId`.
- CONFIRMED. `generation_config.json` and `configuration.json` of Ornith-1.5-35B-A3B are hash-identical to those of Qwen3.6-35B-A3B and not to Qwen3.5-35B-A3B's (Qwen3.5 has a different `generation_config.json` and no `configuration.json`). — same API source.
- CONFIRMED. `tokenizer_config.json`: Ornith-1.5-35B-A3B differs from Qwen3.5-35B-A3B in exactly one key, the embedded `chat_template`. All other keys are equal, including `tokenizer_class` (`Qwen2Tokenizer`), `added_tokens_decoder` (33 special tokens starting at id 248044 `<|endoftext|>`, 248045 `<|im_start|>`, 248046 `<|im_end|>`, through 248076 `<|audio_pad|>`), `additional_special_tokens`, `eos_token` `<|im_end|>`, `pad_token` `<|endoftext|>`, `model_max_length` 262144. — [Ornith tokenizer_config.json](https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B/blob/main/tokenizer_config.json); [Qwen3.5 tokenizer_config.json](https://huggingface.co/Qwen/Qwen3.5-35B-A3B/blob/main/tokenizer_config.json).
- CONFIRMED. Chat template: Ornith 1.0 and 1.5 ship the same `chat_template.jinja` (sha256 `182e77dd...`, 7,536 bytes). Against Qwen3.5's template (7,756 bytes) it differs in two places: Ornith always re-emits the `<think>...</think>` block for past assistant turns (Qwen3.5 only does so after the last user query), and the tool-argument serialisation test is rewritten. Against Qwen3.6's template the difference is the same reasoning-history change plus Qwen3.6's `preserve_thinking` option and `generation` markers. — [Ornith chat_template.jinja](https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B/blob/main/chat_template.jinja); [Qwen3.5 chat_template.jinja](https://huggingface.co/Qwen/Qwen3.5-35B-A3B/blob/main/chat_template.jinja); [Qwen3.6 chat_template.jinja](https://huggingface.co/Qwen/Qwen3.6-35B-A3B/blob/main/chat_template.jinja).
- CONFIRMED. Weight shards are not byte-identical to any Qwen repo (different shard counts and sizes: Ornith 16 shards, Qwen3.5 14, Qwen3.6 26), so there is no trivial re-upload of Qwen files. — HF API `?blobs=true`.
- CONFIRMED. The Ornith card's own serving recipes use Qwen parsers: `--tool-call-parser qwen3_xml`, `--reasoning-parser qwen3` (vLLM), `qwen3_coder` (SGLang). — [Ornith-1.5-35B-A3B README, Quickstart](https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B/blob/main/README.md).

### Inferences
- Identical shapes, identical parameter count, identical tensor names and a byte-identical 248,320-entry tokenizer are what a continuation of Qwen weights looks like, and they agree with the publisher's own statement. On their own they would also fit a from-scratch model in the same architecture, but the publisher rules that reading out.
- The packaging evidence points in two directions for the exact parent: the per-expert MTP tensor layout matches Qwen3.5-35B-A3B, while `generation_config.json` and `configuration.json` are byte-identical to Qwen3.6-35B-A3B's. Neither is decisive; both are consistent with Qwen3.6-35B-A3B itself being a later post-train in the Qwen3.5 architecture.
- The 844,640,768-parameter gap between Ornith-1.0-35B and 1.5 corresponds to the MTP head that 1.0 omitted (users report 0 `mtp.*` tensors in 1.0; see section 4).

### Gaps
- I did not compare weight values. Everything above is metadata, file hashes and text files.

## 4. Independent evidence on whether the weights derive from Qwen's

### Takeaway
Several independent community members who did compare weights report that the Ornith 35B checkpoints are very close to `Qwen/Qwen3.6-35B-A3B` (cosine similarity at or above about 0.998, vision tower bit-identical) and that Qwen3.6's speculative-decoding head works on Ornith. That contradicts the publisher's "Qwen3.5" wording for this size. None of these checks was reproduced by me and the publisher has not commented.

### Cited Findings
- CONFIRMED (that the claim is made; the measurement itself is unverified by me). A third-party repackager states Ornith-1.0-35B "is a light post-train of Qwen3.6-35B-A3B", reporting "cosine similarity >= 0.998 on every sampled tensor" and "final norm bit-identical" between Ornith-1.0-35B and Qwen3.6-35B-A3B, and that Ornith-1.0-35B ships 0 `mtp.*` tensors out of 31,666. — [crucible-labs/Ornith-1.0-35B-MTP README](https://huggingface.co/crucible-labs/Ornith-1.0-35B-MTP/blob/main/README.md), sections on verification and drift.
- CONFIRMED (claim made; unverified by me). Another third party states Ornith-1.5-35B-A3B and a second model are "both post-trains of Qwen/Qwen3.6-35B-A3B", that "Ornith's language tower is only ~0.2-1% away from Qwen3.6 (measured cosine per tensor group)" and that the vision tower is "bit-identical between Ornith and Qwen3.6". — [EryriLabs/Ornith-1.5-35B-A3B-BigBang-MTP README](https://huggingface.co/EryriLabs/Ornith-1.5-35B-A3B-BigBang-MTP/blob/main/README.md), "The MTP finding" and "Merge recipe"; same author in [Ornith-1.5-35B-A3B discussion 10](https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B/discussions/10).
- CONFIRMED. Functional evidence from several users: grafting Qwen3.6-35B-A3B's MTP head onto Ornith gives 50 to 75 percent draft acceptance (70.3 percent at n=2 on 1.0; 55 to 75 percent on 1.5; 50.19 percent on code in a separate measurement), which only works if hidden states are close to Qwen3.6's. — [Ornith-1.0-35B discussion 2](https://huggingface.co/ornith-ai/Ornith-1.0-35B/discussions/2); [Ornith-1.5-35B-A3B discussion 10](https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B/discussions/10).
- CONFIRMED. A user reports that the Qwen 3.6 vision projector works with Ornith-1.0-35B in llama.cpp and the Qwen 3.5 one does not: "I see that the description is Qwen 3.5 but i guess it really is Qwen 3.6, since the mmproj from that works with Ornith and not the 3.5 one?" The thread was closed without a reply. On 1.5, another user confirms vision works with the Qwen3.6 mmproj. — [Ornith-1.0-35B discussion 21](https://huggingface.co/ornith-ai/Ornith-1.0-35B/discussions/21); [Ornith-1.5-35B-A3B discussion 7](https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B/discussions/7).
- CONFIRMED. A user computed a weight difference between Ornith-1.0-35B and another Qwen 35B-A3B derivative and extracted it as a rank-32 LoRA via SVD, which presupposes a shared parent and matching tensor shapes. — [Ornith-1.0-35B discussion 28](https://huggingface.co/ornith-ai/Ornith-1.0-35B/discussions/28); [hotdogs/Qwen35b-agent-R2O3 README](https://huggingface.co/hotdogs/Qwen35b-agent-R2O3/blob/main/README.md).
- CONFIRMED (disputed finding). The MTP head shipped with Ornith-1.5-35B-A3B at launch was reported as untrained random initialisation (std 0.0200, about 13 percent acceptance). A later commenter disputed the statistics and attributed low acceptance to a norm-conversion issue. The publisher re-uploaded `model-00016-of-00016.safetensors` on 2026-08-23 with no announcement. — [Ornith-1.5-35B-A3B discussion 10](https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B/discussions/10); [discussion 25](https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B/discussions/25); [commit history](https://huggingface.co/api/models/ornith-ai/Ornith-1.5-35B-A3B/commits/main).
- CONFIRMED. A user reports the 1.5 GGUF model identifying itself as "Claude, an AI assistant made by Anthropic" and calls it "a post-training/distillation artifact". This is one user's observation and speculation; the publisher states nothing about distillation. — [Ornith-1.5-35B-A3B-GGUF discussion 18](https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B-GGUF/discussions/18).
- CONFIRMED. Independent coverage repeats the publisher's lineage statement rather than testing it: Simon Willison quotes "Built on top of pretrained Gemma 4 and Qwen 3.5" and notes both bases are Apache 2.0; TestingCatalog says "Each variant is trained on top of pretrained Gemma 4 and Qwen 3.5 foundations" (that article is tagged "Sponsored"). — [Simon Willison](https://simonwillison.net/2026/jun/29/ornith/); [TestingCatalog](https://www.testingcatalog.com/deepreinforce-releases-ornith-1-0-open-source-coding-models/).
- UNVERIFIABLE. A search result attributed to Sebastian Raschka's architecture gallery says Ornith-1.5-35B-A3B "matches Qwen3.6 35B-A3B's 40-layer decoder geometry"; the page returned HTTP 406 to my fetch, so I did not read it. — [gallery page](https://sebastianraschka.com/llm-architecture-gallery/models/ornith-1-5-35b-a3b/).
- UNVERIFIABLE. A search snippet says a third-party MLX conversion card claims Ornith-1.0 "was fine-tuned directly from Qwen3.5-35B-A3B, not Qwen3.6". I did not open that card; it conflicts with the measured claims above. — [programmer-666/Ornith-1.0-35B-MLX-oQ7](https://huggingface.co/programmer-666/Ornith-1.0-35B-MLX-oQ7).

### Inferences
- That Ornith's weights derive from Alibaba Qwen weights is supported both by the publisher and by independent weight-level reports. I found no source arguing the opposite.
- For the 35B size specifically, the community evidence favours Qwen3.6-35B-A3B as the immediate parent. Qwen3.6-35B-A3B was released on 2026-04-15, two months before Ornith-1.0 (2026-06-21), so this is chronologically possible ([Qwen3.6-35B-A3B API](https://huggingface.co/api/models/Qwen/Qwen3.6-35B-A3B), `createdAt`). If true, the publisher's "Qwen 3.5" wording is loose for this size (Qwen3.6-35B-A3B uses the `qwen3_5_moe` architecture), or the 35B was started from a different Qwen checkpoint than the other sizes.
- The publisher benchmarks Ornith against Qwen3.6-35B-A3B as a "similar-sized peer" without saying whether it is the parent.

### Gaps
- No peer-reviewed or systematic fingerprinting study was found. All weight-level evidence is from model cards and discussion posts by individual users, with small samples of tensors in at least one case.
- No weight-level evidence was found for the 9B, 122B or 397B sizes.

## 5. Other Ornith sizes and whether they mirror official Qwen 3.5 sizes

### Takeaway
Every published Ornith 1.5 size has an official Qwen 3.5 counterpart with exactly the same total parameter count and a config that differs only in bookkeeping fields: 9B, 35B-A3B, 122B(-A10B) and 397B(-A17B). There is no Qwen3.6 release at 9B, 122B or 397B, so those three can only correspond to Qwen 3.5.

### Cited Findings
- CONFIRMED. The org lists 36 model repos. Base checkpoints: Ornith-1.0-9B, 1.0-35B, 1.0-397B (created 2026-06-21 to 06-23); Ornith-1.5-9B, 1.5-35B-A3B, 1.5-397B (2026-08-18); Ornith-1.5-122B (2026-10-16). The rest are GGUF, FP8, NVFP4, MLX and DFlash variants. — [HF API, author=ornith-ai](https://huggingface.co/api/models?author=ornith-ai&limit=100).
- CORRECTED. The brief lists 1.5 sizes as 9B, 122B, 397B alongside 35B. The 1.5 launch post names only three scales ("397B MoE, 35B MoE, and 9B Dense"); the 122B was added about two months later. — [Ornith-1.5 blog](https://ornith.ai/ornith_1_5.html), paragraph 2; HF `createdAt` for [Ornith-1.5-122B](https://huggingface.co/api/models/ornith-ai/Ornith-1.5-122B).
- CONFIRMED. Parameter totals match exactly:

| Ornith 1.5 | Parameters | Official Qwen 3.5 | Parameters (BF16 + F32) |
|---|---|---|---|
| Ornith-1.5-9B | 9,653,104,368 | Qwen3.5-9B | 9,653,100,528 + 3,840 = 9,653,104,368 |
| Ornith-1.5-35B-A3B | 35,951,822,704 | Qwen3.5-35B-A3B | 35,951,817,904 + 4,800 = 35,951,822,704 |
| Ornith-1.5-122B | 125,086,497,008 | Qwen3.5-122B-A10B | 125,086,490,096 + 6,912 = 125,086,497,008 |
| Ornith-1.5-397B | 403,397,928,944 | Qwen3.5-397B-A17B | 403,397,920,304 + 8,640 = 403,397,928,944 |

  — HF API `safetensors.parameters` for each repo, e.g. [Ornith-1.5-9B](https://huggingface.co/api/models/ornith-ai/Ornith-1.5-9B), [Qwen3.5-9B](https://huggingface.co/api/models/Qwen/Qwen3.5-9B), [Ornith-1.5-122B](https://huggingface.co/api/models/ornith-ai/Ornith-1.5-122B), [Qwen3.5-122B-A10B](https://huggingface.co/api/models/Qwen/Qwen3.5-122B-A10B), [Ornith-1.5-397B](https://huggingface.co/api/models/ornith-ai/Ornith-1.5-397B), [Qwen3.5-397B-A17B](https://huggingface.co/api/models/Qwen/Qwen3.5-397B-A17B).
- CONFIRMED. Config diffs against the Qwen 3.5 counterpart are bookkeeping only: 9B, 53 identical fields, differences are `transformers_version`, `use_cache`, `vision_config.model_type` and explicitly written defaults; 122B, 58 identical fields; 397B, 58 identical fields. The Ornith 1.0 sizes have fewer parameters (1.0-9B 9,409,813,744; 1.0-397B 396,802,360,816), the same pattern as the 35B (no MTP head). — `config.json` of each repo, e.g. [Ornith-1.5-9B config](https://huggingface.co/ornith-ai/Ornith-1.5-9B/blob/main/config.json) vs [Qwen3.5-9B config](https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/config.json).
- CONFIRMED. Official Qwen 3.5 sizes on Hugging Face: 0.8B, 2B, 4B, 9B, 27B, 35B-A3B, 122B-A10B, 397B-A17B (plus Base, FP8 and GPTQ variants). Official Qwen3.6 open-weight releases: only 35B-A3B and 27B. Ornith has no 0.8B, 2B, 4B or 27B counterpart. — [HF API, Qwen3.5 search](https://huggingface.co/api/models?author=Qwen&search=Qwen3.5&limit=100); [Qwen3.6 search](https://huggingface.co/api/models?author=Qwen&search=Qwen3.6&limit=50).
- CONFIRMED. The "31B-Dense" variant announced for Ornith 1.0 (the Gemma 4 sized one) is not in the org's model list. Users asked where it is and got no maintainer answer. — [Ornith-1.0-35B discussion 1](https://huggingface.co/ornith-ai/Ornith-1.0-35B/discussions/1); [HF API, author=ornith-ai](https://huggingface.co/api/models?author=ornith-ai&limit=100).

### Inferences
- The published Ornith line-up is a subset of the Qwen 3.5 line-up with exact parameter-count matches, which is consistent with each size being initialised from the corresponding Qwen checkpoint.
- No published Ornith checkpoint is Gemma-based, so the "Gemma 4" half of the lineage statement does not apply to any model one can download from the org today.

### Gaps
- Whether the 31B Gemma-based model was withdrawn or never released is not stated.

## 6. Licence and usage terms

### Takeaway
The cards declare MIT, but none of the Ornith Hugging Face repositories I checked contains a LICENSE file and the `license_link` in the card is dead. The only licence text is the standard MIT licence in the GitHub repository, copyright "deepreinforce.ai". No Apache 2.0 notice or attribution file for Qwen is shipped with the weights. No gating, acceptable-use policy or regional restriction is stated.

### Cited Findings
- CONFIRMED. Card metadata: `license: mit`, `license_link: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B/blob/main/LICENSE`; HF tag `license:mit`; `gated: false`. — [HF API](https://huggingface.co/api/models/ornith-ai/Ornith-1.5-35B-A3B), fields `cardData`, `gated`.
- CORRECTED. The brief asks to read the licence text in the repository; there is none. `resolve/main/LICENSE` returns 404 for Ornith-1.5-35B-A3B, 1.5-9B, 1.5-122B, 1.5-397B, 1.0-35B, 1.0-9B, 1.0-397B and the 1.5-35B-A3B GGUF repo, and LICENSE is absent from the file listings. The Ornith-1.0 cards' `license_link` points at the old `deepreinforce-ai` namespace. — [file list via HF API](https://huggingface.co/api/models/ornith-ai/Ornith-1.5-35B-A3B) (`siblings`); [dead link](https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B/blob/main/LICENSE).
- CONFIRMED. The GitHub repository `ornith-ai/Ornith-1` has a LICENSE file, read in full (1,073 bytes): the unmodified MIT License, "Copyright (c) 2026 deepreinforce.ai", with the usual grant to "use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies", the condition that the copyright and permission notice be included in all copies or substantial portions, and the "AS IS" warranty disclaimer. No additional terms. — [GitHub LICENSE](https://github.com/ornith-ai/Ornith-1/blob/HEAD/LICENSE).
- CONFIRMED. Publisher's summary of terms: "MIT licensed, globally accessible, and free from regional limitations." — [Ornith-1.0-35B README, Highlights](https://huggingface.co/ornith-ai/Ornith-1.0-35B/blob/main/README.md); [GitHub README, line 21](https://github.com/ornith-ai/Ornith-1/blob/HEAD/README.md).
- CONFIRMED. The Qwen parents are Apache 2.0: `Qwen/Qwen3.5-35B-A3B` and `Qwen/Qwen3.6-35B-A3B` both declare `license: apache-2.0` and ship the full Apache License 2.0 text as LICENSE. — [Qwen3.5-35B-A3B LICENSE](https://huggingface.co/Qwen/Qwen3.5-35B-A3B/blob/main/LICENSE); [Qwen3.6-35B-A3B LICENSE](https://huggingface.co/Qwen/Qwen3.6-35B-A3B/blob/main/LICENSE).
- CONFIRMED. Third parties have noticed the missing file: "Ornith-1.0-35B declares MIT in its model card metadata. Its repository does not currently ship a LICENSE file, so there is no upstream copyright notice to reproduce here". A separate open thread reports a missing licence declaration on the MLX-4bit repo. — [crucible-labs/Ornith-1.0-35B-MTP README](https://huggingface.co/crucible-labs/Ornith-1.0-35B-MTP/blob/main/README.md), licence section; [Ornith-1.5-35B-A3B discussion 36](https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B/discussions/36) (title only read from the thread list).
- CONFIRMED. One independent writer's view on compatibility: "As far as I can tell the licenses of those underlying models is compatible with being used in this way - Gemma 4 is Apache 2.0 licensed ... and Qwen 3.5 is Apache 2.0 licensed as well." — [Simon Willison](https://simonwillison.net/2026/jun/29/ornith/).

### Inferences
- Practical terms for a user are MIT as declared, with no gating or use restrictions stated. The declaration rests on card metadata and a GitHub licence file, not on a licence file distributed with the weights.
- Since the weights are, by the publisher's account, derived from Apache 2.0 Qwen weights, Apache 2.0 section 4 (keep a copy of the licence and existing notices when redistributing derivative works) would normally apply to the Qwen-derived portion. The Ornith repos carry no Apache licence copy or Qwen attribution file. This is my reading of the licence texts, not a legal opinion, and no source opened makes a formal claim of non-compliance.

### Gaps
- No publisher statement on how the MIT relicensing relates to the Apache 2.0 terms of the parent weights.
- No terms of service or acceptable-use document was found on ornith.ai (the site index is a script-rendered page I could not read as static text).
