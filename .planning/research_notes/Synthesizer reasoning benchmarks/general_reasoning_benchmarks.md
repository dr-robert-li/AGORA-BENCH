# General reasoning benchmarks runnable locally against 20B to 70B open-weight models (state as of December 2026)

Reading notes for the report writer:

- Every bullet under "Cited Findings" was read from a web page this session (13 December 2026). Several search results were aggregator pages with inconsistent dates and figures; those are marked "secondary".
- Bullets marked **[memory, not fetched]** come from the researcher's background knowledge (cutoff mid-2026) and were NOT confirmed this session. They are kept in "Gaps" or "Inferences", never in "Cited Findings". Verify before relying on them.
- Time arithmetic used throughout: at 10 tokens/s, 2,000 to 6,000 output tokens per item is 200 to 600 s per item, so 100 items = 5.6 to 16.7 h per model; multiply by 18 models for the full screen. At 5 tokens/s double it; at 100 tokens/s divide by 10.

## Which of these are genuinely "widely accepted" in late 2026?

### Takeaway
The benchmarks that labs, independent leaderboards and peer-reviewed comparisons all still use for mid-size open-weight models are GPQA Diamond and MMLU-Pro (both now near ceiling for the best 27B to 31B reasoning models and demoted to "legacy" by Artificial Analysis), Humanity's Last Exam, and ARC-AGI-2; BIG-Bench Extra Hard is the one pure general-reasoning set that a major lab reports on a 31B open model card and that is fully public with a programmatic scorer. The composite indices have moved away from one-shot reasoning questions towards agentic and judge-graded tasks, so "widely accepted" and "simple to run locally" now overlap in only a few places.

### Cited Findings

#### Composite indices: what they include and why

