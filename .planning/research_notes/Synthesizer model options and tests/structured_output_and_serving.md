# Structured output and serving for 24B-70B open-weight models on a 128 GB GB10 (DGX Spark class) machine

Research date: 2026-12-12. Sources were fetched on that date unless stated.

Source labels used below:
- **[primary]**: official docs, a paper, or a maintainer post that I opened.
- **[community]**: forum, blog or reviewer measurements (one machine, one operator).
- **[snippet]**: seen only in a search-result summary, page not opened. Treat as a lead, not a confirmed fact.

---

## 1. Constrained / structured decoding: llama.cpp, vLLM v0.35-era, SGLang

### Takeaway
All three engines can force syntactically valid JSON, but each supports only a subset of JSON Schema. llama.cpp's built-in converter silently skips keywords it does not support, so a "valid" output can still violate the schema; post-validation with a real JSON Schema validator is required whichever engine is used.

### Cited Findings

**llama.cpp (GBNF and JSON-schema-to-grammar)**
- The converter covers "a subset" of JSON Schema, and "Unsupported features are skipped silently." [primary] — [llama.cpp grammars README](https://raw.githubusercontent.com/ggml-org/llama.cpp/HEAD/grammars/README.md)
- Listed limits in the same README [primary]:
  - `minimum` / `maximum` family is "only supported for `"type": "integer"` for now, not `number`".
  - "Nested `$ref`s are broken"; remote `$ref`s are not supported in the C++ version.
  - `prefixItems` is broken (`items` works); no `patternProperties`.
  - "Can't mix `properties` w/ `anyOf` / `oneOf` in the same type".
  - `pattern` must start with `^` and end with `$`; string formats lack `uri` and `email`.
  - `uniqueItems`, `contains` / `minContains`, `$anchor`, `not` and `if` / `then` / `else` / `dependentSchemas` are "unlikely to be implemented (hard and/or too slow to support w/ stateless grammars)".
  — [llama.cpp grammars README](https://raw.githubusercontent.com/ggml-org/llama.cpp/HEAD/grammars/README.md)
- "`additionalProperties` defaults to `false` (produces faster grammars + reduces hallucinations)." [primary] — [llama.cpp grammars README](https://raw.githubusercontent.com/ggml-org/llama.cpp/HEAD/grammars/README.md)
- Performance gotcha: "`x? x? x?.... x?` (with N repetitions) may result in extremely slow sampling"; write `x{0,N}` instead. [primary] — [llama.cpp grammars README](https://raw.githubusercontent.com/ggml-org/llama.cpp/HEAD/grammars/README.md)
- "The JSON schema is only used to constrain the model output and is not injected into the prompt" (tool calling excepted). The schema therefore has to be written into the prompt by the caller. [primary] — [llama.cpp grammars README](https://raw.githubusercontent.com/ggml-org/llama.cpp/HEAD/grammars/README.md)
- The README does not discuss large enums, recursion or left recursion. [primary] — [llama.cpp grammars README](https://raw.githubusercontent.com/ggml-org/llama.cpp/HEAD/grammars/README.md)
- Optional LLGuidance backend: build with `cmake -B build -DLLAMA_LLGUIDANCE=ON` (needs Rust and cargo). JSON Schema requests then go to LLGuidance, and "Unsupported schemas result in an error message" instead of being skipped. [primary] — [llama.cpp docs/llguidance.md](https://raw.githubusercontent.com/ggml-org/llama.cpp/HEAD/docs/llguidance.md)
- LLGuidance behaves differently from the built-in grammars: `additionalProperties` defaults to `true`, any whitespace is allowed, and property definition order is kept (built-in grammars put required properties first). [primary] — [llama.cpp docs/llguidance.md](https://raw.githubusercontent.com/ggml-org/llama.cpp/HEAD/docs/llguidance.md)
- LLGuidance mask cost for a 128k-token tokenizer: about 50 microseconds average single-core CPU time on JSON Schema Bench, p99 0.5 ms, p100 20 ms. [primary, vendor claim] — [llama.cpp docs/llguidance.md](https://raw.githubusercontent.com/ggml-org/llama.cpp/HEAD/docs/llguidance.md)
- LLGuidance caveat: errors print to stderr and generation continues. [primary] — [llama.cpp docs/llguidance.md](https://raw.githubusercontent.com/ggml-org/llama.cpp/HEAD/docs/llguidance.md)
- JSONSchemaBench measured llama.cpp's built-in grammar engine at 27-30 ms per output token against 15-17 ms unconstrained (Llama-3.1-8B Q8), with grammar compile time about 0.05 s. Guidance on the same backend was 6-9 ms per token, faster than unconstrained because it fast-forwards forced tokens. [primary] — [JSONSchemaBench, arXiv 2501.10868v3](https://arxiv.org/html/2501.10868v3)
- A server PR described as "fix json_schema response_format handling" (March 2026) says a missing schema previously fell back to an empty schema `{}` that matches any JSON. [snippet, seen in a fork] — [codeanker/llama.cpp PR 4](https://github.com/codeanker/llama.cpp/pull/4)
- The server rejects requests that carry both fields: 'Either "json_schema" or "grammar" can be specified, but not both'. [snippet] — [llama.cpp issue 11847](https://github.com/ggml-org/llama.cpp/issues/11847)

**vLLM (latest docs, footer dated 2026-11-26; not version-pinned to v0.35.0)**
- Backends are xgrammar and guidance (llguidance). "The default backend is `auto`, which will try to choose an appropriate backend based on the details of the request." Select with `--structured-outputs-config.backend`. [primary] — [vLLM structured outputs](https://docs.vllm.ai/en/latest/features/structured_outputs.html)
- "The `lm-format-enforcer` structured outputs backend was removed in v0.35.0." [primary] — [vLLM structured outputs](https://docs.vllm.ai/en/latest/features/structured_outputs.html)
- The `guided_json` / `guided_regex` / `guided_choice` / `guided_grammar` request fields were removed in v0.12.0; use `structured_outputs` (`json`, `regex`, `choice`, `grammar`, `structural_tag`). [primary] — [vLLM structured outputs](https://docs.vllm.ai/en/latest/features/structured_outputs.html)
- Backends use Rust-style regex, not Python `re`. [primary] — [vLLM structured outputs](https://docs.vllm.ai/en/latest/features/structured_outputs.html)
- vLLM's xgrammar backend has a checker (`has_xgrammar_unsupported_json_features`) that rejects `multipleOf` on numeric types, `uniqueItems`, `contains`, `minContains`, `maxContains`, string `format` values outside a supported list, and some object keywords. A parallel checker exists for guidance. [snippet; versions v0.17 to stable] — [vLLM xgrammar backend API](https://docs.vllm.ai/en/stable/api/vllm/v1/structured_output/backend_xgrammar/), [vLLM guidance backend API](https://docs.vllm.ai/en/latest/api/vllm/v1/structured_output/backend_guidance/)
- Large enums: xgrammar 0.1.23 had a denial-of-service slowdown on very large grammars (over 100k characters; proof of concept was a 10,000-value enum behind `$ref`), fixed in 0.1.24 (CVE-2025-58446). [snippet] — [Miggo CVE-2025-58446](https://www.miggo.io/vulnerability-database/cve/CVE-2025-58446)
- Compile cost: the XGrammar-2 paper reports about 10 ms compile time against more than 1000 ms for XGrammar. [snippet] — [XGrammar-2, arXiv 2601.04426](https://arxiv.org/pdf/2601.04426)
- Per-request grammar compilation is CPU-bound and a known throughput cost. [snippet] — [vLLM forum: grammar CPU bound performance](https://discuss.vllm.ai/t/grammar-cpu-bound-performance/372)

**SGLang**
- Three grammar backends: XGrammar (default; JSON schema, regex, EBNF, Lark dialect), Outlines (JSON schema, regex), Llguidance (JSON schema, regex, EBNF). Select with `--grammar-backend`. [primary] — [SGLang structured outputs](https://docs.sglang.io/docs/advanced_features/structured_outputs)
- "Only one constraint parameter (`json_schema`, `regex`, or `ebnf`) can be specified for a request." [primary] — [SGLang structured outputs](https://docs.sglang.io/docs/advanced_features/structured_outputs)
- "It's advisable to explicitly include instructions in the prompt to guide the model to generate the desired format." [primary] — [SGLang structured outputs](https://docs.sglang.io/docs/advanced_features/structured_outputs)

**Cross-engine coverage and correctness (JSONSchemaBench, about 10K real schemas, revised Feb 2025)**
- Compliance rate (schema-valid outputs divided by schemas the engine accepted), easy to hard datasets [primary] — [JSONSchemaBench](https://arxiv.org/html/2501.10868v3):

| Dataset | LM only (Llama-3.2-1B) | Guidance | llama.cpp | Outlines | XGrammar |
|---|---|---|---|---|---|
| GlaiveAI | 0.90 | 0.98 | 0.97 | 0.96 | 0.93 |
| GitHub Easy | 0.65 | 0.96 | 0.88 | 0.83 | 0.87 |
| GitHub Medium | 0.38 | 0.87 | 0.74 | 0.40 | 0.66 |
| Kubernetes | 0.56 | 0.92 | 0.78 | 0.58 | 0.58 |
| GitHub Hard | 0.13 | 0.69 | 0.63 | 0.06 | 0.41 |
| JSONSchemaStore | 0.21 | 0.88 | 0.69 | 0.24 | 0.43 |

- JSON Schema Test Suite, categories (of 43) with at least one failure of each kind [primary] — [JSONSchemaBench](https://arxiv.org/html/2501.10868v3):

| Failure type | Outlines | llama.cpp | XGrammar | Guidance |
|---|---|---|---|---|
| Compile error | 42 | 37 | 3 | 25 |
| Over-constrained | 16 | 18 | 5 | 7 |
| Under-constrained | 8 | 7 | 38 | 1 |

- Categories with full (100%) test-suite coverage: Guidance 13, llama.cpp 1, XGrammar 1, Outlines 0. [primary] — [JSONSchemaBench](https://arxiv.org/html/2501.10868v3)
- Outlines took 40 s to 10 min on schemas with `minItems`, `maxItems`, `enum` and arrays, and its low compliance was mostly generation timeouts. [primary] — [JSONSchemaBench](https://arxiv.org/html/2501.10868v3)

**Does constrained decoding hurt content quality?**
- Against: Tam et al., "Let Me Speak Freely?" (EMNLP 2024 Industry) reports that stricter formats generally degrade reasoning performance, that key order matters, and that a two-step approach (free text, then convert) generally did better; classification tasks were neutral or improved. [snippet] — [arXiv 2408.02442](https://arxiv.org/abs/2408.02442v2)
- Rebuttal: the .txt post "Say What You Mean" re-ran the tasks on Llama-3-8B-Instruct with matched prompts and got structured above unstructured: GSM8K 0.78 vs 0.77, Last Letter 0.77 vs 0.73, Shuffled Objects 0.44 vs 0.41. It attributes the original result to mismatched prompts, JSON prompts that omitted the schema, and an LLM-based answer parser. [primary, vendor-authored] — [.txt blog](https://blog.dottxt.ai/say-what-you-mean.html)
- For: JSONSchemaBench, Llama-3.1-8B, accuracy unconstrained vs constrained: Last Letters 50.7 vs 51.2-54.0, Shuffle Objects 52.6 vs 52.6-55.9, GSM8K 80.1 vs 81.6-83.8. No engine was worse than unconstrained. [primary] — [JSONSchemaBench](https://arxiv.org/html/2501.10868v3)
- Later nuance: "The Format Tax" (arXiv 2604.03616, April 2026; six open-weight and four API models; JSON, XML, LaTeX, Markdown) says the format-requesting instructions in the prompt cause most of the accuracy loss, while sampling bias from constrained decoding "explains only a fraction". Free-form generation followed by reformatting, or thinking enabled in one generation, recovers most of the loss. Abstract only; no numbers extracted. [primary, abstract] — [arXiv 2604.03616](https://arxiv.org/abs/2604.03616)
- Practical advice from the rebuttal: put the target structure in the prompt, use the chat template, include a one-shot example in the exact structure, put a reasoning field before the answer field and cap its length. [primary, vendor-authored] — [.txt blog](https://blog.dottxt.ai/say-what-you-mean.html)

### Inferences
- For a schema with optional clauses, numeric ranges on non-integers and nested references, llama.cpp's built-in converter is the riskiest path: `number` ranges are dropped silently and nested `$ref` is broken. Either hand-write GBNF for the DSL, flatten the schema (inline all refs, no `anyOf` beside `properties`), or build with LLGuidance so unsupported keywords raise an error.
- Switching between built-in grammars and LLGuidance changes key order and the `additionalProperties` default, so the engine choice must be fixed before the test battery is run and recorded with each result.
- Since the quality evidence points at prompt design more than at the decoder mask, the battery should run each model both unconstrained (schema in prompt only) and constrained, with identical prompts, and compare content scores as well as validity.
- Numeric ranges and cross-field constraints are cheaper to enforce in a post-validator with one retry than in the grammar.

### Gaps
- No documented statement of how llama.cpp grammars behave on recursive schemas or very large enums; the README is silent. Needs a local test.
- The exact unsupported-keyword list for vLLM v0.35.0's xgrammar and guidance backends was not read from source; the list above is from search snippets of several versions.
- The vLLM docs page read is "latest" (November 2026), not the pinned v0.35.0 page.
- No published overhead measurements for constrained decoding on 24B-70B models; JSONSchemaBench timings are for 1B-8B models.
- Whether the Tam et al. authors answered the rebuttal was not checked.

---

## 2. Constrained decoding with reasoning / thinking modes

### Takeaway
vLLM has a documented mechanism: with a reasoning parser, constraints start after the first end-of-reasoning boundary. For llama.cpp I found no primary documentation that `json_schema` waits for the thinking block; third-party reports say the grammar applies from the first token, so thinking must either be disabled or written into a custom grammar.

### Cited Findings
- vLLM: structured outputs can be combined with a reasoning parser (example `--reasoning-parser deepseek_r1`); constraints apply after the first reasoning-end boundary, and "This path does not support reopening an unconstrained thinking block after the boundary". [primary] — [vLLM structured outputs](https://docs.vllm.ai/en/latest/features/structured_outputs.html)
- vLLM: "structured outputs might become disabled if the reasoning content does not get parsed into the `reasoning` field separately"; `--structured-outputs-config.enable_in_reasoning=True` changes when constraints apply. [primary] — [vLLM structured outputs](https://docs.vllm.ai/en/latest/features/structured_outputs.html)
- vLLM: custom grammars that include boundary tokens such as `</think>` need token-level elements, because "A text-only grammar can emit ordinary vocabulary tokens with the same decoded spelling as a boundary token." [primary] — [vLLM structured outputs](https://docs.vllm.ai/en/latest/features/structured_outputs.html)
- llama.cpp server flags: `--reasoning-format` (`none`, `deepseek`, `deepseek-legacy`) controls whether thought tags are extracted; `--reasoning-budget` is "-1 for unrestricted, 0 for immediate end, N>0 for token budget"; `chat_template_kwargs` accepts `{"enable_thinking": false}`; `reasoning_effort` `none` disables thinking. [primary] — [llama.cpp server README](https://raw.githubusercontent.com/ggml-org/llama.cpp/HEAD/tools/server/README.md)
- The llama.cpp server README text I could read does not say how grammar interacts with thinking. [primary, page truncated at 100k of 149k characters] — [llama.cpp server README](https://raw.githubusercontent.com/ggml-org/llama.cpp/HEAD/tools/server/README.md)
- The grammars README shows a manual pattern: a root rule that is a think block (any text without the closing tag) followed by the constrained output. [snippet] — [llama.cpp grammars README](https://raw.githubusercontent.com/ggml-org/llama.cpp/HEAD/grammars/README.md)
- A feature request asked for grammar / JSON-schema enforcement to start only after `</think>`; it was auto-closed as stale in April 2025. [snippet] — [llama.cpp issue 12276](https://github.com/ggml-org/llama.cpp/issues/12276)
- A llama.cpp discussion notes that a grammar that stops a reasoning model from emitting its reasoning tokens may degrade quality. [snippet] — [llama.cpp discussion 12204](https://github.com/ggml-org/llama.cpp/discussions/12204)
- For harmony-format models, the grammar is applied before llama.cpp strips some channel tags, and a grammar that blocks the end-of-thinking token can hang generation. [snippet] — [llama.cpp discussion 15341](https://github.com/ggml-org/llama.cpp/discussions/15341)
- A third-party article states that llama-server applies a grammar from the first token, so a thinking model asked for JSON cannot think first, and describes an Ollama-side workaround (free text up to a closing string, constrained after). [snippet, unverified secondary source] — [Towards AI article](https://pub.towardsai.net/ollama-0-34-4-lets-qwen-think-before-json-then-blocks-the-tool-call-5-of-6-parsers-tested-8313c8dfb089)
- A how-to guide passes `"chat_template_kwargs": {"enable_thinking": false}` together with a `json_schema` response format. [snippet] — [simplified.guide](https://www.simplified.guide/_export/xhtml/llama-cpp/server-constrain-json-schema)
- "The Format Tax" reports that enabling extended thinking within a single generation recovers most of the accuracy lost to format requirements. [primary, abstract] — [arXiv 2604.03616](https://arxiv.org/abs/2604.03616)

### Inferences
- Three workable patterns in llama.cpp, in order of simplicity: (a) thinking off plus `json_schema`, with a bounded free-text `rationale` field first in the schema; (b) two calls, free reasoning then a constrained formatting call (doubles prompt processing unless the slot's prompt cache is reused); (c) a custom GBNF whose root is `think-block json`. Pattern (c) is fragile for models whose thinking delimiters are special tokens or channel tags.
- Each of the three models should be tested for what it emits under grammar with thinking left on: empty thinking, thinking leaked into the first string field, or a hang.
- `--reasoning-budget` gives a hard cap that keeps a thinking model from spending minutes at 4-10 tok/s before the first draft token.

### Gaps
- No primary source confirming whether current llama.cpp (late 2026) applies `json_schema` lazily after the thinking block. The unread last third of the server README, and the source in `common/chat.cpp`, would settle it. A local test settles it faster.
- SGLang's structured-output page does not cover reasoning models.

---

## 3. Published validity / function-call accuracy without constrained decoding

### Takeaway
I found no published schema-validity table for unconstrained 24B-70B open models. The available numbers are for much smaller models (13-90% validity depending on schema difficulty) or are aggregate scores, so per-model validity has to be measured locally.

### Cited Findings
- Unconstrained Llama-3.2-1B-Instruct produced schema-valid output for 0.90 of GlaiveAI (function-call style) schemas, 0.65 GitHub Easy, 0.46 Snowplow, 0.38 GitHub Medium, 0.56 Kubernetes, 0.40 Washington Post, 0.13 GitHub Hard, 0.21 JSONSchemaStore. [primary] — [JSONSchemaBench](https://arxiv.org/html/2501.10868v3)
- StructEval (44 task types, 18 formats in v1; TMLR 01/2026): o1-mini averaged 75.58, and the best open-source model, named in the abstract as Llama-3-8B-Instruct, was about 10 points behind. Generation tasks were harder than conversion tasks. [snippet] — [StructEval, arXiv 2505.20139](https://arxiv.org/html/2505.20139v3)
- BFCL V4 leaderboard was last updated 2025-12-16 and separates native function-calling ("FC") from prompt-based entries. [snippet] — [BFCL leaderboard](https://gorilla.cs.berkeley.edu/leaderboard.html)
- An Epoch AI review rated BFCL v4 "Flawed"; its audit of 50 sampled tasks found defects that could affect accuracy in 24 (48%). [snippet] — [Epoch AI BFCL review](https://epoch.ai/benchmarks/berkeley-function-calling-leaderboard/review)
- The .txt post found that with a prompt that shows the JSON structure, unconstrained Llama-3-8B scored 0.73 on Last Letter against 0.77 constrained, i.e. prompt design closes most of the gap. [primary, vendor-authored] — [.txt blog](https://blog.dottxt.ai/say-what-you-mean.html)

### Inferences
- Validity falls steeply with schema difficulty even when the model is fixed (0.90 to 0.13 above), so a deep schema with optional clauses and four drafts per output should be assumed to fail unconstrained at a non-trivial rate until measured, even at 24B-70B.
- The battery should report three rates per model: parses as JSON, validates against the schema, and passes semantic checks (references to constraint and argument IDs that exist in the input). Constrained decoding only guarantees the first, and the second only for supported keywords.

### Gaps
- No BFCL per-model numbers for 24B-70B open models were retrieved; the live leaderboard is a JavaScript table and its last update is a year old.
- No JSONSchemaBench or StructEval results for 24B-70B open models were found.
- No source ranks model families (Qwen, Llama, Mistral, Gemma and others) on schema validity at this size.

---

## 4. Quantization effects

### Takeaway
On short-context benchmarks, good 4-bit quants cost about a point or less and 8-bit is indistinguishable from full precision. On long inputs (64K+) 4-bit methods degrade much more and unevenly across model families, while 8-bit stays within about 1%. All the long-context evidence is for vLLM-style quants (AWQ, GPTQ, BNB), not GGUF K-quants.

### Cited Findings

**GGUF**
- Llama-3.1-8B-Instruct, GGUF, delta vs F16 in points (F16: GSM8K 77.63, IFEval 78.93, MMLU 63.50, average 69.47) [primary, single model, single run] — [arXiv 2601.14277](https://arxiv.org/html/2601.14277v1):

| Quant | GSM8K | IFEval | MMLU | Avg | Perplexity (F16 7.32) |
|---|---|---|---|---|---|
| Q3_K_S | -9.32 | -5.04 | -4.19 | -3.98 | 8.96 |
| Q3_K_M | -4.47 | -1.74 | -1.49 | -1.40 | 7.96 |
| Q4_0 | -1.97 | -1.47 | -1.30 | -1.49 | 7.74 |
| Q4_K_M | -0.22 | +0.13 | -1.07 | -0.32 | 7.56 |
| Q5_K_M | +0.91 | -0.26 | -0.70 | -0.11 | 7.40 |
| Q6_K | +0.54 | -1.30 | -0.33 | -0.24 | 7.35 |
| Q8_0 | -0.15 | -0.14 | -0.07 | -0.06 | 7.33 |

- The same paper notes standard errors of roughly 0.4 to 1.2 points per benchmark, so differences near one point may be noise. It did not test long context or structured output. [primary] — [arXiv 2601.14277](https://arxiv.org/html/2601.14277v1)
- Llama 3.1 8B Q4_K_M: KL divergence about 0.031 and about 92% top-token agreement with the reference; Q8_0 far closer. [snippet, blog summarising llama.cpp measurements] — [particula.tech](https://particula.tech/blog/q4-k-m-vs-q8-0)

**Long context (Mekala et al., EMNLP 2025; Llama-3.1 8B/70B, Qwen-2.5 7B/32B/72B; vLLM, greedy decoding; 9.7K examples)**
- Average accuracy change vs BF16: FP8 and GPTQ-int8 between -0.2% and -0.8% (the paper states the two figures inconsistently), AWQ-int4 -1.8%, GPTQ-int4 -2.7%, BNB-nf4 -6.9%. [primary] — [arXiv 2505.20276v3](https://arxiv.org/html/2505.20276v3)
- At 8K tokens on Ruler all methods are similar to BF16; at 64K and 128K BNB-nf4 is significantly worse. 4-bit degradation grows with length, up to a 23% average decrease at 128K on OneRuler. [primary] — [arXiv 2505.20276v3](https://arxiv.org/html/2505.20276v3)
- Family dependence: Qwen-2.5 32B and 72B stay near BF16 on OneRuler at 4-bit, while Llama-3.1 70B under BNB-nf4 lost between 32% and 66% depending on where in the paper the figure is quoted. [primary] — [arXiv 2505.20276v3](https://arxiv.org/html/2505.20276v3)
- 8-bit is not uniformly safe: FP8 on Qwen-2.5 32B is named as an exception to the "under 3%" Ruler result, and GPTQ-int8 on Llama-3.1 70B lost 11-13% on NoCha above 75K tokens. [primary] — [arXiv 2505.20276v3](https://arxiv.org/html/2505.20276v3)
- Constraint-satisfaction writing (CS4): AWQ-int4 and GPTQ between +0.8% and -0.3%, FP8 -1.8%, BNB-nf4 -1.0%; FP8 and BNB-nf4 losses grow with the number of constraints. [primary] — [arXiv 2505.20276v3](https://arxiv.org/html/2505.20276v3)
- Paper's recommendation: 8-bit is generally safe; use 4-bit with caution, especially BNB-nf4; evaluate per task and per model. [primary] — [arXiv 2505.20276v3](https://arxiv.org/html/2505.20276v3)
- Contrasting earlier result: a Red Hat / Neural Magic RULER study (Feb 2024) reported over 99% accuracy recovery for 4-bit and 8-bit from 4K to 64K, with INT W4A16 at 128K dropping to 85% (8B) and 88% (70B), and called 128K results noisy. [snippet] — [Red Hat Developer](https://developers.redhat.com/articles/2024/02/03/how-well-do-quantized-models-handle-long-context-tasks)

**FP8 / INT8 / W4A16 / AWQ / NVFP4**
- "Give Me BF16 or Give Me Death?" (over 500,000 evaluations, Llama-3.1 family): FP8 (W8A8-FP) preserves average accuracy within the margin of error; INT8 costs 1-3% per task when tuned; W4A16-INT is on par with INT8; a GPTQ variant beat AWQ on real-world tasks. [snippet] — [arXiv 2411.02355](https://arxiv.org/html/2411.02355v3)
- A separate 2024 study (up to 405B) found AWQ generally degraded less than GPTQ, so the AWQ-vs-GPTQ ranking differs between studies. [snippet] — [arXiv 2409.11055](https://arxiv.org/html/2409.11055v1)
- "Twice as Fast, Until It Isn't" (Nov 2026, 9B-20B models, vLLM and SGLang): batch-1 decoding is memory-bandwidth-bound so 4-bit weights roughly double speed (Qwen2.5-14B on A100: 2.12x); the gain disappears at large batch (1.02x at batch 256). It also says many published accuracy deltas, including every HumanEval delta, fall within sampling noise. [primary, abstract] — [arXiv 2611.04380](https://arxiv.org/abs/2611.04380)
- NVFP4 on GB10 needs the right kernels: about 1.1 tok/s on vanilla vLLM (emulation fallback) against 77.1 tok/s with FlashInfer CUTLASS kernels, same weights. [community, Aug 2026] — [NVIDIA forum, measured inference benchmarks](https://forums.developer.nvidia.com/t/measured-inference-benchmarks-on-a-single-dgx-spark-same-harness-across-ollama-llama-cpp-and-vllm-notes-data-published/379766)

**MoE vs dense**
- Older work (MoQE, FineQuant; translation models) found MoE expert layers more robust to low-bit quantization than dense FFN layers. [snippet] — [MoQE, arXiv 2310.02410](https://arxiv.org/abs/2310.02410), [FineQuant, arXiv 2308.09723](https://arxiv.org/pdf/2308.09723)
- QuantMoE-Bench (2024) says post-training quantization is less effective when applied directly to MoE models, and that attention layers need more precision than FFNs and shared experts more than token-conditioned experts. [snippet] — [arXiv 2406.08155](https://arxiv.org/html/2406.08155v2)
- 2026 community KL-divergence threads disagree with each other on whether MoE is more sensitive. [snippet, community] — [omlx discussion 945](https://github.com/jundot/omlx/discussions/945)

### Inferences
- A defensible floor from this evidence: Q4_K_M minimum for any size, never Q3 or legacy Q4_0; prefer Q5_K_M / Q6_K or Q8_0 where memory allows. For 24-32B models Q8_0 fits comfortably beside the vLLM server, so there is little reason to run them at 4-bit. For 50-70B models, memory (section 5) forces roughly Q4_K_M to Q5_K_M.
- The task here is long structured input with many hard constraints, which is the regime where the long-context paper found 4-bit losses largest and FP8 losses growing with constraint count. The battery should therefore include a same-model quant comparison (for example 32B at Q4_K_M vs Q8_0) on real-length inputs, not rely on short-benchmark deltas.
- Family matters more than bit-width in some cases (Qwen robust, Llama-3.1 70B fragile at 4-bit), so the quant check has to be per model.
- GGUF K-quants with importance matrices are not the same methods as BNB-nf4 or AWQ; BNB-nf4 was the worst method measured, so its numbers are an upper bound on harm, not a prediction for Q4_K_M.

### Gaps
- No published measurement of GGUF quants (any level) on long-context reading or on schema validity.
- No controlled MoE-vs-dense quantization study on current LLMs.
- No published guidance stating a minimum safe quant specifically for 24-32B or 50-70B models; the floor above is my inference.
- No accuracy evaluation of NVFP4 was found.

---

## 5. Long-context behaviour and memory

### Takeaway
Advertised context is not usable context: on a non-literal retrieval benchmark, 70B-class open models fall below 85% of their base score by 2K-4K tokens and to roughly half by 16K-32K. Memory is the smaller problem: a 70B model at 4-bit plus a 32K context fits beside the vLLM server, but 8-bit 70B does not.

### Cited Findings
- NoLiMa (ICML 2025; needle retrieval without literal keyword overlap). "Effective length" is the longest context where the model keeps at least 85% of its base score. Accuracy (%) [primary] — [NoLiMa README](https://raw.githubusercontent.com/adobe-research/NoLiMa/main/README.md):

| Model | Claimed | Effective | Base | 4K | 8K | 16K | 32K |
|---|---|---|---|---|---|---|---|
| Llama 3.3 70B | 128K | 2K | 97.3 | 81.5 | 72.1 | 59.5 | 42.7 |
| Llama 3.1 70B | 128K | 2K | 94.5 | 71.2 | 62.7 | 51.8 | 43.2 |
| Mistral Large 2 | 128K | 2K | 87.9 | 73.3 | 51.5 | 32.6 | 18.7 |
| Gemma 3 27B | 128K | <1K | 88.6 | 48.1 | 32.7 | 20.2 | 9.5 |
| Llama 4 Maverick | 1M | 2K | 90.1 | 68.8 | 49.0 | 34.3 | 24.5 |
| GPT-4o (reference) | 128K | 8K | 99.3 | 95.7 | 89.2 | 81.6 | 69.7 |

- The NoLiMa table has no Qwen models. [primary] — [NoLiMa README](https://raw.githubusercontent.com/adobe-research/NoLiMa/main/README.md)
- Chroma's "Context Rot" report (July 2025, 18 models) found performance becomes increasingly unreliable as input length grows and that standard needle-in-a-haystack understates the difficulty. [snippet] — [Chroma research](https://trychroma.com/research/context-rot)
- "Context Length Alone Hurts LLM Performance Despite Perfect Retrieval" reports 13.9%-85% degradation as input length grows, across 5 models, even when all relevant information is retrievable. [snippet] — [arXiv 2510.05381](https://arxiv.org/html/2510.05381v1)
- GB10 exposes about 121 GiB of the 128 GB as usable unified memory. [community] — [NVIDIA forum, measured inference benchmarks](https://forums.developer.nvidia.com/t/measured-inference-benchmarks-on-a-single-dgx-spark-same-harness-across-ollama-llama-cpp-and-vllm-notes-data-published/379766)
- "Spark's CPU, GPU, operating system, container runtime, model weights, and KV cache share one 128 GB memory pool"; vLLM's `--gpu-memory-utilization` is a fraction of that pool and must leave headroom for other processes. [primary] — [vLLM blog, DGX Spark, 2026-06-01](https://vllm.ai/blog/2026-06-01-vllm-dgx-spark)
- File sizes: Llama 3.3 70B Q4_K_M is 42.5 GB; gpt-oss-120b MXFP4 is 63.4 GB. [community] — [VerdictBits DGX Spark benchmarks](https://verdictbits.com/reviews/dgx-spark-benchmarks/)
- llama.cpp server: `-c` defaults to the model's trained context; `-np` defaults to auto; `--kv-unified` (one KV buffer shared across slots) is on by default when the slot count is auto. [primary] — [llama.cpp server README](https://raw.githubusercontent.com/ggml-org/llama.cpp/HEAD/tools/server/README.md)

### Inferences
- KV cache per token (my arithmetic, f16 cache: 2 x layers x KV heads x head dim x 2 bytes; architecture figures recalled from model configs, not re-verified today):
  - 70B Llama-style (80 layers, 8 KV heads, head dim 128): about 0.31 MiB per token, so about 5 GiB at 16K, 10 GiB at 32K, 20 GiB at 64K.
  - 32B Qwen-style (64 layers, 8 KV heads, head dim 128): about 0.25 MiB per token, so about 8 GiB at 32K.
  - Each candidate's real figure should be read from the llama.cpp load log, which prints the KV buffer size.
- Memory budget (my arithmetic): about 121 GiB usable, minus about 34 GiB for the vLLM server (10 GiB weights plus 24 GiB KV), minus the 16 GiB watchdog floor, leaves about 71 GiB for the synthesizer including OS and page cache.
  - 70B at Q4_K_M (42.5 GB) plus 32K context (about 10 GiB): fits with roughly 15 GiB spare.
  - 70B at Q5_K_M (about 50 GB by bits-per-weight estimate): fits at 16K-32K with little margin.
  - 70B at Q6_K (about 58 GB estimate) or Q8_0 (about 75 GB estimate): does not fit while the vLLM server is up.
  - 24-32B at Q8_0 (about 26-35 GB estimate): fits with 32K-64K context.
- Always pass an explicit `-c` (for example 32768) and `-np 1`. Leaving `-c` at the model default of 128K on a 70B model would allocate roughly 40 GiB of KV and trip the watchdog.
- Given the NoLiMa curve, inputs of tens of thousands of tokens are where 70B-class models already miss a large share of non-literal lookups. Mitigations to test: put the hard-constraint list at both the start and the end of the prompt, keep IDs literal so lookups are keyword matches, and prune the argument graph to stay under about 16K where possible. The battery needs a constraint-recall probe at realistic lengths (plant constraints at the start, middle and end and check each draft honours them).

### Gaps
- No NoLiMa-style results for the specific current 24B-70B candidates or for any Qwen model.
- No published per-token KV figures for the candidates; the figures above are computed, not measured.
- Page-cache behaviour on unified memory (whether the GGUF file is counted twice during load with `--no-mmap`) was not found documented; measure available memory during a load before trusting the budget.

---

## 6. Performance on DGX Spark / GB10

### Takeaway
Dense models are slow to generate on this hardware (about 4.8 tok/s for a 70B Q4, about 9.5 tok/s for a 32B Q4) but fast to read prompts (hundreds of tok/s), and MoE models are 5-10x faster at generation. Sequential load, run, unload with llama.cpp is realistic: loads take about 20-30 s with `--no-mmap` on a fixed kernel, against 10-15 minutes for a 120B safetensors load in vLLM.

### Cited Findings

**llama.cpp, dense models**
- Llama 3.3 70B Instruct Q4_K_M (42.5 GB), llama.cpp commit 338fce6, `llama-bench -fa on -p 2048 -n 32 -ub 2048`, mean of 3 runs, rented GB10, 27 Oct 2026 [community] — [VerdictBits](https://verdictbits.com/reviews/dgx-spark-benchmarks/):

| Context depth | Empty | 4K | 8K | 16K | 32K |
|---|---|---|---|---|---|
| Prompt tok/s | 433.42 | 402.98 | 379.32 | 337.50 | 280.79 |
| Generation tok/s | 4.78 | 4.63 | 4.51 | 4.29 | 3.92 |

- Llama 3.1 70B q4_K_M under Ollama: 4.42 tok/s generation (Ollama blog, v0.12.6, Oct 2025) and 4.58 tok/s (LMSYS, Oct 2025). Prompt speeds for the same model disagree widely: 1,911 vs 411 tok/s. [community, as tabulated by VerdictBits] — [VerdictBits](https://verdictbits.com/reviews/dgx-spark-benchmarks/)
- Llama 3.1 70B FP8 under SGLang: 803.54 tok/s prefill, 2.66 tok/s decode (LMSYS, 2,048 in / 2,048 out). [community] — [VerdictBits](https://verdictbits.com/reviews/dgx-spark-benchmarks/), original at [LMSYS blog](https://www.lmsys.org/blog/2025-10-13-nvidia-dgx-spark)
- Qwen3 32B q4_K_M under Ollama: 9.41 tok/s (Ollama blog) and 9.53 tok/s (LMSYS); prompt speed 705 vs 100 tok/s (sources disagree). Gemma 3 27B q4_K_M: 10.83 tok/s, prompt 834 tok/s. [community] — [VerdictBits](https://verdictbits.com/reviews/dgx-spark-benchmarks/)
- A forum thread states the Spark's memory bandwidth is 273 GB/s and that decode reads all weights once per token, so tok/s is bounded by bandwidth divided by model bytes. [snippet, community] — [NVIDIA forum](https://forums.developer.nvidia.com/t/trouble-with-llama-70b-3-3-instruct-fp8-model-at-3-tokens-per-second/360643)

**llama.cpp, MoE models (for contrast)**
- Same VerdictBits run, empty / 32K context: Qwen3-30B-A3B Q4_K_M (18.6 GB) 90.27 / 39.11 tok/s generation, 3,635 / 1,542 tok/s prompt; gpt-oss-120b MXFP4 (63.4 GB) 58.48 / 43.71 tok/s generation, 2,638 / 1,866 tok/s prompt. [community] — [VerdictBits](https://verdictbits.com/reviews/dgx-spark-benchmarks/)
- llama.cpp build b7941 (5 Feb 2026): Qwen3-Coder 30B-A3B Q8_0 61.06 / 30.21 tok/s generation; Nemotron 3 Super 120B-A12B Q4_K 19.94 / 19.45 tok/s. [community, as tabulated by VerdictBits from the llama.cpp project numbers] — [VerdictBits](https://verdictbits.com/reviews/dgx-spark-benchmarks/)
- Maintainer bench commands: `llama-bench -fa 1 -d 0,4096,8192,16384,32768 -p 2048 -n 32 -ub 2048 -mmp 0` and `llama-batched-bench -fa 1 -c 300000 -ub 2048 -npp 4096,8192 -ntg 32 -npl 1,2,4,8,16,32 --no-mmap`; build is `cmake -B build-cuda -DGGML_CUDA=ON`. [primary] — [llama.cpp discussion 16578](https://github.com/ggml-org/llama.cpp/discussions/16578)

**Load time and aarch64 / CUDA issues**
- gpt-oss-120b (59 GiB) load: 1 min 44 s on DGX OS kernel 6.11 (Oct 2025); 22 s cold with `--no-mmap` on a compiled 6.17.1 kernel; 27 s on kernel 6.14; mmap load 1 min 30 s even on 6.17.1 ("don't use it"). [community] — [llama.cpp discussion 16578](https://github.com/ggml-org/llama.cpp/discussions/16578)
- `GGML_CUDA_ENABLE_UNIFIED_MEMORY=1` reduced prompt and generation speed and lengthened load in the same tests. [community] — [llama.cpp discussion 16578](https://github.com/ggml-org/llama.cpp/discussions/16578)
- CUDA spin scheduling (PR 16585, Oct 2025) improved decode and applies to sm_121 (Spark). [primary/community] — [llama.cpp discussion 16578](https://github.com/ggml-org/llama.cpp/discussions/16578)
- vLLM on Spark: weight load for a 120B NVFP4 model took 10-15 minutes on the default safetensors path, and the first request needs about 25 s of JIT codegen. [primary] — [vLLM blog, DGX Spark](https://vllm.ai/blog/2026-06-01-vllm-dgx-spark)
- vLLM blog: moving `cu130-nightly` tags should be replaced by a pinned release tag, commit tag or digest; sm_121 builds should be validated specifically for Spark. [primary] — [vLLM blog, DGX Spark](https://vllm.ai/blog/2026-06-01-vllm-dgx-spark)

**vLLM throughput on Spark**
- Nemotron 3 Super 120B-A12B NVFP4, single Spark, median of three: 22.7-23.7 tok/s decode; prefill 1,636-1,884 tok/s for 1.8K-7.2K-token prompts; TTFT 3.85 s at 7,234 tokens. [primary] — [vLLM blog, DGX Spark](https://vllm.ai/blog/2026-06-01-vllm-dgx-spark)
- The same post says dense models "are less aligned with Spark's decode profile" and that above four concurrent decode streams "the per-token bandwidth tax can outweigh continuous-batching gains". [primary] — [vLLM blog, DGX Spark](https://vllm.ai/blog/2026-06-01-vllm-dgx-spark)
- Single-Spark comparison (Aug 2026, vLLM 0.26.1rc1 dev build): vLLM 4-bit single-stream 55-77 tok/s on MoE models; at 8 concurrent vLLM reached 116-313 tok/s aggregate while Ollama's aggregate equalled its single-stream rate (no batching). Concurrent figures varied by plus or minus 30% between runs. Prefill about 6,000 tok/s; a 27,000-token prompt prefilled in 3.6 s (MoE model). [community] — [NVIDIA forum](https://forums.developer.nvidia.com/t/measured-inference-benchmarks-on-a-single-dgx-spark-same-harness-across-ollama-llama-cpp-and-vllm-notes-data-published/379766)
- Dense 27B under vLLM on one Spark: roughly 65-105 tok/s FP8 and 88-134 tok/s NVFP4 across scenarios. These read as aggregate throughput, not single-stream; the thread was not opened. [snippet, community] — [NVIDIA forum, 27B NVFP4 vs FP8](https://forums.developer.nvidia.com/t/qwen3-8-27b-on-dgx-spark-using-vllm-nvfp4-vs-fp8-performance/380258)
- StorageReview (as tabulated by VerdictBits): Qwen3 Coder 30B-A3B FP8 under vLLM 46.5 tok/s at 1 request, 482.6 at 64. [community] — [VerdictBits](https://verdictbits.com/reviews/dgx-spark-benchmarks/)

**Other unified-memory hardware**
- Jetson AGX Thor, llama.cpp b6771 (Oct 2025): Qwen3-Coder-30B-A3B Q8_0 44.26 tok/s generation and 1,654 tok/s prompt, falling to 26.92 and 686 at 32K depth; gpt-oss-120b MXFP4 42.0 tok/s. [community] — [llama.cpp discussion 16578](https://github.com/ggml-org/llama.cpp/discussions/16578)
- AMD Strix Halo (ROCm), gpt-oss-120b MXFP4: about 1,000 tok/s prompt, 45-47 tok/s generation, 25 s load. [community] — [llama.cpp discussion 16578](https://github.com/ggml-org/llama.cpp/discussions/16578)

**Parallel slots in llama.cpp server**
- "values greater than 1 will allow for higher throughput with multiple parallel requests but the results will not be deterministic due to differences in rounding error" (server README, wording may vary by version). [snippet] — [llama.cpp server README](https://raw.githubusercontent.com/ggml-org/llama.cpp/HEAD/tools/server/README.md)
- One issue reports that `--parallel 1` still initialised 4 slots on some build. [snippet] — [llama.cpp issue tracker, via search](https://github.com/ggml-org/llama.cpp/issues/17989)
- Thor batched bench at 4,096-token prompts: aggregate throughput rose only from 1,241 to 1,573 tok/s between batch 1 and batch 32. [community] — [llama.cpp discussion 16578](https://github.com/ggml-org/llama.cpp/discussions/16578)

### Inferences
- Per-slate time, dense 70B Q4_K_M under llama.cpp (my arithmetic from the VerdictBits curve): a 20K-token prompt reads in about 60-70 s at about 300-340 tok/s; four drafts totalling about 2,000 output tokens take about 8 minutes at about 4.2 tok/s. Roughly 9-10 minutes per slate, so about 6 slates per hour.
- Dense 24-32B at Q4: about 9.5-11 tok/s, so about 3-4 minutes per slate. At Q8_0 expect roughly half that speed (file is about twice the size and decode is bandwidth-bound); this is a scaling estimate, not a measurement.
- An MoE candidate in the same total-parameter class would be several times faster. If any of the three candidates is MoE, its throughput should be estimated from the MoE rows, not the dense ones.
- Sequential load, run all prompts, unload is the realistic pattern: two 40-60 GB models cannot be resident together beside the vLLM server, and a 20-30 s load is negligible against minutes per slate.
- Use `-np 1`. Parallel slots add little for dense bandwidth-bound decode, multiply KV memory, and break determinism.
- Running the 70B models under vLLM instead offers no clear gain: FP8 70B (about 70 GB) does not fit the memory budget, the one dense 70B FP8 figure is 2.66 tok/s, loads take minutes, and a second vLLM instance competes with the pinned citizen server for the same pool. llama.cpp with GGUF is the lower-risk engine for the synthesizer models.
- The citizen vLLM server and the synthesizer share one memory-bandwidth budget, so synthesizer speed will drop while the citizen server is generating. Benchmarks above were all taken on an otherwise idle machine.
- Sustained multi-minute dense generation is the thermal worst case for this box; with a 95 C kill threshold, the battery should log temperature per run and the first long run should be watched.

### Gaps
- No published dense 49-70B numbers under vLLM on GB10 other than the single SGLang FP8 figure.
- No GB10 measurement of prompt processing on a real 10K-30K-token prompt for a dense 70B; the figures are 2,048-token batches at a given context depth.
- No GB10 `llama-batched-bench` results were on the page read (the maintainer's full tables are in `benches/dgx-spark/dgx-spark.md` in the repo, not opened).
- No published load time for a 42 GB dense GGUF on GB10; the 22-27 s figure is for a 59 GiB MoE file.
- No Apple M-series 128 GB numbers were collected.
- No measurements of llama.cpp speed while a vLLM server is active on the same GB10.
- No documented thermal-throttling data for long dense runs.

---

## 7. Determinism, reproducibility and what to log

### Takeaway
Neither engine promises bit-identical output across batch shapes. In llama.cpp, one slot, a fixed seed and prompt caching off is the reproducible configuration; in vLLM, online serving is reproducible only with batch invariance enabled, and only on the same hardware and vLLM version.

### Cited Findings
- vLLM: "vLLM does not guarantee the reproducibility of the results by default, for the sake of performance." [primary] — [vLLM reproducibility](https://docs.vllm.ai/en/latest/usage/reproducibility/)
- vLLM: "In V1, the `seed` parameter defaults to `0`", so results stay consistent per run even at temperature above 0; a seed cannot be un-specified. [primary] — [vLLM reproducibility](https://docs.vllm.ai/en/latest/usage/reproducibility/)
- vLLM: offline, set `VLLM_ENABLE_V1_MULTIPROCESSING=0` for deterministic scheduling or enable batch invariance; "In online mode, you can only enable batch invariance." [primary] — [vLLM reproducibility](https://docs.vllm.ai/en/latest/usage/reproducibility/)
- vLLM: "Even with the above settings, vLLM only provides reproducibility when it runs on the same hardware and the same vLLM version." [primary] — [vLLM reproducibility](https://docs.vllm.ai/en/latest/usage/reproducibility/)
- vLLM concurrent throughput varied plus or minus 30% between identical runs on a Spark, attributed to prefix-cache warming (a speed observation, not an output one). [community] — [NVIDIA forum](https://forums.developer.nvidia.com/t/measured-inference-benchmarks-on-a-single-dgx-spark-same-harness-across-ollama-llama-cpp-and-vllm-notes-data-published/379766)
- llama.cpp server: request `seed` defaults to `-1` (random). [primary] — [llama.cpp server README](https://raw.githubusercontent.com/ggml-org/llama.cpp/HEAD/tools/server/README.md)
- llama.cpp server: `cache_prompt` defaults to `true`, and the README warns it "can cause nondeterministic results" because logits may differ across batch sizes. [primary] — [llama.cpp server README](https://raw.githubusercontent.com/ggml-org/llama.cpp/HEAD/tools/server/README.md)
- llama.cpp: for a given seed and a varying number of slots the server's results are not deterministic, because llama.cpp does not produce bit-for-bit identical results when batch size changes. [snippet, maintainer PR discussion] — [llama.cpp PR 6835 overview](https://app.semanticdiff.com/gh/ggml-org/llama.cpp/pull/6835/overview)
- llama.cpp server exposes `/props` with `build_info` in the form "b(build number)-(build commit hash)", and per-response `timings`; the response `model` field is only the alias (the path is in `/props`). [primary] — [llama.cpp server README](https://raw.githubusercontent.com/ggml-org/llama.cpp/HEAD/tools/server/README.md)
- The long-context quantization paper ran all evaluations with greedy decoding at temperature 0.0. [primary] — [arXiv 2505.20276v3](https://arxiv.org/html/2505.20276v3)

### Inferences
- Reproducible llama.cpp configuration: `-np 1`, explicit `seed` per request, `cache_prompt: false` (or always the same cache state), fixed `-c`, `-b` / `-ub` and thread count, same binary, same GPU offload. Check the actual slot count in the startup log given the reported `--parallel 1` anomaly.
- Even so, bit-identical replay should be treated as "same machine, same build" only. The auditable record is therefore the stored output plus enough metadata to explain it, not a promise of regeneration.
- Minimum log record per generation:
  - Model: GGUF filename, sha256, size, quant label, source repo and revision.
  - Engine: llama.cpp `build_info` (build number and commit), CMake flags (CUDA, LLGuidance on or off), CUDA and driver version, kernel version.
  - Server launch line in full (`-c`, `-np`, `-ngl`, `-b`, `-ub`, `--no-mmap`, flash attention, reasoning flags, chat template source and its hash).
  - Request: full rendered prompt or its sha256 plus token count, all sampler settings (seed, temperature, top_k, top_p, min_p, repeat penalties, sampler order), `cache_prompt`, max tokens, the JSON schema or GBNF text and its sha256, thinking on/off and budget.
  - Response: raw text before any parsing (including any thinking block), finish reason, token counts, `timings`, schema-validation result and validator version, retry count.
  - Host: timestamp, available memory and temperature at start and end, whether the citizen vLLM server was active.
- For the pinned vLLM citizen server, log the image digest, the batch-invariance setting and the per-request seed; do not assume the default seed of 0 makes concurrent runs repeat.

### Gaps
- How to enable batch invariance in vLLM v0.35.0, its supported hardware (including GB10 / sm_121) and its speed cost were not read; the reproducibility page only links to the feature page.
- No measured run-to-run variance figures (for example, fraction of differing outputs at fixed seed) for llama.cpp or vLLM on GB10.
- Whether llama.cpp CUDA on aarch64 is bit-deterministic across repeated identical single-slot runs was not found documented; a 3x repeat test at fixed seed would answer it.
- The `system_fingerprint` field of llama.cpp chat responses was in the unread part of the README.
