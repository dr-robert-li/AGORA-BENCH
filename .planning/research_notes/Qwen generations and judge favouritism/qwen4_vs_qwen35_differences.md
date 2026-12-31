# Qwen4 versus Qwen3.5: documented differences (state of the world 2026-12-18)

Status marks: **CONFIRMED** = read in the primary source named. **CORRECTED** = the primary source differs from a common claim. **UNVERIFIABLE** = no primary source found. **OWN MEASUREMENT** = computed here from the published files, not a published claim.

How each source was read (applies to every locator below):

- Hugging Face files (`config.json`, `README.md`, tokenizer files, `model.safetensors.index.json`, safetensors byte ranges) and the GitHub README were downloaded raw with curl on 2026-12-18 and read directly.
- arXiv 2608.30320 (the Qwen architecture report) was downloaded as PDF and converted to text. Read directly: abstract, section 1, the training-details part of 2.1.2, parts of 3.2 and 3.3, sections 4 and 5, Table 11. The rest was keyword-scanned (distill, teacher, scratch, initialis, corpus, cutoff, synthetic, tokeniz, Qwen3.5), not read line by line.
- qwen.ai blog pages are rendered by JavaScript and returned only a heading. The Qwen3.5 launch post was read through its Alibaba Cloud republication, and the Qwen4-Max launch through the Alibaba press release. Both were read through a page-extraction tool, so quotes from them are as that tool returned them, not checked against raw HTML.
- Independent papers: 2609.17857 and 2606.07810 were downloaded and read in part (abstract, introduction, the lineage appendix). 2506.07962 and 2502.04313 were read at abstract level only.

## 1. Which open-weight Qwen4 and Qwen3.5 models exist

### Takeaway
Exactly one open-weight Qwen4 model exists: Qwen4-35B-A3B (MoE, Apache 2.0, repo created 2026-12-03, announced 2026-12-04), plus its FP8 copy. There is no Qwen4 model in the 7B to 9B range; the nearest small Qwen models are Qwen3.5-9B and Qwen3.5-4B. Between Qwen3.5 and Qwen4 sit Qwen3.6, Qwen3.7 (hosted only), Qwen3.8 and the Qwen3.8-Flash-Next architecture preview.