- Artificial Analysis Intelligence Index is at v5.0.2: nine evaluations in four equal 25% categories. Knowledge Work: AA-Briefcase v1.1 (91 tasks, Elo from pairwise and rubric grading), AutomationBench-AA (657 tasks), GDP.pdf (100 tasks, rubric judge). Coding: FrontierCode-AA 2.0 (132 tasks), Terminal-Bench 4.1 (66 tasks). Science: Terminal-Bench-Science 0.1 (70 tasks), CritPt v2 Hard Subset (40 of 70). General: AA-Omniscience v1.1 (3,000 questions), HLE-Diamond (1,000 questions: 500 reasoning, 500 knowledge; answer matcher). — [Artificial Analysis methodology](https://artificialanalysis.ai/methodology/intelligence-benchmarking)
- The same page lists MMLU-Pro, GPQA Diamond and LiveBench under "Legacy Evaluations"; the fetched text gave no explicit removal reason. IFBench, Global-MMLU-Lite and MMMU Pro are reported separately, outside the Index. The page was truncated at 100,000 of 209,413 characters, so details past that point were not read. — [Artificial Analysis methodology](https://artificialanalysis.ai/methodology/intelligence-benchmarking)
- Earlier Index versions: v4.1 listed GDPval-AA v2, tau3-Banking, Terminal-Bench v2.1, SciCode, AA-LCR, AA-Omniscience, Humanity's Last Exam, GPQA Diamond and CritPt; v1 used four single-turn exam-style evaluations (secondary summary via search result). — [Artificial Analysis methodology, v4.2 view](https://artificialanalysis.ai/methodology/intelligence-benchmarking?version=4.2)
- Cost signal for the Index on mid-size models: running the (April 2026) Index consumed 98M output tokens for Qwen3.5 27B (Reasoning), 100M for Qwen3.5 35B A3B (Reasoning), 73M for Gemma 4 26B A4B (Reasoning), 39M for Gemma 4 31B (Reasoning), 25M for Qwen3.5 27B non-reasoning and 7.1M for Gemma 4 31B non-reasoning. — [Artificial Analysis, sub-32B open weights, 13 April 2026](https://artificialanalysis.ai/articles/sub-32b-open-weights)
- HELM Capabilities v1.0.0 (Stanford CRFM, March 2025) has five scenarios: MMLU-Pro (general knowledge; 12k downsampled to 1k; regex extraction, no judge), GPQA (reasoning; 448 items; regex extraction, no judge), IFEval (instruction following; 541 items; script checker, no judge), WildBench (dialogue; 1k; three LLM judges), Omni-MATH (maths; 4,428 downsampled to 1k; three LLM judges). Selection criteria: not saturated by state-of-the-art models, recency, and quality (clarity, adoption, reproducibility). — [HELM Capabilities announcement](https://crfm.stanford.edu/2025/03/20/helm-capabilities.html)
- Open LLM Leaderboard v2 (Hugging Face, launched 26 June 2024) used six benchmarks: MMLU-Pro, GPQA, BBH, IFEval, MATH and MuSR, chosen because the v1 set was "overused and saturated"; GPQA partly because it is gated, MuSR and MMLU-Pro partly because they were recent and less likely contaminated. — [Open LLM Leaderboard v2 blog](https://open-llm-leaderboard-blog.static.hf.space/); [Hugging Face leaderboard docs](https://huggingface.co/docs/leaderboards/open_llm_leaderboard/about)
- The Open LLM Leaderboard was retired; a secondary timeline dates the announcement to 13 March 2025, after 13,000+ models, with maintainers describing it as "slowly becoming obsolete". The archive org is `open-llm-leaderboard-old`. No primary Hugging Face post for the date was retrieved. — [AI Wiki timeline (secondary)](https://aiwiki.ai/wiki/open_llm_leaderboard); [archive org](https://huggingface.co/open-llm-leaderboard-old)
- Epoch AI's hub runs itself: GPQA Diamond, MATH Level 5, Mock AIME 2024-2025, FrontierMath, SWE-bench Verified, using the Inspect framework, zero-shot chain-of-thought, empty system prompt, 16 runs per model on GPQA Diamond. GPQA Diamond and MATH Level 5 were chosen because they were "convenient to run, not yet saturated, and widely used"; MATH Level 5 is described as "now reaching saturation". External benchmarks are prioritised if economically valuable, rigorously evaluated, widely cited, and too expensive to run internally. — [Epoch AI benchmarks: about](https://epoch.ai/benchmarks/about)
- Epoch's registry now covers about 80 benchmarks, including EnigmaEval and SimpleBench as externally sourced entries (search-result summary of the hub page). — [Epoch AI benchmarks](https://epoch.ai/data/ai-benchmarking-dashboard); [Epoch EnigmaEval page](https://epoch.ai/benchmarks/enigmaeval)

#### What labs report on 2026 mid-size open-weight model cards

- The Gemma 4 31B model card table (as mirrored by NVIDIA) reports MMLU Pro (about 85.2%), AIME 2026 without tools (about 89.2%), LiveCodeBench v6 (about 80.0%), GPQA Diamond (about 84.3%), Tau2, MMMLU, HLE (with and without search), and BigBench Extra Hard, plus vision rows. — [NVIDIA mirror of Gemma 4 31B IT model card](https://build.nvidia.com/google/gemma-4-31b-it/modelcard)
- Gemma 3 27B to Gemma 4 31B moved GPQA Diamond from about 42.4 to 84.3; the same analysis warns that Gemma and Qwen figures are provider-reported, not from one independent harness. — [Gemma 4 architecture and benchmark notes (third-party analysis)](https://sebastianraschka.com/blog/2026/gemma-4-release-notes.html)
- The MMLU-Pro dataset card leaderboard was updated 11 March 2026 with frontier models; top listed entries include Qwen3.5-397B-A17B at 87.8 and Qwen3.5-122B-A10B at 86.7. — [TIGER-Lab/MMLU-Pro dataset card](https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro)

#### Catalogue: per-benchmark facts confirmed this session

**BIG-Bench Extra Hard (BBEH)**
- Google DeepMind, 2025 (arXiv 2502.19187; ACL 2025 long paper). Replaces each of the 23 BBH tasks with a harder task probing a similar skill. — [arXiv 2502.19187](https://arxiv.org/abs/2502.19187); [ACL Anthology](https://aclanthology.org/2025.acl-long.1285)
- Size: 4,520 examples in the full version, 460 in the official BBEH Mini subset (a secondary page says 200 per task except Disambiguation QA with 120, and gives 4,580, which conflicts with the repo's 4,520). — [google-deepmind/bbeh](https://github.com/google-deepmind/bbeh); [alphaXiv BBEH page (secondary)](https://www.alphaxiv.org/benchmarks/google-deepmind/bbeh)
- Licence: software Apache 2.0, other materials CC-BY 4.0. Scoring code is `evaluate.py` in the `bbeh` folder. The repository was archived (read-only) on 10 July 2026. — [google-deepmind/bbeh](https://github.com/google-deepmind/bbeh)
- Primary metric is the (adjusted) harmonic mean across tasks; the paper also gives micro-average accuracy. — [arXiv 2502.19187](https://arxiv.org/abs/2502.19187)
- Published scores (harmonic mean / micro average / Mini micro average): o3-mini (high) 44.8 / 54.2 / 56.7; Gemini 2.0 Flash 9.8 / 23.9 / 27.0; DeepSeek R1 6.8 / 34.9 / 37.2; GPT-4o 6.0 / 22.3 / 23.5; Distill R1 Qwen 32b 5.2 / 19.2 / 15.4; Gemma3 27b 4.9 / 18.8 / 17.4; Gemma3 12b 4.5 / 16.3 / 14.3; Gemma2 27b IT 4.0 / 14.8 / 15.0; Llama 3.1 8b Instruct 3.6 / 10.6 / 11.5; Random 2.4 / 8.4 / 8.4. — [BBEH leaderboard.md](https://raw.githubusercontent.com/google-deepmind/bbeh/main/leaderboard.md)
- Still reported by a major lab in 2026: it appears on the Gemma 4 31B card. — [NVIDIA mirror of Gemma 4 31B IT model card](https://build.nvidia.com/google/gemma-4-31b-it/modelcard)

**MMLU-Pro**
- TIGER-Lab, 2024. 12,032 test questions and 70 validation, up to ten options, 14 subjects (Math, Physics, Chemistry, Law, Engineering, Other, Economics, Health, Psychology, Business, Biology, Philosophy, Computer Science, History). MIT licence, parquet on Hugging Face. Corrections logged through 18 January 2026 (leading-space fix affecting STEM options) and 6 April 2025 (15 medical answers corrected). — [TIGER-Lab/MMLU-Pro dataset card](https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro)
- HELM runs a 1,000-item downsample with regex extraction from chain-of-thought output; Open LLM Leaderboard v2 ran it 5-shot with 10 choices. — [HELM Capabilities](https://crfm.stanford.edu/2025/03/20/helm-capabilities.html); [Hugging Face leaderboard docs](https://huggingface.co/docs/leaderboards/open_llm_leaderboard/about)
- Saturation signals: Gemma 4 31B about 85.2%; a 2.5B model is vendor-reported at 70.8 and a 4B model at 78.0 (secondary); best listed model 89.75. — [NVIDIA mirror of Gemma 4 31B IT model card](https://build.nvidia.com/google/gemma-4-31b-it/modelcard); [MiniCPM5 news page (secondary)](https://mer.vin/news/minicpm5-2b-tops-the-sub-4b-open-model-class/?amp=1); [TIGER-Lab/MMLU-Pro dataset card](https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro)

**GPQA (and Diamond)**
- 2023 (arXiv 2311.12022). 448 multiple-choice questions in biology, physics and chemistry in the main set; CSV; CC BY 4.0; gated on Hugging Face, and users must agree not to reveal examples in plain text or images online. Intended primarily for scalable-oversight experiments. — [Idavidrein/gpqa dataset card](https://huggingface.co/datasets/Idavidrein/gpqa)
- Epoch notes strict answer-format scoring can push some models below the random baseline on GPQA Diamond, and runs it 16 times per model. — [Epoch AI benchmarks: about](https://epoch.ai/benchmarks/about)
- Mid-size open-weight scores (GPQA Diamond): Qwen3.5 27B (Reasoning) 86% (Artificial Analysis run); Gemma 4 31B about 84.3% (model card); Gemma 3 27B about 42.4; aggregator headlines say three permissive open-weight models over 30B cluster above 90 (secondary). — [Artificial Analysis sub-32B article](https://artificialanalysis.ai/articles/sub-32b-open-weights); [Gemma 4 notes](https://sebastianraschka.com/blog/2026/gemma-4-release-notes.html); [aggregator (secondary)](https://select.keenable.ai/r/permissively-licensed-open-weight-models-over-30b-with-gpqa-scores/aQHq9W9l-X5b8sLakuSU9g)

**LiveBench**
- The official repository has been restructured into "LiveBench 2.0": categories are data_analysis, reasoning, coding, browser, design, research and long_agentic. "The scored task sets are not here, because a public task is a contaminated task." The maintainers "run every model on the board ourselves, on the private task set"; a model is requested by issue or email. — [livebench/LiveBench](https://github.com/livebench/LiveBench)
- The repo ships only the harness, sandbox image, graders, example tasks and a demo suite (Python 3.12, Docker on amd64). Code and example tasks are Apache 2.0; published leaderboard results are CC BY 4.0. The design grader needs Gemini and Anthropic API keys. — [livebench/LiveBench](https://github.com/livebench/LiveBench)
- "LiveBench v1, the one-shot question benchmark (ICLR 2025), is frozen in `v1/` and at the tag `v1-final`. Its Data Analysis and Reasoning suites carry on in 2.0, graded by v1's own scorers." — [livebench/LiveBench](https://github.com/livebench/LiveBench)
- Public v1 data remains on Hugging Face: `livebench/reasoning` shows 200 rows, parquet, a `ground_truth` column, tasks including `zebra_puzzle` and `spatial`, release dates from 2024-06-24 to 2024-11-25 in the viewer. No licence is stated on the card. — [livebench/reasoning dataset](https://huggingface.co/datasets/livebench/reasoning)
- v1 usage pattern (from the v1-era README and a fork): serve the model on an OpenAI-compatible API and run `run_livebench.py` with `--api-base`, `--bench-name live_bench/<category>`, `--livebench-release-option <date>`, with `--resume` and `--retry-failures`. — [fork retaining the v1 README](https://github.com/maxim-saplin/LiveBench)

**ARC-AGI-2**
- ARC Prize Foundation, 2025. 1,000 public training tasks and 120 public evaluation tasks; JSON files with `train` and `test` input/output grids of integers 0 to 9, from 1x1 to 30x30; exact match on every cell including dimensions, 2 trials per test input; Apache 2.0. Average human performance on public evaluation tasks was 66%. — [arcprize/ARC-AGI-2](https://github.com/arcprize/ARC-AGI-2)
- Open-weight results on the semi-private set (secondhand report of ARC Prize posts, March 2026): Kimi K2.5 12%, MiniMax M2.5 5%, GLM-5 5%, DeepSeek V3.2 4%. Aggregators put frontier closed systems at 85 to 96% by late 2026 but disagree with one another. — [secondary report](https://blockchain.news/ainews/arc-agi-2-results-chinese-open-weight-models-underperform-frontier-llms-data-backed-analysis); [aggregator (secondary)](https://llm-stats.com/benchmarks/arc-agi-v2)
- 2025 Kaggle competition top private score was 24.03% (specialised offline solutions, not general chat models). — [ARC Prize 2025 technical report](https://arxiv.org/abs/2601.10904)

**ZebraLogic**
- 2025 (arXiv 2502.01100; ICML 2025, PMLR v267). 1,000 programmatically generated logic-grid puzzles, sizes 2x2 to 6x6, 40 per size. Metrics: puzzle-level accuracy (every cell right) and cell-wise accuracy; easy/hard split by size. One-shot prompt, JSON-formatted answer. Harness: ZeroEval. — [ZebraLogic blog post](https://huggingface.co/blog/yuchenlin/zebra-logic); [PMLR](https://proceedings.mlr.press/v267/lin25i.html)
- Data: `allenai/ZebraLogicBench` on Hugging Face, parquet, configs `grid_mode` (1,000 rows) and `mc_mode` (3,260 rows), ungated, README empty so no licence stated on the card; the `solution` column shows placeholder "___" cells in the viewer. A third-party paper lists ZebraLogic's licence as Apache 2.0. — [allenai/ZebraLogicBench](https://huggingface.co/datasets/allenai/ZebraLogicBench); [third-party table (secondary)](https://arxiv.org/pdf/2410.08047)
- Launch-era scores: Claude 3.5 Sonnet 33.4% of all puzzles, 12.4% of hard; 7B to 10B open models under 1% on hard. — [ZebraLogic blog post](https://huggingface.co/blog/yuchenlin/zebra-logic)

**Reasoning Gym** (new candidate, procedural)
- 2025 (arXiv 2505.24760; NeurIPS 2025 Datasets and Benchmarks). More than 100 procedural generators with verifiers across algebra, arithmetic, computation, cognition, geometry, graph theory, logic and common games. Apache-2.0. Seeded generation and scoring in two lines: `reasoning_gym.create_dataset('leg_counting', size=10, seed=42)` then `data.score_answer(answer=..., entry=x)`. Results tracked in a separate `reasoning-gym-eval` repo. — [open-thought/reasoning-gym](https://github.com/open-thought/reasoning-gym); [NeurIPS 2025](https://papers.neurips.cc/paper_files/paper/2025/hash/528d56195a2c77c808494c86fa7c77ad-Abstract-Datasets_and_Benchmarks_Track.html)

**BeyondBench** (new candidate, procedural)
- arXiv 2509.24210, ICLR 2026 poster. 44 algorithmic tasks, 117 variations, in three suites: Easy (29 tasks, arithmetic and statistics), Medium (5 tasks, 49 variations, sequence patterns), Hard (10 tasks, 68 variations, NP-complete and constraint-satisfaction problems). Solutions verified deterministically (SAT and CSP solvers check uniqueness). 101 models evaluated (85 open, 16 closed), 0.5B to 141B parameters, across multiple quantisation schemes. PyPI package `beyondbench`. Paper licence CC BY 4.0. — [arXiv 2509.24210](https://arxiv.org/abs/2509.24210); [ICLR 2026 poster](https://iclr.cc/virtual/2026/poster/10007593); [PyPI](https://pypi.org/project/beyondbench/0.0.1/)
- Hard Suite scores: Llama-3.3-70B 27.16%, Qwen2.5-72B 33.37%, Gemini-2.5-pro 56.21%. — [arXiv 2509.24210](https://arxiv.org/abs/2509.24210)

**Other procedural or contamination-resistant generators found**
- KUMO (arXiv 2504.02810): LLM plus SAT-engine task generation. X-RAY (arXiv 2603.05290, March 2026): programmatic transformations with formal solvers. MatheMagic (arXiv 2510.05962): seeded counterfactual maths. Reasoning Core (arXiv 2603.02208): MIT-licensed symbolic generators. — [KUMO](https://arxiv.org/pdf/2504.02810); [X-RAY](https://arxiv.org/html/2603.05290v1); [MatheMagic](https://arxiv.org/html/2510.05962v1); [Reasoning Core](https://arxiv.org/html/2603.02208v1)

**Humanity's Last Exam (HLE)**
- 2,500 questions, multi-modal (image and text), multiple-choice and short-answer, MIT licence, gated parquet (274 MB) on Hugging Face, with a canary string. — [cais/hle dataset card](https://huggingface.co/datasets/cais/hle)
- Mid-size open-weight score: Gemma 4 31B (Reasoning) 23% (Artificial Analysis); Artificial Analysis now uses a 1,000-question "HLE-Diamond" subset. — [Artificial Analysis sub-32B article](https://artificialanalysis.ai/articles/sub-32b-open-weights); [Artificial Analysis methodology](https://artificialanalysis.ai/methodology/intelligence-benchmarking)

**SimpleBench and EnigmaEval**
- SimpleBench: about ten questions are public, the rest private; the SimpleBench team runs evaluations; each question is asked five times and guessing scores 16.7% (secondary). — [Epoch/pydantic summary (secondary)](https://pydantic.dev/models/benchmarks/simplebench/)
- EnigmaEval: exact match of the final answer; an open-source version exists with 23 fewer puzzles than the paper; top listed scores around 37% (a Gemini model) and 24% (a Claude model). — [Scale leaderboard](https://labs.scale.com/leaderboard/enigma_eval); [Epoch EnigmaEval page](https://epoch.ai/benchmarks/enigmaeval)

**Perturbation-robust numeracy**
- GSM-Symbolic (2024, arXiv 2410.05229): templates on GitHub plus a generated sample on Hugging Face (`apple/GSM-Symbolic`), variants Symbolic, P1 (one extra clause) and P2 (two extra clauses); licence CC BY-NC-ND 4.0. Secondary source: 5,000 examples as 50 sets of 100. — [apple/GSM-Symbolic README](https://huggingface.co/datasets/apple/GSM-Symbolic/blob/main/README.md); [alphaXiv (secondary)](https://alphaxiv.org/benchmarks/apple/gsm-symbolic)
- GSM-Plus (2024, arXiv 2402.19255): 1,319 GSM8K test questions with eight variations each, 10,552 total; new contributions CC BY-SA 4.0. — [qintongli/GSM-Plus README](https://huggingface.co/datasets/qintongli/GSM-Plus/blob/main/README.md)
- MATH-Perturb (2025, arXiv 2502.06453): MATH-P-Simple and MATH-P-Hard, 279 perturbed level-5 MATH problems each. — [arXiv 2502.06453](https://arxiv.org/abs/2502.06453)

**Classic logic sets**
- LogiQA 2.0: official repo states CC BY-NC-SA 4.0; a Hugging Face mirror lists cc-by-sa-4.0 (conflict). — [csitfun/LogiQA2.0](https://github.com/csitfun/LogiQA2.0); contradicted by [baber/logiqa2 card](https://huggingface.co/datasets/baber/logiqa2/blob/3122a64beb39d48ab32db2234ea8b7fe0cb4714d/README.md)
- AR-LSAT: listed as MIT by an aggregator card (not checked against the upstream repo). — [logikon-bench README (secondary)](https://huggingface.co/datasets/logikon/logikon-bench/blob/main/README.md)
- FOLIO: expert-written first-order-logic set, 1,351 or 1,435 examples depending on source. ProofWriter: extends RuleTaker with closed- and open-world assumption variants. PrOntoQA: generated from synthetic first-order-logic world models. LogicBench: 25 reasoning patterns over propositional, first-order and non-monotonic logics; its authors argue LogiQA and ReClor mix logic with other reasoning and FOLIO and PrOntoQA cover one logic type with few rules. — [Logical reasoning survey, arXiv 2502.09100](https://arxiv.org/html/2502.09100v1); [LogicBench, arXiv 2404.15522](https://arxiv.org/html/2404.15522v2)

**Multi-hop**
- MuSiQue is listed as CC BY 4.0 and HotpotQA as CC BY-SA 4.0 in a third-party appendix; HotpotQA has about 113,000 questions and many of its 2-hop questions are solvable without real multi-hop reasoning, which motivated MuSiQue. StrategyQA is binary yes/no with implicit strategy. — [MuSiQue paper](https://arxiv.org/abs/2108.00573); [2026 preprint appendix (secondary)](https://arxiv.org/pdf/2608.16096)

### Inferences
- Tiering by acceptance, from the evidence above:
  - Tier A (multiple labs' model cards plus independent hubs): GPQA Diamond, MMLU-Pro, HLE, ARC-AGI-2. All four are on the Gemma 4 card and/or Artificial Analysis/Epoch.
  - Tier B (peer-reviewed, reported by at least one major lab on a mid-size open model, or run by one independent hub): BBEH (ACL 2025, on the Gemma 4 card), LiveBench (ICLR 2025, was in Artificial Analysis, now legacy there), IFEval (HELM, Open LLM Leaderboard v2), EnigmaEval and SimpleBench (Epoch external).
  - Tier C (peer-reviewed and cited, but not a model-card staple): ZebraLogic (ICML 2025), Reasoning Gym (NeurIPS 2025), BeyondBench (ICLR 2026), GSM-Symbolic, GSM-Plus, MATH-Perturb, FOLIO, ProofWriter, PrOntoQA, LogicBench, LogiQA 2.0, ReClor, AR-LSAT, StrategyQA, HotpotQA, MuSiQue, MuSR, BBH.
- The index maintainers' direction of travel (Artificial Analysis v5, LiveBench 2.0) is towards agentic, sandboxed and judge-graded tasks. No composite index in late 2026 is something a single-machine llama.cpp setup can reproduce; only individual constituents (GPQA, MMLU-Pro, IFEval, HLE text subset) are.
- BBEH's repository being archived in July 2026 means the data is frozen and no new leaderboard rows will be added; it does not withdraw the licence or data.

### Gaps
- Could not confirm how many labs besides Google report BBEH on model cards in 2026; only the Gemma 4 card was seen.
- No primary Qwen, Mistral, Nemotron or gpt-oss model card was fetched, so the "what labs report" list rests on one card plus aggregators.
- The reason Artificial Analysis moved MMLU-Pro, GPQA Diamond and LiveBench to "legacy" was not in the text read (page truncated).
- Epoch's full external list (about 80 entries) was not retrieved.
- **[memory, not fetched]** BIG-Bench Hard: 23 tasks, 6,511 items, 2022, MIT-licensed repo with JSON files; frontier and strong mid-size models have been above 90% since 2024, which is why BBEH was created. Verify at the BBH GitHub repo.
- **[memory, not fetched]** GPQA subset sizes: main 448, Diamond 198, extended 546. The 198 figure is the commonly quoted Diamond size but was not on the card text read.
- **[memory, not fetched]** HLE official scoring uses an LLM judge to compare free-form answers; roughly 10 to 15% of questions need an image. Neither was stated on the dataset card.
- **[memory, not fetched]** MuSR: about 756 narrative-reasoning items (murder mysteries, object placement, team allocation), multiple choice.
- **[memory, not fetched]** ARC-AGI-1: 400 public training and 400 public evaluation tasks, same JSON format, Apache 2.0; mostly saturated for frontier systems by 2025 to 2026.

## Which still discriminate among 20B to 70B open-weight models rather than being saturated or at floor?

### Takeaway
BBEH is the best-evidenced discriminator for this size class: 27B to 32B models scored 15 to 19% micro-average in early 2025 against 54% for a frontier reasoning model, and a 2026 lab still reports it. MMLU-Pro and GPQA Diamond are compressed near the top for 2026 reasoning models (mid-80s for 27B to 31B), HLE and ARC-AGI-2 sit near the floor for this class, and procedural suites (BeyondBench Hard, ZebraLogic large grids, Reasoning Gym hard configs) give adjustable headroom.

### Cited Findings
- BBEH spread in the size class (2025 models): Distill R1 Qwen 32b 19.2% micro / 5.2 harmonic; Gemma3 27b 18.8 / 4.9; Gemma2 27b 14.8 / 4.0; random 8.4 / 2.4; o3-mini (high) 54.2 / 44.8. — [BBEH leaderboard.md](https://raw.githubusercontent.com/google-deepmind/bbeh/main/leaderboard.md)
- GPQA Diamond for 2026 mid-size reasoning models is 84 to 86% (Gemma 4 31B 84.3, Qwen3.5 27B 86), up from 42.4 for Gemma 3 27B a year earlier. — [Artificial Analysis sub-32B article](https://artificialanalysis.ai/articles/sub-32b-open-weights); [Gemma 4 notes](https://sebastianraschka.com/blog/2026/gemma-4-release-notes.html)
- MMLU-Pro: Gemma 4 31B about 85.2% versus a best-listed 89.75, a spread of under 5 points between a 31B model and the top of the board. — [NVIDIA mirror of Gemma 4 31B card](https://build.nvidia.com/google/gemma-4-31b-it/modelcard); [TIGER-Lab/MMLU-Pro](https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro)
- The Artificial Analysis Index itself still separates the class: Qwen3.5 27B (Reasoning) 42, Gemma 4 31B (Reasoning) 39, Qwen3.5 35B A3B (Reasoning) 37, Gemma 4 31B non-reasoning 32, Gemma 4 26B A4B (Reasoning) 31, Nemotron Cascade 2 30B A3B 28, Nemotron 3 Nano 30B A3B about 24, gpt-oss-20B (high) about 24. — [Artificial Analysis sub-32B article](https://artificialanalysis.ai/articles/sub-32b-open-weights)
- HLE: Gemma 4 31B (Reasoning) 23%. — [Artificial Analysis sub-32B article](https://artificialanalysis.ai/articles/sub-32b-open-weights)
- ARC-AGI-2: far larger open-weight models scored 4 to 12% on the semi-private set in March 2026 (secondary). — [secondary report](https://blockchain.news/ainews/arc-agi-2-results-chinese-open-weight-models-underperform-frontier-llms-data-backed-analysis)
- BeyondBench Hard Suite: Llama-3.3-70B 27.16%, Qwen2.5-72B 33.37%, best closed model 56.21%; performance "drops sharply as complexity increases". — [arXiv 2509.24210](https://arxiv.org/abs/2509.24210)
- ZebraLogic at launch: best model solved 33.4% overall and 12.4% of hard puzzles; difficulty scales with grid size from 2x2 to 6x6. — [ZebraLogic blog post](https://huggingface.co/blog/yuchenlin/zebra-logic)
- MATH Level 5 is "now reaching saturation" per Epoch. — [Epoch AI benchmarks: about](https://epoch.ai/benchmarks/about)
- A public-versus-private analysis argues public benchmarks understate the open/closed gap and that the best open models perform at about the level of the best closed models from 8 to 10 months earlier on private benchmarks. — [LessWrong analysis](https://www.lesswrong.com/posts/rJcCrXyEsJKmmDpWG/how-far-behind-are-open-models)

### Inferences
- Likely status for a mixed field of 18 models at 20B to 70B (some 2025 non-reasoning, some 2026 reasoning):

| Benchmark | Expected position for this class | Discriminates? |
|---|---|---|
| BBEH / BBEH Mini | roughly 15 to 50% micro average | Yes, widest evidenced spread |
| MMLU-Pro | roughly 65 to 87% | Weakly; knowledge-heavy, top compressed |
| GPQA Diamond | roughly 40 to 88% | Yes across generations, but only 198 items so about plus or minus 5 to 7 points of sampling noise per run; knowledge-heavy |
| LiveBench v1 reasoning (2024 sets) | unknown for 2026 models | Probably, but frozen and public since 2024 |
| ZebraLogic | easy sizes near ceiling, 5x5 and 6x6 hard | Yes if stratified by size |
| BeyondBench Hard / Reasoning Gym hard | 25 to 50% | Yes, difficulty adjustable |
| HLE | 5 to 25% | Weak (near floor), and judge-scored |
| ARC-AGI-2 | 0 to 10% | No (floor) |
| BBH, ProofWriter, PrOntoQA, StrategyQA, GSM-Symbolic base | near ceiling (see Gaps) | No |

- The Gemma 3 to Gemma 4 jump on GPQA (42 to 84) shows that a benchmark can discriminate strongly between model generations while still failing to separate same-generation reasoning models; the 18-model pool probably spans both situations.
- A harmonic-mean metric (BBEH) punishes any single near-zero task; for screening, micro-average or per-task scores will be more stable than the headline harmonic mean, which was 4 to 5 for all mid-size models in 2025.

### Gaps
- No 2026 BBEH scores for mid-size open-weight models were retrieved (the Gemma 4 card value was not captured, and the public leaderboard stopped at early-2025 models).
- No current ZebraLogic, LiveBench-reasoning, FOLIO, LogiQA 2.0, ReClor, AR-LSAT, LogicBench, StrategyQA, HotpotQA or MuSiQue scores for 2026 mid-size models were found; saturation of the classic logic and multi-hop sets is the researcher's expectation, not a sourced finding.
- **[memory, not fetched]** By 2025, frontier models were reported at 90%+ on ReClor, LogiQA-style sets, ProofWriter, PrOntoQA and StrategyQA; AR-LSAT stayed harder for non-reasoning models. Reasoning models from 2025 were reported to solve most ZebraLogic puzzles including large grids. Needs confirmation.
- **[memory, not fetched]** The GSM-Symbolic paper reported small drops for strong models on the base variant and larger drops on P2 and "NoOp" variants for smaller models.

## Which can be scored objectively without a judge model?

### Takeaway
Almost all of the candidates that fit this project are judge-free: BBEH (shipped `evaluate.py`), MMLU-Pro and GPQA (letter extraction), ZebraLogic (JSON grid comparison), ARC-AGI (exact grid match), LiveBench v1 reasoning and data analysis (ground truth with v1 scorers), IFEval (rule scripts), and all procedural suites (built-in verifiers). HLE, Omni-MATH, WildBench and most of the current composite-index constituents need a judge model.

### Cited Findings
- MMLU-Pro and GPQA: regex extraction of the chosen letter from chain-of-thought, no LLM judge; IFEval: script-based checker from the official implementation; WildBench and Omni-MATH: averaged across three LLM judges. — [HELM Capabilities](https://crfm.stanford.edu/2025/03/20/helm-capabilities.html)
- BBEH ships evaluation code (`evaluate.py`). — [google-deepmind/bbeh](https://github.com/google-deepmind/bbeh)
- ZebraLogic: puzzle-level accuracy requires every cell of a JSON solution to match; cell-wise accuracy is the share of cells correct. — [ZebraLogic blog post](https://huggingface.co/blog/yuchenlin/zebra-logic)
- ARC-AGI-2: "Only exact solutions (all cells match the expected answer) can be said to be correct." — [arcprize/ARC-AGI-2](https://github.com/arcprize/ARC-AGI-2)
- LiveBench v1: "Each question has verifiable, objective ground-truth answers"; the public reasoning set carries a `ground_truth` column. LiveBench 2.0's design category uses vision-model votes needing Gemini and Anthropic keys. — [livebench/reasoning](https://huggingface.co/datasets/livebench/reasoning); [livebench/LiveBench](https://github.com/livebench/LiveBench)
- Reasoning Gym: every dataset exposes `score_answer(answer, entry)`. BeyondBench: deterministic verification with SAT/CSP solvers. — [open-thought/reasoning-gym](https://github.com/open-thought/reasoning-gym); [arXiv 2509.24210](https://arxiv.org/abs/2509.24210)
- EnigmaEval: exact match of the final answer. — [Epoch EnigmaEval page](https://epoch.ai/benchmarks/enigmaeval)
- Artificial Analysis Index v5: Elo from pairwise and rubric grading, rubric judges, an "answer matcher" for HLE-Diamond, a grading server for CritPt. — [Artificial Analysis methodology](https://artificialanalysis.ai/methodology/intelligence-benchmarking)
- Epoch: strict answer-format scoring can push models below random on GPQA Diamond. — [Epoch AI benchmarks: about](https://epoch.ai/benchmarks/about)

### Inferences
- "Judge-free" still leaves answer extraction as the main source of scoring error. Reasoning models that emit long thinking then a terse answer, or that hit a token cap mid-thought, will be scored wrong by a strict regex. A screening script should (a) strip thinking blocks, (b) require a fixed final-answer line in the prompt, (c) log extraction failures separately from wrong answers.
- BBEH's answers are mixed free-form (numbers, lists, words) so its shipped scorer, not a home-made one, should be used to stay comparable with published numbers.
- Multi-hop sets (HotpotQA, MuSiQue) use token-F1 or exact match against short answers; both are judge-free but noisy for verbose models.

### Gaps
- The exact matching rules inside BBEH `evaluate.py` (normalisation, fuzzy match) were not read.
- Whether ZebraLogic solutions are fully public was not confirmed: the viewer showed placeholder cells, and a private companion dataset may hold answers (**[memory, not fetched]**: the researcher recalls a gated `allenai/ZebraLogicBench-private` holding solutions). If so, access must be requested and redistribution of per-item answers may be restricted.
- HLE's judge requirement is from memory (see previous Gaps).

## Which have permissive licences that allow use in published research and redistribution of per-item results?

### Takeaway
BBEH (Apache 2.0 code, CC-BY 4.0 data), MMLU-Pro (MIT), ARC-AGI-2 (Apache 2.0), Reasoning Gym (Apache-2.0) and HLE (MIT, gated) are clearly permissive. GPQA is CC BY 4.0 but gated with an explicit promise not to publish examples; GSM-Symbolic (NC-ND) and LogiQA 2.0 (NC-SA) are restrictive; ZebraLogic and the public LiveBench v1 question sets have no licence stated on their dataset cards.

### Cited Findings

| Benchmark | Licence as found | Source |
|---|---|---|
| BBEH | Software Apache 2.0; other materials CC-BY 4.0 | [repo](https://github.com/google-deepmind/bbeh) |
| MMLU-Pro | MIT | [card](https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro) |
| GPQA | CC BY 4.0; gated; agree not to reveal examples online in text or images | [card](https://huggingface.co/datasets/Idavidrein/gpqa) |
| HLE | MIT; gated; canary string | [card](https://huggingface.co/datasets/cais/hle) |
| ARC-AGI-2 | Apache-2.0 | [repo](https://github.com/arcprize/ARC-AGI-2) |
| LiveBench | Code and example tasks Apache 2.0; leaderboard results CC BY 4.0; scored 2.0 tasks private; v1 `reasoning` card states no licence | [repo](https://github.com/livebench/LiveBench); [card](https://huggingface.co/datasets/livebench/reasoning) |
| ZebraLogic | No licence on dataset card (README empty); Apache 2.0 per a third-party table | [card](https://huggingface.co/datasets/allenai/ZebraLogicBench); [third-party](https://arxiv.org/pdf/2410.08047) |
| Reasoning Gym | Apache-2.0 | [repo](https://github.com/open-thought/reasoning-gym) |
| Reasoning Core | MIT | [paper](https://arxiv.org/html/2603.02208v1) |
| BeyondBench | Paper CC BY 4.0; package licence not confirmed | [arXiv](https://arxiv.org/abs/2509.24210) |
| GSM-Symbolic | CC BY-NC-ND 4.0 | [README](https://huggingface.co/datasets/apple/GSM-Symbolic/blob/main/README.md) |
| GSM-Plus | CC BY-SA 4.0 for the new variations | [README](https://huggingface.co/datasets/qintongli/GSM-Plus/blob/main/README.md) |
| LogiQA 2.0 | CC BY-NC-SA 4.0 (official repo); a mirror says CC BY-SA 4.0 | [repo](https://github.com/csitfun/LogiQA2.0); [mirror](https://huggingface.co/datasets/baber/logiqa2/blob/3122a64beb39d48ab32db2234ea8b7fe0cb4714d/README.md) |
| AR-LSAT | MIT per aggregator | [aggregator](https://huggingface.co/datasets/logikon/logikon-bench/blob/main/README.md) |
| MuSiQue / HotpotQA | CC BY 4.0 / CC BY-SA 4.0 per third-party appendix | [appendix](https://arxiv.org/pdf/2608.16096) |
| SimpleBench | About ten public questions; rest private | [secondary](https://pydantic.dev/models/benchmarks/simplebench/) |

### Inferences
- "Redistribution of per-item results" has two levels. Publishing item ID plus correct/incorrect plus the model's output is fine under all the permissive licences above. Publishing the question text alongside is fine for BBEH, MMLU-Pro, ARC-AGI-2 and Reasoning Gym; it breaks the GPQA access agreement, and for HLE the canary/gating convention argues for publishing IDs only.
- Model outputs on GPQA or HLE often restate the question; publishing raw transcripts could leak items even when only "results" are intended. ID-keyed results with transcripts withheld or encrypted avoid this.
- GSM-Symbolic's ND term blocks redistributing modified instances; generating fresh instances from its templates and publishing them is likely a derivative and should be avoided in a published artefact.
- Procedural generators (Reasoning Gym, BeyondBench) side-step the redistribution question: the published artefact is a generator name, config and seed.

### Gaps
- Licences NOT confirmed this session: BBH, ReClor, FOLIO, ProofWriter, PrOntoQA, LogicBench, StrategyQA, MuSR, MATH-Perturb, EnigmaEval open set, BeyondBench package, ARC-AGI-1. **[memory, not fetched]**: BBH MIT; ReClor obtainable only by request for non-commercial research (LSAT/GMAT-derived text); FOLIO CC BY-SA 4.0; ProofWriter CC BY 4.0; PrOntoQA Apache-2.0; LogicBench MIT; StrategyQA MIT; MuSR MIT or CC BY 4.0; ARC-AGI-1 Apache-2.0.
- AR-LSAT, ReClor and LogiQA derive from copyrighted exam material (LSAT, GMAT, civil-service exams); the repository licence may not settle the underlying rights. Not investigated.
- ZebraLogic's actual licence needs a direct check of the dataset repo files or the ZeroEval repo.
- LiveBench v1 question licence: not stated on the dataset card read; the v1 repo was Apache 2.0 (**[memory, not fetched]**).

## Which can be run from plain data files with a simple script against an OpenAI-compatible chat endpoint, without a heavy harness?

### Takeaway
BBEH, MMLU-Pro, GPQA, ZebraLogic, ARC-AGI, LiveBench v1 reasoning, GSM-Plus, GSM-Symbolic and the classic logic sets are all plain JSON, CSV or parquet with a ground-truth field, so a loop over rows plus the official scorer (or letter match) is enough. LiveBench 2.0 and every current composite index need Docker sandboxes, private task sets or judge APIs and cannot be reproduced locally.

### Cited Findings
- BBEH: data and `evaluate.py` live in the `bbeh` folder of the repo; a 460-item Mini subset is provided. — [google-deepmind/bbeh](https://github.com/google-deepmind/bbeh)
- MMLU-Pro: parquet on Hugging Face (12,032 test rows, 70 validation rows used as few-shot examples); community `run_openai.py`-style scripts exist. — [TIGER-Lab/MMLU-Pro](https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro); [example script](https://huggingface.co/spaces/oceansweep/tldw/blob/b05f753f86629aed8b85cb7e000299adf5328a41/App_Function_Libraries/Benchmarks_Evaluations/MMLU_Pro/run_openai.py)
- GPQA: CSV, gated (requires accepting conditions with a Hugging Face account). — [Idavidrein/gpqa](https://huggingface.co/datasets/Idavidrein/gpqa)
- ZebraLogic: parquet, ungated, `grid_mode` 1,000 rows and `mc_mode` 3,260 rows. — [allenai/ZebraLogicBench](https://huggingface.co/datasets/allenai/ZebraLogicBench)
- ARC-AGI-2: one JSON file per task. — [arcprize/ARC-AGI-2](https://github.com/arcprize/ARC-AGI-2)
- LiveBench: can the question sets and scoring code be run offline against a local endpoint? For **v1**, yes in principle: the public parquet sets include ground truth, the v1 code is frozen at tag `v1-final` in `v1/`, and the v1 README recommended an OpenAI-compatible server with `run_livebench.py --api-base`. For **2.0**, no: scored tasks are private, the harness needs Python 3.12 plus Docker on amd64, and only example tasks and a demo suite are public; reasoning and data_analysis run through a lighter `livebench.runners.quiz` path "graded by v1's own scorers". — [livebench/LiveBench](https://github.com/livebench/LiveBench); [livebench/reasoning](https://huggingface.co/datasets/livebench/reasoning); [fork with v1 README](https://github.com/maxim-saplin/LiveBench)
- Reasoning Gym: pip package; generation and scoring are Python calls, so it needs an install but no harness. — [open-thought/reasoning-gym](https://github.com/open-thought/reasoning-gym)
- BeyondBench: pip package `beyondbench`. — [PyPI](https://pypi.org/project/beyondbench/0.0.1/)
- Epoch runs GPQA Diamond through Inspect; HELM and (formerly) the Open LLM Leaderboard used their own harnesses; Artificial Analysis's constituents need sandboxes, graders and a grading server. — [Epoch about](https://epoch.ai/benchmarks/about); [HELM Capabilities](https://crfm.stanford.edu/2025/03/20/helm-capabilities.html); [Artificial Analysis methodology](https://artificialanalysis.ai/methodology/intelligence-benchmarking)

### Inferences
- Simplest to hardest to wire to a llama.cpp chat endpoint: (1) MMLU-Pro and GPQA (prompt plus letter regex); (2) BBEH (prompt from file plus shipped scorer); (3) ZebraLogic grid mode (JSON answer parse); (4) LiveBench v1 reasoning (import v1 scorers per task); (5) Reasoning Gym / BeyondBench (package install; the project constraint "do not install packages" applied to this research task, not necessarily to the later run); (6) ARC-AGI (grid serialisation and long prompts).
- ARC-AGI suitability for text-only local models: the format is text (integer grids in JSON), so it is technically runnable, but 30x30 grids with several demonstrations produce prompts of many thousands of tokens and outputs up to 900 cells, and open-weight chat models sit near the floor. It is a poor screen for this class.
- The published "harness" numbers (Epoch's 16 repeats, HELM's downsample, the Open LLM Leaderboard's 5-shot) differ from each other, so local scores will not be directly comparable with any leaderboard unless the prompt, shot count and sampling settings are copied exactly. A local screen should be framed as a within-pool ranking.
- 4-bit GGUF quantisation and local sampling settings add further distance from published scores; BeyondBench is the only source found that evaluated across quantisation schemes.

### Gaps
- BBEH's data file layout (one JSON per task?) was not confirmed; the repo page did not name the files.
- Whether the frozen LiveBench v1 code still installs cleanly and which is the last public question release (the viewer showed 2024-06-24 to 2024-11-25; **[memory, not fetched]** later 2025 releases existed with the newest questions withheld) was not confirmed.
- The `--api-base` flag was seen via a fork and search summary, not in the current official README.

## Roughly how long would each take per model at 10 tokens per second for a reasoning model that uses 2,000 to 6,000 tokens per item?

### Takeaway
At 200 to 600 seconds per item, only subsets of a few hundred items are practical for 18 models on one machine: BBEH Mini (460 items) costs about 26 to 77 hours per model at 10 tokens/s, GPQA Diamond about 11 to 33 hours, and a 200-item stratified sample of anything about 11 to 33 hours. Full MMLU-Pro (12,032 items) would take 28 to 84 days per model and is out of reach without heavy subsampling.

### Cited Findings
Item counts used below are the sourced figures from the catalogue above:
- BBEH 4,520 full, 460 Mini — [google-deepmind/bbeh](https://github.com/google-deepmind/bbeh)
- MMLU-Pro 12,032; HELM uses 1,000 — [TIGER-Lab/MMLU-Pro](https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro); [HELM Capabilities](https://crfm.stanford.edu/2025/03/20/helm-capabilities.html)
- GPQA main 448 — [Idavidrein/gpqa](https://huggingface.co/datasets/Idavidrein/gpqa)
- LiveBench v1 reasoning 200 public rows — [livebench/reasoning](https://huggingface.co/datasets/livebench/reasoning)
- ZebraLogic 1,000 — [ZebraLogic blog post](https://huggingface.co/blog/yuchenlin/zebra-logic)
- ARC-AGI-2 public evaluation 120 — [arcprize/ARC-AGI-2](https://github.com/arcprize/ARC-AGI-2)
- HLE 2,500; HLE-Diamond 1,000 — [cais/hle](https://huggingface.co/datasets/cais/hle); [Artificial Analysis methodology](https://artificialanalysis.ai/methodology/intelligence-benchmarking)
- IFEval 541 — [HELM Capabilities](https://crfm.stanford.edu/2025/03/20/helm-capabilities.html)
- GSM-Plus 10,552; MATH-Perturb 279 + 279 — [GSM-Plus README](https://huggingface.co/datasets/qintongli/GSM-Plus/blob/main/README.md); [arXiv 2502.06453](https://arxiv.org/abs/2502.06453)
- Real-world token appetite of mid-size reasoning models: 39M to 100M output tokens to complete the April 2026 Artificial Analysis Index, versus 7M to 25M for the same models without reasoning. — [Artificial Analysis sub-32B article](https://artificialanalysis.ai/articles/sub-32b-open-weights)

### Inferences
Computed estimates (output tokens only; prompt processing is extra and matters for ARC and long-context items). Per model, single stream, 10 tokens/s:

| Benchmark (items) | Tokens total at 2k to 6k per item | Hours per model at 10 tok/s | Days for 18 models at 10 tok/s |
|---|---|---|---|
| 100-item sample of anything | 0.2M to 0.6M | 5.6 to 16.7 | 4.2 to 12.5 |
| ARC-AGI-2 public eval (120) | 0.24M to 0.72M (likely more) | 6.7 to 20 | 5 to 15 |
| GPQA Diamond (198, count from memory) | 0.4M to 1.2M | 11 to 33 | 8.3 to 24.8 |
| LiveBench v1 reasoning (200) | 0.4M to 1.2M | 11.1 to 33.3 | 8.3 to 25 |
| GPQA main (448) | 0.9M to 2.7M | 24.9 to 74.7 | 18.7 to 56 |
| BBEH Mini (460) | 0.92M to 2.76M | 25.6 to 76.7 | 19.2 to 57.5 |
| IFEval (541) | 1.1M to 3.2M (answers are short; real cost lower) | 30 to 90 | 22.5 to 67.6 |
| MATH-Perturb Simple + Hard (558) | 1.1M to 3.3M | 31 to 93 | 23.3 to 69.8 |
| ZebraLogic (1,000) | 2M to 6M | 55.6 to 166.7 | 41.7 to 125 |
| MMLU-Pro HELM-size sample (1,000) | 2M to 6M | 55.6 to 166.7 | 41.7 to 125 |
| HLE (2,500) | 5M to 15M | 139 to 417 | 104 to 313 |
| BBEH full (4,520) | 9M to 27M | 251 to 753 | 188 to 565 |
| MMLU-Pro full (12,032) | 24M to 72M | 668 to 2,005 | 501 to 1,504 |

- The pool spans 5 to 100 tokens/s, so the same job ranges from 2x the table (5 tok/s) to one tenth of it (100 tok/s). The slow reasoning models dominate wall-clock time; a per-item token cap and a fixed item budget per model are needed to bound the worst case.
- llama.cpp can serve parallel slots, but on one unified-memory machine parallelism mostly divides the same throughput; the table should be treated as a floor on total compute, not something batching will fix.
- A stratified subsample is unavoidable. Twenty items from each of BBEH's 23 tasks is exactly BBEH Mini's size; ten per task (230 items) would cost 12.8 to 38.3 hours per model. For a binomial score near 30%, 230 items gives a standard error of about 3 points and 460 items about 2.1 points, enough to separate models 8 to 10 points apart but not close neighbours.
- Non-reasoning models answering in 300 to 800 tokens cut these times by 5 to 10 times, consistent with the 4x to 5x reasoning/non-reasoning output-token ratios Artificial Analysis measured.

**Ranked shortlist (researcher's judgement, combining all six questions)**

1. **BBEH Mini (460 items, or a per-task subsample of it).** Purpose-built general reasoning across 23 skills; peer-reviewed (ACL 2025); still reported by a major lab on a 31B open model card in 2026; evidenced headroom for this class; official small subset; shipped programmatic scorer; CC-BY 4.0 data. Risks: public since February 2025 so contamination is possible; repo archived July 2026; headline harmonic mean is harsh and noisy at mid-size scores, so report micro-average and per-task too; some tasks have long prompts and long reasoning. Several tasks (BoardgameQA, Zebra puzzles, Web of Lies, multi-constraint scheduling-style tasks) resemble the "many simultaneous constraints" demand of the downstream drafting job.
2. **A procedural constraint-satisfaction set as the contamination-proof second leg: ZebraLogic (stratified, about 100 to 200 puzzles across sizes) or Reasoning Gym / BeyondBench Hard with a fixed seed.** Directly measures holding many constraints at once; objective scoring; difficulty adjustable so neither ceiling nor floor; fresh instances defeat memorisation. ZebraLogic has the better citation record (ICML 2025) but an unconfirmed licence and possibly gated solutions; Reasoning Gym is Apache-2.0 with built-in verifiers (NeurIPS 2025) but has less leaderboard uptake.
3. **GPQA Diamond** as an optional comparability anchor only: the single most widely reported reasoning number on 2026 model cards, small, judge-free. Weaknesses for this project: measures graduate science knowledge as much as reasoning, compressed at 84 to 86% for 2026 reasoning models, gated with a no-publication promise, 198 items so noisy.
4. **LiveBench v1 reasoning plus data-analysis public sets (frozen).** Judge-free and small (200 reasoning items), and the data-analysis category (table reformatting, joins) is close to structured-output work, but the public sets are from 2024, the project has moved to a private 2.0, and the dataset licence is not stated.
5. **MMLU-Pro 1,000-item sample (HELM-style)** only if a knowledge-breadth number is wanted; it is not primarily a reasoning test and is compressed at the top.
6. Not recommended for this screen: ARC-AGI-1/2 (floor, long grids), HLE (near floor, judge-scored, 2,500 items), SimpleBench (private), EnigmaEval (largely multimodal puzzles, floor), BBH and the classic logic and multi-hop sets (expected ceiling, exam-derived licences, or retrieval confounds), GSM-Symbolic (NC-ND licence; arithmetic at ceiling for this class).

### Gaps
- Actual tokens per item for these benchmarks on mid-size reasoning models were not found; the 2,000 to 6,000 range is the task's assumption. BBEH and ZebraLogic items can provoke far longer reasoning (10,000+ tokens) in models that reason at length, so the table may understate by 2x or more for those.
- Prompt lengths per benchmark were not measured; BBEH has some long-context tasks and ARC prompts are long, so prompt-evaluation time at low tokens/s is unaccounted for.
- No source was found that benchmarks 4-bit GGUF versions of 2026 mid-size models on BBEH or ZebraLogic, so the expected score ranges in the shortlist are extrapolations from full-precision 2025 results.
- Instruction-following sets (IFEval, IFBench) are relevant to the downstream constrained-drafting task and are judge-free, but were only covered in passing; they measure format compliance, not reasoning, and may belong to an adjacent researcher's scope.
