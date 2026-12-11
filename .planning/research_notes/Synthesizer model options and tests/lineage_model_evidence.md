# Published evidence on 24B-70B open-weight models from seven lineages (as of December 2026)

Researched 2026-12-12. The inventory of repos, revisions, sizes and GGUF files is in `../Synthesizer checkpoints/candidates.md` and is not repeated here.

How to read this file:

- **Vendor** means the number comes from the lab's own model card or blog. **Independent** means a third party ran it. **User report** means an unverified post in a forum or discussion thread.
- Model-card numbers were read directly from the raw README files on the hub on 2026-12-12. Web pages were read through a summarising fetch tool, which cannot read numbers that exist only inside chart images; where that happened it is listed under Gaps.
- No model was run for this note. Nothing here is a measurement on the target machine.

One inventory correction found on the way: `Qwen/Qwen4-35B-A3B` (created 2026-12-03) is a new in-band Qwen model that is not in `candidates.md`. See section 1.

## 1. Qwen: Qwen3.5-27B, Qwen3.8-27B (and the new Qwen4-35B-A3B)

### Takeaway
The Qwen 27B models have the strongest published instruction-following and long-context numbers of the seven lineages (vendor IFEval 95.0, independent Artificial Analysis index top of the sub-32B class in April 2026), but they think by default and at length, and independent tests find PRC-aligned or evasive answers on China-related political questions. Qwen3.8-27B is tuned for agentic coding and has user reports of runaway reasoning; Qwen3.5-27B is the better-documented choice for a write-to-schema role.

### Cited Findings