### Cited Findings
- CONFIRMED. The Qwen organisation lists two Qwen4 repositories: `Qwen/Qwen4-35B-A3B` and `Qwen/Qwen4-35B-A3B-FP8`, both created 2026-12-03. No base (pre-trained only) Qwen4 repository exists. — [HF API, author=Qwen search=Qwen4](https://huggingface.co/api/models?author=Qwen&search=Qwen4)
- CONFIRMED. Qwen4-35B-A3B licence is `apache-2.0`; no `base_model` field; tag `qwen4_moe`; safetensors total 56,823,261,843 parameters. The card explains the total: "35B with 3B activated, plus 20B n-gram embedding and 2B MTP". — [HF API record](https://huggingface.co/api/models/Qwen/Qwen4-35B-A3B); [model card, Model Overview](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- CONFIRMED. Announcement date: "2026-12-04: Qwen4-35B-A3B is now available on Hugging Face Hub and ModelScope." — [QwenLM/Qwen4 README, News](https://github.com/QwenLM/Qwen4)
- CONFIRMED. The card was updated 2026-12-07: the MTP module was replaced, "the main model weights remain unchanged". — [model card, top note](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- CONFIRMED. More Qwen4 open models are promised but not named or sized: "the Qwen4 open model series is now on its way". — [model card, introduction](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- CONFIRMED (via extraction tool). Qwen4-Max was announced 2026-11-16, is an MoE with "2.4 trillion total parameters" and "71 billion per token" activated, and the release says "Open-weight, smaller-scale models from the Qwen4 series will soon be released". Qwen4-Max weights are not on the Qwen Hugging Face organisation. — [Alibaba Cloud press room](https://www.alibabacloud.com/press-room/alibaba-unveils-qwen4-max); [HF API listing](https://huggingface.co/api/models?author=Qwen&search=Qwen4)
- CONFIRMED. Qwen3.5 post-trained repositories and creation dates: 397B-A17B (2026-02-16), 122B-A10B, 35B-A3B and 27B (2026-02-24), 9B and 4B (2026-02-27), 2B and 0.8B (2026-02-28). Base (pre-trained only) repositories exist for 35B-A3B, 9B, 4B, 2B and 0.8B. The `-A` names are MoE; 27B, 9B, 4B, 2B, 0.8B are dense. — [HF API, author=Qwen search=Qwen3.5](https://huggingface.co/api/models?author=Qwen&search=Qwen3.5)
- CONFIRMED. Qwen3.5-35B-A3B: `apache-2.0`, `base_model: Qwen/Qwen3.5-35B-A3B-Base`, `new_version: Qwen/Qwen3.6-35B-A3B`, 35,951,822,704 parameters. Qwen3.5-9B: `apache-2.0`, `base_model: Qwen/Qwen3.5-9B-Base`, 9,653,104,368 parameters, dense (`Qwen3_5ForConditionalGeneration`). — [Qwen3.5-35B-A3B API record](https://huggingface.co/api/models/Qwen/Qwen3.5-35B-A3B); [Qwen3.5-9B API record](https://huggingface.co/api/models/Qwen/Qwen3.5-9B)
- CONFIRMED. Intermediate open releases: Qwen3.6-35B-A3B (2026-04-15) and Qwen3.6-27B (2026-04-21); Qwen3.8-27B (2026-08-05, Apache 2.0); Qwen3.8-2.4T-A95B (2026-08-08); Qwen3.8-Flash-Next (2026-08-24, 125B-A6B plus 51B n-gram, licence `qwen-community-1.0`, not Apache). No Qwen3.7 repository exists on the organisation. — [HF API, Qwen org sorted by creation](https://huggingface.co/api/models?author=Qwen&sort=createdAt&direction=-1&limit=1000); [Qwen3.8-Flash-Next card front matter and LICENSE](https://huggingface.co/Qwen/Qwen3.8-Flash-Next)

### Inferences
- The only like-for-like pair across the two generations is Qwen4-35B-A3B against Qwen3.5-35B-A3B (and Qwen3.6-35B-A3B). A 7B to 9B comparison is cross-size as well as cross-generation: Qwen3.5-9B against Qwen4-35B-A3B.
- Qwen4 is five named releases after Qwen3.5 (3.6, 3.7, 3.8, 3.8-Flash-Next, 4), about nine and a half months apart.

### Gaps
- Licences were read for 35B-A3B, 9B, 3.6-35B-A3B, 3.8-27B, 3.8-Flash-Next and Qwen4-35B-A3B only. The other Qwen3.5 sizes and Qwen3.8-2.4T-A95B were not checked individually.
- `createdAt` is the repository creation time, which can precede the public announcement by a day or more.
- Sizes and dates of further Qwen4 open models: not published.

## 2. Architecture: what Alibaba states, and the config.json comparison

### Takeaway
Qwen4 is declared a new architecture generation, previewed in Qwen3.8-Flash-Next, but it keeps the Qwen3.5 skeleton. At 35B-A3B the two configs share every core dimension (hidden 2048, 40 layers, 3:1 linear-to-attention layout, 256 experts with 8 routed plus 1 shared, same vision tower, same 248,320 vocabulary). Qwen4 adds four things: sparse attention with an indexer in place of gated full attention, a four-branch gated residual, a 10-million-entry n-gram embedding layer (20B parameters), and a native 1,048,576-token context.

### Cited Findings
- CONFIRMED. Qwen4 config: `model_type: qwen4_moe`, `architectures: [Qwen4MoeForConditionalGeneration]`, `hidden_size 2048`, `num_hidden_layers 40`, `vocab_size 248320`, `num_experts 256`, `num_experts_per_tok 8`, `moe_intermediate_size 512`, `full_attention_interval 4`, `max_position_embeddings 1048576`, `transformers_version 5.26.0.dev0`. — [Qwen4-35B-A3B config.json](https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/config.json)
- CONFIRMED. Qwen3.5 config: `model_type: qwen3_5_moe`, `architectures: [Qwen3_5MoeForConditionalGeneration]`, `hidden_size 2048`, `num_hidden_layers 40`, `vocab_size 248320`, `num_experts 256`, `num_experts_per_tok 8`, `moe_intermediate_size 512`, `full_attention_interval 4`, `max_position_embeddings 262144`, `transformers_version 4.57.0.dev0`. — [Qwen3.5-35B-A3B config.json](https://huggingface.co/Qwen/Qwen3.5-35B-A3B/blob/main/config.json)
- CONFIRMED. Fields present in the Qwen4 config and absent from Qwen3.5: `hc_count 4`, `hc_lowrank 256` (gated residual); `indexer_budget 2048`, `indexer_compress_ratio 4`, `indexer_head_dim 128`, `indexer_n_heads 4`, `indexer_kv_heads 1` (sparse attention indexer); `ngram_size 3`, `ngram_vocab_size_base 10000000`, `heads_per_ngram 8`, `ple_layer_ids [2]`, `split_ngram_parts 128` (n-gram embedding); `output_gate_type sigmoid`. Field present in Qwen3.5 and absent from Qwen4: `attn_output_gate true`. — same two config files
- CONFIRMED. Identical in both configs: the full 40-entry `layer_types` list, all Gated DeltaNet fields (`linear_num_value_heads 32`, `linear_num_key_heads 16`, head dims 128, conv kernel 4), attention heads 16 with 2 KV heads and head dim 256, RoPE parameters (`rope_theta 10000000`, `mrope_section [11,11,10]`, partial factor 0.25), the whole `vision_config` (depth 27, hidden 1152, patch 16, intermediate 4304, out 2048), and every special token id (`image_token_id 248056`, `eos 248044`, and so on). — same two config files
- CONFIRMED. Card layouts. Qwen4: "10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE))", "N-gram Embedding: 10,000,000 (bigrams/trigrams at layer 2)", "Gated Residual: Number of Branches: 4, Bottleneck Rank: 256", "Context Length: 1,048,576 natively". Qwen3.5: "10 × (3 × (Gated DeltaNet → MoE) → 1 × (Gated Attention → MoE))", "Context Length: 262,144 natively and extensible up to 1,010,000 tokens". — [Qwen4 card, Model Overview](https://huggingface.co/Qwen/Qwen4-35B-A3B); [Qwen3.5 card, Model Overview](https://huggingface.co/Qwen/Qwen3.5-35B-A3B)
- CONFIRMED. Alibaba's framing of Qwen4: "Built on a hybrid of linear attention and sparse attention ... enabling a native 1,000,000-token context window. Combined with n-gram embeddings". It calls this "this next-generation architecture". — [Qwen4 card, Highlights](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- CONFIRMED. Qwen3.8-Flash-Next is "an early preview of the architecture used in Qwen4. It plays the same role that Qwen3-Next played for Qwen3.5: the hybrid Gated DeltaNet + Gated Attention design introduced at that time has since been used across the Qwen3.5, Qwen3.6, Qwen3.7 and Qwen3.8 series." — [QwenLM/Qwen4 README, Introduction](https://github.com/QwenLM/Qwen4)
- CONFIRMED. The architecture report names four changes over the Qwen3.5 structure: GDN plus Qwen Sparse Attention, Gated Residual, n-gram embedding, and the Muon optimizer with a refitted scaling law. It states the sparse attention is not there from the start: "at continued-pretraining time those full-attention layers are replaced by Qwen Sparse Attention". — [arXiv 2608.30320, abstract and section 1](https://arxiv.org/abs/2608.30320)
- CONFIRMED. Qwen3.8-Flash-Next uses `model_type: qwen4_exp`, hidden 2560, 48 layers, 512 experts, 20M n-gram base, context 262,144. So the Qwen4 release widened context from 262,144 to 1,048,576 relative to the preview. — [Qwen3.8-Flash-Next config.json](https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/config.json)
- CONFIRMED. Qwen3.8-27B still uses the Qwen3.5 classes (`Qwen3_5ForConditionalGeneration`, `qwen3_5`) and its card says "Built on the architectural foundation of Qwen3.5". — [Qwen3.8-27B config.json and card](https://huggingface.co/Qwen/Qwen3.8-27B)
- CONFIRMED. Both generations are multimodal with the same input types (text, image, video) and both carry audio and TTS special tokens in the tokenizer that the cards do not describe as supported inputs. — [Qwen4 card, API Usage](https://huggingface.co/Qwen/Qwen4-35B-A3B); [tokenizer_config.json](https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/tokenizer_config.json)
- CONFIRMED. Tensor inventory differs as the configs predict. Qwen4 has `attn_hyper_connection.*` and `mlp_hyper_connection.*` in every layer, `self_attn.indexer.*` in the 10 attention layers, and 128 `ple.ple_embedding.ngram_embedding.shard_*` tables at layer 2; it has no `input_layernorm`, `post_attention_layernorm` or final `norm`. Qwen3.5 has those three norms and none of the Qwen4 additions. — [Qwen4 model.safetensors.index.json](https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/model.safetensors.index.json); [Qwen3.5 model.safetensors.index.json](https://huggingface.co/Qwen/Qwen3.5-35B-A3B/blob/main/model.safetensors.index.json)

### Inferences
- Qwen4-35B-A3B is an evolution of the Qwen3.5 design, not a different family of architecture. Core width, depth, MoE layout, linear-attention blocks and vision tower are numerically identical; the changes are additions around that core.
- A config match this exact makes weight reuse physically possible for the shared tensors, so the config alone cannot settle "fresh or continued". Section 4 settles it with the weights.
- The claim sometimes made that Qwen4 has "a 35B model" comparable to Qwen3.5's 35B needs a qualifier: the Qwen4 checkpoint holds about 57B parameters because of the n-gram tables and MTP.

### Gaps
- The qwen.ai Qwen4-Max blog post could not be read (JavaScript page). Its architecture claims are taken from the model card, the GitHub README and the press release instead.
- Sections 2.2, 2.3 and 3.1 of the architecture report were keyword-scanned, not read in full.

## 3. Tokenizer, vocabulary, chat template and thinking format

### Takeaway
The vocabulary is unchanged: Alibaba says so, and the files are identical entry for entry. The chat format is the same ChatML family with the same `<think>` and tool-call tags, but the Qwen4 template differs in several concrete ways: a mandatory reasoning-effort system line, four effort levels, a `tool` role, no newlines around thinking, and a tokenizer that separates control tokens from text at the ID level.

### Cited Findings
- CONFIRMED. "Qwen4 uses the same BPE vocabulary as the Qwen3.5 series." — [README-tokenizer.md, BPE Vocabulary](https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/README-tokenizer.md)
- OWN MEASUREMENT. `tokenizer-compat/vocab.json` (Qwen4) and `vocab.json` (Qwen3.5-35B-A3B and Qwen3.6-35B-A3B) parse to the same 248,044-entry mapping with zero id mismatches. The merges files contain the same 247,587 rules in the same order (the Qwen4 file differs only by CRLF line endings). The 33 added special tokens, ids 248044 to 248076, are identical. — [Qwen4 tokenizer-compat/](https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/main/tokenizer-compat); [Qwen3.5-35B-A3B files](https://huggingface.co/Qwen/Qwen3.5-35B-A3B/tree/main)
- CONFIRMED. Same `pretokenize_regex` string in both `tokenizer_config.json` files. Tokenizer class changes from `Qwen2Tokenizer` to a custom `Qwen4Tokenizer` loaded with `trust_remote_code=True` and backed by `tiktoken`. `model_max_length` goes from 262144 to 1048576. — [Qwen4 tokenizer_config.json](https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/tokenizer_config.json); [Qwen3.5 tokenizer_config.json](https://huggingface.co/Qwen/Qwen3.5-35B-A3B/blob/main/tokenizer_config.json)
- CONFIRMED. Qwen3.5 enlarged the vocabulary over Qwen3: "a 250k vocabulary (vs. 150k)". So the vocabulary break is between Qwen3 and Qwen3.5, not between Qwen3.5 and Qwen4. — [Qwen3.5 launch post, Alibaba Cloud republication](https://www.alibabacloud.com/blog/qwen3-5-towards-native-multimodal-agents_602894) (via extraction tool)
- CONFIRMED. Qwen4 ships no top-level `chat_template.jinja`; the Jinja template is in `tokenizer-compat/` "for backward compatibility only", and "the resulting token IDs can be different, since the reference implementation distinguishes control tokens from regular tokens at the ID level". Example in the file: a literal `<think>` typed in a user message is tokenized as ordinary text (`' <'`, `'think'`, `'>'`), not as token 248068. — [README-tokenizer.md, Chat Encoding and Compatibility](https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/README-tokenizer.md)
- CONFIRMED. Qwen4 template always opens with `<|im_start|>system\nReasoning effort is set to {effort}.` followed by the tool block, then renders any user system message as a separate system turn. Qwen3.5 has no effort line and merges tools with the user's system message. — [Qwen4 tokenizer-compat/chat_template.jinja](https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/tokenizer-compat/chat_template.jinja); [Qwen3.5 chat_template.jinja](https://huggingface.co/Qwen/Qwen3.5-35B-A3B/blob/main/chat_template.jinja)
- CONFIRMED. Thinking control. Qwen4: `reasoning_effort` in `xhigh`, `high` (default), `low`, `off`, and `preserve_thinking` on by default; `enable_thinking=False` equals `off`. Qwen3.5: binary `enable_thinking` only, and earlier-turn reasoning is dropped. — [Qwen4 card, Thinking Control](https://huggingface.co/Qwen/Qwen4-35B-A3B); same two templates
- CONFIRMED. Thinking text layout. Qwen3.5 writes `<think>\n` + reasoning + `\n</think>\n\n` + answer, and the no-thinking prefill is `<think>\n\n</think>\n\n`. Qwen4 writes `<think>` + reasoning + `</think>` + answer with no newlines, and the no-thinking prefill is `<think></think>`. — same two templates
- CONFIRMED. Tool results. Qwen3.5 wraps them as `<tool_response>` blocks inside a `user` turn. Qwen4 uses a dedicated `<|im_start|>tool` turn and reorders results to match call order. The tool-call syntax itself (`<tool_call><function=name><parameter=name>`) is the same in both. Qwen4 also accepts a `developer` role, mapped to `system`. — same two templates
- CONFIRMED. Qwen3.6 sits between the two: its template is the Qwen3.5 one plus `preserve_thinking` and generation-mask markers. — [Qwen3.6-35B-A3B chat_template.jinja](https://huggingface.co/Qwen/Qwen3.6-35B-A3B/blob/main/chat_template.jinja), diffed against the Qwen3.5 file
- CONFIRMED. Recommended sampling is the same in both generations for thinking mode (`temperature=1.0, top_p=0.95, top_k=20`) and `generation_config.json` is the same apart from the version field. — [Qwen4 generation_config.json](https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/generation_config.json); [Qwen3.5 generation_config.json](https://huggingface.co/Qwen/Qwen3.5-35B-A3B/blob/main/generation_config.json)

### Inferences
- Identical tokenization means any tokenizer-based fingerprint (token boundaries, logit-lens vocab alignment, likelihood scoring of one model's text by the other) treats the two generations as the same on the input side. A Qwen4 judge reads Qwen3.5 output in exactly its own token units.
- The template differences are large enough that prompts built for Qwen3.5 (for example prefilling `<think>\n\n</think>\n\n`) are not in-distribution for Qwen4. A harness has to use each model's own template.

### Gaps
- `encoding_qwen4.py` (the reference Python encoder) was downloaded but not read line by line; the behaviour above is from `README-tokenizer.md` and the compat template.

## 4. Training data and procedure; is Qwen4 initialised or distilled from Qwen3.5

### Takeaway
Alibaba publishes almost nothing on Qwen4 training data and nothing on distillation or initialisation, for either Qwen4 or Qwen3.5. The published weights answer the initialisation question directly: the Qwen4-35B-A3B language model shares no weights with Qwen3.5 or Qwen3.6 (cosine about 0.00 on every sampled tensor), whereas Qwen3.6 is plainly a continuation of Qwen3.5 (cosine 0.95 to 1.00). The vision encoder is the exception: its earliest layers are close to the Qwen3.5 ones. Shared data pipeline and distillation from earlier Qwen models are neither stated nor excluded.

### Cited Findings

Alibaba statements, Qwen4:
- CONFIRMED. The card's only training-stage statement is "Training Stage: Pre-training & Post-training", and that the open series builds "on the same architecture and training techniques" as Qwen4-Max. The card contains no occurrence of distill, teacher, initialis, corpus, cutoff, synthetic or safety. — [Qwen4-35B-A3B card](https://huggingface.co/Qwen/Qwen4-35B-A3B) (full text read; keyword scan of the raw README)
- CONFIRMED. Same position in the repository README: "The Qwen4 open model series shares the architecture and training techniques of Qwen4-Max". No data, cutoff or distillation statement. — [QwenLM/Qwen4 README](https://github.com/QwenLM/Qwen4)
- CONFIRMED. The card cites no Qwen4 paper. Its citations are the August 2026 architecture report for Qwen3.8-Next and a bare model-page entry. — [Qwen4 card, Citation](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- CONFIRMED (via extraction tool). For Qwen4-Max, the press release says "Alibaba filtered training data by task intent" for cybersecurity and cites "dedicated safety datasets and post-training enhancements" for CBRN risk. No data sources, sizes, cutoff, RL or distillation. — [Alibaba Cloud press room, 2026-11-16](https://www.alibabacloud.com/press-room/alibaba-unveils-qwen4-max)
- CONFIRMED. The architecture report describes training method, not data. It states the backbone uses "standard random initialization", that the production run of Qwen3.8-Flash-Next was compared over its "first 276B tokens" against Qwen3.5-structure runs "sharing the same data order, learning-rate schedule, and optimizer", and that the result needed "1/3 of the training tokens" of the 397B-A17B predecessor. The only distillation in the report is internal: the sparse-attention indexer is distilled from the same model's dense attention during continued pre-training. — [arXiv 2608.30320, sections 2.1.2, 2.2, 3.3, 4](https://arxiv.org/abs/2608.30320)
- CONFIRMED. The report names no data sources, token totals, cutoff or synthetic share (keyword scan of the full text found none). — [arXiv 2608.30320](https://arxiv.org/abs/2608.30320)

Alibaba statements, Qwen3.5 and earlier:
- CONFIRMED (via extraction tool). Qwen3.5 pre-training: "Trained on a significantly larger scale of visual-text tokens compared to Qwen3", "with enriched Chinese/English, multilingual, STEM, and reasoning data under stricter filtering", 119 to 201 languages, "Built on Qwen3-Next architecture". Post-training gains "primarily stem from our extensive scaling of virtually all RL tasks". The post gives no token totals, sources, synthetic share, distillation or initialisation statement, and defers to an "upcoming technical report". — [Qwen3.5 launch post, 2026-02-17](https://www.alibabacloud.com/blog/qwen3-5-towards-native-multimodal-agents_602894)
- UNVERIFIABLE. A Qwen3.5 technical report. One search found none on arXiv; the Qwen3.5 card cites only the blog post. — [Qwen3.5 card, Citation](https://huggingface.co/Qwen/Qwen3.5-35B-A3B)
- CONFIRMED. The Qwen3.5 cards state RL only: "Reinforcement learning scaled across million-agent environments". No distillation statement for any size, including 9B. — [Qwen3.5-35B-A3B card](https://huggingface.co/Qwen/Qwen3.5-35B-A3B); [Qwen3.5-9B card](https://huggingface.co/Qwen/Qwen3.5-9B)
- CONFIRMED. The last generation with a full disclosure is Qwen3: 36 trillion pre-training tokens, synthetic data generated by Qwen2.5-Math and Qwen2.5-Coder, text extracted by a finetuned Qwen2.5-VL, and small models (0.6B to 14B and 30B-A3B) post-trained by "Strong-to-Weak Distillation" with logits aligned to "a teacher model (Qwen3-32B or Qwen3-235B-A22B)". — [arXiv 2505.09388, sections 1, 3 and 4.5](https://arxiv.org/abs/2505.09388)

Weight-level evidence (OWN MEASUREMENT, not a published claim). Method: for each tensor name present with the same shape in all four checkpoints, the first 2 MiB (1,048,576 bf16 values, or the whole tensor if smaller) was fetched by HTTP range request and compared by cosine similarity. Script: `/tmp/claude-1000/s/090322640194/scratchpad/scripts/wcmp.py` (scratch, not durable). Files: [Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/main), [Qwen3.6-35B-A3B](https://huggingface.co/Qwen/Qwen3.6-35B-A3B/tree/main), [Qwen3.5-35B-A3B](https://huggingface.co/Qwen/Qwen3.5-35B-A3B/tree/main), [Qwen3.5-35B-A3B-Base](https://huggingface.co/Qwen/Qwen3.5-35B-A3B-Base/tree/main).

| Tensor | Qwen4 vs Qwen3.5 | Qwen4 vs Qwen3.6 | Qwen3.6 vs Qwen3.5 | Qwen3.5 vs its Base |
|---|---|---|---|---|
| `embed_tokens.weight` | +0.0014 | +0.0015 | +0.9759 | +0.9991 |
| `lm_head.weight` | +0.0030 | +0.0030 | +0.9946 | +0.9997 |
| `layers.0.linear_attn.in_proj_qkv.weight` | +0.0010 | +0.0007 | +0.9658 | +0.9996 |
| `layers.0.linear_attn.conv1d.weight` | +0.0046 | +0.0046 | +0.9989 | +0.9999 |
| `layers.3.self_attn.q_proj.weight` | +0.0014 | +0.0019 | +0.9750 | +0.9997 |
| `layers.20.linear_attn.out_proj.weight` | -0.0007 | -0.0006 | +0.9907 | +0.9996 |
| `layers.0.mlp.gate.weight` (router) | -0.0045 | -0.0045 | +0.9887 | +0.9998 |
| `layers.20.mlp.experts.down_proj` | +0.0001 | -0.0000 | +0.9521 | +0.9983 |
| `layers.39.mlp.shared_expert.down_proj.weight` | -0.0014 | -0.0014 | +0.9931 | +0.9990 |
| `visual.patch_embed.proj.weight` | +0.9802 | +0.9803 | +0.9997 | +1.0000 |
| `visual.blocks.0.attn.qkv.weight` | +0.9359 | +0.9361 | +0.9999 | +1.0000 |
| `visual.pos_embed.weight` | +0.2115 | +0.2119 | +0.9980 | +1.0000 |
| `visual.blocks.26.mlp.linear_fc1.weight` | +0.1635 | +0.1633 | +0.9779 | +1.0000 |
| `visual.merger.linear_fc2.weight` | -0.0001 | -0.0003 | +0.9699 | +0.9991 |

- OWN MEASUREMENT. Every sampled language-model tensor in Qwen4 has cosine within 0.005 of zero against Qwen3.5, Qwen3.5-Base and Qwen3.6, although the shapes match exactly. The same tensors give 0.95 to 1.00 between Qwen3.6 and Qwen3.5.
- OWN MEASUREMENT. The vision tower is different: the patch embedding (0.98) and first block (0.94) are close to Qwen3.5's, the last block (0.16) and position embedding (0.21) are far, and the merger into the language model is unrelated (0.00).

### Inferences
- The Qwen4-35B-A3B language model was not initialised from Qwen3.5-35B-A3B, its Base, or Qwen3.6-35B-A3B. A fine-tune or continued pre-training leaves cosine near 1, as the Qwen3.6 column shows; near 0 on same-shaped tensors means an independent initialisation. This agrees with the report's "standard random initialization" and with the fact that the residual structure changed (no layer norms, four-branch residual), which makes direct weight reuse impractical.
- Qwen3.6-35B-A3B, by contrast, is a continuation of the Qwen3.5-35B-A3B weights. Its card does not say this (it has no `base_model` field); the weights do.
- The Qwen4 vision encoder shares ancestry with the Qwen3.5 one in its early layers. Two readings fit: both were initialised from the same earlier pretrained vision checkpoint, or Qwen4's tower was initialised from Qwen3.5's and then trained heavily. The data cannot separate these. Either way the shared part is low-level image features, not language behaviour.
- "Fresh weights" does not mean "independent model" for the purpose of judge favouritism. Three channels of dependence remain open and undisclosed: (a) the same lab's data pipeline, which the Qwen3 report shows includes text synthesised by earlier Qwen models; (b) post-training on outputs of, or distillation from, larger Qwen models, which was the stated practice for small Qwen3 models and would most plausibly use Qwen4-Max as teacher for a 35B-A3B model; (c) the same RL environments and reward design carried across generations. Alibaba states none of these for Qwen4 and denies none.
- The phrase "data order" in the architecture report shows the lab runs old-structure and new-structure models over the same data stream in ablations. This is weak evidence that the pre-training corpus is a continuing pipeline, not a rebuilt one. It is not a statement about the production corpus of Qwen4-35B-A3B.

### Gaps
- Qwen4 pre-training data: sources, size, cutoff date, synthetic share. Alibaba publishes nothing. This absence is a finding.
- Whether Qwen4-35B-A3B was distilled from Qwen4-Max or any earlier Qwen model. Not stated anywhere read. No Qwen4 base checkpoint is released, so pre-training and post-training effects cannot be separated from outside.
- Qwen4 post-training recipe, RL environments, safety and alignment tuning for the 35B-A3B model. The only safety statements found concern Qwen4-Max and come from a press release.
- The same items for Qwen3.5: only the RL emphasis and the qualitative data description are published; the promised technical report was not found.
- The weight comparison is a sample (first 2 MiB of 15 tensors), not a full-checkpoint comparison, and cosine near zero cannot detect behavioural distillation or neuron-permuted copies. A permutation-invariant test (for example comparing singular-value spectra, or activation similarity on shared inputs) was not run.
- Lab provenance beyond "Qwen Team, Alibaba Group" (card citation) is not documented: no statement on whether the same sub-team or training cluster produced both generations.

## 5. Published measurements of behavioural similarity between Qwen generations

### Takeaway
No published study was found that measures similarity between Qwen4 and Qwen3.5, or between any two of Qwen3.5, 3.6, 3.8 and 4. The independent literature covers older Qwen generations and the general effect: same-family judges give a small positive lift, and models from the same provider make more correlated errors.

### Cited Findings
- UNVERIFIABLE. Any output-similarity, error-correlation, fingerprinting or lineage study that includes Qwen4-35B-A3B. Three searches (general lineage and fingerprinting, same-family judge bias, and the two model names with similarity terms) returned none. The model is two weeks old.
- CONFIRMED. A fully crossed open-weight judge panel (Llama 3.1, Qwen 2.5, Gemma 2, Yi 1.5; 9,312 judgments) finds that after holding the candidate family fixed, "All four families then show a positive same-family lift (3.4–8.4 percentage points)", global family-preference statistic 0.067 (95% CI [0.053, 0.084]). The naive per-family statistic is confounded with candidate quality (r = 0.95 with Bradley–Terry ability) and makes Qwen look far more biased than it is. Adding the judge's likelihood of the candidate text reduces the coefficient by 61%. Within-family only; it does not test across Qwen generations. — [arXiv 2609.17857, abstract and section 1](https://arxiv.org/abs/2609.17857)
- CONFIRMED. The one study found that separates two Qwen generations as distinct lineages treats Qwen2.5 and Qwen3 as separate families. With a difference-in-differences on false-accept rate, at a 10-token budget the lineage effect is +0.010 for Qwen3 and +0.010 for Qwen2.5 ("no family favors its own lineage at the quick verdict"); with room to reason the Qwen3 judges become more lenient to the Qwen3-lineage student (+0.206). The authors note the effect is entangled with student quality. Qwen3.5 models appear in this paper as judges and students (Qwen3.5-122B, Qwen3.5-35B) but not in the lineage test. — [arXiv 2606.07810 v2, Appendix U.6](https://arxiv.org/abs/2606.07810)
- CONFIRMED (abstract only). Across many models, error correlation is driven by factors "including shared architectures and providers", with downstream effects shown for "LLM-as-judge evaluation". No Qwen model is named in the abstract. — [arXiv 2506.07962](https://arxiv.org/abs/2506.07962)
- CONFIRMED (abstract only). "LLM-as-a-judge scores favor models similar to the judge", measured with an error-overlap metric (CAPA), and "model mistakes are becoming more similar with increasing capabilities". — [arXiv 2502.04313](https://arxiv.org/abs/2502.04313)
- CONFIRMED (search result only, papers not opened). Fingerprinting methods that could be applied exist, for example refusal-vector provenance and decision-region lineage tests. Neither was confirmed to include Qwen3.5 or Qwen4. — [arXiv 2602.09434](https://arxiv.org/abs/2602.09434); [arXiv 2607.25880](https://www.alphaxiv.org/abs/2607.25880.md)

### Inferences
- Whether a Qwen4 judge favours Qwen3.5 output is an open empirical question with no published answer. The priors point both ways: independent language-model weights and a changed template argue for distance; identical tokenizer, same lab, same RL-heavy post-training lineage and probable shared data argue for closeness.
- The 2609.17857 result that judge-side likelihood accounts for much of the same-family lift suggests a cheap direct test: score Qwen3.5 text under Qwen4 (and under an unrelated judge) and compare the likelihood advantage. Identical tokenizers make this comparison clean.
- The 2606.07810 finding that lineage leniency appears only when the judge reasons at length is relevant to a Qwen4 judge, whose default is `reasoning_effort="high"`.

### Gaps
- No measurement exists for Qwen4 against Qwen3.5 on any similarity metric. It would have to be measured in-house.
- 2506.07962 and 2502.04313 were read at abstract level; which Qwen versions they include, and their per-pair numbers, were not checked.
- The two fingerprinting papers were not opened.
