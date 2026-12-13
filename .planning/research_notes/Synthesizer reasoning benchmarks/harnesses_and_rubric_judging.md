# Harnesses and rubric-based judging for a local reasoning screen (state as of December 2026)

Reading notes for the report writer:

- Every bullet under "Cited Findings" was read from the linked page in this research session unless it is marked **(search snippet only)**, which means it came from a search-result summary and the page itself was not opened.
- Arithmetic, design suggestions and anything recalled from background knowledge is under "Inferences" or "Gaps", and is flagged where it was not confirmed against a live source.
- No software was run. Nothing here is a measurement on the project's machine.

## 1. Evaluation harnesses

### Takeaway
Inspect AI (with inspect_evals) and lm-evaluation-harness are the two maintained, widely used harnesses that can drive an OpenAI-compatible chat endpoint and already contain MMLU-Pro, GPQA, BBH and LiveBench-style tasks; both are Python packages with no official Docker image found, so they would have to run inside a generic Python container. HELM went into maintenance mode in June 2026, OpenAI simple-evals was frozen in July 2025, and LiveBench's current release (2.0) is an agentic, amd64-only Docker harness, with the older question-answer benchmark frozen at tag `v1-final`.

### Cited Findings

**Inspect AI and inspect_evals**
- Inspect targets any OpenAI-compatible server with the model name form `openai-api/<provider-name>/<model-name>`; it reads `<PROVIDER_NAME>_API_KEY` and `<PROVIDER_NAME>_BASE_URL` from the environment (provider name upper-cased, hyphens to underscores). — [Inspect providers](https://inspect.aisi.org.uk/providers.html)
- Inspect also has named local providers: `llama-cpp-python/<model>` (base URL from `LLAMA_CPP_PYTHON_BASE_URL`, default `http://localhost:8000/v1`), `ollama/<model>` and vLLM (`VLLM_BASE_URL`). The docs page does not mention llama.cpp's own `llama-server` by name. — [Inspect providers](https://inspect.aisi.org.uk/providers.html)
- Reasoning handling: Inspect normalises reasoning into `ContentReasoning` blocks shown in their own region of the log viewer. It captures reasoning from a `reasoning` or `reasoning_content` field on the assistant message, from `<think></think>` tags in the text ("captures it automatically without any vLLM or SGLang configuration"), and from provider-specific APIs. Reasoning-token usage is recorded in `ModelUsage` when the server returns it. — [Inspect reasoning](https://inspect.aisi.org.uk/reasoning.html)
- Inspect options: `reasoning_effort` (provider-mapped; "a no-op" for open-weight models without adjustable effort), `reasoning_tokens` (deprecated), `reasoning_history` (`none`/`all`/`last`/`auto`). Thinking on or off for open-weight models is set separately through chat-template kwargs such as `enable_thinking`. — [Inspect reasoning](https://inspect.aisi.org.uk/reasoning.html)
- inspect_evals lists 201 evals (129 in-repo, 72 external). Present: GPQA, MMLU-Pro, Humanity's Last Exam, SimpleQA, BBH, BIG-Bench Extra Hard (bbeh), MuSR, LiveBench, WorldSense, LingOly, PAWS, AIME 2024/2025/2026, MATH (dataset noted as taken down after a DMCA notice). Not listed: ARC-AGI. — [inspect_evals listing](https://ukgovernmentbeis.github.io/inspect_evals/)
- inspect_evals is MIT licensed; install is `pip install inspect-evals` or `uv sync` from a checkout; recommended Python 3.11 or 3.12; Docker is not needed in general, only for evals that pull images (for example CyBench). Run form: `inspect eval inspect_evals/<task> --model <provider/model>`. — [inspect_evals repository](https://github.com/UKGovernmentBEIS/inspect_evals)
- Inspect's `epochs` parameter (repeat each question several times and average) is singled out by a statistics guide as the correct way to reduce chain-of-thought sampling variance. — [Statistical approach to model evals](https://www.anthropic.com/research/statistical-approach-to-model-evals)

**lm-evaluation-harness**
- Model types `local-completions` and `local-chat-completions` target servers that mirror the OpenAI Completions and ChatCompletions APIs; arguments include `base_url`, `num_concurrent` (default 1), `max_retries`. A `gguf` model type talks to a llama.cpp server's `/v1/completions` endpoint (`lm_eval --model gguf --model_args base_url=http://127.0.0.1:8080 --tasks ...`, needs a llama.cpp release from December 2024 or later). — [lm-evaluation-harness README](https://raw.githubusercontent.com/EleutherAI/lm-evaluation-harness/main/README.md)
- Chat-completion endpoints support `generate_until` tasks only. Loglikelihood and classic multiple-choice (logprob-scored) tasks such as MMLU work only with completion endpoints. Default `max_gen_toks` is 256 unless the task YAML sets it; default seed 1234. — [lm-eval API guide](https://raw.githubusercontent.com/EleutherAI/lm-evaluation-harness/main/docs/API_guide.md)
- `think_end_token` (July 2025) strips reasoning traces, but is documented only for the `hf`, `vllm` and `sglang` backends, not for `local-chat-completions`. The API guide has no mention of `reasoning_content` or think tags in API responses. — [lm-evaluation-harness README](https://raw.githubusercontent.com/EleutherAI/lm-evaluation-harness/main/README.md); [lm-eval API guide](https://raw.githubusercontent.com/EleutherAI/lm-evaluation-harness/main/docs/API_guide.md)
- Recent changes: base install no longer pulls `transformers`/`torch` (December 2025, backends are extras such as `lm_eval[api]`); CLI now has `run`, `ls`, `validate` subcommands; plugin registration added September 2026. The README does not mention Docker. — [lm-evaluation-harness README](https://raw.githubusercontent.com/EleutherAI/lm-evaluation-harness/main/README.md)
- The harness's BBH zero-shot CoT task uses `temperature: 0.0`, `do_sample: false`, stop strings `</s>`, `Q:`, `<|im_end|>`, exact match with case ignored, on the Hugging Face dataset `SaylorTwift/bbh`. — [lm-eval BBH template](https://raw.githubusercontent.com/EleutherAI/lm-evaluation-harness/main/lm_eval/tasks/bbh/cot_zeroshot/_cot_zeroshot_template_yaml)

**HELM**
- "HELM entered maintenance mode on June 1, 2026." Install is `pip install crfm-helm`. — [HELM docs](https://crfm-helm.readthedocs.io/en/latest/)
- Local servers are added through a model-deployment file with `client_spec.class_name` set to `helm.clients.vllm_client.VLLMChatClient` and a `base_url`. **(search snippet only)** — [HELM adding new models](https://crfm-helm.readthedocs.io/en/latest/adding_new_models/)
- HELM Capabilities uses MMLU-Pro, GPQA, IFEval, WildBench and Omni-MATH, each downsampled to 1,000 instances. The two multiple-choice tasks are scored by regex extraction from chain-of-thought output; WildBench and Omni-MATH are scored by an LLM judge. **(search snippet only)** — [HELM Capabilities post](https://crfm.stanford.edu/2025/03/20/helm-capabilities.html)

**OpenAI simple-evals**
- Frozen: since July 2025 it "will no longer be updated for new models or benchmark results"; it remains a reference implementation. Includes MMLU, MATH, GPQA, DROP, MGSM, HumanEval, SimpleQA, BrowseComp, HealthBench. MIT licensed. — [simple-evals README](https://raw.githubusercontent.com/openai/simple-evals/main/README.md)
- Philosophy: zero-shot chain-of-thought with simple instructions; few-shot and role-play prompts are described as carryovers from base-model evaluation. — [simple-evals README](https://raw.githubusercontent.com/openai/simple-evals/main/README.md)

**LiveBench**
- The current repository is LiveBench 2.0: Python 3.12 plus Docker on x86-64; "the images are amd64 only", so ARM machines run under emulation, which the README says is slow and may not work for every category. Categories are data_analysis, reasoning, coding, browser, design, research, long_agentic. Scored task sets are withheld ("a public task is a contaminated task"); only example tasks are public. Reasoning and data analysis are run with `python -m livebench.runners.quiz --suite reasoning` and graded by the v1 scorers. Code is Apache 2.0; leaderboard results CC BY 4.0. The v1 benchmark is frozen at tag `v1-final`. — [LiveBench README](https://raw.githubusercontent.com/LiveBench/LiveBench/main/README.md)
- v1 runner (`v1-final` tag): `python run_livebench.py --model <name> --bench-name live_bench/reasoning --livebench-release-option 2024-11-25`, with `--api-base` for OpenAI-compatible servers, `--api-key` / `--api-key-name`, `--model-display-name`, `--max-tokens` (default 4096), `--force-temperature`, `--parallel-requests`, and `--question-source jsonl` for local question files. Scoring is `gen_ground_truth_judgment.py` then `show_livebench_result.py`. "Local model inference is unmaintained"; the maintainers recommend an OpenAI-compatible server. The last release with all questions public is 2024-11-25; the 2025-04-25 release is not fully public. Six categories, 18 tasks. — [LiveBench v1-final README](https://raw.githubusercontent.com/LiveBench/LiveBench/v1-final/README.md)

**llama.cpp's own tools**
- `examples/llama-eval` is "a simple evaluation tool for llama.cpp with support for multiple datasets". It sends requests to one or more OpenAI-compatible endpoints (`--server`), supports GSM8K and AIME 2025 (math), HumanEval and ClassEval (code) and an agentic coding suite, and grades by `--grader-type regex`, `llm` or `exec`. Options include `--n_cases`, `--threads`, `--n_predict`, `--temperature`, `--top-p`, and `--dataset-source` (local `.jsonl` or a Hugging Face repo id). MMLU-Pro, GPQA and BBH are not mentioned. — [llama-eval README](https://github.com/ggml-org/llama.cpp/tree/master/examples/llama-eval)
- llama.cpp also has `llama-bench` and a k6-based server bench, but these measure speed, not answer quality. **(search snippet only)** — [llama-bench README](https://sources.debian.org/src/llama.cpp/7965%2Bdfsg-1/tools/llama-bench/README.md)
- `llama-server` reasoning controls: `--reasoning-format` (default `auto`; `none` leaves thoughts in `message.content`, `deepseek` puts them in `message.reasoning_content`, `deepseek-legacy` does both); `--reasoning on|off|auto`; `--reasoning-budget N` (-1 unrestricted, 0 immediate end, N>0 a token budget); per-request `chat_template_kwargs` such as `{"enable_thinking": false}` and `reasoning_effort`. Defaults: temperature 0.80, seed -1 (random), `n_predict` -1 (unlimited), prompt caching on (the docs warn cache reuse "can cause nondeterministic results"). Responses carry a `timings` object (`prompt_n`, `predicted_n`, per-second rates). — [llama.cpp server README](https://raw.githubusercontent.com/ggml-org/llama.cpp/master/tools/server/README.md)

**promptfoo and DeepEval**
- promptfoo can use a local OpenAI-compatible server as the grader for its model-graded assertions (`llm-rubric`, `g-eval`, `factuality`); the base URL must be the `/v1` root. `showThinking: false` only hides reasoning from promptfoo; thinking must be disabled server-side to save tokens. By default `llm-rubric` grades with an OpenAI model unless `--grader` overrides it. **(search snippet only)** — [promptfoo vLLM provider](https://promptfoo.dev/docs/providers/vllm); [promptfoo llm-rubric](https://www.promptfoo.dev/docs/configuration/expected-outputs/model-graded/llm-rubric/)
- DeepEval supports local OpenAI-compatible servers through `deepeval set-local-model` or a `LocalModel` object, and custom judges by subclassing `DeepEvalBaseLLM`; its `GEval` metric takes the judge as a `model` argument. **(search snippet only)** — [DeepEval vLLM integration](https://deepeval.com/integrations/models/vllm)

**Vendor wrappers**
- NVIDIA's evaluator wraps lm-evaluation-harness and others and has a `ResponseReasoningInterceptor` that strips `<think>…</think>` (and end-tag-only) reasoning and collects reasoning statistics. **(search snippet only)** — [NVIDIA evaluator: reasoning models](https://docs.nvidia.com/nemo/evaluator/latest/evaluation/run-evals/reasoning.html)

### Inferences
- For hidden-reasoning models behind `llama-server`, the cleanest path for any harness is to leave `--reasoning-format` at `auto`/`deepseek` so the answer arrives in `content` and the thoughts in `reasoning_content`. Inspect will log both. lm-evaluation-harness's chat-completions path has no documented reasoning handling, so it would score whatever is in `content` and silently discard the reasoning field; if the server were set to `none`, the answer regex would run over the thoughts as well.
- lm-evaluation-harness's 256-token default `max_gen_toks` would truncate nearly every thinking model unless raised per task.
- Neither Inspect nor lm-evaluation-harness was found to publish an official container image. Both can be installed inside a throwaway Python container that reaches the host's `llama-server` over the network, which keeps the project environment free of new packages. This was not tested.
- LiveBench 2.0 is a poor fit for this screen: it is agentic, its scored tasks are private, and its images are amd64-only. The v1 reasoning category (public 2024-11-25 questions, ground-truth scoring, `--api-base`) is the usable part, at the cost of being two years old and therefore more exposed to training-data contamination.
- `llama-eval` is the only harness here that is maintained by the serving project itself, but its dataset list (math and code) does not cover the reasoning benchmarks named in the brief.
- Acceptance: published model cards and leaderboards most often cite numbers produced with simple-evals-style prompts, the benchmark's own script, or lm-evaluation-harness; Inspect is the standard in the AI-safety evaluation community. This is a judgement from the sources above, not a measured survey.

### Gaps
- Licence of inspect_ai itself, lm-evaluation-harness, HELM, promptfoo and DeepEval was not confirmed in this session (background knowledge says MIT, MIT, Apache 2.0, MIT and Apache 2.0 respectively; verify before citing).
- Whether Inspect scorers exclude `ContentReasoning` from the text they score is not stated on the reasoning page; needs a check in the scorer docs.
- Whether lm-evaluation-harness has added reasoning handling for `local-chat-completions` after the README's July 2025 note was not confirmed.
- No documentation was found for wiring a local judge into HELM annotators.
- DeepEval's and promptfoo's Docker stories and their own "reasoning benchmark" bundles were not confirmed; both are application-testing tools rather than benchmark runners.
- Whether `llama-server`'s `max_tokens` counts reasoning tokens is not stated in the README text that was read (the last third of the page was not read).

## 2. Running multiple-choice and exact-match benchmarks with a standard-library script

### Takeaway
The official scoring code for MMLU-Pro, GPQA (simple-evals) and LiveBench v1 reasoning is a prompt string plus a few regular expressions, all reproducible with Python's `re`, `json`, `csv` and `urllib`. The comparability risks are in the details: which prompt, first or last regex match, what a failed extraction scores, option shuffling seed, and the data file format.

### Cited Findings

**MMLU-Pro (official `evaluate_from_api.py`)**
- Prompt: "The following are multiple choice questions (with answers) about {subject}. Think step by step and then output the answer in the format of "The answer is (X)" at the end." followed by few-shot examples formatted as `Question: …\nOptions: \nA. …\nB. …\nAnswer: <chain of thought>\n\n`; the shots are all validation-split items for the question's category; no system prompt. — [MMLU-Pro evaluate_from_api.py](https://raw.githubusercontent.com/TIGER-AI-Lab/MMLU-Pro/main/evaluate_from_api.py)
- Extraction chain: (1) `r"answer is \(?([A-J])\)?"`; (2) `r'.*[aA]nswer:\s*([A-J])'`; (3) `r"\b[A-J]\b(?!.*\b[A-J]\b)"` with DOTALL (last standalone letter). — [MMLU-Pro evaluate_from_api.py](https://raw.githubusercontent.com/TIGER-AI-Lab/MMLU-Pro/main/evaluate_from_api.py)
- Failed extraction is not scored as wrong: the script draws a random option (`random.seed(12345)`) and scores that guess. — [MMLU-Pro evaluate_from_api.py](https://raw.githubusercontent.com/TIGER-AI-Lab/MMLU-Pro/main/evaluate_from_api.py)
- Settings in the official script: temperature 0 and `max_tokens` 4000 for most API models. — [MMLU-Pro evaluate_from_api.py](https://raw.githubusercontent.com/TIGER-AI-Lab/MMLU-Pro/main/evaluate_from_api.py)
- The repository says it offers alternative extraction mechanisms and that they "have minor impact on the results"; third-party code differs on first-match versus last-match. **(search snippet only)** — [MMLU-Pro README](https://raw.githubusercontent.com/TIGER-AI-Lab/MMLU-Pro/main/README.md)

**GPQA (simple-evals reference implementation)**
- Data: a CSV at `https://openaipublic.blob.core.windows.net/simple-evals/gpqa_{variant}.csv`, default variant `diamond`. — [simple-evals gpqa_eval.py](https://raw.githubusercontent.com/openai/simple-evals/main/gpqa_eval.py)
- Options are `[Correct Answer, Incorrect Answer 1, 2, 3]` permuted with `rng.sample(range(4), 4)` from `random.Random(0)`; default `n_repeats = 4`, each repeat with its own permutation; one user message, no few-shot. — [simple-evals gpqa_eval.py](https://raw.githubusercontent.com/openai/simple-evals/main/gpqa_eval.py)
- Prompt begins "Answer the following multiple choice question. The last line of your response should be of the following format:" (remainder not captured verbatim in this session). Extraction regex: `(?i)Answer[ \t]*:[ \t]*\$?([A-D])\$?` applied with `re.search` (first match). No match scores 0. — [simple-evals common.py](https://raw.githubusercontent.com/openai/simple-evals/main/common.py); [simple-evals gpqa_eval.py](https://raw.githubusercontent.com/openai/simple-evals/main/gpqa_eval.py)
- simple-evals reports mean and standard deviation, with an optional 1,000-resample bootstrap standard deviation (unseeded). — [simple-evals common.py](https://raw.githubusercontent.com/openai/simple-evals/main/common.py)

**A widely cited third-party convention (Artificial Analysis)**
- Multiple-choice instruction: "The last line of your response should be in the following format: 'Answer: A/B/C/D' (e.g. 'Answer: A')."; MMLU-Pro uses the same structure with A to J. Primary regex: `(?i)[\*\_]{0,2}Answer[\*\_]{0,2}\s*:[\s\*\_]{0,2}\s*([A-Z])(?![a-zA-Z0-9])`, then fallbacks in order (LaTeX `\boxed{}`, "answer is", "answer is (", "D) …" choice format, "is the correct answer", standalone letter at end, letter plus period, letter plus non-word character); "the last match is always taken". GPQA Diamond and MMLU-Pro are scored pass@1 by regex. — [Artificial Analysis methodology](https://artificialanalysis.ai/methodology/intelligence-benchmarking)

**BBH**
- lm-evaluation-harness zero-shot CoT BBH: exact match with `ignore_case: true` and ignored patterns `\.$`, `,`, `\\`, newline and `"`; temperature 0; dataset `SaylorTwift/bbh`. — [lm-eval BBH template](https://raw.githubusercontent.com/EleutherAI/lm-evaluation-harness/main/lm_eval/tasks/bbh/cot_zeroshot/_cot_zeroshot_template_yaml)

**LiveBench v1 reasoning (example: web_of_lies_v2)**
- Extraction order: last `<solution>…</solution>` match; else bold `**…**` spans, keeping up to the last three words among yes/no/unknown; else the last `\boxed{}` (after mapping `\textbf{` and `\fbox{` to `\boxed{`); else the latest-occurring comma-joined triple of yes/no/unknown in plain text. Score is 1 on exact match with the lower-cased ground truth (or substring match when exactly three tokens were parsed), else 0. — [LiveBench v1 web_of_lies_v2 scorer](https://raw.githubusercontent.com/LiveBench/LiveBench/v1-final/livebench/process_results/reasoning/web_of_lies_v2/utils.py)

**Extraction sensitivity**
- A 2025 study reports that measured performance of reasoning models is "highly sensitive" to the answer-extraction rule and proposes "answer regeneration": one extra inference with the original prompt and output plus "Answer:" appended, extracting from that. — [Finding Answers in Thought Matters](https://arxiv.org/abs/2510.14773)

### Inferences
- Effort for a standard-library client is low: one function to POST chat completions with `urllib.request`, one prompt builder and one extractor per benchmark, a JSONL writer for per-item outputs. The scoring code above is under 50 lines per benchmark.
- Comparability traps to fix in advance: (a) MMLU-Pro official scoring gives a random guess (expected 10% credit) for unparseable output, while simple-evals and Artificial Analysis give 0; (b) MMLU-Pro official is 5-shot CoT, the others are zero-shot; (c) GPQA numbers depend on the shuffle seed and number of repeats; (d) first-match versus last-match changes results for models that restate options.
- A screen that subsamples 100 to 300 items is not directly comparable with published full-set numbers in any case; the value of using the official prompt and regex is that the method is recognisable and defensible, not that the numbers will match.
- For hidden-reasoning models, apply the regex to `message.content` only, and record `reasoning_content` alongside for publication.
- Data formats (background knowledge, not verified this session): MMLU-Pro's official release on Hugging Face is Parquet, which the standard library cannot read, so a one-off conversion to JSONL outside the project environment (for example inside a container) would be needed; the official GPQA release is gated and its authors ask that items not be republished in plain text, which matters for a project that publishes per-item outputs; BBH's original repository ships per-task JSON and few-shot CoT prompt text files.

### Gaps
- The complete simple-evals multiple-choice template was not captured verbatim; copy it from `common.py` rather than from these notes.
- The official BBH few-shot CoT prompt files and the extraction convention used in the original paper ("So the answer is …") were not fetched.
- GPQA's own repository baseline prompts and its redistribution terms were not fetched.
- LiveBench v1 default temperature was not confirmed from the README.
- Whether MMLU-Pro on Hugging Face still offers only Parquet was not checked.

## 3. Established rubric-based evaluation methods

### Takeaway
In the literature, "judging by rubric" means an evaluator (human or LLM) scoring a response against written criteria, either holistically on a 1 to 5 scale or analytically per criterion, usually with a reference answer. It is designed for outputs that cannot be checked programmatically; on problems with a correct answer, LLM judges have been shown to be barely better than chance unless they can solve the problem themselves, and rubric quality (not judge size) is the main bottleneck.

### Cited Findings

**G-Eval (2023)**
- LLM judge with chain-of-thought evaluation steps and a form-filling paradigm; with GPT-4 it reached Spearman 0.514 with human judgements on summarisation; the authors flag a possible bias of LLM evaluators towards LLM-generated text. — [G-Eval](https://arxiv.org/abs/2303.16634)

**FLASK (2023)**
- Defines 12 fine-grained skills; each instance is scored 1 to 5 per relevant skill by humans or an LLM, using the reference answer and skill-specific rubrics, with instance-specific rubrics for the 89 hardest items (FLASK-Hard). Reliability was studied on 200 instances with 10 human labellers; GPT-4 was the default evaluator. **(search snippet only)** — [FLASK](https://arxiv.org/abs/2307.10928v4)

**Prometheus 2 (2024)**
- Open-weight judges built on Mistral-7B-Instruct-v0.2 and Mixtral-8x7B-Instruct-v0.1, trained on 100K direct-assessment and 200K pairwise instances. Direct-assessment input is instruction, response, reference answer and a rubric with a description for each score 1 to 5; output is feedback then an integer score. Models are Apache 2.0. — [Prometheus 2](https://arxiv.org/html/2405.01535)
- Pearson correlation with GPT-4-1106 on FLASK: 0.617 (7B) and 0.659 (8x7B). With humans on FLASK: 0.555 for the 8x7B model, against 0.679 for GPT-4 with humans. Stated limits: only 1 to 5 Likert and A/B formats; agreement with humans is an indirect measure. — [Prometheus 2](https://arxiv.org/html/2405.01535)
- On JudgeBench (objective correctness), Prometheus 2 scored 34.86% (7B) and 40.29% (8x7B), below the 50% level of a coin flip under that benchmark's consistency rule. — [JudgeBench](https://arxiv.org/html/2410.12784v2)

**JudgeBench (2024)**
- 350 response pairs (154 knowledge, 98 reasoning, 56 math, 42 coding) built from MMLU-Pro, LiveBench and LiveCodeBench; each pair has one objectively correct and one incorrect response; each pair is judged twice with order swapped and inconsistent verdicts count as wrong. — [JudgeBench](https://arxiv.org/html/2410.12784v2)
- Accuracy: vanilla GPT-4o 50.86%; GPT-4o with the Arena-Hard prompt 56.57%; Claude 3.5 Sonnet 64.29%; o1-preview 75.43%; Llama-3.1-70B-Instruct 52.29%; fine-tuned Skywork judge (70B) 57.43%; reward model Skywork-Reward-Gemma-2-27B 64.29%. — [JudgeBench](https://arxiv.org/html/2410.12784v2)
- A model's accuracy as a judge closely tracks its accuracy as a solver (GPT-4o 54.57 solver, 56.57 judge; Claude 3.5 Sonnet 64.57 and 64.29); the authors conclude that verifying is highly correlated with being able to solve. — [JudgeBench](https://arxiv.org/html/2410.12784v2)

**HELM**
- HELM Capabilities scores multiple-choice scenarios by regex and uses LLM judges only for free-form scenarios (WildBench, Omni-MATH). **(search snippet only)** — [HELM Capabilities post](https://crfm.stanford.edu/2025/03/20/helm-capabilities.html)

**Humanity's Last Exam**
- Grading is answer matching by a judge model, not a rubric over reasoning: the judge (default `o3-mini-2025-01-31`) fills a structured form with `extracted_final_answer`, `reasoning`, `correct` (yes/no) and `confidence`; it is told not to solve the problem and to answer "no" on any inconsistency or ambiguity. Accuracy is reported with a 95% Wald interval, `1.96 * sqrt(acc * (100 - acc) / n)`, plus a binned calibration error. — [HLE run_judge_results.py](https://raw.githubusercontent.com/centerforaisafety/hle/main/hle_eval/run_judge_results.py)

**Autorubric (2026) and RubricBench (2026)**
- Autorubric is an MIT-licensed Python framework that packages rubric practice: analytic rubrics by default; binary (MET/UNMET), ordinal (with behavioural anchors) and nominal criteria; weights and penalties; a CANNOT_ASSESS abstention; few-shot calibration; multi-judge ensembles; option-order shuffling with a per-item seed; one LLM call per criterion to limit halo effects; mandatory explanations. It reports Cohen's kappa, quadratic-weighted kappa and Spearman. It does not mitigate verbosity bias. — [Autorubric](https://arxiv.org/html/2603.00077)
- Autorubric results: on a 100-item chatbot benchmark, a binary factual-accuracy criterion reached 87.0% exact agreement (kappa 0.642); ordinal criteria reached 38 to 58% exact but 85 to 93% adjacent agreement; overall Spearman 0.810 with a +0.170 leniency bias. Judge family dominated configuration effects: pooled exact accuracy 60.4% (Gemini-3-Flash), 51.0% (GPT-5.4-nano), 19.4% (Llama-3.1-8B). In another task the ranking of the top two systems changed with the judge; inter-judge kappa was 0.53. — [Autorubric](https://arxiv.org/html/2603.00077)
- RubricBench: 1,147 pairwise comparisons with expert-written rubrics of atomic yes/no checks. Human-written rubrics beat model-generated rubrics by about 22 to 28 points across seven judges (for example 57.8% to 84.9% for one judge). Generated rubrics recovered 26 to 54% of human criteria and had 54 to 76% hallucinated criteria. The authors conclude "rubric mis-specification emerges as the dominant bottleneck". Open-weight judges without rubrics scored 44 to 55%. — [RubricBench](https://arxiv.org/html/2603.01562v2)

**Reasoning-chain metrics**
- ROSCOE is a suite of unsupervised scores for step-by-step reasoning covering semantic consistency, logicality, informativeness, fluency and factuality, validated by correlation with human-annotated error types. **(search snippet only)** — [ROSCOE](https://arxiv.org/abs/2212.07919)
- ReCEval scores reasoning chains reference-free on correctness and informativeness, using NLI models and information gain per step; reported correlation with human-annotated overall quality is low in absolute terms (0.36 on GSM-8K, 0.22 on DROP). **(search snippet only)** — [ReCEval](https://arxiv.org/html/2304.10703v2)
- SocREval reports that a prompted GPT-4 judge correlates better with human judgement of reasoning quality than ROSCOE and ReCEval, improving overall-quality correlation from 0.40 to 0.58. **(search snippet only)** — [SocREval](https://arxiv.org/pdf/2310.00074)

**Bias surveys**
- A 2024 study quantifies 12 bias types in LLM judges with an automated perturbation framework and finds significant biases persist in advanced models on specific tasks. — [Justice or Prejudice?](https://arxiv.org/abs/2410.02736)
- Two 2026 surveys treat rubrics as a unifying evaluation framework and list open problems including rubric reward hacking and bias. **(search snippet only)** — [From Holistic Evaluation to Structured Criteria](https://arxiv.org/html/2606.08625); [Rubrics survey](https://8421bcd.github.io/_pages/Rubrics_Survey.pdf)

### Inferences
- The owner's phrase "judging reasoning by rubric" maps onto two different things in the literature: (1) rubric judging of the final response (G-Eval, FLASK, Prometheus, Autorubric), and (2) scoring the reasoning chain itself (ROSCOE, ReCEval, SocREval). The second has weak human correlations even with frontier judges, and for hidden-reasoning models the chain may be summarised, absent or unfaithful.
- For tasks with a checkable answer, exact-match scoring is both cheaper and more reliable than any rubric judge found here; the JudgeBench figures say a judge of the candidates' own size class would add noise rather than signal on reasoning correctness.
- If a rubric is used, the evidence favours: human-written criteria, analytic binary or anchored-ordinal criteria, one criterion per call, a reference answer, order shuffling, a published judge prompt, and reporting inter-judge kappa. All of this is implementable without a framework.
- Autorubric is the closest thing to an "established tool" for rubric judging in 2026, but it is a Python package and its paper shows a small open-weight judge performing far worse than API judges.

### Gaps
- FLASK's correlation figures, ROSCOE's and ReCEval's details were not read from the papers themselves in this session.
- The 12 bias names in the 2024 bias study were not captured.
- HELM's judge prompts and rubric text for WildBench and Omni-MATH were not found.
- No 2025 to 2026 study was found that validates a rubric for reasoning-trace quality against human raters at scale.

## 4. Which judge to use, if one is needed

### Takeaway
The evidence leans towards a judge that is at least as capable as the models judged, from a different model family, and ideally a small panel from disjoint families; open-weight judges trail frontier API judges in most direct comparisons found. Self-preference is real but partly confounded with genuine quality.

### Cited Findings
- Judging ability tracks solving ability; mid-2024 frontier models scored 51 to 64% on objective-correctness pairs and only a reasoning model reached 75%. Llama-3.1-70B scored 52.29%. — [JudgeBench](https://arxiv.org/html/2410.12784v2)
- A panel of smaller judges from disjoint model families outperformed a single large judge across three settings and six datasets, was over seven times cheaper, and showed less intra-model bias. — [Panel of LLM evaluators](https://arxiv.org/abs/2404.18796)
- A weaker judge "will give an increasingly poor signal as the gap in performance between the two models increases", but a weaker judge with good human-written references can agree with annotators better than a stronger judge with synthetic references. **(search snippet only)** — [No Free Labels](https://arxiv.org/html/2503.05061v1)
- Theory: when the judge is less accurate than the evaluated model, debiasing cannot fully repair the estimate; the best case is roughly a doubling of effective sample size. **(search snippet only)** — [arXiv 2410.13341](https://arxiv.org/pdf/2410.13341v3)
- Self-preference: stronger models show more self-preference, much of which aligns with genuinely better outputs; the harmful part appears when the judge's own answer is wrong. **(search snippet only)** — [Do LLM Evaluators Prefer Themselves for a Reason?](https://arxiv.org/html/2504.03846v3)
- A 2026 paper argues that evaluator uncertainty accounts for 89.6% of measured self-preference on average and that many reported effects lose significance under a proper null. **(search snippet only)** — [arXiv 2604.22891](https://arxiv.org/html/2604.22891)
- Open-weight versus API judges against human ratings in one audio-language evaluation (197 items): Qwen-2.5-32B 72.4%, Llama-3.3-70B 68.6%, Llama-3.1-8B 51.2%, Claude 4 Sonnet 76.8%, GPT-4o highest; the search summary notes the source table is internally inconsistent. **(search snippet only)** — [AHELM](https://arxiv.org/pdf/2508.21376)
- Fine-tuned judges go stale: they "struggle to evaluate newer, stronger model responses". **(search snippet only)** — [Shelf life of fine-tuned judges](https://arxiv.org/html/2509.23542v1)
- A 2026 stress test reports some moderately sized open models matching premium judges on reliability, and formatting perturbations hurting more than semantic ones; described as preliminary. **(search snippet only)** — [Judge Reliability Harness](https://arxiv.org/pdf/2603.05399)
- Judge choice can flip rankings: in one Autorubric experiment a gap between two systems was significant under one judge and not under another. — [Autorubric](https://arxiv.org/html/2603.00077)
- Running statistics on raw LLM-judge scores inflates false positives; corrections using a small human-labelled set (prediction-powered inference) are proposed. — [evalstats paper](https://arxiv.org/abs/2609.35815)

### Inferences
- In this project every available local judge is in the same size class as the candidates (20B to 70B), and some candidates would be judging their own family. On the evidence above that is the weakest configuration: a peer-level judge on reasoning correctness is near chance, and same-family judging invites the self-preference objection even if the true effect is small.
- If a judge is unavoidable, the defensible local design is a panel of three judges from different families, none judging its own family, with a human-labelled calibration subset (30 to 50 items) to report judge-human agreement. A frontier API judge would be stronger but conflicts with a local-only setup and adds a dependency.
- Restricting the judge to answer matching against a reference (the HLE pattern) asks much less of it than judging reasoning quality, and is where open-weight judges are most likely to be adequate.

### Gaps
- No head-to-head 2026 study was found of an open-weight panel versus a frontier API judge on reasoning tasks.
- The panel paper's member models and agreement figures were not read beyond the abstract.
- Several findings in this section rest on search-result summaries and should be opened before being quoted.

## 5. Statistical practice for a small screen

### Takeaway
Run every model on the identical items, analyse paired per-item differences, and report intervals suited to small samples (Wilson or Bayesian rather than plain CLT or bootstrap). With 100 to 300 items, expect intervals of roughly ±6 to ±10 points on a single score, so a screen can separate tiers but not rank 18 models finely; fix the items, prompts, parsing, exclusion rules and ranking rule in a dated, committed file before any scoring.

### Cited Findings
- Five recommendations from a widely cited statistics guide: (1) report the standard error of the mean and a 95% interval (mean ± 1.96 SEM); (2) cluster standard errors when questions are grouped (clustered errors were over three times larger on popular evals); (3) reduce within-question variance by resampling chain-of-thought answers several times and averaging per question; (4) analyse paired differences, since models answer the same questions and frontier models' per-question scores typically correlate at 0.3 to 0.7; report mean difference, standard error, interval and correlation; (5) use power analysis to set the number of questions. — [Statistical approach to model evals](https://www.anthropic.com/research/statistical-approach-to-model-evals); [Adding Error Bars to Evals](https://arxiv.org/abs/2411.00640)
- CLT-based intervals "fail to give adequate uncertainty estimates" on small benchmarks and collapse to zero width when a model scores 0 or 1; the recommended replacements are Wilson score or Bayesian (Beta-Bernoulli) intervals. **(search snippet only)** — [Don't Use the CLT in LLM Evals With Fewer Than a Few Hundred Datapoints](https://arxiv.org/abs/2503.01747)
- A 2026 paper on small-sample evaluation (N < 100) warns against bootstrap intervals in that regime, gives recommendations on family-wise error correction, and notes that raw LLM-judge scores inflate false positives. — [evalstats paper](https://arxiv.org/abs/2609.35815)
- Wilson and Jeffreys intervals had the best coverage for binary metrics from n = 10 to 100 in that paper. **(search snippet only)** — [evalstats paper](https://arxiv.org/pdf/2609.35815)
- Humanity's Last Exam reports a plain 95% Wald interval. — [HLE run_judge_results.py](https://raw.githubusercontent.com/centerforaisafety/hle/main/hle_eval/run_judge_results.py)
- simple-evals runs GPQA with 4 repeats per question (re-shuffled options); Artificial Analysis runs 1 to 10 repeats depending on the benchmark (10 for AIME 2025). — [simple-evals gpqa_eval.py](https://raw.githubusercontent.com/openai/simple-evals/main/gpqa_eval.py); [Artificial Analysis methodology](https://artificialanalysis.ai/methodology/intelligence-benchmarking)
- HELM Capabilities downsamples each scenario to 1,000 instances. **(search snippet only)** — [HELM Capabilities post](https://crfm.stanford.edu/2025/03/20/helm-capabilities.html)
- Pre-registration practice in recent LLM evaluation papers: commit in advance the datasets, configurations, decoding parameters, output-parsing and exclusion rules, dependent variables and thresholds; hash and archive the criteria file before measurements; never lower thresholds, re-specify statistics or add seeds after seeing data; label later changes as post-registration; pre-commit stop conditions for failures. A structured template (PREP-Eval) exists. **(search snippet only)** — [Preregistering for the Next LLM](https://arxiv.org/pdf/2606.27687); [VERITYGATE](https://arxiv.org/pdf/2610.00833); [PREP-Eval](https://prep-eval.github.io/prep-eval/mi_paper.pdf)
- Statistical methods for choosing a metric threshold in advance are covered in a 2024 paper. **(search snippet only)** — [How to Choose a Threshold](https://arxiv.org/pdf/2412.12148)

### Inferences
- Worked numbers (own arithmetic, binary scoring, accuracy near 50%): 95% half-width is about ±9.8 points at n = 100, ±6.9 at n = 200, ±5.7 at n = 300. For a paired difference between two models whose per-item scores correlate at 0.5, the half-width is about the same as the single-score figure (±6.9 points at n = 200); at correlation 0 it is about ±9.8.
- With 18 models there are 153 pairwise comparisons, so some "significant" gaps will be false positives without correction. A tier rule fixed in advance (for example: a model stays in the top tier unless its paired interval against the best model excludes zero) is more honest than a strict ranking.
- Everything needed (Wilson interval, exact McNemar or sign test on discordant pairs, paired standard error, Holm correction) can be written with Python's `math`, `statistics` and `random` modules; no package is required.
- Multiple seeds only matter if sampling is on. At temperature 0 with one server slot, a second run mostly measures nondeterminism from caching and numerics; with sampled decoding, three or more repeats per item (averaged per item first, then analysed across items) follows the guidance above, at proportional time cost.
- If items come from several benchmarks or share a passage or template, treat the group as a cluster when computing errors.
- The project's existing habit of committing result files and checkpoints gives a natural timestamped pre-registration: commit the protocol file before the first scored run.

### Gaps
- No source gives a recommended item count specifically for a screening (as opposed to ranking) purpose; the power analysis has to be done for the project's own minimum difference of interest.
- The small-sample position paper and the pre-registration sources were not read in full.

## 6. Token budgets and fairness between thinking and non-thinking models

### Takeaway
There is no single standard. Practice ranges from a fixed cap for everyone (4,000 to 4,096 tokens in older benchmark scripts) to "maximum allowed" for reasoning models; truncated answers are normally scored as wrong, and published studies show that rankings change with the budget. The cap, the truncation rate per model and a finished-items-only analysis should all be reported.

### Cited Findings
- Older benchmark scripts use a fixed cap: MMLU-Pro 4,000 tokens; LiveBench v1 default 4,096 unless overridden per model. — [MMLU-Pro evaluate_from_api.py](https://raw.githubusercontent.com/TIGER-AI-Lab/MMLU-Pro/main/evaluate_from_api.py); [LiveBench v1-final README](https://raw.githubusercontent.com/LiveBench/LiveBench/v1-final/README.md)
- Artificial Analysis: 16,384 output tokens for non-reasoning models; for reasoning models the "maximum output tokens allowed, as disclosed by model creators". — [Artificial Analysis methodology](https://artificialanalysis.ai/methodology/intelligence-benchmarking)
- OpenAI's reference results report reasoning models at named effort levels (for example o3-mini at "medium", some at low and high) rather than at a token cap. — [simple-evals README](https://raw.githubusercontent.com/openai/simple-evals/main/README.md)
- A 2026 paper on budget-dependent rankings scores a response that hits the cap as incorrect, finds truncation rates differ widely (one 32B thinking model was truncated on 59.7% of GPQA items at a 4,096-token budget, a 70B non-thinking model on 0.5%), and adds a "stop-only" analysis restricted to items each model finished. **(search snippet only)** — [Who Thinks Best Depends on How Long You Let Them](https://arxiv.org/pdf/2608.12150)
- An 8K cap truncated about 42% of one 32B reasoning model's chains against about 5% at 16K. **(search snippet only)** — [TuRTLe](https://arxiv.org/pdf/2504.01986)
- Thinking could not be capped independently of total output for one open-weight reasoning model: lowering the total budget raised empty outputs from 11% to 77%. **(search snippet only)** — [PBEBench](https://arxiv.org/pdf/2505.23126)
- Another benchmark raised truncation length to 120K tokens for several thinking models to avoid "false evaluation failures". **(search snippet only)** — [LongBench Pro](https://arxiv.org/pdf/2601.02872)
- Measured token use of one open-weight thinking model: 4,517 tokens per request on average for three-digit multiplication under a 38,912-token limit; in a 10-query sample 33,686 reasoning tokens against 3,536 answer tokens (about 9.5% visible). — [Benchmarking reasoning models](https://rocm.blogs.amd.com/artificial-intelligence/benchmark-reasoning-models/README.html)
- Vendor guidance: raise max tokens substantially for reasoning tasks because the limit covers both the trace and the answer, and check whether reasoning finishes within it. **(search snippet only)** — [NVIDIA evaluator: reasoning models](https://docs.nvidia.com/nemo/evaluator/0.2.5/evaluation/run-evals/reasoning.html)
- `llama-server` offers `--reasoning-budget N` (with an optional injected message when the budget runs out), `--reasoning off`, and per-request `chat_template_kwargs`; a chat-completions response ending on the cap is reported through the stop reason. — [llama.cpp server README](https://raw.githubusercontent.com/ggml-org/llama.cpp/master/tools/server/README.md)

### Inferences
- Three defensible policies, each with a cost: (a) one generous cap for all (for example 16K to 32K total output within the 64K context), truncation scored wrong, truncation rate reported; (b) each model in its vendor-recommended mode with its own cap, which is closest to how labs report but makes budgets unequal; (c) thinking disabled for all, which is equal but tests a mode the thinking models were not built for. Policy (a) is the one most consistent with the cited practice of counting truncation as wrong.
- Whatever the policy, record per item: finish reason, reasoning tokens, answer tokens and wall time. A "finished items only" secondary table protects against the criticism that the cap, not reasoning ability, decided the ranking.
- The 64K context bounds prompt plus reasoning plus answer; with few-shot prompts of a few thousand tokens there is room for caps up to about 32K, but the slowest models make such caps expensive (see section 9).

### Gaps
- Artificial Analysis's policy on truncated responses was not found in the portions of its methodology page that were read.
- No benchmark maintainer statement was found that standardises thinking budgets for open-weight models.
- How `llama-server` reports a cap hit inside the reasoning phase (empty `content` with finish reason `length`) is expected but was not confirmed from the docs.

## 7. Sampling settings

### Takeaway
Benchmark scripts written for non-reasoning models use temperature 0; evaluators of reasoning models commonly use the vendor-recommended sampling (around 0.6) because greedy decoding is discouraged for several thinking models. Either is defensible if fixed in advance and applied by a stated rule; `llama-server`'s defaults (temperature 0.8, random seed) must be overridden explicitly.

### Cited Findings
- Artificial Analysis: "Temperature: 0 for non-reasoning models, 0.6 for reasoning models (unless another temperature is recommended by the model lab)". — [Artificial Analysis methodology](https://artificialanalysis.ai/methodology/intelligence-benchmarking)
- MMLU-Pro's official script uses temperature 0 for standard API models and sets no temperature for the reasoning model it supports. — [MMLU-Pro evaluate_from_api.py](https://raw.githubusercontent.com/TIGER-AI-Lab/MMLU-Pro/main/evaluate_from_api.py)
- lm-evaluation-harness BBH: `temperature: 0.0`, `do_sample: false`. — [lm-eval BBH template](https://raw.githubusercontent.com/EleutherAI/lm-evaluation-harness/main/lm_eval/tasks/bbh/cot_zeroshot/_cot_zeroshot_template_yaml)
- `llama-server` defaults are temperature 0.80 and seed -1 (random); prompt-cache reuse "can cause nondeterministic results". — [llama.cpp server README](https://raw.githubusercontent.com/ggml-org/llama.cpp/master/tools/server/README.md)
- With sampled decoding, resampling each question several times and averaging per question is the recommended way to control the added variance. — [Statistical approach to model evals](https://www.anthropic.com/research/statistical-approach-to-model-evals)
- simple-evals handles variance on GPQA by repeating each question 4 times with reshuffled options. — [simple-evals gpqa_eval.py](https://raw.githubusercontent.com/openai/simple-evals/main/gpqa_eval.py)

### Inferences
- A rule that mirrors published practice: temperature 0 for non-thinking models; the model card's recommended sampling for thinking models, with a fixed seed per item and repeat. The alternative, temperature 0 for all, is simpler and more reproducible but departs from several vendors' guidance for thinking models and can cause repetition loops in long reasoning.
- If sampling is used for any model, single-run scores on 100 to 300 items carry extra noise on top of the item-sampling noise in section 5, so at least a few repeats for those models, or a clear statement that scores are single-sample, is needed.
- Send `temperature`, `top_p`, `top_k`, `seed` and `max_tokens` explicitly in every request and log them with each item, since server defaults are not evaluation-safe.

### Gaps
- No systematic 2026 comparison was found of temperature 0 versus model-card sampling on reasoning benchmarks for open-weight thinking models.
- Individual model cards' recommended settings were not collected (model-specific, outside this scope).

## 8. Published results for GGUF and 4-bit quantised models, and community leaderboards

### Takeaway
Published evidence suggests Q4_K_M costs mid-size and larger models little on knowledge and reasoning benchmarks (roughly zero to three points, often within noise), with larger losses for small models. Community leaderboards for quantised local models exist but none has been formally audited; the more careful ones measure divergence from the full-precision model rather than task accuracy.

### Cited Findings
- An Apple-Silicon study reports one 8B-class model at 54.2 on MMLU with Q4_K_M against 55.9 at BF16, and GGUF and MLX 4-bit variants losing 1.2 to 3.3 MMLU points. **(search snippet only)** — [arXiv 2610.31479](https://arxiv.org/pdf/2610.31479)
- A 2026 preprint reports Q4_K_M matching or slightly exceeding BF16 on a 36B and a 32B model on a multi-benchmark average including MMLU-Pro and GPQA Diamond, with much smaller models losing 5 to 7 points; it notes that short-context benchmarks do not establish accuracy at the full served context. **(search snippet only)** — [arXiv 2611.21003](https://arxiv.org/pdf/2611.21003)
- A study of 13 llama.cpp quantisation configurations on one 8B checkpoint measures both benchmark loss and perplexity increase; an MMLU-Pro study over eight models finds higher precision better with diminishing returns. **(search snippet only)** — [arXiv 2601.14277](https://arxiv.org/pdf/2601.14277); [arXiv 2605.19645](https://arxiv.org/pdf/2605.19645.pdf)
- One newsletter benchmarked 15 GGUF builds of a 27B-class model on 950 prompts from MMLU-Pro, LiveCodeBench and GPQA Diamond, treating a build as acceptable above 95% of BF16 accuracy, and notes that a GGUF sometimes scores above BF16 purely from sampling and benchmark variance. **(search snippet only; paywalled)** — [GGUF benchmark Q4 to Q1](https://kaitchup.substack.com/p/qwen38-27b-gguf-benchmark-q4-to-q1); [Leaderboard for quantised versions](https://kaitchup.substack.com/p/the-kaitchup-index)
- A community benchmark ranks GGUF builds by KL divergence and top-1 token agreement against the BF16 model over about 250,000 tokens in six categories (including documents up to about 30K tokens), using the model's own chat template; it says KL values of 0.01 to 0.03 reported elsewhere for Q4_K_M come from easier, short-context text and that harder inputs give higher values. — [GGUF quality benchmark methodology](https://localbench.substack.com/p/gguf-benchmark-methodology)
- An early (2024) vendor leaderboard for low-bit quantised models was motivated by the lack of accuracy results for most quantised models. **(search snippet only)** — [Low-bit quantised open LLM leaderboard](https://intel.com/content/www/us/en/developer/articles/technical/low-bit-quantized-open-llm-leaderboard.html)
- Provenance warnings: a community report of possibly mislabelled GGUF quantisations, and an aggregator that marks some scores as approximations collected from forum threads and model cards. **(search snippet only)** — [Mislabelled GGUF report](https://0dev.duckdns.org/en/posts/reddit-user-exposes-potentially-mislabeled-gguf-model-quantizations-by-atomicchat); [Quantisation impact leaderboard](https://awesomeagents.ai/leaderboards/llm-quantization-impact-leaderboard/)
- The main commercial index describes testing through model API providers and says nothing about quantised or self-hosted models. — [Artificial Analysis methodology](https://artificialanalysis.ai/methodology/intelligence-benchmarking)

### Inferences
- Published full-precision scores for the 18 candidates are a reasonable prior for the ranking, but not a substitute for the screen: quantisation loss differs by model and by who built the GGUF, and the evidence above is mostly from single model families.
- A screen run on Q4_K_M files should name the exact GGUF file (repository, file name, hash) per model, since build provenance is a known source of variation.
- No community leaderboard found can be cited as an authoritative source of reasoning scores for quantised 20B to 70B models. They are useful for sanity checks only.
- The warning that short-context benchmarks do not establish behaviour at full context applies here: a 64K-context deployment is not validated by short benchmark items.

### Gaps
- Almost every finding in this section is from search-result summaries of preprints or newsletters; none was read in full and model names and dates were not verified.
- No peer-reviewed 2026 study was found isolating Q4_K_M's effect on GPQA or on thinking-mode reasoning specifically.
- No formal audit of any community quantisation leaderboard was found.

## 9. Time and token estimate for 100 to 300 items across 18 models

### Takeaway
Output tokens dominate. Non-thinking models at moderate speed finish a 200-item set in about an hour each; slow thinking models can take most of a day each. A realistic mixed fleet of 18 lands at several days of sequential compute for 200 items, driven almost entirely by the slowest thinking models, and a rubric judge pass adds roughly another day or more.

### Cited Findings
- Only measured token figures found for an open-weight thinking model: about 4,517 tokens per request on a simple arithmetic task; about 3,700 tokens per query in a 10-query sample, of which about 90% was reasoning. — [Benchmarking reasoning models](https://rocm.blogs.amd.com/artificial-intelligence/benchmark-reasoning-models/README.html)
- Fixed caps in official scripts (an upper bound on tokens per non-thinking answer): 4,000 (MMLU-Pro), 4,096 (LiveBench v1). — [MMLU-Pro evaluate_from_api.py](https://raw.githubusercontent.com/TIGER-AI-Lab/MMLU-Pro/main/evaluate_from_api.py); [LiveBench v1-final README](https://raw.githubusercontent.com/LiveBench/LiveBench/v1-final/README.md)
- `llama-server` returns per-request `timings` (prompt and predicted token counts and rates), so actual cost can be logged per item. — [llama.cpp server README](https://raw.githubusercontent.com/ggml-org/llama.cpp/master/tools/server/README.md)

### Inferences
All figures below are own arithmetic from the speeds in the brief (5 to 100 tokens per second, one request at a time) and assumed token counts. They are planning estimates, not measurements. Prompt processing and model load time are excluded.

Assumed output per item: about 800 tokens for a non-thinking chain-of-thought answer; about 4,000 for a thinking model (in line with the one measurement above); 8,000 as a heavy-thinking case.

Wall time per model = items × tokens per item ÷ tokens per second:

| Items | Tokens per item | Total output tokens | At 100 tok/s | At 20 tok/s | At 5 tok/s |
|---|---|---|---|---|---|
| 100 | 800 | 80,000 | 13 min | 1.1 h | 4.4 h |
| 100 | 4,000 | 400,000 | 1.1 h | 5.6 h | 22 h |
| 300 | 800 | 240,000 | 40 min | 3.3 h | 13 h |
| 300 | 4,000 | 1,200,000 | 3.3 h | 17 h | 67 h |
| 300 | 8,000 | 2,400,000 | 6.7 h | 33 h | 133 h |

- Fleet bounds for 18 models: from about 1.4 million output tokens (100 items, all non-thinking) to about 21.6 million (300 items, all thinking at 4,000 tokens).
- Illustrative mixed fleet at 200 items: nine non-thinking models at 40 tok/s and 800 tokens take about 1.1 h each (10 h total); nine thinking models at 15 tok/s and 4,000 tokens take about 15 h each (133 h total). Total about 143 h, roughly six days of sequential running, with over 90% of it spent on the thinking models.
- Levers, in order of effect: fewer items for the slowest models is not allowed if comparisons are paired, so the practical levers are the item count for everyone, a reasoning budget, and zero-shot rather than few-shot prompts (few-shot adds input tokens only, which are cheap by comparison).
- Repeats multiply everything: three sampled repeats of the illustrative fleet is about 18 days.
- A judge pass, if used: 18 × 200 = 3,600 judgements. At about 300 output tokens and 1,500 to 3,000 input tokens each on a 20 tok/s judge, allow roughly 30 seconds each, about 30 hours for one judge with one call per response; a three-judge panel or one call per criterion multiplies that by 3 to 5.
- A pilot of 10 items per model, logging `timings`, would replace these assumptions with measured tokens per item and is cheap (minutes for fast models, about two hours for a 5 tok/s thinking model at 4,000 tokens).

### Gaps
- No published per-item token counts were found for the specific benchmarks (MMLU-Pro, GPQA, BBH, LiveBench reasoning) on 20B to 70B thinking models; the 4,000-token assumption rests on one vendor blog about a smaller model on other tasks.
- Prompt-processing speed and model load and unload time on the project's machine are unknown and excluded.
- Hard reasoning items (GPQA, LiveBench zebra puzzles) are likely to draw more thinking tokens than the arithmetic example; the heavy row in the table may be the realistic one for those.