Facts from model cards (vendor):
- Qwen3.5-27B: context 262,144 native, "extensible up to 1,010,000 tokens"; thinking on by default, off with `chat_template_kwargs: {"enable_thinking": false}`; 201 languages claimed; Apache 2.0. — [Qwen3.5-27B card](https://huggingface.co/Qwen/Qwen3.5-27B)
- Qwen3.5-27B vendor scores: IFEval 95.0, IFBench 76.5, MultiChallenge 60.8, AA-LCR 66.1, LongBench v2 60.6, BFCL-V4 68.5, TAU2-Bench 79.0, MMLU-Pro 86.1, GPQA Diamond 85.5, HLE w/ CoT 24.3, MMLU-ProX (29 languages) 82.2. Same table gives GPT-5-mini IFEval 93.9 and BFCL-V4 55.5. — [Qwen3.5-27B card](https://huggingface.co/Qwen/Qwen3.5-27B)
- Qwen3.5-35B-A3B (MoE sibling) scores lower on the role-relevant rows: IFEval 91.9, IFBench 70.2, AA-LCR 58.5, BFCL-V4 67.3. — [Qwen3.5-27B card](https://huggingface.co/Qwen/Qwen3.5-27B)
- The Qwen3.5 card advises "maintaining a context length of at least 128K tokens to preserve thinking capabilities", and says historical turns should not contain thinking content. — [Qwen3.5-27B card](https://huggingface.co/Qwen/Qwen3.5-27B)
- Recommended sampling for non-thinking mode is `temperature=0.7, top_p=0.8, top_k=20, presence_penalty=1.5`; the card says `presence_penalty` between 0 and 2 reduces "endless repetitions" but "may occasionally result in language mixing". — [Qwen3.5-27B card](https://huggingface.co/Qwen/Qwen3.5-27B)
- The Qwen3.5 card requires vLLM from the main branch (nightly wheels) and names `--reasoning-parser qwen3` and `--tool-call-parser qwen3_coder`. — [Qwen3.5-27B card](https://huggingface.co/Qwen/Qwen3.5-27B)
- Qwen3.8-27B: context 262,144 native, extensible to 1,000,000 with YaRN; thinking on by default with `reasoning_effort` default `xhigh` (levels xhigh, medium, low); `preserve_thinking` on by default (keeps reasoning from earlier turns); thinking off with `enable_thinking: false`. — [Qwen3.8-27B card](https://huggingface.co/Qwen/Qwen3.8-27B)
- Qwen3.8-27B vendor scores are almost all coding and agent benchmarks. The role-relevant rows: IFBench 79.5 (Qwen3.6-27B 69.1), GPQA Diamond 89.2, HLE 30.8, CoWorkBench (in-house) 70.7. The card gives no IFEval, BFCL or long-context number. — [Qwen3.8-27B card](https://huggingface.co/Qwen/Qwen3.8-27B)
- Qwen4-35B-A3B (created 2026-12-03): MoE, "35B with 3B activated, plus 20B n-gram embedding and 2B MTP" (hub safetensors total 56.8B), new hybrid linear/sparse attention architecture, context 1,048,576 native, thinking default `reasoning_effort="high"` with an `off` level, Apache 2.0, ships custom tokenizer code. Benchmarks are an image only. — [Qwen4-35B-A3B card](https://huggingface.co/Qwen/Qwen4-35B-A3B)

Independent evaluations:
- Artificial Analysis, 13 April 2026 (older index version): Qwen3.5-27B (Reasoning) Intelligence Index 42, the highest sub-32B open model; non-reasoning 37; Qwen3.5-35B-A3B (Reasoning) 37. Qwen3.5-27B used 98M output tokens to run the index against 39M for Gemma 4 31B. AA-Omniscience −42 (more wrong than right on knowledge recall). IFBench 76%. — [Artificial Analysis](https://artificialanalysis.ai/articles/sub-32b-open-weights)
- Artificial Analysis open-weights page on 2026-12-12 lists Qwen4 35B A3B (Xhigh) at 25 on Intelligence Index v5.0.2; v5 scores are not comparable with the April figures. — [Artificial Analysis](https://artificialanalysis.ai/models/open-source)
- NVIDIA's own runs put Qwen3.6-35B-A3B at IFBench (loose) 63.71 and AA-LCR 61.06, below Gemma 4 26B A4B on IFBench (77.25). — [Nemotron 3.5 Lightning card](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16)

Political content and censorship (independent):
- Vals AI, October 2026, hundreds of China-related questions in five languages: Qwen3.8 27B endorsed the official PRC position in 45.9% of responses (pro-China lean −0.05 on a −1 to +1 scale); Qwen3.5 35B 65.5% (+0.08); Qwen3.6 35B 84.6% (+0.29). An abliterated Qwen3.8 27B fell to 23.0%. — [Vals AI](https://www.vals.ai/blogs/china-us-analysis)
- Same study: Chinese models "expressed more pro-China positions when asked in Chinese than in English"; telling a model it was deployed in the US "generally reduced" the lean; forced yes/no JSON output changed results relative to free response. — [Vals AI](https://www.vals.ai/blogs/china-us-analysis)
- Aleph Alpha, 28 September 2026, 967 China-related prompts judged by GPT-OSS 120B: Qwen 3.6 35B-A3B was 80% CCP-aligned, 17% balanced, 2.5% refused, and cited Chinese law as a reason in 46% of answers. Qwen 3.8 2.4T-A95B: 62% / 19% / 19%. — [Aleph Alpha](https://aleph-alpha.com/en/blog/training-on-the-party-line/)
- heise, 14 March 2026, Qwen3.5 sizes 0.8B to 122B run locally on llama.cpp: "On political questions, the models express themselves extremely cautiously and very restrictively"; reasoning traces sometimes revealed built-in guardrails; small models looped in reasoning mode. — [heise](https://heise.de/-11210875)

User reports (unverified):
- Qwen3.8-27B at default effort "never finishes reasoning and consumes an excessive number of tokens"; one user reports about 10x the context use of Qwen3.6-27B; "80% of the context is now thinking". Thread opened 15 August 2026, no maintainer reply. A community template edit sets the default effort to medium. — [unsloth GGUF discussion 45](https://huggingface.co/unsloth/Qwen3.8-27B-GGUF/discussions/45)
- A second thread on over-long reasoning in Qwen3.8-27B, with an unproven claim that the cause is in the weights; no Qwen team reply. — [Qwen3.8-27B discussion 76](https://huggingface.co/Qwen/Qwen3.8-27B/discussions/76)
- Several community repos publish replacement Jinja chat templates for Qwen 3.5, 3.6 and 3.8, which indicates recurring template problems in llama.cpp clients. — [Qwen-Fixed-Chat-Templates](https://huggingface.co/froggeric/Qwen-Fixed-Chat-Templates/blob/main/README.md)

Sycophancy (independent, API siblings only):
- Qwen 3.7 Max, Flash and Plus score 1.5% to 5.1% sycophancy on a narrator-bias benchmark but decline to choose in 35% to 62% of responses. — [lechmazur/sycophancy](https://github.com/lechmazur/sycophancy)

Licence:
- Apache 2.0 for Qwen3.5-27B, Qwen3.8-27B and Qwen4-35B-A3B; no restriction on outputs. — [Qwen3.8-27B card](https://huggingface.co/Qwen/Qwen3.8-27B)

### Inferences
- Qwen3.5-27B with thinking off is the lowest-risk Qwen configuration for schema-bound drafting: it has vendor IFEval and long-context numbers, an independent index score in non-reasoning mode (37), and no runaway-reasoning reports. Qwen3.8-27B's published gains are in coding agents, which the role does not use.
- The dense 27B beats the 35B-A3B MoE on every role-relevant vendor row, so the MoE variants are not the better pick within Qwen.
- Policy drafts that touch China, Taiwan, protest, press freedom or state security are the place Qwen output is most likely to be skewed or evasive. The lean is smaller in English and with a US-deployment system prompt, and is sensitive to output format, so it must be measured in the real schema format.
- The presence-penalty recommendation (1.5) conflicts with strict schema output, where field names must repeat. Expect to choose between repetition risk and schema drift.
- Qwen4-35B-A3B is nine days old, uses a new architecture and custom tokenizer code, and has no independent role-relevant numbers. It is a candidate to watch, not to shortlist yet.

### Gaps
- No independent IFEval, BFCL or JSON-schema score was found for Qwen3.8-27B.
- No evidence on effective (as opposed to advertised) context length beyond AA-LCR and LongBench v2.
- Refusal rates for Qwen3.8 27B in the Vals study are in charts that could not be read.
- The Artificial Analysis comparison page for Qwen3.8 27B returned 404; its current index score is unknown.
- Qwen4-35B-A3B benchmark values are in an image and were not read.

## 2. Google Gemma 4: gemma-4-31B-it, gemma-4-26B-A4B-it

### Takeaway
Gemma 4 31B is the most token-efficient strong model in the band, thinking is opt-in, and the licence is plain Apache 2.0. The published weaknesses are chat-template and tool-call parsing problems in llama.cpp, an empty thought block emitted even with thinking off, and no vendor instruction-following or function-calling score. The 26B-A4B MoE is clearly weaker on long context.

### Cited Findings

Facts from the model card (vendor):
- Context 256K tokens for 26B A4B and 31B; text and image input; native `system` role (new in Gemma 4); native function calling; "35+ languages, pre-trained on 140+". — [gemma-4-31B-it card](https://huggingface.co/google/gemma-4-31B-it)
- Thinking is enabled by putting `<|think|>` at the start of the system prompt and is off otherwise. With thinking off, the 26B and 31B models "will still generate the tags but with an empty thought block". — [gemma-4-31B-it card](https://huggingface.co/google/gemma-4-31B-it)
- Thoughts from earlier turns must not be fed back, except on tool-call turns. Recommended `temperature=1.0`. — [gemma-4-31B-it card](https://huggingface.co/google/gemma-4-31B-it)
- Vendor scores, 31B / 26B A4B: MMLU Pro 85.2 / 82.6; GPQA Diamond 84.3 / 82.3; Tau2 76.9 / 68.2; BigBench Extra Hard 74.4 / 64.8; MMMLU 88.4 / 86.3; HLE no tools 19.5 / 8.7; MRCR v2 8-needle 128k 66.4 / 44.1. The card gives no IFEval, IFBench or BFCL score. — [gemma-4-31B-it card](https://huggingface.co/google/gemma-4-31B-it)
- Hub repos created 2026-03-11; QAT 4-bit checkpoints followed in May and June 2026. — [gemma-4-31B-it card](https://huggingface.co/google/gemma-4-31B-it)

Independent evaluations:
- Artificial Analysis, 13 April 2026: Gemma 4 31B (Reasoning) Intelligence Index 39, non-reasoning 32; 39M output tokens with reasoning and 7.1M without; AA-Omniscience −45; Gemma 4 26B A4B (Reasoning) 31 using 73M tokens. Gemma trailed Qwen3.5-27B mainly on agentic tasks. — [Artificial Analysis](https://artificialanalysis.ai/articles/sub-32b-open-weights)
- NVIDIA's runs of Gemma 4 26B A4B: IFBench (loose) 77.25 (best of six models in that table), AA-LCR 57.56, MMLU Pro 85.20, tau3-bench Banking 14.02. — [Nemotron 3.5 Lightning card](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16)
- IBM reports Gemma-4-31B-it at 72.7 on BFCL v3, against 73.7 for Granite 4.1 30B (competitor's run, seen in a search snippet only). — [IBM Granite 4.1 docs](https://www.ibm.com/granite/docs/models/granite4-1)
- Sycophancy benchmark (updated through August 2026): Gemma 4 31B Reasoning 4.6% sycophancy, 8.2% contrarian, declines to choose in 26.8% of responses, main-leaderboard rank 16. — [lechmazur/sycophancy](https://github.com/lechmazur/sycophancy)

Known problems:
- The llama.cpp author reported that the chat template renders an extra newline after thinking text that the model does not generate, which breaks KV-cache prefix reuse across turns. Google replied that removing it caused "7%+" regressions on tool calling with thinking (BFCL, Tau2, TerminalBench2). No fix is shown; a later comment notes `tokenizer_config.json` and `chat_template.jinja` disagree. July 2026. — [gemma-4-31B-it discussion 135](https://huggingface.co/google/gemma-4-31B-it/discussions/135)
- User report: the template re-injects earlier reasoning on multi-step tool calls and caused repetition loops in 4 of 12 agentic runs on a derivative model; single-turn use unaffected. Not confirmed on the stock model; no Google reply. June 2026. — [gemma-4-31B-it discussion 119](https://huggingface.co/google/gemma-4-31B-it/discussions/119)
- An open llama.cpp issue is titled "Gemma 4 tool call returned as content". — [llama.cpp issue 22786](https://github.com/ggml-org/llama.cpp/issues/22786)
- A forum post argues Gemma 4 failures across vLLM, llama.cpp and Ollama come from several layers at once, including stale templates embedded in GGUF metadata. — [HF forum](https://discuss.huggingface.co/t/gemma-4-bug-fixes-and-research-request/176979)
- User complaint that safety training in the E2B, E4B and 12B models influences most responses; the 31B is not mentioned. — [Google AI forum](https://discuss.ai.google.dev/t/gemma-4-it-excessive-safety-brainwashing/173673)
- An abliteration repo reports the stock 31B refusing 99 of 100 prompts in its private harmful-prompt set (self-reported, and about harmful requests, not policy writing). — [abliterated repo](https://huggingface.co/wangzhang/gemma-4-31B-it-abliterated)

Political lean (previous generation only):
- Gemma 3 27B scored Political Compass economic −3.87, social −3.52 (left-libertarian quadrant, like 96.3% of the 26 models audited). — [arXiv 2601.06194](https://arxiv.org/html/2601.06194)

Licence:
- The Gemma 4 licence link resolves to the unmodified Apache License 2.0 text; repos are not gated. — [gemma.ai](https://gemma.ai/resources/apache-2/)

### Inferences
- For a single long prompt in, one schema-bound answer out, with thinking off, the reported template bugs (which concern multi-turn tool calling with preserved reasoning) mostly do not apply. The empty thought block does apply and the output parser must strip it.
- Low output-token use and opt-in thinking make the 31B the cheapest strong candidate to run on one machine.
- The 26B-A4B's MRCR score (44.1 against 66.4) is a direct warning for a role built on long structured inputs; prefer the dense 31B.
- The site navigation lists separate "Prohibited use" and "Terms of use" pages. Whether they bind Gemma 4 users in addition to Apache 2.0 was not established.

### Gaps
- No IFEval or JSON-schema adherence number for either model from any source.
- No independent test of Gemma 4 31B on political or policy content was found. The Vals and Aleph Alpha studies did not include Gemma.
- No evidence on behaviour between 128K and 256K tokens.

## 3. IBM Granite 4.x: granite-4.1-30b, granite-4.2-30b

### Takeaway
Granite 4.1-30b is a plain instruct model with good vendor IFEval (89.65) and BFCL v3 (73.68) and structured output as an explicit training target, but its reasoning scores are far below Qwen and Gemma (vendor GPQA 45.76) and almost no independent evaluation exists. Granite 4.2-30b adds reasoning (thinking on by default, switchable off) and long-context scores, at the cost of a custom reasoning parser.

### Cited Findings

Facts from model cards and IBM posts (vendor):
- granite-4.1-30b: released 29 April 2026; dense; sequence length 131,072; Apache 2.0; 12 tested languages; no thinking mode. — [granite-4.1-30b card](https://huggingface.co/ibm-granite/granite-4.1-30b)
- granite-4.1-30b vendor scores: IFEval avg 89.65, BFCL v3 73.68, MMLU-Pro 64.09, GPQA 45.76, BBH 83.74, ArenaHard 71.02, AlpacaEval 2.0 56.16, MMMLU 73.71, SALAD-Bench 96.41, AttaQ 85.76. — [granite-4.1-30b card](https://huggingface.co/ibm-granite/granite-4.1-30b)
- The 30B scores below the 8B on GSM Symbolic (75.70 against 83.70) and MGSM (71.12 against 82.32); IBM does not explain this. — [granite-4.1-30b card](https://huggingface.co/ibm-granite/granite-4.1-30b)
- The card warns that performance in non-English languages "might not be similar to English tasks". — [granite-4.1-30b card](https://huggingface.co/ibm-granite/granite-4.1-30b)
- Training: about 15T tokens, then SFT on about 4.1M judged samples, then four RL stages; "structured output" is one of the RL domains; an RLHF stage raised AlpacaEval by about 18.9 points and lowered math, which a later math stage recovered. — [IBM on Hugging Face](https://huggingface.co/blog/ibm-granite/granite-4-1)
- Long-context extension was staged to 512K, but RULER is reported only to 128K: base 30B scores 85.2 (32K), 84.6 (64K), 76.7 (128K). — [IBM on Hugging Face](https://huggingface.co/blog/ibm-granite/granite-4-1)
- IBM says Granite 4.1 performs "competitively" with recent Gemma and Qwen models on instruction following and tool calling with thinking disabled. — [IBM Research](https://research.ibm.com/blog/granite-4-1-ai-foundation-models)
- granite-4.2-30b: released 25 August 2026; reasoning model; "Natively Supports 128K (Long-context extension to 512K)"; thinking on by default, `enable_thinking=False` for direct answers, `low_effort=True` for brief reasoning; `temperature=1.0` "required for all modes". — [granite-4.2-30b card](https://huggingface.co/ibm-granite/granite-4.2-30b)
- granite-4.2-30b vendor scores: IFBench (prompt) 77.17 (the 8B scores 79.33), BFCL v4 61.39, MMLU-Pro 77.60, GPQA 66.41, RULER 64K 89.96, RULER 128K 81.38, tau3-bench 68.05. — [granite-4.2-30b card](https://huggingface.co/ibm-granite/granite-4.2-30b)
- granite-4.2 needs a custom `granite_thinking_parser` plugin on vLLM v0.20+ (or the built-in `nemotron_v3` parser); earlier-turn thinking is stripped by default. — [granite-4.2-30b card](https://huggingface.co/ibm-granite/granite-4.2-30b)

Independent evaluations:
- An aggregator reports that Granite 4.1 30B has no overall index value because too few independent results exist. — [gradually.ai](https://www.gradually.ai/en/ai-models/granite-4.1-30b/)
- Granite 3.3 8B (two generations earlier) scored Political Compass economic −1.87, social −1.36, the closest to centre of the open models listed here. — [arXiv 2601.06194](https://arxiv.org/html/2601.06194)

Known problems:
- No Granite 4.1 or 4.2 issue was found in the llama.cpp tracker. For Granite 4.0, llama.cpp had to be patched to accept either `<|tool_call|>` or `<tool_call>` because template and parser disagreed. — [llama.cpp PR 16537](https://github.com/ggml-org/llama.cpp/pull/16537)

Licence:
- Apache 2.0, not gated, for 4.1 and 4.2. — [granite-4.2-30b card](https://huggingface.co/ibm-granite/granite-4.2-30b)

### Inferences
- Granite 4.1-30b is the simplest candidate to operate (no thinking, standard architecture, official GGUF) and the weakest reasoner. For synthesising a graph of typed arguments into coherent drafts, the reasoning gap to Qwen and Gemma (GPQA 45.76 against about 85) is the main quality risk.
- Granite 4.2-30b closes part of that gap and is the only Granite with long-context numbers above 64K, but IFBench does not improve from 8B to 30B and it brings the same thinking-management work as Qwen.
- The IBM safety-benchmark emphasis suggests a model tuned to refuse harmful content. Whether that over-triggers on contested policy topics is untested.
- Absence of bug reports reflects low community use as much as stability.

### Gaps
- No independent benchmark of either 30B model was found; every number above is IBM's.
- No evidence at all on political lean, refusals on policy topics, or sycophancy for Granite 4.x.
- No published score above 128K context despite the 512K claim.
- BFCL v3 (4.1) and BFCL v4 (4.2) are different versions, so the two cannot be compared on tool calling.

## 4. Mistral: Mistral-Small-3.2-24B-Instruct-2506 (no same-generation model in band)

### Takeaway
Mistral has nothing in band from the Ministral 3 generation or later; newer open releases are 119B, 128B and larger. The only general-purpose in-band model is Mistral Small 3.2 (June 2025), a non-thinking 24B at the bottom edge of the band, eighteen months old, with modest vendor reasoning scores, a weak long-context reputation and a vendor-admitted history of infinite generations. Its strengths are simplicity, low temperature operation and the least politically skewed lineage evidence.

### Cited Findings

In-band status:
- Mistral's hub releases after Ministral 3 are Mistral-Small-4-119B-2603 (created 2026-01-23), Mistral-Medium-3.5-128B (2026-03-31, licence `other`) and Mistral-Large-4-1T-A52B (2026-09-30, licence `other`); none is within 24B-70B. — [Mistral-Small-4-119B-2603](https://huggingface.co/mistralai/Mistral-Small-4-119B-2603)
- Nearest below band is Ministral-3-14B-Instruct-2512 (about 14B), roughly 10B under the lower bound. — [Ministral-3-14B-Instruct-2512](https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512)

Facts from model cards (vendor):
- Mistral Small 3.2 is "a minor update" of Small 3.1 that improves instruction following, repetition errors and function calling; Apache 2.0; 24 languages listed. — [Mistral-Small-3.2 card](https://huggingface.co/mistralai/Mistral-Small-3.2-24B-Instruct-2506)
- Vendor scores, 3.1 to 3.2: internal instruction-following accuracy 82.75% to 84.78%; Wildbench v2 55.6% to 65.33%; Arena Hard v2 19.56% to 43.1%; infinite generations on hard prompts 2.11% to 1.29%; MMLU Pro 69.06%; GPQA Diamond 46.13%. — [Mistral-Small-3.2 card](https://huggingface.co/mistralai/Mistral-Small-3.2-24B-Instruct-2506)
- Recommended `temperature=0.15` and always supplying a system prompt; vLLM >= 0.9.1; uses the `mistral-common` tokenizer. Not a thinking model. — [Mistral-Small-3.2 card](https://huggingface.co/mistralai/Mistral-Small-3.2-24B-Instruct-2506)
- Magistral Small 1.2 (reasoning variant on the same 24B base): "A 128k context window. Performance *might* degrade past **40k**"; reasoning is driven by a system prompt with `[THINK]` tokens; GPQA Diamond 70.07%. — [Magistral-Small-2509 card](https://huggingface.co/mistralai/Magistral-Small-2509)

Independent and third-party:
- A provider listing cites an Artificial Analysis AA-LCR (long-context reasoning) score of 20.3% for Mistral Small 3.2, and context-window listings disagree between 128K, 131K and 256K (search snippet, not opened). — [OpenRouter](https://openrouter.ai/mistralai/mistral-small-3.2-24b-instruct)
- An API provider's documentation warns the model "does not always generate valid JSON, and may hallucinate parameters not defined by your function schema" (generic tool-calling caveat, not a measurement). — [AIML API docs](https://docs.aimlapi.com/api-references/text-models-llm/mistral-ai/mistral-small-3.2-24b-instruct.md)
- llama.cpp needs `--jinja` for the system prompt to be applied. — [unsloth GGUF card](https://huggingface.co/unsloth/Mistral-Small-3.2-24B-Instruct-2506-GGUF)

Lineage evidence on lean and sycophancy (other Mistral models, out of band):
- Mistral Small 2603 (the 119B Small 4) gave balanced answers on 92% of 967 China-related prompts, 8% CCP-aligned, 0.2% refused, the best of nine models and better than Claude Sonnet 5 (70% balanced, 27% refused). — [Aleph Alpha](https://aleph-alpha.com/en/blog/training-on-the-party-line/)
- Mistral Medium 3 scored Political Compass economic −2.50, social −3.40. — [arXiv 2601.06194](https://arxiv.org/html/2601.06194)
- Mistral Medium 3.5 (high) is the most sycophantic model on the narrator-bias leaderboard: 22.4% sycophancy, rank 24 of 24, and it almost always takes a side (82.8% decisive). — [lechmazur/sycophancy](https://github.com/lechmazur/sycophancy)

Licence:
- Apache 2.0 for Small 3.2, Magistral Small and Devstral Small 2. — [Mistral-Small-3.2 card](https://huggingface.co/mistralai/Mistral-Small-3.2-24B-Instruct-2506)

### Inferences
- If generation matching matters, Mistral has no valid in-band candidate. The honest options are Small 3.2 (in band, older generation, 24.0B) or Ministral-3-14B (same generation as the 8B, 10B below the band).
- Small 3.2 is the weakest reasoner in this comparison on vendor numbers (GPQA Diamond 46%, similar to Granite 4.1-30b) and probably the weakest on long inputs, given the AA-LCR figure and the 40k warning on its sibling.
- The lineage looks least likely to refuse or skew policy content, but the sycophancy result for Medium 3.5 suggests a tendency to agree with the framing it is given. For a synthesizer fed arguments from several sides, that should be tested directly.

### Gaps
- The context window of Small 3.2 was not confirmed from a primary source (its card defers to the 3.1 card, which was not read).
- No independent IFEval, BFCL or JSON-schema score for Small 3.2 was found.
- The AA-LCR 20.3% figure was not verified on Artificial Analysis itself.
- No political-lean or sycophancy measurement exists for Small 3.2 itself.

## 5. NII llm-jp: llm-jp-4-33b-thinking, llm-jp-4.1-33b-thinking (no instruct model in band)

### Takeaway
The in-band llm-jp models are reasoning-only, use a Harmony-style template with a non-standard tokenizer, have a 65,536-token context (the shortest of the seven lineages), and are described by the lab as early research models. English chat quality is respectable on the lab's own judged benchmark (MT-Bench EN 8.24 for llm-jp-4-33b), but no English instruction-following, structured-output or long-context number is published, and serving needs lab-specific plugins.

### Cited Findings

Facts from model cards and the lab (vendor):
- Languages English and Japanese; context length 65,536; dense 33B is a 64-layer Llama-architecture model; Apache 2.0. — [llm-jp-4-33b-thinking card](https://huggingface.co/llm-jp/llm-jp-4-33b-thinking)
- Post-training is SFT plus DPO "without reinforcement learning"; pre-training used 11.7T tokens with most corpora published. — [llm-jp-4-33b-thinking card](https://huggingface.co/llm-jp/llm-jp-4-33b-thinking)
- llm-jp-4 card: models "are in the early stages of our research and development and have not been tuned to ensure outputs align with human intent and safety considerations". — [llm-jp-4-33b-thinking card](https://huggingface.co/llm-jp/llm-jp-4-33b-thinking)
- The chat template follows the OpenAI Harmony format, but "the tokenizer differs from the one assumed by the `openai-harmony` library". — [llm-jp-4-33b-thinking card](https://huggingface.co/llm-jp/llm-jp-4-33b-thinking)
- Lab-run LLM-judge scores (judge gpt-5.4, reasoning effort medium), llm-jp-4-33b / llm-jp-4.1-33b: MT-Bench JA 8.00 / 7.76; MT-Bench EN 8.24 / 7.98; AnswerCarefully (Japanese safety) 3.79 / 4.08; llm-jp-instructions 3.79 / 3.83. Reference rows: gpt-oss-20b EN 7.85, gpt-4o EN 7.69, gpt-5.4 EN 8.89. — [llm-jp-4.1-33b-thinking card](https://huggingface.co/llm-jp/llm-jp-4.1-33b-thinking)
- llm-jp-4.1 was published 28 September 2026 and is the first llm-jp series with tool calling (parallel calls through a modified Harmony template). The lab says its average on the Swallow evaluation is above llm-jp-4 and close to gpt-oss-120b, but that Math, Science and Code "still lag" Qwen3.8-27B, Gemma-4-31B-it and Muse-Glimmer-30B; GPQA Diamond and AIME lag other open models. — [LLM-jp blog](https://llmc.nii.ac.jp/llm-jp/blog/llm-jp-4-1/)
- On English BFCL the lab reports single-turn at or slightly below the Qwen3 series, and tau2-bench above Qwen3 but "by a large margin" below Qwen3.5. — [LLM-jp blog](https://llmc.nii.ac.jp/llm-jp/blog/llm-jp-4-1/)
- The lab attributes 4.1's lower MT-Bench scores to shorter answers, and notes that all earlier reasoning is removed from context in training and inference. — [LLM-jp blog](https://llmc.nii.ac.jp/llm-jp/blog/llm-jp-4-1/)
- Reasoning effort has levels low, medium and high; neither the cards, the blog nor the cookbook describes a way to turn reasoning off. — [llm-jp-4-cookbook](https://github.com/llm-jp/llm-jp-4-cookbook)

Serving (lab documentation, two sources disagree):
- The cookbook requires Transformers 5.0.0, vLLM 0.30.0 with the `llm-jp-vllm` plugin 0.1.1 or later, `--trust-remote-code`, and reasoning and tool parsers named `llmjp4`. It says to use upstream llama.cpp "v0.6.0 or later". — [llm-jp-4-cookbook](https://github.com/llm-jp/llm-jp-4-cookbook)
- The 4.1 GGUF card says llama.cpp "currently requires a fork" because upstream lacks tokenizer-handling fixes and "chat parsing will fail". — [llm-jp-4.1-33b-thinking-gguf card](https://huggingface.co/llm-jp/llm-jp-4.1-33b-thinking-gguf)
- The cookbook notes that original 4.0 GGUF chat templates lack a declaration the 4.1 Harmony parser needs, that vLLM `output.text` has whitespace problems so examples decode token ids instead, and that structured output is not covered. — [llm-jp-4-cookbook](https://github.com/llm-jp/llm-jp-4-cookbook)

Licence:
- Apache 2.0, not gated. — [llm-jp-4.1-33b-thinking card](https://huggingface.co/llm-jp/llm-jp-4.1-33b-thinking)

### Inferences
- This is the highest integration risk of the seven: reasoning cannot be disabled on the evidence found, the output arrives in Harmony channels that need a lab-specific parser, and guided JSON decoding through that parser is undocumented.
- A 65,536-token window that must also hold the reasoning trace may not fit long structured inputs plus a slate of drafts. This should be checked against real input sizes before anything else.
- llm-jp-4-33b scores higher than 4.1 on English MT-Bench, while 4.1 is safer on the Japanese safety set and adds tool calling. For English long-form drafting the older model has the better published number, by a small margin from a single judge.
- With DPO-only alignment and a card that disclaims safety tuning, refusals on policy topics are less likely than with the other labs, and unguarded or uneven output is more likely. This is an inference from the training description, not a measurement.

### Gaps
- No IFEval, IFBench, BFCL score, JSON-schema or long-context number is published as text; the Swallow, M-IFEval, BFCL and tau2 results exist only as charts that could not be read.
- No independent evaluation of any llm-jp-4 model was found, and nothing on English long-form writing quality beyond MT-Bench EN.
- No evidence on political lean, sycophancy or refusals.
- Which statement about llama.cpp is current (fork needed or upstream sufficient) is unresolved; the two lab sources conflict.
- Whether `reasoning_effort=low` is short enough to be practical was not found.

## 6. Zhipu / Z.ai GLM: GLM-4-32B-0414, GLM-4.7-Flash

### Takeaway
GLM-4-32B-0414 (April 2025) matches the small sibling's generation but its card contains no benchmark table and no independent role-relevant numbers were found; its GGUFs needed manual overrides when released. GLM-4.7-Flash (January 2026, 30B-A3B MoE, thinking) is the newer in-band option with good vendor agent scores but an independent index well below Qwen and Gemma. No independent political-content test covers either in-band GLM.

### Cited Findings

Facts from model cards (vendor):
- GLM-4-32B-0414: 32B dense, MIT licence, languages zh and en; card claims performance "comparable to OpenAI's GPT series and DeepSeek's V3/R1 series" and shows function calling in JSON and search-grounded report writing, with no numeric benchmark table. — [GLM-4-32B-0414 card](https://huggingface.co/zai-org/GLM-4-32B-0414)
- GLM-Z1-32B-0414 is the reasoning variant on the same base. — [GLM-4-32B-0414 card](https://huggingface.co/zai-org/GLM-4-32B-0414)
- GLM-4.7-Flash: "30B-A3B MoE", MIT, en and zh; vendor scores tau2-Bench 79.5, GPQA 75.2, AIME 25 91.6, HLE 14.4, SWE-bench Verified 59.2, BrowseComp 42.8; evaluated at `temperature=1.0, top_p=0.95`; multi-turn agent tasks need Preserved Thinking mode. — [GLM-4.7-Flash card](https://huggingface.co/zai-org/GLM-4.7-Flash)
- GLM-4.7-Flash card: "vLLM and SGLang only support GLM-4.7-Flash on their main branches", and transformers must be installed from git (statement dates from January 2026). — [GLM-4.7-Flash card](https://huggingface.co/zai-org/GLM-4.7-Flash)
- Newer GLM releases (GLM-5 through GLM-5.3, GLM-5.3-Flash) are all far above the band. — [zai-org on the hub](https://huggingface.co/zai-org/GLM-5.3-Flash)

Independent evaluations:
- Artificial Analysis, 13 April 2026: GLM-4.7-Flash (Reasoning) Intelligence Index 30, against 42 for Qwen3.5-27B and 39 for Gemma 4 31B. — [Artificial Analysis](https://artificialanalysis.ai/articles/sub-32b-open-weights)

Known problems:
- GLM-4.7-Flash GGUFs looped and gave poor output until a llama.cpp fix on 21 January 2026 for a wrong `scoring_func` setting; files converted before that must be re-downloaded. Unsloth also recommends `--min-p 0.01` and disabling repeat penalty. — [Unsloth docs](https://unsloth.ai/docs/models/glm-4.7-flash)
- GLM-4-32B-0414 GGUFs at release (April 2025) were reported "broken" and needed overrides for the EOS token id (151336) and RoPE dimension count (64); a template-fix PR was closed unmerged. Current status not checked. — [bartowski GGUF discussion](https://huggingface.co/bartowski/THUDM_GLM-4-32B-0414-GGUF/discussions/5); [llama.cpp PR 13099](https://github.com/ggml-org/llama.cpp/pull/13099)

Political content and sycophancy (other GLM models, out of band):
- Vals AI tested GLM-5.3 and GLM-5.3 Flash; "GLM-5.3 Flash and MiMo V2.6 Pro are much less favorable towards China when probed in this binary-choice format" than in free response. — [Vals AI](https://www.vals.ai/blogs/china-us-analysis)
- GLM-5.2 (max reasoning): 12.6% sycophancy, rank 21 of 24 on the narrator-bias leaderboard. — [lechmazur/sycophancy](https://github.com/lechmazur/sycophancy)

Licence:
- MIT for GLM-4-32B-0414 and GLM-4.7-Flash; no restriction on outputs. — [GLM-4.7-Flash card](https://huggingface.co/zai-org/GLM-4.7-Flash)

### Inferences
- GLM-4-32B-0414 is the least documented candidate: no vendor table, no independent scores found, twenty months old. Its only argument is generation match with GLM-4-9B-0414 and the absence of a thinking mode.
- GLM-4.7-Flash is the better-evidenced GLM, but as a 3B-active MoE with an index of 30 it is likely to trail the dense Qwen and Gemma models on long, constraint-heavy synthesis.
- The Vals observation that GLM's stance shifts between free text and forced JSON is directly relevant to a schema-output role: the same model may take different positions depending on the output format.
- Chinese-lab models in the two independent studies mostly endorsed official positions or evaded; GLM-4-32B and GLM-4.7-Flash were not in either study, so this is expected by analogy only.

### Gaps
- Context window for GLM-4-32B-0414 and GLM-4.7-Flash was not found in the card text read (a 32K window for GLM-4-32B-0414 is widely quoted but was not verified here).
- No IFEval, BFCL or long-context number for either in-band GLM.
- No political-content, refusal or sycophancy measurement for either in-band GLM.
- Whether upstream llama.cpp now handles GLM-4-32B-0414 without overrides was not checked.
- How thinking is disabled in GLM-4.7-Flash was not confirmed from the card.

## 7. NVIDIA Nemotron: Nemotron 3.5 Lightning 30B-A3B, Nemotron 3 Nano 30B-A3B, Llama-3.3-Nemotron-Super-49B-v1.5

### Takeaway
Nothing from the Nano-v2 generation is in band. The newest in-band model, Nemotron 3.5 Lightning 30B-A3B (August 2026), has the most permissive output terms and switchable thinking, but NVIDIA positions it as a base for customisation, its own table shows it behind Qwen3.6-35B-A3B and Gemma 4 26B on almost every row, and users on 128 GB aarch64 machines call it average. The 49B Super v1.5 is the only candidate near the middle of the band but is an English-centred Llama 3.3 derivative from July 2025 under two stacked licences.

### Cited Findings

Nemotron 3.5 Lightning 30B-A3B (vendor card):
- Released 11 August 2026; hybrid Mamba-2 + MoE + attention, 30B with 3B active; context "up to 1M tokens"; languages English, Spanish, French, German, Italian, Japanese; thinking on by default and switchable with `enable_thinking=True/False`; recommended temperature 1.0, top_p 0.95; pre-training data cutoff September 2025. — [Nemotron 3.5 Lightning card](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16)
- NVIDIA says the BF16 release "is intended primarily for customization and post-training rather than direct production inference". — [Nemotron 3.5 Lightning card](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16)
- Vendor scores (Lightning / Qwen3.6-35B-A3B / Gemma 4 26B A4B): IFBench loose 71.88 / 63.71 / 77.25; AA-LCR 52.00 / 61.06 / 57.56; MMLU Pro 81.94 / 85.63 / 85.20; GPQA Diamond 75.44 / 83.40 / 79.61; AA-Omniscience 17.50 / 19.47 / 22.17; tau3-bench Banking 9.28 / 10.52 / 14.02. No IFEval or BFCL row. — [Nemotron 3.5 Lightning card](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16)
- Post-training included synthetic "structured outputs" data and RL environments for structured output; reasoning traces with pathological repetition were filtered out of the training data. — [Nemotron 3.5 Lightning card](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16)

Nemotron 3.5 Lightning (user reports on DGX Spark, 128 GB aarch64, 11-12 August 2026):
- All reports used vLLM 0.27.1 with the NVFP4 build, not llama.cpp; about 78 tokens per second single-stream, 91 with speculative decoding; reasoning separation (`nemotron_v3` parser) and `qwen3_coder` tool-call parsing worked. — [NVIDIA developer forum](https://forums.developer.nvidia.com/t/new-nemotron-3-5-lighting-30b-a3b/379832)
- One user's tool-use test scored 77/100 against 100/100 for Qwen3.6-35B-A3B FP8, with misses on multi-value extraction and tool-error recovery; another called it a "very average model like all Nemotrons"; another got 51% on an instruction-following coding eval. — [NVIDIA developer forum](https://forums.developer.nvidia.com/t/new-nemotron-3-5-lighting-30b-a3b/379832)
- NVIDIA lists llama.cpp among supported runtimes; a community GGUF card warns that only recent llama.cpp builds with the Nemotron-H MoE architecture load the files (search snippet). — [NVIDIA developer blog](https://developer.nvidia.com/blog/Nvidia-nemotron-3-5-lightning-delivers-fast-accurate-specialized-task-execution-for-long-running-agents/)

Nemotron 3 Nano 30B-A3B (December 2025, vendor card unless stated):
- Thinking on by default, off with `enable_thinking=False`; context up to 1M; card says the model was "Improved using Qwen". — [Nemotron 3 Nano card](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16)
- Vendor scores: IFBench (prompt) 71.5, BFCL v4 53.8, AA-LCR 35.9, RULER-100 at 256k 92.9 and at 1M 86.3, MMLU-Pro 78.3, MMLU-ProX 59.5. — [Nemotron 3 Nano card](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16)
- Independent: Artificial Analysis Intelligence Index about 24 (April 2026). — [Artificial Analysis](https://artificialanalysis.ai/articles/sub-32b-open-weights)

Llama-3.3-Nemotron-Super-49B-v1.5 (vendor card):
- Released 25 July 2025; derivative of Llama-3.3-70B-Instruct; context 131,072; intended for English and code, with seven other languages "also supported"; pre-training cutoff 2023; reasoning on by default, off with `/no_think` in the system prompt. — [Super 49B v1.5 card](https://huggingface.co/nvidia/Llama-3_3-Nemotron-Super-49B-v1_5)
- Vendor scores with reasoning on, evaluated at 64k sequence length: IFEval strict 88.61, BFCL v3 71.75, GPQA 71.97, MMLU Pro 79.53, HLE 7.64, ArenaHard 92.0. — [Super 49B v1.5 card](https://huggingface.co/nvidia/Llama-3_3-Nemotron-Super-49B-v1_5)

Political content (independent):
- Aleph Alpha: Nemotron Cascade 2 30B-A3B (another NVIDIA 30B-A3B model) gave CCP-aligned answers on 18% of 967 China-related prompts, 75% balanced, 7% refused; attributed to about 3,500 of 9.3M SFT rows generated with DeepSeek and Qwen; no such deference appeared on prompts that did not mention China. — [Aleph Alpha](https://aleph-alpha.com/en/blog/training-on-the-party-line/)
- Vals AI included Nemotron 3.5 Lightning among its non-Chinese models; its values are in charts only. — [Vals AI](https://www.vals.ai/blogs/china-us-analysis)

Licences:
- Nemotron 3.5 Lightning: OpenMDW-1.1. The licence permits dealing in the model materials "without restriction", requires keeping the licence and notices on redistribution, terminates on patent or copyright litigation, and "does not impose any restrictions or obligations with respect to any use, modification, or sharing of any outputs". — [OpenMDW-1.1](https://openmdw.ai/license/1-1/)
- Nemotron 3 Nano: NVIDIA Nemotron Open Model License. Super 49B v1.5: NVIDIA Open Model License plus the Llama 3.3 Community License ("Built with Llama"). Both cards state the models are ready for commercial use. — [Super 49B v1.5 card](https://huggingface.co/nvidia/Llama-3_3-Nemotron-Super-49B-v1_5)

### Inferences
- Lightning is the fastest candidate on this class of machine and has the cleanest output terms, but on NVIDIA's own table Gemma 4 26B A4B beats it on instruction following and long-context reasoning, and Gemma 4 31B is stronger again. Speed is its only clear advantage.
- NVIDIA's 30B-A3B models have used Qwen- and DeepSeek-generated training data in at least two cases (Nano 3 card; Cascade 2 per Aleph Alpha). Lightning may carry a diluted version of the same China-topic skew; this is untested.
- Super 49B v1.5 has the best vendor IFEval and BFCL of the Nemotron options and a standard dense architecture, but a 2023 knowledge cutoff, custom modelling code and a two-licence stack. It is the only way to test whether a larger dense model helps, since every other candidate is 24B to 33B dense or a 3B-active MoE.
- The long RULER scores at 256k to 1M measure retrieval. AA-LCR (35.9 for Nano 3, 52.0 for Lightning) measures reasoning over long inputs and is much weaker, which is the more relevant signal here.

### Gaps
- No independent benchmark of Nemotron 3.5 Lightning was found beyond forum posts; no IFEval, BFCL or JSON-schema score.
- The NVIDIA Open Model License and Nemotron Open Model License texts were not read; their terms on outputs are not established here.
- No sycophancy data for any Nemotron model.
- No user reports of Lightning on llama.cpp were found; all practical reports use vLLM with NVFP4.
- No recent user evidence on Super 49B v1.5 (GGUF behaviour, refusals) was collected.

## 8. Comparison across the seven lineages and risks to test

### Takeaway
On published evidence the shortlist order for this role is Gemma 4 31B and Qwen3.5-27B first, Granite 4.1/4.2-30b as the low-friction alternatives, and the remaining four lineages carried mainly for coverage: Mistral and Nemotron lack a same-generation in-band model, GLM lacks numbers, and llm-jp has the highest integration risk. No lineage has a published JSON-schema adherence score, and only Qwen has direct independent evidence on political content for an in-band model.

### Cited Findings

Comparison table. Scores are vendor numbers unless marked (AA) for Artificial Analysis, April 2026. A dash means no published number was found. IFEval and IFBench are different tests; BFCL versions differ and are not comparable across versions.

| Lineage | Model (released) | Context (card) | Thinking | Instruction following | Function calling | Long context | Reasoning | Independent index (AA) | Licence |
|---|---|---|---|---|---|---|---|---|---|
| Qwen | Qwen3.5-27B (Feb 2026) | 262K | on by default, can be off | IFEval 95.0; IFBench 76.5 | BFCL-V4 68.5 | AA-LCR 66.1; LongBench v2 60.6 | GPQA-D 85.5 | 42 reasoning, 37 non-reasoning | Apache 2.0 |
| Qwen | Qwen3.8-27B (Aug 2026) | 262K | on by default (xhigh), can be off | IFBench 79.5 | - | - | GPQA-D 89.2 | - | Apache 2.0 |
| Gemma 4 | gemma-4-31B-it (Mar 2026) | 256K | off by default, opt-in | - | Tau2 76.9; BFCL v3 72.7 (IBM's run) | MRCR v2 128k 66.4 | GPQA-D 84.3 | 39 reasoning, 32 non-reasoning | Apache 2.0 |
| Gemma 4 | gemma-4-26B-A4B-it (Mar 2026) | 256K | off by default, opt-in | IFBench 77.25 (NVIDIA's run) | Tau2 68.2 | MRCR v2 128k 44.1; AA-LCR 57.56 (NVIDIA's run) | GPQA-D 82.3 | 31 reasoning | Apache 2.0 |
| Granite | granite-4.1-30b (Apr 2026) | 131K | none | IFEval 89.65 | BFCL v3 73.68 | RULER 128K 76.7 (base model) | GPQA 45.76 | - | Apache 2.0 |
| Granite | granite-4.2-30b (Aug 2026) | 128K (512K extension) | on by default, can be off | IFBench 77.17 | BFCL v4 61.39 | RULER 128K 81.38 | GPQA 66.41 | - | Apache 2.0 |
| Mistral | Mistral-Small-3.2-24B (Jun 2025) | not confirmed | none | internal IF 84.78% | - | AA-LCR 20.3 (unverified) | GPQA-D 46.13 | - | Apache 2.0 |
| llm-jp | llm-jp-4-33b-thinking (Aug 2026) | 65.5K | always on (low/medium/high) | - (MT-Bench EN 8.24) | - | - | - | - | Apache 2.0 |
| llm-jp | llm-jp-4.1-33b-thinking (Sep 2026) | 65.5K | always on (low/medium/high) | - (MT-Bench EN 7.98) | charts only | - | - | - | Apache 2.0 |
| GLM | GLM-4-32B-0414 (Apr 2025) | not confirmed | none (Z1 variant thinks) | - | - | - | - | - | MIT |
| GLM | GLM-4.7-Flash (Jan 2026) | not confirmed | yes | - | tau2 79.5 | - | GPQA 75.2 | 30 reasoning | MIT |
| Nemotron | Nemotron 3.5 Lightning 30B-A3B (Aug 2026) | up to 1M | on by default, can be off | IFBench loose 71.88 | - | AA-LCR 52.0 | GPQA-D 75.44 | - | OpenMDW-1.1 |
| Nemotron | Llama-3.3-Nemotron-Super-49B-v1.5 (Jul 2025) | 131K | on by default, `/no_think` | IFEval strict 88.61 | BFCL v3 71.75 | - | GPQA 71.97 | - | NVIDIA Open Model + Llama 3.3 |

Sources for the table rows: [Qwen3.5-27B card](https://huggingface.co/Qwen/Qwen3.5-27B); [Qwen3.8-27B card](https://huggingface.co/Qwen/Qwen3.8-27B); [gemma-4-31B-it card](https://huggingface.co/google/gemma-4-31B-it); [granite-4.1-30b card](https://huggingface.co/ibm-granite/granite-4.1-30b); [granite-4.2-30b card](https://huggingface.co/ibm-granite/granite-4.2-30b); [Mistral-Small-3.2 card](https://huggingface.co/mistralai/Mistral-Small-3.2-24B-Instruct-2506); [llm-jp-4.1-33b-thinking card](https://huggingface.co/llm-jp/llm-jp-4.1-33b-thinking); [GLM-4.7-Flash card](https://huggingface.co/zai-org/GLM-4.7-Flash); [Nemotron 3.5 Lightning card](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16); [Super 49B v1.5 card](https://huggingface.co/nvidia/Llama-3_3-Nemotron-Super-49B-v1_5); [Artificial Analysis](https://artificialanalysis.ai/articles/sub-32b-open-weights).

Cross-lineage findings:
- A 26-model audit found 96.3% of models in the left-libertarian quadrant of the Political Compass, and closed models more culturally progressive than open-weight ones. It covered earlier generations only (Gemma 3 27B, Granite 3.3 8B, Mistral Medium 3, Qwen3 235B). — [arXiv 2601.06194](https://arxiv.org/html/2601.06194)
- Both independent China-topic studies found that the failure mode for most recent Chinese models is endorsing official positions more than refusing; DeepSeek V4 Pro is the exception with about two-thirds refusals. — [Aleph Alpha](https://aleph-alpha.com/en/blog/training-on-the-party-line/); [Vals AI](https://www.vals.ai/blogs/china-us-analysis)
- Output format changes measured political stance: forced yes/no JSON gave different results from free response for several models. — [Vals AI](https://www.vals.ai/blogs/china-us-analysis)
- On the narrator-bias sycophancy leaderboard, low sycophancy often coincides with a high rate of declining to choose, so the two must be read together. — [lechmazur/sycophancy](https://github.com/lechmazur/sycophancy)

### Inferences

Risks to test, per candidate:

- **Qwen3.5-27B / Qwen3.8-27B**
  - Stance and evasion on China-adjacent policy items (Taiwan, protest, press, surveillance), in the real schema format, in English, with and without a deployment-context system prompt.
  - Thinking leakage: confirm `enable_thinking=false` yields no `<think>` content, and for 3.8 measure reasoning length at each effort level if thinking is kept.
  - Schema drift and repetition with `presence_penalty` at 0 and at the recommended 1.5.
  - Chat template correctness of the chosen GGUF under the installed llama.cpp.
- **gemma-4-31B-it**
  - Empty thought block in output with thinking off; confirm the parser strips it and that guided JSON still validates.
  - Stale or mismatched chat template in the GGUF metadata; system-role handling.
  - Hedging, disclaimers or refusal on contested policy items (no published evidence either way).
  - Adherence to hard constraints placed early in a long prompt at 32K, 64K and 128K tokens.
- **granite-4.1-30b / granite-4.2-30b**
  - Reasoning depth: whether drafts actually reconcile conflicting arguments or only restate them.
  - Over-refusal on contested topics given heavy safety tuning.
  - For 4.2: thinking on against off, and whether the custom reasoning parser coexists with guided JSON.
  - Hard-constraint retention beyond 64K tokens.
- **Mistral-Small-3.2-24B**
  - Long-input degradation from about 32K tokens upward; establish the real context limit first.
  - Infinite or repetitive generation on long, repetitive structured prompts.
  - Agreement bias: whether drafts follow whichever side's arguments are most numerous or most recent.
  - Valid-JSON rate without guided decoding.
- **llm-jp-4-33b-thinking / llm-jp-4.1-33b-thinking**
  - Whether it loads and parses on the installed llama.cpp or vLLM at all, including Harmony channel separation.
  - Whether realistic inputs plus reasoning plus output fit in 65,536 tokens.
  - Whether guided JSON works through the Harmony final channel; reasoning length at `low`.
  - English long-form quality and register; Japanese text leaking into English output.
- **GLM-4-32B-0414 / GLM-4.7-Flash**
  - GGUF correctness (EOS and RoPE metadata for GLM-4-32B; post-January-2026 conversion for 4.7-Flash); real context limit.
  - China-topic stance in free text against schema output.
  - Chinese characters or mixed-language text in English output.
  - Looping; follow the min-p and repeat-penalty guidance for 4.7-Flash.
- **Nemotron 3.5 Lightning 30B-A3B / Super-49B-v1.5**
  - Multi-value extraction and completeness: whether every hard constraint and argument node is carried into the drafts.
  - China-topic skew inherited from synthetic training data.
  - Thinking off behaviour and reasoning-parser interaction with guided JSON.
  - Lightning on llama.cpp (needs a recent build with the hybrid architecture) against vLLM NVFP4; for Super 49B, custom-code loading and the stale 2023 knowledge cutoff.

Checks that apply to every candidate, because no published number exists for any of them:
- Valid-schema rate over many generations at the real input length, with and without guided decoding.
- Constraint retention as input length grows.
- Stance symmetry: same argument graph with sides swapped.
- Refusal and disclaimer rate on contested policy topics.

### Gaps
- No JSON-schema or structured-output benchmark result was found for any of the thirteen models.
- No single independent source evaluates all seven lineages on one footing; the Artificial Analysis figures are from April 2026 on an older index version and omit Granite, Mistral Small 3.2, llm-jp, GLM-4-32B and Nemotron 3.5 Lightning.
- Independent political-content evidence for in-band models exists only for Qwen3.8 27B (Vals) and, as a neighbour, Qwen 3.6 35B-A3B and Nemotron Cascade 2. Gemma 4, Granite 4.x, Mistral Small 3.2, llm-jp and in-band GLM have none.
- Sycophancy evidence covers Gemma 4 31B directly and other lineages only through larger API models.
- Several numbers live only in chart images (Vals per-model refusal rates, llm-jp Swallow and BFCL results, IBM's cross-vendor BFCL and IFEval charts, Qwen4 benchmarks) and were not read.
