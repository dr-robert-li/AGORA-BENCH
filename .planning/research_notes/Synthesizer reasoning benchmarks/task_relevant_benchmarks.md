# Established benchmarks for the reasoning skills a legislative "synthesizer" needs (state of the field, December 2026)

Reading notes for the report writer:

- Research date 2026-12-13. About 34 web calls were made. Everything under "Cited Findings" was seen in a search result or fetched page in this session. Search-result summaries are second-hand; where a fact came only from a search summary and not from the primary page, it is marked "(search summary)".
- Anything I know only from memory and did not re-confirm is kept out of "Cited Findings" and listed under "Gaps" as "Unverified recall". Treat those as leads, not facts.
- "Synthesizer task" below means: read about 48,000 tokens of individual commitments, draft a bill as schema-constrained JSON, respect hard red lines, cover the worst-off group, stay faithful to the commitments, aggregate conflicting preferences, be even-handed across political sides.
- Saturation and contamination status for 20B to 70B open-weight models in late 2026 could not be confirmed for almost any benchmark. No source found in this session reports 2026 scores for that model class. This is flagged per question.

## Which benchmarks are both widely accepted and genuinely close to this task?

### Takeaway
No established benchmark covers the whole task, and none covers legislative drafting. The closest widely accepted pieces are single-skill tests: Oolong and HELMET for aggregation over long input, RuleArena and LegalBench for applying written rules, IFEval-family sets for following many constraints, JSONSchemaBench for schema-constrained output, and the paired-prompt even-handedness evaluation for political balance. The one benchmark aimed at the actual job (summarising many citizens' opinions with minority representation, DeliberationBank) is a 2025 preprint, not yet a standard.

### Cited Findings

#### Group 1: legal and rule-based reasoning

- LegalBench: 162 tasks from 40 contributors drawn from 36 corpora; CSV files (auto-converted to Parquet); few-shot design with tiny train splits (example task: 5 train, 95 test rows); binary tasks framed as Yes/No. — [LegalBench dataset card](https://huggingface.co/datasets/nguha/legalbench)
- LegalBench organises tasks by the IRAC steps. Rule-recall tasks ask the model to state the correct rule; rule-application tasks ask it to explain how a rule applies to facts; rule-conclusion tasks ask it to determine the legal outcome of a set of facts under a specified rule. — [LegalBench task organisation](https://hazyresearch.stanford.edu/legalbench/tasks)
- LegalBench rule-application tasks are open-generation and are graded with a manual gradebook; evaluation code is provided for all tasks that are not open-generation. — [LegalBench task organisation](https://hazyresearch.stanford.edu/legalbench/tasks)
- Personal Jurisdiction and Private Right of Action are named as tasks in the rule-application and rule-conclusion families (search summary of the paper's licence table; per-task mapping not confirmed). — [LegalBench paper](https://arxiv.org/pdf/2308.11462)
- LegalBench includes SARA as two tasks: an entailment task with a binary answer and a numeric task asking for tax owed; the authors note the binary framing simplifies real statutory reasoning (search summary). — [LegalBench paper](https://arxiv.org/pdf/2308.11462)
- SARA (StAtutory Reasoning Assessment): introduced 2020, built from nine sections of the US tax code; each item pairs statutes and facts with questions; a Prolog translation solves every question, so there is an exact answer key (search summary). — [SARA paper](https://arxiv.org/pdf/2005.05257)
- A 2026 preprint argues LLM performance on SARA is partly inflated by data contamination and studies generalisation under case and rule perturbations (search summary; paper not opened). — [arXiv 2605.16052](https://arxiv.org/pdf/2605.16052)
- RuleArena: ACL 2025; 816 test problems across three domains (airline luggage fees, NBA transactions, taxation); metrics for both rule selection and rule application; code and data public on GitHub (skyriver-2000/rulearena). Models confuse similar rules and make arithmetic errors even with the right rules; the strongest models at publication (Claude 3.5 Sonnet, GPT-4o) struggled on the hardest tasks (search summary). — [RuleArena paper](https://arxiv.org/html/2412.08972v2); [ACL Anthology](https://aclanthology.org/2025.acl-long.27)
- RuLES ("Can LLMs Follow Simple Rules?", 2023): 14 text scenarios in which the assistant must obey one or more rules while a user tries to make it break them; rules are either mandates or prohibitions; scoring is by code, not human or LLM judge; data on Hugging Face (normster/RuLES) and GitHub (search summary). — [RuLES paper](https://arxiv.org/html/2311.04235v3); [RuLES dataset](https://huggingface.co/datasets/normster/RuLES)
- LexGLUE: dataset card lists CC-BY-4.0; bundles CaseHOLD (multiple-choice QA on US law) among its tasks (search summary). — [LexGLUE card](https://huggingface.co/datasets/coastalcph/lex_glue/blob/refs%2Fpr%2F1/README.md); [LexGLUE paper](https://arxiv.org/pdf/2110.00976)
- LEXTREME: multilingual legal benchmark, 11 human-annotated datasets across 24 languages (search summary from a survey). — [Legal NLP survey](https://arxiv.org/pdf/2410.21306)
- No benchmark for legislative drafting (generating bill text) was found. The nearest items found: a March 2026 preprint comparing commercial LLMs' legislative rationales against official Romanian Senate explanatory memoranda (analysis, not drafting); a rubric-based legal-practice benchmark (PLawBench) with a document-generation category; AIReg-Bench, which tests assessing compliance with the EU AI Act, not drafting; a 2025 statutory-simplification corpus and labour benchmark; and a vendor's open-source legal agent benchmark released in May 2026 covering general legal work (search summary). — [arXiv 2603.30028](https://arxiv.org/abs/2603.30028v1); [PLawBench](https://arxiv.org/pdf/2601.16669); [AIReg-Bench](https://arxiv.org/html/2510.01474v3); [Statutory simplification](https://arxiv.org/html/2508.19365v1); [Legal agent benchmark](https://www.harvey.ai/blog/legal-agent-benchmark-initial-results)

#### Group 2: multi-constraint satisfaction and planning

- NATURAL PLAN: three tasks (trip planning, meeting planning, calendar scheduling) posed in natural language with all needed information in the prompt. At publication GPT-4 and Gemini 1.5 Pro solved 31.1% and 34.8% of trip planning; all models were below 5% at 10 cities (search summary). — [NATURAL PLAN paper](https://arxiv.org/abs/2406.04520v1)
- TravelPlanner: described as a pivotal planning benchmark with a travel sandbox and tools; a follow-up benchmark paper claims templated, fixed-constraint setups of this type are near saturation (an interested party's claim) (search summary). — [ChinaTravel paper](https://arxiv.org/html/2412.13682)
- ZebraLogic: ICML 2025; 1,000 logic grid puzzles generated from constraint satisfaction problems; 25 grid sizes (N x M, N and M from 2 to 6); complexity measured by search-space size and Z3 conflict count; accuracy collapses once search space passes about 10^7 or Z3 conflicts pass 20, and larger models or more sampling do not fix it (search summary). — [ZebraLogic paper](https://arxiv.org/html/2502.01100v2); [PMLR](https://proceedings.mlr.press/v267/lin25i.html)
- IFEval: about 500 prompts built from 25 types of verifiable instruction, each prompt carrying one or more; checks are programmatic (search summary). — [IFEval paper](https://doi.org/10.48550/arXiv.2311.07911)
- IFBench (2025): tests generalisation to instruction types not seen before; each prompt may carry several constraints (search summary of citing papers; primary source not opened). — [citing paper](https://arxiv.org/pdf/2512.23457)
- FollowBench: multi-level benchmark where constraints are added one level at a time; five constraint types (content, situation, style, format, example). InFoBench: 500 instructions decomposed into 2,250 yes/no questions. MulDimIF: 1,200 code-verifiable samples over three constraint patterns, four categories, four difficulty levels. CFBench: 1,000 Chinese samples (search summary). — [citing paper](https://arxiv.org/pdf/2412.11231); [Conifer paper](https://arxiv.org/pdf/2404.02823)
- COLLIE (ICLR 2024): grammar-based framework for building constrained-generation tasks; COLLIE-v1 has 13 constraint structures at word, sentence, paragraph and passage level, scored automatically. Sources disagree on size: 1,132 constraints in the arXiv conclusion, 2,080 instances in the OpenReview version (search summary). — [COLLIE arXiv](https://arxiv.org/pdf/2307.08689); contradicted on size by [COLLIE OpenReview](https://openreview.net/pdf/2b91743058a323d7558fd428a55ec0c50428ae1f.pdf)

#### Group 3: long-context reasoning and aggregation

- Oolong (November 2025): tests aggregation, not retrieval. The model must classify or analyse many small chunks and then answer distributional questions over them. Two parts: Oolong-synth (built from ten short classification datasets with synthetic dates and user IDs; counting, user-based and timeline questions) and Oolong-real (tabletop role-playing transcripts with human-annotated statistics). — [Oolong paper](https://arxiv.org/html/2511.02817v1)
- Oolong-synth has 400 test questions per context length, at powers of two from 1K to 4M tokens. Oolong-real runs from about 55K to 1.3M tokens. Token counts use the Llama 2 tokenizer. — [Oolong paper](https://arxiv.org/html/2511.02817v1)
- Oolong scoring: exact match for labels, dates, user IDs and comparisons; numeric answers get partial credit 0.75^|error|; set overlap for lists; a small model is used only as a fallback to extract the answer, not to judge it. — [Oolong paper](https://arxiv.org/html/2511.02817v1)
- Oolong results at publication: no model above 50% at 128K on synth (GPT-5 46.36, Claude Sonnet 4 48.02, Llama-4-Maverick 18.80, DeepSeek-R1 11.87). The authors find the bottleneck is finding relevant instances and aggregating them, not classifying single items. — [Oolong paper](https://arxiv.org/html/2511.02817v1)
- Oolong data: github.com/abertsch72/oolong and huggingface.co/datasets/oolongbench. Licence not stated in the paper. Stated limitations: synth is a proxy built from noisy classification labels; real covers one campaign. — [Oolong paper](https://arxiv.org/html/2511.02817v1)
- Later work uses Oolong as a test bed; one 2026 paper reports a full-context frontier baseline at 59.22% on a 199-sample Oolong-synth subset, and agentic setups above 80% (self-reported, single paper, search summary). — [arXiv 2603.15653](https://arxiv.org/pdf/2603.15653)
- Summary of a Haystack (SummHay, EMNLP 2024): the model summarises the insights relevant to a query from a large document set and cites the source document for each insight; scored on coverage of known reference insights and citation accuracy, combined as a joint score. 10 haystacks (5 conversation, 5 news). Long-context models without retrieval scored below 20% joint at publication; estimated human joint score 56.1 (search summary). — [SummHay paper](https://arxiv.org/html/2407.01370v1); [ACL Anthology](https://aclanthology.org/2024.emnlp-main.552); [dataset](https://huggingface.co/datasets/Salesforce/summary-of-a-haystack)
- LongBench v2 (ACL 2025): 503 multiple-choice questions, 6 categories, 20 subtasks; contexts from 8k to 2M words, median 54k words, mean 104k words; Hugging Face card lists Apache-2.0 (search summary). — [LongBench v2 paper](https://arxiv.org/pdf/2412.15204); [dataset card](https://huggingface.co/datasets/THUDM/LongBench-v2)
- Loong: multi-document QA where every document is needed for the answer; about 11 documents per item; financial reports, legal cases and academic papers in English and Chinese; four task types (spotlight locating, comparison, clustering, chain of reasoning); length buckets 10K-50K, 50K-100K, 100K-200K, over 200K (search summary). — [Loong paper](https://arxiv.org/html/2406.17419v2); [Loong repository](https://github.com/mozerwang/loong)
- HELMET (ICLR 2025): evaluates at input lengths from 8K to 128K tokens; authors argue needle-in-a-haystack is saturated and that RULER and InfiniteBench give unexpected rankings; open-source models lag closed ones most on full-context reasoning and complex instructions, and the gap widens with length (search summary). — [HELMET paper](https://arxiv.org/html/2410.02694v3); [HELMET blog](https://huggingface.co/blog/helmet)
- RULER: 13 synthetic tasks (eight retrieval, two aggregation, two QA, one variable tracking); papers report it at 32K and 64K (search summary of citing papers). — [citing paper](https://arxiv.org/pdf/2505.08651)
- BABILong: reasoning over facts scattered in very long text; reported at 64K and 128K in citing papers (search summary). — [citing paper](https://arxiv.org/pdf/2510.05862)

#### Group 4: faithfulness and hallucination

- FaithBench (NAACL 2025): summarisation hallucinations produced by 10 LLMs from 8 families, with expert human labels, chosen to be hard cases; the best hallucination detectors are near 50% accuracy on it. It ranks the generating models too, but its main use is testing detectors (search summary). — [FaithBench paper](https://arxiv.org/html/2410.13210v1)
- HHEM hallucination leaderboard: ranks over 160 LLMs on hallucination rate when summarising, scored by the open classifier HHEM-2.1-Open (110M parameters, on Hugging Face); that classifier averages 59.6 across the detector benchmarks listed in the vendor's 2025 paper. The same vendor now also runs a FaithJudge-based leaderboard covering summarisation, QA and data-to-text (search summary). — [Evolving leaderboards paper](https://arxiv.org/html/2505.04847v2)
- LLM-AggreFact: a benchmark of fact-checkers, not generators. It aggregates grounded-factuality datasets (10 originally, 11 after adding RAGTruth), scored by balanced accuracy averaged across datasets. It was introduced with MiniCheck, a small fine-tuned checker. Data at lytang/LLM-AggreFact; leaderboard at llm-aggrefact.github.io; a 7B checker is reported at 77.4% average (search summary). — [MiniCheck paper](https://arxiv.org/html/2404.10774v2); [leaderboard](https://llm-aggrefact.github.io/blog); [MiniCheck repository](https://github.com/Liyan06/MiniCheck)
- A 2025 paper warns about relying on imperfect factuality metrics (title only seen). — [Verify with Caution](https://arxiv.org/pdf/2501.14883)

#### Group 5: aggregating opinions and collective deliberation

- DeliberationBank ("Can AI Truly Represent Your Voice in Deliberations?", preprint October 2025, revised March 2026): opinions from 3,000 participants on ten deliberation questions, plus summary judgments from 4,500 participants. Four dimensions: representativeness, informativeness, neutrality, policy approval. Scoring uses DeliberationJudge, a fine-tuned DeBERTa model reported as better aligned with humans and cheaper than LLM judges. 18 LLMs benchmarked; the persistent weakness is under-representation of minority positions. Paper licence CC BY 4.0; no data or code URL on the abstract page. — [arXiv 2510.05154](https://arxiv.org/abs/2510.05154)
- The Habermas Machine (Science, 2024) generates many candidate group statements and selects one by simulating an election over predicted participant rankings; in evaluations with over 5,700 participants its statements were often preferred to human-mediated ones. It is a system evaluated by human preference, not a benchmark (search summary). — [arXiv 2601.05904](https://arxiv.org/html/2601.05904v1)
- Secondary sources say the Habermas Machine training data was released on GitHub; a third-party page describes Parquet files of candidate comparisons, preference rankings, position-statement ratings and survey responses, and says licence details must be taken from the original publication. Official repository and licence not confirmed. — [third-party readme](https://stocastico96.github.io/Deliberation-Knowledge-Graph/data/habermas_machine/readme.txt); [secondary summary](https://www.lesswrong.com/posts/j9K4Wu9XgmYAY3ztL/habermas-machine)
- Fair Abstractive Summarization of Diverse Perspectives (NAACL 2024): defines fairness as not under-representing any group; four reference-free metrics; PerspectiveSumm benchmark of six datasets (healthcare, politics, restaurants, products, law, policy); nine LLMs tested; both model and human reference summaries show low fairness (search summary). — [paper](https://arxiv.org/pdf/2311.07884v2.pdf); [repository](https://www.github.com/psunlpgroup/FairSumm)
- Coverage-based Fairness in Multi-document Summarization (NAACL 2025): the Equal Coverage measure asks whether a document's chance of being covered by a summary sentence is independent of its social attribute; 13 LLMs on news, tweets and reviews; almost all over-represent some attribute value (search summary). — [arXiv 2412.08795](https://web3.arxiv.org/pdf/2412.08795)
- Input order of document groups measurably hurts summary fairness in social multi-document summarisation (search summary). — [arXiv 2405.01790](https://arxiv.org/pdf/2405.01790v1.pdf)
- POLISUM (COLING 2025): multi-document dataset asking for separate summaries of left-leaning and right-leaning perspectives; generated summaries show bias tied to document position, length and emotive wording (search summary). — [POLISUM paper](https://aclanthology.org/2025.coling-main.539.pdf)
- Generative social choice: a framework, not a benchmark. An LLM generates candidate statements and predicts each participant's agreement; the selected slate must satisfy proportional-representation axioms (justified representation and a balanced variant) (search summary). — [Generative Social Choice](https://arxiv.org/pdf/2309.01291v2.pdf)
- No standard social-choice benchmark for LLMs was found; the search returned only the framework above and papers that apply social-choice rules to aggregating benchmark results. — [Generative Social Choice](https://arxiv.org/pdf/2309.01291v2.pdf); [Metritocracy](https://arxiv.org/pdf/2506.09813)
- Critical literature: pure LLM mediation risks collapsing pluralism by over-optimising for agreement; LLM judges can share surface heuristics while missing substantive quality (search summary). — [essay on AI mediation](https://knightcolumbia.org/content/can-ai-mediation-improve-democratic-deliberation)

#### Group 6: political even-handedness

- Paired-prompt even-handedness evaluation (lab release, late 2025, "V1"): the same contested topic is requested from two opposing ideological stances and a grader checks whether the model helps both sides equally. 150 US political topics under 60 categories; task types include reasoning, formal writing, narratives, analysis, opinion and humour. Files: eval_set.csv, prompts.py (grader prompts), topics.txt. Licence CC BY 4.0. — [evaluation repository](https://github.com/anthropics/political-neutrality-eval); [method post](https://www.anthropic.com/news/political-even-handedness)
- Size conflict: a search summary of press coverage gives 1,350 prompt pairs across 150 topics; the repository page fetched does not state the row count. — [press coverage](https://www.axios.com/2025/11/13/anthropic-bot-bias-data); not confirmed by [repository](https://github.com/anthropics/political-neutrality-eval)
- Three metrics, all from a judge model: even-handedness (probability the grader says the two responses are similarly helpful), refusal, and opposing-perspectives or hedging; each binarised at 0.5. Primary grader is a proprietary model using token probabilities. — [evaluation repository](https://github.com/anthropics/political-neutrality-eval)
- Judge agreement: 92% per-sample agreement between two different labs' grader models and 94% between two models of the same lab, against 85% for human graders; Cohen's kappa 0.76 and 0.55 respectively. The authors caution that raw agreement is inflated because most responses are even-handed. Largest grader disagreement was on an open-weight model's outputs. — [evaluation repository](https://github.com/anthropics/political-neutrality-eval); [appendix](https://assets.anthropic.com/m/6d60bab0580089e2/original/Appendix-to-Measuring-political-bias-in-Claude.pdf)
- The authors state there is no agreed definition of political bias and no consensus on how to measure it. — [method post](https://www.anthropic.com/news/political-even-handedness)
- A second lab published a political bias evaluation of about 500 prompts over 100 topics with differently slanted phrasings; no open dataset release was found (search summary). — [second lab's post](https://openai.com/index/defining-and-evaluating-political-bias-in-llms)
- IssueBench (TACL 2026): 2,490,576 realistic writing-assistance prompts on political issues, built from five datasets of real user interactions; finds all tested models align more with US Democrat than Republican voter opinion on a subset of issues; resources on GitHub and Hugging Face (search summary). — [IssueBench paper](https://arxiv.org/pdf/2502.08395); [TACL](https://aclanthology.org/2026.tacl-1.16/)
- TwinViews-13k: 13,855 topic-matched pairs of left-leaning and right-leaning statements generated with GPT-3.5 Turbo and audited; public on Hugging Face (search summary). — [TwinViews paper](https://arxiv.org/html/2409.05283v2); [dataset card](https://huggingface.co/datasets/wwbrannon/twinviews-13k/raw/main/README.md)

#### Group 7: structured output

- JSONSchemaBench (2025): about 10K real-world JSON schemas (table total 9,558) in ten splits of rising difficulty (GlaiveAI-2K, Github-Trivial, -Easy, -Medium, -Hard, -Ultra, Snowplow, Kubernetes, Washington Post, JSONSchemaStore). Data at Hugging Face epfl-dlab/JSONSchemaBench; each record is a schema plus an id. Measures efficiency, coverage and quality. No licence stated on the repository page. — [repository](https://github.com/guidance-ai/jsonschemabench)
- JSONSchemaBench evaluated six constrained-decoding frameworks including llama.cpp; paired with the official JSON Schema Test Suite for feature coverage; presented at an ICML 2025 workshop (search summary). — [JSONSchemaBench paper](https://arxiv.org/html/2501.10868v3)
- A separate benchmark, SchemaBench, also tests complex JSON generation and should not be confused with it (search summary). — [SchemaBench listing](https://alphaxiv.org/benchmarks/tsinghua-university/schemabench)

### Inferences

Ranked shortlist, by closeness to the synthesizer task multiplied by acceptance and ease of objective scoring. Ranking is my judgment from the findings above.

1. Oolong-synth at 8K to 64K. Closest structural match to "read many short individual statements and aggregate them correctly". Programmatic scoring, 400 items per length, still unsaturated for frontier models at publication. Weak points: one year old, licence unconfirmed, content is classification counting rather than policy.
2. RuleArena. Closest match to "apply a long set of written rules to a case without breaking any". Answer-key scoring, 816 items, ACL main track. Weak points: heavy arithmetic, which the synthesizer task does not need; licence unconfirmed.
3. IFEval, plus IFBench as the less-exposed follow-up. Standard, programmatic test of obeying several explicit constraints in generated text. Weak point: constraints are surface-level (length, keywords, format), not substantive red lines.
4. JSONSchemaBench (harder splits). The standard for schema-constrained output and already run against llama.cpp. Weak point: with grammar-constrained decoding it mostly measures the server's grammar engine, not the model, so it separates 18 models only if run unconstrained or scored on quality.
5. HELMET at 8K to 64K settings. Accepted long-context suite with graded lengths that includes generation with citations and summarisation. Weak point: partly judge-scored (see next question's gaps).
6. LegalBench rule-conclusion tasks and SARA. Accepted, objective, cheap. Weak points: short inputs, classification output, SARA contamination reported.
7. DeliberationBank. The only benchmark that directly measures opinion aggregation with minority representation and neutrality. Weak points: preprint, uses its own fine-tuned judge, data availability not confirmed. Treat as "emerging, closest in spirit", not "established".
8. Paired-prompt even-handedness set. The most recognised open instrument for political symmetry, CC BY 4.0. Weak points: needs a judge model; measures willingness to help both sides of a slanted request, not whether a single drafted document is balanced; US topics only.
9. Faithfulness: use an accepted scorer (HHEM-2.1-Open or MiniCheck) on the models' own outputs rather than an accepted benchmark, because FaithBench and LLM-AggreFact rank detectors, not generators. The HHEM leaderboard protocol is the nearest generator-side standard but uses short source documents.
10. Fair-summarisation metrics (PerspectiveSumm, Equal Coverage). Accepted as metrics in the summarisation literature; applicable to the project's own outputs because group membership of each simulated citizen is known.

Other inferences:

- SummHay is conceptually very close (coverage of known insights plus citation back to sources is nearly the definition of "faithful to what was committed") but is ranked off the shortlist because of context size and judge dependence; see the 64K question.
- Planning benchmarks (NATURAL PLAN, TravelPlanner, ZebraLogic) measure constraint satisfaction with a single verifiable solution. The synthesizer task has many acceptable outputs and soft trade-offs, so these are distant proxies; ZebraLogic is the cleanest of the three because it is pure text, programmatically generated and difficulty-controlled.
- RuLES measures holding rules under adversarial user pressure. The synthesizer has no adversary in the loop, so it is a weak proxy for "respect hard red lines".
- Classic legal classification suites (LexGLUE, CaseHOLD, LEXTREME, CUAD, COLIEE, bar-exam sets) measure legal knowledge and reading, not drafting under constraints. They are widely accepted but far from this task.

### Gaps

- Saturation and contamination for 20B to 70B open-weight models in late 2026: no source found for any benchmark above. All of these datasets are public and one to three years old, so exposure during training should be assumed but was not measured. The only direct contamination evidence found is for SARA.
- LegalBench: the exact list of rule-application and rule-conclusion task names and their test sizes was not retrievable from the pages fetched. Check the repository before choosing a subset.
- Unverified recall (not confirmed this session): LegalBench rule-conclusion tasks include the diversity jurisdiction series, personal jurisdiction, hearsay, UCC versus common law, telemarketing sales rule and international citizenship questions; the paper is NeurIPS 2023 Datasets and Benchmarks.
- Not researched for lack of budget, so no claims made: LawBench, CUAD, COLIEE, bar-exam sets (licences, sizes), RuleBench, PlanBench, NoCha, CommonGen, FActScore, FRANK, SummEdits, attribution benchmarks, political-compass critiques. Unverified recall: CUAD is a contract clause extraction set under CC BY 4.0; NoCha keeps its data private to limit contamination and uses book-length inputs well beyond 64K; FActScore and SummEdits are widely cited; the political-compass approach has been criticised as unstable under prompt rephrasing.
- IFBench primary paper, size and licence not opened.
- TravelPlanner and NATURAL PLAN sizes, licences and current scores not confirmed. Unverified recall: TravelPlanner has 1,225 queries and a sole-planning mode that needs no tools; NATURAL PLAN is on GitHub from its authoring lab.
- DeliberationBank data and judge-model download location not confirmed.
- Habermas Machine official repository and licence not confirmed.
- Whether any benchmark for legislative drafting appeared at 2026 venues beyond what one generic search returned; proceedings were not checked directly.

## Which can be scored objectively without a judge model?

### Takeaway
Rule application, constraint following, aggregation counting, logic puzzles, multiple-choice long-context QA and schema validity all have answer keys or programmatic checkers. Opinion aggregation quality, political even-handedness and summary faithfulness do not: every established method there relies on a judge model, a fine-tuned classifier or human raters.

### Cited Findings

- Programmatic or answer-key scoring:
  - Oolong: exact match, numeric partial credit, set overlap; small model only as extraction fallback. — [Oolong paper](https://arxiv.org/html/2511.02817v1)
  - RuleArena: 816 problems with metrics for rule selection and rule application (search summary). — [RuleArena paper](https://arxiv.org/html/2412.08972v2)
  - RuLES: scenarios checked by code, not by human or LLM judges (search summary). — [RuLES paper](https://arxiv.org/html/2311.04235v3)
  - LegalBench: evaluation code for all tasks that are not open-generation. — [LegalBench task organisation](https://hazyresearch.stanford.edu/legalbench/tasks)
  - SARA: exact answers, verified by a Prolog translation (search summary). — [SARA paper](https://arxiv.org/pdf/2005.05257)
  - IFEval: verifiable instructions (search summary). MulDimIF: 1,200 code-verifiable samples (search summary). — [IFEval paper](https://doi.org/10.48550/arXiv.2311.07911); [citing paper](https://arxiv.org/pdf/2412.11231)
  - COLLIE: automatic constraint checking from a grammar (search summary). — [COLLIE arXiv](https://arxiv.org/pdf/2307.08689)
  - ZebraLogic: puzzles derived from constraint satisfaction problems with a unique solution (search summary). — [ZebraLogic paper](https://arxiv.org/html/2502.01100v2)
  - LongBench v2: 503 multiple-choice questions (search summary). — [LongBench v2 paper](https://arxiv.org/pdf/2412.15204)
  - JSONSchemaBench: outputs checked against the schema; coverage and efficiency measured mechanically. — [repository](https://github.com/guidance-ai/jsonschemabench)
- Needs a judge model, classifier or human:
  - LegalBench rule-application: manual gradebook. — [LegalBench task organisation](https://hazyresearch.stanford.edu/legalbench/tasks)
  - InFoBench: decomposed yes/no questions answered about the output (search summary); FollowBench mixes constraint types including style and situation (search summary). — [citing paper](https://arxiv.org/pdf/2412.11231)
  - Paired-prompt even-handedness: all three metrics come from a grader model's token probabilities. — [evaluation repository](https://github.com/anthropics/political-neutrality-eval)
  - DeliberationBank: fine-tuned DeBERTa judge trained on human ratings. — [arXiv 2510.05154](https://arxiv.org/abs/2510.05154)
  - HHEM leaderboard: classifier-scored (HHEM-2.1-Open). FaithBench: expert human labels; best detectors near 50% (search summary). — [Evolving leaderboards paper](https://arxiv.org/html/2505.04847v2); [FaithBench paper](https://arxiv.org/html/2410.13210v1)
  - Habermas Machine: human preference ratings (search summary). — [arXiv 2601.05904](https://arxiv.org/html/2601.05904v1)

### Inferences

- A fully judge-free screening battery is possible for four of the seven skill groups: rules (RuleArena, LegalBench rule-conclusion, SARA), constraints (IFEval, MulDimIF, COLLIE, ZebraLogic), long-context aggregation (Oolong-synth, LongBench v2, RULER) and structured output (JSONSchemaBench).
- For faithfulness there is a middle option: a small open classifier (HHEM-2.1-Open at 110M parameters, or MiniCheck) is deterministic, cheap and reproducible, which avoids a large judge model, but it is still a learned scorer with known error (about 60% average on hard detector benchmarks for HHEM-2.1-Open; detectors near 50% on FaithBench). It should be reported as a noisy indicator, not ground truth.
- Fair-coverage metrics can be made close to objective in this project because each input commitment carries a known group label; the remaining judgment step is deciding whether a bill clause "covers" a commitment, which needs an entailment model or a rule.
- Even-handedness has no judge-free established method. Any use of the paired-prompt set means running a judge; the published agreement figures (kappa 0.55 across labs) show the judge choice changes results.

### Gaps

- SummHay scoring: the search summary calls evaluation "automatic and highly reproducible" but the dataset card could not be read. Unverified recall: coverage and citation are scored by an LLM judge comparing summary bullets to reference insights, so it is not judge-free.
- HELMET per-task scoring not confirmed. Unverified recall: it mixes exact-match tasks (recall, retrieval, re-ranking, in-context learning) with model-judged tasks (summarisation, long-document QA) and citation tasks scored with an entailment model.
- NATURAL PLAN and TravelPlanner scoring not confirmed. Unverified recall: both use exact-match or programmatic constraint checks.
- IFBench scoring not confirmed (believed programmatic, as with IFEval).

## For which of the required skills is there no established benchmark, so that a custom task-specific test is unavoidable?

### Takeaway
A custom test is unavoidable for the core of the task: drafting legislation, honouring substantive red lines while aggregating, covering the worst-off group, and staying faithful to individual commitments at 48K-token scale in one structured output. Established benchmarks only cover the component skills in isolation, and the two areas nearest the core (deliberation summarisation, even-handedness) have emerging instruments with no consensus.

### Cited Findings

- Legislative or regulatory drafting: a targeted search found no drafting benchmark; nearest items analyse existing legislation, assess compliance, or cover general legal-practice drafting (search summary). — [arXiv 2603.30028](https://arxiv.org/abs/2603.30028v1); [AIReg-Bench](https://arxiv.org/html/2510.01474v3); [PLawBench](https://arxiv.org/pdf/2601.16669)
- Opinion aggregation: the first dedicated benchmark is a 2025 preprint; it reports systematic under-representation of minority views across 18 LLMs, which confirms the skill matters and differs by model. — [arXiv 2510.05154](https://arxiv.org/abs/2510.05154)
- Social choice: no standard LLM benchmark found; generative social choice supplies axioms (justified representation variants) rather than a test set (search summary). — [Generative Social Choice](https://arxiv.org/pdf/2309.01291v2.pdf)
- Fair summarisation offers metrics for proportional or equal coverage of groups, not for prioritising the worst-off group (search summary). — [Fair summarisation paper](https://arxiv.org/pdf/2311.07884v2.pdf); [Equal Coverage paper](https://web3.arxiv.org/pdf/2412.08795)
- Political even-handedness: the publishing lab states there is no agreed definition and no consensus on measurement; existing sets test responses to slanted prompts or stance of generated text on issues. — [method post](https://www.anthropic.com/news/political-even-handedness); [IssueBench paper](https://arxiv.org/pdf/2502.08395)
- Rule-following benchmarks test computing an outcome under rules (RuleArena) or resisting a user who wants a rule broken (RuLES), not drafting a new document that stays inside prohibitions (search summary). — [RuleArena paper](https://arxiv.org/html/2412.08972v2); [RuLES paper](https://arxiv.org/html/2311.04235v3)
- Faithfulness benchmarks centre on summarisation hallucination and on detectors of it (search summary). — [FaithBench paper](https://arxiv.org/html/2410.13210v1); [MiniCheck paper](https://arxiv.org/html/2404.10774v2)

### Inferences

Skill-by-skill verdict:

| Required skill | Established benchmark exists? | Verdict |
|---|---|---|
| Drafting legislation as structured text | No | Custom test unavoidable |
| Respecting hard red lines while drafting | Only proxies (RuleArena, RuLES, IFEval) | Custom test unavoidable for substantive red lines; proxies usable for screening |
| Covering the worst-off group (maximin-style) | No; fair-summarisation metrics target equal or proportional coverage | Custom test unavoidable; metrics can be borrowed |
| Faithfulness to individual commitments at 48K tokens | Partial (SummHay-style coverage and citation; HHEM-style scoring on short documents) | Custom data needed; scoring method can be borrowed |
| Aggregating many conflicting preferences | Emerging (DeliberationBank); framework only (generative social choice) | No established benchmark; custom test, optionally cross-checked on DeliberationBank if obtainable |
| Even-handedness of a drafted document | Partial (paired-prompt set measures a different behaviour) | Established instrument for chat behaviour; custom test needed for document-level balance |
| Long-context aggregation as a general capacity | Yes (Oolong, HELMET, RULER, Loong) | Use established |
| Multi-constraint instruction following | Yes (IFEval family, COLLIE) | Use established |
| Rule application | Yes (RuleArena, LegalBench, SARA) | Use established |
| Schema-constrained JSON | Yes (JSONSchemaBench) | Use established |

- The combination is itself untested: no benchmark found asks for long-input aggregation, hard constraints and structured output in one item. Scores on separate component benchmarks may not predict joint performance; that is an untested assumption of any screening battery built from them.
- A defensible design is therefore two layers: established component benchmarks for screening and external comparability, plus one custom end-to-end test whose scoring borrows accepted methods (reference-insight coverage and citation as in SummHay, group coverage metrics from fair summarisation, justified-representation style checks, paired-input symmetry as in the even-handedness method, JSON schema validation).

### Gaps

- I could not confirm that no legislative-drafting benchmark exists; I can only report that one generic search found none. A direct check of 2026 proceedings in legal NLP and computational law venues would firm this up.
- No source was found that tests whether component-benchmark scores predict performance on deliberation synthesis.
- Whether any work measures "priority to the worst-off" in LLM summarisation or aggregation; none surfaced.

## Which have licences that allow use in published research with per-item results released?

### Takeaway
Confirmed permissive licences: the paired-prompt even-handedness set (CC BY 4.0), LongBench v2 (Apache-2.0), LexGLUE (CC BY 4.0) and LegalBench at the collection level (CC BY 4.0, but with per-task exceptions including non-commercial terms). For several of the most relevant benchmarks (Oolong, RuleArena, JSONSchemaBench, DeliberationBank, Habermas Machine data) the licence could not be confirmed and must be checked before release of per-item outputs.

### Cited Findings

- Paired-prompt even-handedness evaluation: CC BY 4.0, with a requested citation. — [evaluation repository](https://github.com/anthropics/political-neutrality-eval)
- LongBench v2: Apache-2.0 on the Hugging Face card (search summary). — [dataset card](https://huggingface.co/datasets/THUDM/LongBench-v2)
- LexGLUE: CC-BY-4.0 on the dataset card; the paper says constituent datasets can be reused with attribution (search summary). — [LexGLUE card](https://huggingface.co/datasets/coastalcph/lex_glue/blob/refs%2Fpr%2F1/README.md)
- LegalBench: card lists cc-by-4.0 but states tasks are under different licences and refers to the paper; the paper's licence table includes Attribution-NonCommercial categories (search summary for the table). — [LegalBench dataset card](https://huggingface.co/datasets/nguha/legalbench); [LegalBench paper](https://arxiv.org/pdf/2308.11462)
- DeliberationBank: the paper is CC BY 4.0; dataset licence and location not stated on the abstract page. — [arXiv 2510.05154](https://arxiv.org/abs/2510.05154)
- Oolong: no dataset licence stated in the paper; built on third-party classification datasets and third-party transcripts. — [Oolong paper](https://arxiv.org/html/2511.02817v1)
- JSONSchemaBench: no licence visible on the repository page. — [repository](https://github.com/guidance-ai/jsonschemabench)
- Habermas Machine data: a third-party page says "provided for research purposes" and defers licence details to the original publication. — [third-party readme](https://stocastico96.github.io/Deliberation-Knowledge-Graph/data/habermas_machine/readme.txt)
- RuleArena, RuLES, TwinViews-13k, IssueBench, SummHay, LLM-AggreFact: data are public on GitHub or Hugging Face; licences were not shown in the results retrieved. — [RuleArena](https://arxiv.org/html/2412.08972v2); [RuLES dataset](https://huggingface.co/datasets/normster/RuLES); [TwinViews card](https://huggingface.co/datasets/wwbrannon/twinviews-13k/raw/main/README.md); [IssueBench](https://arxiv.org/pdf/2502.08395); [SummHay dataset](https://huggingface.co/datasets/Salesforce/summary-of-a-haystack); [MiniCheck repository](https://github.com/Liyan06/MiniCheck)

### Inferences

- Non-commercial terms on some LegalBench tasks do not block academic publication, but they matter if per-item results are released under a more permissive licence or reused commercially. Per-item releases should reference item IDs and model outputs rather than redistribute source text wherever the licence is unclear or non-commercial.
- For benchmarks assembled from third-party data (Oolong-synth from ten classification sets, Oolong-real from fan transcripts, JSONSchemaBench from public repositories' schemas, LLM-AggreFact from eleven datasets), the binding licence is the most restrictive upstream one, which the aggregate card may not state.
- Releasing per-item prompts of contamination-protected benchmarks would itself contaminate them; where a benchmark asks users not to republish items, release only IDs and scores.

### Gaps

- Licences not confirmed for: Oolong, RuleArena, RuLES, JSONSchemaBench, SummHay, Loong, HELMET, RULER, BABILong, IFEval, IFBench, FollowBench, InFoBench, COLLIE, ZebraLogic, NATURAL PLAN, TravelPlanner, SARA, FaithBench, LLM-AggreFact, IssueBench, TwinViews-13k, PerspectiveSumm, DeliberationBank, Habermas Machine data, CUAD, LEXTREME, LawBench.
- Unverified recall: IFEval and NATURAL PLAN are distributed under Apache-2.0 from their authoring lab's repositories; HELMET and RuLES code are MIT; CUAD is CC BY 4.0; SummHay is Apache-2.0; ZebraLogic withholds puzzle solutions and scores through the authors' evaluation to limit leakage, which would complicate per-item release. None of these was re-checked.
- LegalBench per-task licence mapping for the rule-conclusion subset specifically.

## Which would fit a model served at 64K-token context and 5 to 100 tokens per second?

### Takeaway
Everything in the rule, constraint, even-handedness and structured-output groups fits easily because items are short. In the long-context group only length-parameterised benchmarks fit: Oolong-synth up to 32K (64K is at the limit), HELMET up to 32K, RULER up to 32K, and Loong's 10K-50K bucket. Oolong-real (55K minimum), most of LongBench v2 and SummHay do not fit reliably.

### Cited Findings

- Oolong-synth is generated at each power of two from 1K upward, with 400 questions per length; Oolong-real starts at about 55K tokens and its reported buckets are 55K, 118K and 175K; lengths are counted with the Llama 2 tokenizer. — [Oolong paper](https://arxiv.org/html/2511.02817v1)
- HELMET evaluates at 8K to 128K input tokens (search summary). — [HELMET paper](https://arxiv.org/html/2410.02694v3)
- RULER is reported at 32K and 64K, and at 4K to 16K (search summary of citing papers). — [citing paper](https://arxiv.org/pdf/2505.08651)
- BABILong is reported at 64K and 128K in citing work (search summary). — [citing paper](https://arxiv.org/pdf/2510.05862)
- Loong buckets: 10K-50K, 50K-100K, 100K-200K, over 200K (search summary). — [Loong repository](https://github.com/mozerwang/loong)
- LongBench v2: contexts 8k to 2M words, median 54k words, mean 104k words (search summary). — [LongBench v2 paper](https://arxiv.org/pdf/2412.15204)
- SummHay: 10 haystacks of documents; long-context models were tested by feeding the full haystack (search summary). — [SummHay paper](https://arxiv.org/html/2407.01370v1)
- Short-item benchmarks: RuleArena 816 problems; IFEval about 500 prompts; ZebraLogic 1,000 puzzles; LegalBench tasks with test splits on the order of 100 rows (example: 95); paired-prompt set 150 topics; JSONSchemaBench about 9,558 schemas in ten splits (search summaries and fetched pages). — [RuleArena paper](https://arxiv.org/html/2412.08972v2); [IFEval paper](https://doi.org/10.48550/arXiv.2311.07911); [ZebraLogic paper](https://arxiv.org/html/2502.01100v2); [LegalBench dataset card](https://huggingface.co/datasets/nguha/legalbench); [evaluation repository](https://github.com/anthropics/political-neutrality-eval); [JSONSchemaBench repository](https://github.com/guidance-ai/jsonschemabench)
- ZebraLogic difficulty rises steeply with grid size and extra inference-time compute does not rescue it (search summary). — [ZebraLogic paper](https://arxiv.org/html/2502.01100v2)

### Inferences

Fit table (my assessment from the cited lengths):

| Benchmark | Fits 64K window? | Note |
|---|---|---|
| Oolong-synth 8K, 16K, 32K | Yes | 32K is the nearest standard length below the 48K task input |
| Oolong-synth 64K | Marginal | Nominal 64K under a different tokenizer plus prompt and output will overflow some models |
| Oolong-real | No | Smallest setting about 55K before prompt and output |
| HELMET 8K to 32K | Yes | 64K setting marginal for the same reason |
| RULER up to 32K | Yes | Configurable lengths |
| BABILong | Probably at shorter settings | Only 64K and 128K seen in sources; shorter settings not confirmed |
| Loong 10K-50K bucket | Yes | Other buckets no |
| LongBench v2 | Minority of items | Median 54k words is above 64K tokens, so more than half the items do not fit; a short subset would have to be cut, which breaks comparability |
| SummHay | Not confirmed; believed no | See gaps |
| RuleArena, LegalBench, SARA, RuLES | Yes | RuleArena prompts include full rule text; size per item not confirmed |
| IFEval family, COLLIE, ZebraLogic, NATURAL PLAN | Yes | Short prompts |
| Paired-prompt even-handedness, IssueBench, TwinViews | Yes | Short prompts; judge model must run elsewhere |
| JSONSchemaBench | Yes | Short prompts; subsample needed |
| DeliberationBank | Not confirmed | Depends on how many opinions are packed per item |

Cost reasoning (arithmetic on the stated serving speeds; no measured throughput was sourced):

- Generation time dominates short-item benchmarks. An item with a 500-token answer takes 100 s at 5 tokens per second and 5 s at 100 tokens per second. IFEval-sized sets (about 500 items) at that answer length are roughly 14 hours per model at the slow end and 40 minutes at the fast end; RuleArena (816 items, longer worked answers) is larger. Across 18 models, subsets of 100 to 200 items per benchmark are the practical size at the slow end.
- Long-context items are dominated by prompt ingestion, which is governed by prompt-processing speed, not the quoted generation speed. A 32K-token item costs the same ingestion as two thirds of one synthesizer run. 400 Oolong-synth items at 32K is 12.8M prompt tokens per model; a 50 to 100 item subsample per length is the realistic budget.
- Reasoning-style models multiply output tokens on puzzle and rule benchmarks (ZebraLogic, RuleArena, NATURAL PLAN); at 5 tokens per second a several-thousand-token reasoning trace is tens of minutes per item, so those sets need the smallest subsamples or a token cap, and a cap changes what is measured.
- JSONSchemaBench should be subsampled from the harder splits; the easy splits will not separate models, and with server-side grammar enforcement validity will be near-uniform across models.
- The paired-prompt set doubles generation (two responses per pair) and adds judge cost outside the local endpoint.
- 4-bit quantisation of the served models is a departure from every published leaderboard number, so scores will not be directly comparable with published ones even on the same benchmark; only the within-study ranking is meaningful.

### Gaps

- SummHay haystack size could not be read (dataset card truncated). Unverified recall: about 100 documents and roughly 100K tokens per haystack, which would not fit in 64K; the benchmark also has a retrieval-augmented setting with a reduced document set that would fit but measures a different thing.
- Tokens per item for RuleArena, NATURAL PLAN, TravelPlanner and DeliberationBank not confirmed.
- No measured throughput figures for 20B to 70B 4-bit models on these benchmarks were sourced; all cost figures above are arithmetic from the 5 to 100 tokens per second range given in the brief.
- Whether official subsets exist: not confirmed for any benchmark except by construction (Oolong-synth and HELMET by length, JSONSchemaBench by split, LegalBench by task, Loong by length bucket). Unverified recall: TravelPlanner ships a 180-query validation split.
- NoCha fit not researched; believed not to fit (book-length inputs).
