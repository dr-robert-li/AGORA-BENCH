# What published benchmarks measured when language models solve combinatorial optimisation problems in text without tools

Second pass over primary sources, written 14 December 2026. Scope: text-only evaluation, no tools or code execution, unless a row says otherwise.

How to read this file:

- **Measured** means a number printed in the paper (table, figure text or appendix) or in the authors' repository, with its locator.
- **Derived** means I computed it from numbers or data files the authors released. Derived figures are not in the paper and are labelled every time.
- **Authors' interpretation** means a reading the authors give without a controlled measurement behind it.
- Nothing in this file comes from a search summary or an abstract alone. Where I could not read a source in full, the table in section 1 says how much I read, and nothing is recorded from the unread parts.

Working copies of the papers, the cloned repositories and my analysis script were kept in a session scratch directory (`/tmp/claude-1000/s/718905910434/scratchpad`), which is temporary. The method for each derived figure is described next to it so it can be rerun.

---

## 1. Sources and how much of each was actually read

| # | Source | Link read | How much was read | Notes |
|---|---|---|---|---|
| 1 | NLCO, "Reasoning in a Combinatorial and Constrained World" (arXiv 2602.02188v2, Findings of ACL 2026) | [HTML v2](https://arxiv.org/html/2602.02188v2) | **Full text and appendix**, with gaps: body in full; Appendix B (taxonomy), C.3 (instance creation for set and knapsack problems, Tables 9 and 10), Table 5 (sizes), Appendix E (model configuration), Appendix F (Tables 12 and 13). Not read: C.1, C.2, C.4 in detail, Appendix D (prompts), trace examples. | No repository link found in the HTML, so no instance files were inspected. |
| 2 | EHOP, "A Knapsack by Any Other Name: Presentation impacts LLM performance on NP-hard problems" (arXiv 2502.13776v2, Duchnowski, Pavlick, Koller) | [PDF](https://arxiv.org/pdf/2502.13776), [repository](https://github.com/coli-saar/ehop) | **Full text and appendix** (PDF body and Appendices A to K; Table 14 read from the page image because text extraction garbled it). **Repository data analysed**: generator code, all knapsack instance files, released result files for GPT-4o and Qwen3-32B thinking. | These are **one paper**, not two. arXiv has no HTML rendering (`arxiv.org/html/2502.13776`, `v1`, `v2` all return 404), which is why the first pass recorded a 404. Per-size results exist in the paper only as figures; per-size numbers below are derived from the released result files. No DeepSeek-R1 result files are in the repository. |
| 3 | ConstraintBench (arXiv 2602.22465v2, February 2026) | [HTML v2](https://arxiv.org/html/2602.22465v2) | **Full text and appendix** (all sections, Appendices A to D). | No knapsack or set cover domain. No instance sizes reported anywhere. |
| 4 | NPPC, "Nondeterministic Polynomial-time Problem Challenge" (arXiv 2504.11239v2, TMLR) | [HTML v2](https://arxiv.org/html/2504.11239v2), [repository](https://github.com/SMU-DIGA/nppc) | **Body and most of the appendix**: sections 4 to 7, A.6, C.1 (level parameters in full), F, G (Tables 10 to 21), M; Figure 28 viewed as an image. Repository generators for Vertex Cover, Minimum Cover and Subset Sum read. Not read: A.1 to A.5, A.7 to A.10, B, D, E, L. | Repository has no result files. |
| 5 | MathConstraint (arXiv 2605.08498, May 2026) | [HTML](https://arxiv.org/html/2605.08498) | **Partial**: sections 3, 4.1, 4.4, 4.5; Appendix B, D (Tables 5 to 9), E (Table 10); Tables 12, 16, 22, 24, 27; selected rows of Table 29; catalogue entries I.17, I.18, I.20, I.39. Not read: sections 4.2 and 4.3 (tool use), the other appendix tables, traces. | Satisfaction and decision with witness, not optimisation. |
| 6 | NPHardEval (arXiv 2312.14890v4, ACL 2024) | [HTML](https://arxiv.org/html/2312.14890), [repository](https://github.com/casmlab/NPHardEval) | **Body, partial**: sections 3, 4.1, 4.4, 5.1. Not read: 5.2, 5.3, appendices. **Repository data analysed**: knapsack instance files (both data versions) and `summary/results.csv`. | Per-level results are figures in the paper; per-level numbers below come from the repository's results file. A `secrets.txt` in the repository was not opened. |
| 7 | NPHardEval4V (arXiv 2403.01777) | [HTML](https://arxiv.org/html/2403.01777) | Abstract, introduction and section headings only. | Evaluates vision-language models. Out of scope. **Nothing recorded from it.** |
| 8 | GraphArena (arXiv 2407.00379v2, ICLR 2025) | [HTML v2](https://arxiv.org/html/2407.00379v2), [repository README](https://github.com/squareRoot3/GraphArena) | **Body, partial, plus part of the appendix**: sections 1, 2.1 to 2.3, 3 setup, 3.1; Appendix C text; Tables 1, 4, 5. README leaderboard read. Not read: section 3.2, Tables 6 to 8 in detail, prompts. Figures not viewed. | The README adds a DeepSeek-R1 row that is not in the paper. |
| 9 | NLGraph (arXiv 2305.10037, NeurIPS 2023) | [HTML](https://arxiv.org/html/2305.10037) | Section 2 (tasks, Table 1), figure captions, Appendix D text on scale. Results for the NP-hard task (Hamilton path) are a figure only. | 2023 models (text-davinci-003 era). Little of use; see findings. |
| 10 | Forge / Forge-Bench (arXiv 2605.08905, May 2026) | [HTML](https://arxiv.org/html/2605.08905) | **Partial**: sections 2.1 to 2.3, 4.1, 4.2, Table 2; Appendix A.5.1 to A.5.3 (set cover, subset sum, knapsack level parameters). Not read: section 3, ablations, A.5.4 to A.5.10. | No evaluation token settings found by text search. |
| 11 | NP-Engine (arXiv 2510.16476, October 2025) | [HTML](https://arxiv.org/html/2510.16476) | Table 2 and a few lines of section 2 only. | Its Table 2 rows are identical to Forge's Table 2 for the models both list; it appears to be an earlier version of the same work. Nothing recorded beyond that. |
| 12 | "Large Language Models as End-to-end Combinatorial Optimization Solvers" (arXiv 2509.16865, September 2025) | [HTML](https://arxiv.org/html/2509.16865) | **Partial**: Table 1, section 5.1, the instance-scale sentence in section 5.2, Appendix D (baseline prompting), the MIS and MVC generation paragraphs. | Found by search in this pass. Baseline rows only are relevant. |
| 13 | Hazra et al., "Have Large Language Models Learned to Reason? A Characterization via 3-SAT" (arXiv 2504.03930v1, April 2025) | [HTML v1](https://arxiv.org/html/2504.03930v1) | **Body and part of the appendix**: sections 4, 5, 6; Appendix A; B.1 text. Results are figures only and the figures were not viewed. | Found by search in this pass. Satisfiability, not optimisation. The only study found that varies one structural parameter for a reasoning model. |
| 14 | "Empirical Evidence of Complexity-Induced Limits..." (arXiv 2604.13371v1) | [HTML](https://arxiv.org/html/2604.13371v1) | Section headings only. | Planning puzzles (Tower of Hanoi, Checker Jumping, River Crossing), not optimisation. **Nothing recorded.** |
| 15 | Da Ros et al., open-weight models and instance features (arXiv 2512.13374) | not fetched | **Not read.** | Surfaced by search as a feature-extraction study. Nothing recorded. |
| 16 | ZebraLogic, the 3-SAT solving study (2605.28602), "Solver-Hard Is Not Model-Hard" (2607.17047), Pencil Puzzle Bench, The Illusion of Thinking and replies, BBEH, Reasoning Gym, Enigmata, KORGym, DyVal, LiveBench, ARC-AGI-2 | not fetched in this pass | **Not re-read.** | Cited by the first pass. They are outside the list of optimisation sources for this pass. Their first-pass numbers are neither confirmed nor corrected here. |

---

## 2. Corrections to the first pass

First-pass files: `research_notes/Dilemmas search core redesign/llm_hardness_evidence.md` (H) and `benchmark_design_pitfalls.md` (P). Line numbers refer to those files.

### 2.1 Corrected or qualified

| # | First-pass claim | Status | What the source says |
|---|---|---|---|
| 1 | P:137. EHOP "token limits were scaled up by a factor of 4 for thinking models". | **CORRECTED** | Base `max_tokens` is 1024 at temperature 0 for GPT-4o and Llama 3.1 70B. DeepSeek-R1 ran at temperature 0.6 with the limit scaled by **10**, because "performance was near zero without this extension". Qwen3-32B thinking had limits scaled by **4**. [EHOP Appendix A](https://arxiv.org/pdf/2502.13776). So R1's ceiling was about 10,240 tokens and Qwen3's about 4,096. |
| 2 | H:8. "A Knapsack by Any Other Name" not reached (404). | **CORRECTED** | It is the EHOP paper itself (title page of [arXiv 2502.13776](https://arxiv.org/pdf/2502.13776)). Only the HTML rendering is missing. |
| 3 | P:133. "93% of reviewed DeepSeek-R1 knapsack failures in EHOP hit the token limit". | **QUALIFIED** | The 93% is of 100 reviewed non-optimal R1 traces from the zero-shot condition; the passage does not say the sample was knapsack-only, and it sits in a discussion covering all three problems. The cap in force was about 10,240 tokens (row 1). [EHOP section 5.6](https://arxiv.org/pdf/2502.13776) |
| 4 | P:167. R1 solves knapsack "mostly by enumerating candidate solutions until the token limit". | **QUALIFIED** | This is the authors' qualitative reading of traces ("generating and considering as many potential solutions as possible"), not a measurement. [EHOP section 5.6](https://arxiv.org/pdf/2502.13776) |
| 5 | H:58. NLCO per-problem results by tier "were not in the text read". | **CORRECTED** | They exist: [NLCO Table 12, Appendix F](https://arxiv.org/html/2602.02188v2). The table is an average over all 16 evaluated models, not per model. Numbers are in section 3.1 below. No per-model per-task table exists in the paper. |
| 6 | H:30, H:52, P:35, P:62. "Set-based tasks (knapsack, covering) are the easiest family"; "set-cover and knapsack structure with a linear objective is the easiest family measured". | **CONFIRMED as a family-level statement, QUALIFIED by the per-task table** | The paper does say "Set tasks are the easiest" ([NLCO section 4.3](https://arxiv.org/html/2602.02188v2)). But inside that family the spread is wide at the large tier (all-model mean accuracy, [Table 12](https://arxiv.org/html/2602.02188v2)): unweighted Set Cover 0.73, Max k-Coverage 0.66, Hitting Set 0.60, Knapsack 0.52, Quadratic Knapsack 0.29, Set Partitioning 0.12. Knapsack is clearly harder than unweighted set cover, and weighted exact cover is among the hardest tasks in the benchmark. |
| 7 | H:155, P:140. "Instances unsolved because the token budget ran out account for 12.6% of failures". | **CONFIRMED number, QUALIFIED meaning** | 12.6% is the "Unsolvable" share of **infeasible outputs pooled over all models** ([NLCO Figure 3 right and its caption](https://arxiv.org/html/2602.02188v2): "Unsolvable denotes instances that remain unsolved under the token limit"). It is not a share of non-optimal answers, and it is not broken down by model or tier. Token caps differed by model (section 3.4). |
| 8 | P:149. Reasoning models spend "10,000 to 28,000 tokens ... on comparably sized items in NPPC and NLCO". | **QUALIFIED** | Those are whole-benchmark means for the best models. Per task, the all-model mean on NLCO is lower for selection problems: Set Cover 3.25K tokens at 8 to 12 elements and 10.8K at 19 to 25; Knapsack 6.57K at 5 to 10 items and 14.5K at 21 to 30. [NLCO Table 12](https://arxiv.org/html/2602.02188v2) |
| 9 | H:59. NPPC parameter values for "set cover, subset sum, vertex cover, hitting set" not read. | **CORRECTED** | Parameters now read in full ([NPPC Appendix C.1](https://arxiv.org/html/2504.11239v2); values in section 3.1). NPPC has **no Hitting Set** problem (it has "Hitting String"). Per-level accuracy is published only for the 12 core problems (Tables 10 to 21). **No per-level accuracy is published for Subset Sum, Minimum Cover or Set Packing**, and the repository has no result files. |
| 10 | P:14. NPPC "extra levels (11 to 16) were appended for problems where models did not fall below the floor". | **Level counts CONFIRMED, rationale UNVERIFIABLE** | C.1 lists 13 levels for Subset Sum, 16 for Minimum Cover, 11 for Set Packing, 13 for Clique, Independent Set and Partition, 12 for Dominating Set. I did not find the stated reason in the sections read. |
| 11 | P:17. NPPC verifier behaviour "inferred". | **CONFIRMED directly** | The repository verifiers accept any valid certificate (for example any vertex cover of size at most k), not a match to the planted one. [NPPC repository](https://github.com/SMU-DIGA/nppc) |
| 12 | P:138. NPPC "failed attempts usually use more tokens than successes". | **UNVERIFIABLE as a sentence** | Figure 9 plots correct and incorrect solutions as separately coloured points, and the takeaways say tokens "first increase then decrease". I did not find a sentence stating that failures use more tokens. [NPPC section 5.2](https://arxiv.org/html/2504.11239v2) |
| 13 | H:23, H:121. MathConstraint Easy to hard drop and the spread "gpt-5.5 66.9 ... claude-4.6-sonnet 18.5" read as a capability spread. | **Numbers CONFIRMED, interpretation CORRECTED** | Three confounds the first pass did not record. (a) Every model ran with `max_tokens = 16,384` ([Appendix E](https://arxiv.org/html/2605.08498)), and "Length" is the largest failure bucket for several models ([Table 22](https://arxiv.org/html/2605.08498); section 3.4 below). (b) The hard split admits an instance "only if at least one frontier model fails" ([Figure 3 and B.2](https://arxiv.org/html/2605.08498)), so the drop is partly selection. (c) Reasoning settings differed: claude-4.6-sonnet ran with reasoning "none", claude-opus-4.7 with an 8,000-token thinking budget, gemini-3.1-flash-lite at medium, deepseek-v4-flash with none, the rest at high ([Table 10](https://arxiv.org/html/2605.08498)). |
| 14 | H:23. MathConstraint "models accessed 27-28 April 2026". | **UNVERIFIABLE** | Not found in the sections read. The paper says models were "accessed through OpenRouter at temperature 0". |
| 15 | H:31. GraphArena: "All models are under 10% on large NP tasks". | **CORRECTED for 2025** | True of the paper's Table 1 (best is Claude-3.5-Sonnet at 7.2%). The repository README adds DeepSeek-R1 (tested 15 February 2025): NP small 87.7%, **NP large 43.1%**, P small 97.6%, P large 87.7%. [GraphArena README](https://github.com/squareRoot3/GraphArena) |
| 16 | H:57. "Forge-Bench reports solution sizes but only for one tier". | **CORRECTED** | Appendix A.5 gives four tiers (Easy, Medium, Hard, Benchmark) with solution sizes for knapsack and subset sum. Only the Benchmark tier is evaluated in Table 2, and only as a category mean. [Forge A.5.2, A.5.3](https://arxiv.org/html/2605.08905) |
| 17 | H:34. Forge "Selection" scores (99.3 / 98.5 and so on) set against "much larger answers than a 3-4 item set". | **Numbers CONFIRMED, QUALIFIED** | The second number is a quality ratio against a **heuristic**, not exact optimality, and it is a mean over subset sum, set cover and knapsack. It says nothing about exact-optimal accuracy at large solution sizes (section 3.2). |
| 18 | P:110. ConstraintBench: "Claude Opus 4.6 is fourth on feasibility and second on optimality". | **CORRECTED (minor)** | Feasibility: 65.0, 64.0, 50.5 (Opus 4.5), 50.5 (o4-mini), **49.0 (Opus 4.6)**, 44.5. Opus 4.6 is fifth of six on feasibility. Second on joint optimality (21.5) is right. [ConstraintBench Table 3](https://arxiv.org/html/2602.22465v2) |
| 19 | P:216. ConstraintBench quote "can detect large effects but not fine-grained within-domain differences". | **CORRECTED (wording)** | The paper's words: the per-domain sample of 20 "is sufficient to identify the large effects we report (100× feasibility variation across domains) but insufficient for fine-grained analysis within domains". [ConstraintBench limitations](https://arxiv.org/html/2602.22465v2) |
| 20 | P:133, P:136. "18 of 22 errors in ConstraintBench were max-token stops". | **CONFIRMED, scale added** | 22 errors is out of 1,200 evaluations (6 models × 200 tasks), so max-token stops are 1.5% of runs. [ConstraintBench Appendix B](https://arxiv.org/html/2602.22465v2) |
| 21 | P:27. EHOP "Findings of EMNLP 2025". | **UNVERIFIABLE from the paper** | The arXiv PDF carries no venue. |
| 22 | P:193. EHOP quote, reasoning models "similarly sensitive to the presentation". | **UNVERIFIABLE as a verbatim quote** | Not found by text search of the PDF. The Table 3 numbers next to it are confirmed. |
| 23 | P:192. EHOP OPRO: "costumed variants drop about 8 points on average and inverted about 20". | **Half CONFIRMED** | "Costumed dropping by 8 points" is in the text. The inverted figure sits in a passage that text extraction interleaved with a figure, and I could not check it. [EHOP section 5.2](https://arxiv.org/pdf/2502.13776) |
| 24 | P:53, P:117. NPHardEval items marked "snippet only". | **CONFIRMED from the paper** | 10 levels per task, weighted accuracy with weight equal to the level, a separate failure rate, monthly refresh of datapoints. [NPHardEval sections 1, 3, 4](https://arxiv.org/html/2312.14890) |

### 2.2 Confirmed without change

- **NLCO**: every Table 2 number quoted in H:29, H:69, H:122, P:34, P:113 (accuracy, feasibility, tokens for Gemini-3-Flash, GPT-5.1, Claude-Sonnet-4.5, DeepSeek-V3.2, Qwen3-235B-Instruct, Qwen3-14B, Nemotron3-Nano-30B); tier sizes (Table 5); 43 × 3 × 50 = 6,450 instances; 77% / 83% / 56% for GPT-5.1 by objective class (text of section 4.3, read off Figure 2, not per tier); 190 to 10,022 words; cosine filter at 0.7; Gemini-3-Flash 60.9% end-to-end against 83.77% with solver code on the large tier (Table 3); "extra tokens do not fully close the gap". [NLCO](https://arxiv.org/html/2602.02188v2)
- **EHOP**: sizes (knapsack 4, 8, 12, 16, 20, 24 items; colouring and TSP 4 to 9 nodes; 25 per size); HARD keeps only instances the strong greedy fails; colouring sizes 4 and 5 dropped from HARD ("virtually all"); Table 1 to 3 figures (R1 knapsack 62.7 / 48.7; GPT-4o zero-shot CoT 48.0 / 18.0; greedy 75.3% knapsack and 98.0% colouring; R1 with ILP code 98.0 / 97.3; costumed and inverted deltas); "LLMs rarely beat greedy heuristics" is a section heading; "primarily follow a greedy strategy" is the authors' interpretation; R1 names the base problem about 70% of the time; 10% and 16% for GPT-4o inverted answers; the "distorting such a metric" quote; the "dressed up versions of a single textbook problem" limitation. [EHOP](https://arxiv.org/pdf/2502.13776)
- **ConstraintBench**: all Table 3 numbers; domain range 56.7% to 0.0%; tolerance sensitivity 17.1 / 19.7 / 24.4 / 38.1; 4,314 violations with 2,758 structural, 691 entity hallucination, 105 budget or capacity; 64,000 output and 55,000 reasoning tokens; determinism check on 20 tasks; Crew Assignment 0.8% and Project Planning 8.3% feasibility. [ConstraintBench](https://arxiv.org/html/2602.22465v2)
- **NPPC**: 25 problems; level tuples quoted in P:13; "level 1 >90%, level 10 <10%" calibration; 30 instances × 3 seeds (42, 53, 64) = 90; interquartile mean with stratified bootstrap; "the minimum sample size for statistical analysis"; 3-SAT behaviour; Claude-3.7-Sonnet above 50% at level 10 on Superstring (0.74); 10,000 to 20,000 tokens for R1 on 3-SAT, o-series outliers above 40,000, GPT-4o under 2,000; rise-then-fall token pattern; QwQ-32B at a 7,500-token cap (hits it in 64.53% of cases); R1 and Claude failure modes; the prompt contains in-context examples. [NPPC](https://arxiv.org/html/2504.11239v2)
- **MathConstraint**: split medians (17.5 variables / 16.5 constraints / log10 space 8.68 against 46.0 / 154 / 18.7); all accuracy pairs; frontier mean 80.5 to 42.0; witness gaps 53.5 / 51.4 / 54.4; solver-time correlation −0.15; backend split 61.1% against 29.0%; standard error at most 2.8 points at n = 329; the "Deciding existence is easier..." quote. [MathConstraint](https://arxiv.org/html/2605.08498)
- **GraphArena**: Table 1 numbers for GPT-4o and Claude-3.5-Sonnet; size ranges; the four response classes; the sentence "For NP problems, these models typically default to greedy algorithms" (it is in the introduction's summary of findings, an authors' interpretation); GPT-4o on large TSP loses to greedy 77.0% and to the approximation algorithm 88.8% (Table 5). [GraphArena](https://arxiv.org/html/2407.00379v2)
- **Forge-Bench**: instance sizes in H:34; Selection, Planning, Partition and Overall figures in H:34 and H:74. [Forge Table 2 and A.5](https://arxiv.org/html/2605.08905)

### 2.3 Not checked in this pass

Every first-pass number from ZebraLogic, the 3-SAT solving study, "Solver-Hard Is Not Model-Hard", Pencil Puzzle Bench, The Illusion of Thinking, BBEH, Reasoning Gym, Enigmata, KORGym, DyVal, LiveBench and ARC-AGI-2. Treat those as still resting on the first pass.

---

## 3. Findings

### 3.1 Instance sizes, generation method and accuracy by size

#### Takeaway

Every benchmark read generates instances from uniform random or structure-sampled distributions and scales difficulty almost entirely by size. None uses correlated costs, and only two apply any filter (EHOP's greedy filter, MathConstraint's frontier-failure filter). The strongest 2026 reasoning models hold about 89 to 92% exact optimality on 5 to 12 element instances and fall to 53 to 61% at 19 to 30 elements (NLCO, all 43 tasks pooled). For the two tasks nearest to a covering menu, the only per-task numbers are averages over 16 models of mixed strength: unweighted set cover falls from 0.92 to 0.73 and knapsack from 0.85 to 0.52 across those tiers.

#### Cited findings

**NLCO (February 2026; strongest models GPT-5.1, Gemini-3-Flash, Claude-Sonnet-4.5, o4-mini, Grok-4.1-Fast, DeepSeek-V3.2)**

- Sizes by tier, small / medium / large: Knapsack 5–10 / 11–20 / 21–30 items; Set Cover, Set Packing, Set Partitioning, Hitting Set, Max k-Coverage 8–12 / 13–18 / 19–25 elements; Vertex Cover, Independent Set, Dominating Set, Clique 8–12 / 13–18 / 19–25 vertices; TSP, Bin Packing, Quadratic Knapsack 5–10 / 11–15 / 16–25. [NLCO Table 5](https://arxiv.org/html/2602.02188v2)
- Knapsack generation: Pisinger's **uncorrelated** class. Weights and profits are independent uniform integers on 1 to 100, capacity is half the total weight, reference by Gurobi. [NLCO Appendix C.3.15](https://arxiv.org/html/2602.02188v2)
- Set Cover generation: **unweighted** (minimise the number of sets). Sets are 2-hop neighbourhoods in subgraphs sampled from road networks by random walk with restart; each vertex is kept in a set with probability 0.7; duplicates removed. Mean elements / sets / density: small 9.92 / 9.20 / 0.416; medium 15.36 / 14.40 / 0.282; large 21.44 / 20.44 / 0.208. Hitting Set is built the same way (9.84 / 8.90 / 0.410; 15.12 / 14.20 / 0.285; 21.86 / 20.68 / 0.211). [NLCO Appendix C.3.2 and Table 9](https://arxiv.org/html/2602.02188v2)
- Set Partitioning generation: weighted, cost of a set = u × (set size) with u uniform on 1 to 100, so cost is correlated with coverage; mean number of sets 30 / 64 / 124; singleton sets at cost 10,000 guarantee feasibility. Max k-Coverage budget is 20% of the sets (mean k 1.34 / 2.44 / 3.64). [NLCO Appendix C.3 and Table 10](https://arxiv.org/html/2602.02188v2)
- Accuracy over all 43 tasks, small / medium / large ([NLCO Table 2](https://arxiv.org/html/2602.02188v2)):

| Model (setting) | Feasible % S / M / L | Exact optimal % S / M / L | Mean output tokens S / M / L |
|---|---|---|---|
| Gemini-3-Flash (reasoning, high) | 98.8 / 97.5 / 95.4 | 91.6 / 76.8 / 60.9 | 16,993 / 24,325 / 27,700 |
| GPT-5.1 (reasoning, medium) | 98.9 / 98.0 / 95.5 | 90.9 / 72.8 / 57.2 | 6,573 / 12,823 / 16,646 |
| o4-mini (high) | 98.9 / 96.5 / 92.5 | 89.3 / 70.7 / 53.1 | 9,544 / 19,118 / 23,426 |
| Claude-Sonnet-4.5 (reasoning) | 98.7 / 96.7 / 93.2 | 89.0 / 70.4 / 53.0 | 10,755 / 16,802 / 20,590 |
| Grok-4.1-Fast | 98.3 / 93.6 / 83.7 | 88.7 / 70.9 / 53.4 | 6,582 / 12,389 / 16,641 |
| DeepSeek-V3.2 (reasoning) | 98.7 / 96.8 / 92.9 | 88.2 / 69.1 / 54.1 | 9,262 / 15,484 / 19,403 |
| Qwen3-235B-Instruct | 95.3 / 87.6 / 79.7 | 80.1 / 54.9 / 36.3 | 6,701 / – / 9,988 |
| Qwen3-14B | 70.4 / 58.1 / 48.9 | 38.7 / 17.5 / 7.8 | 2,492 / – / 3,328 |

- Per-task results, **mean over all 16 models**, small / medium / large ([NLCO Table 12](https://arxiv.org/html/2602.02188v2)):

| Task | Feasible S / M / L | Exact optimal S / M / L | Mean tokens S / M / L |
|---|---|---|---|
| Set Cover (unweighted) | 0.96 / 0.90 / 0.83 | 0.92 / 0.84 / 0.73 | 3.25K / 7.06K / 10.8K |
| Hitting Set | 0.96 / 0.92 / 0.77 | 0.87 / 0.79 / 0.60 | 3.37K / 6.41K / 11.0K |
| Max k-Coverage | 0.99 / 0.98 / 0.96 | 0.96 / 0.85 / 0.66 | 2.17K / 7.87K / 13.2K |
| Knapsack | 0.96 / 0.92 / 0.83 | 0.85 / 0.68 / 0.52 | 6.57K / 11.4K / 14.5K |
| Set Packing | 0.88 / 0.83 / 0.83 | 0.86 / 0.79 / 0.75 | 10.2K / 15.2K / 17.9K |
| Set Partitioning (weighted) | 0.80 / 0.65 / 0.44 | 0.68 / 0.41 / 0.12 | 11.2K / 19.7K / 25.4K |
| Min Vertex Cover | 0.86 / 0.77 / 0.66 | 0.80 / 0.72 / 0.54 | 9.15K / 13.2K / 17.7K |
| Quadratic Knapsack | 0.94 / 0.90 / 0.85 | 0.75 / 0.48 / 0.29 | – |
| Generalised Assignment | 0.96 / 0.92 / 0.77 | 0.84 / 0.66 / 0.37 | – |
| Bin Packing | 0.98 / 0.92 / 0.83 | 0.94 / 0.81 / 0.64 | – |
| TSP | 0.97 / 0.93 / 0.91 | 0.21 / 0.16 / 0.05 | – |
| Max-Cut | 0.97 / 0.95 / 0.94 | 0.60 / 0.37 / 0.16 | – |

  ("–" means I did not record the token cell, not that the paper lacks it.)
- Authors' interpretation: small-tier instances are "small enough so that the solution space could be sufficiently explored"; set tasks are easiest because they involve "relatively local, enumerable choices". [NLCO section 4](https://arxiv.org/html/2602.02188v2)

**EHOP (February 2025; GPT-4o 2024-08-06, Llama 3.1 70B, Qwen3-32B, DeepSeek-R1)**

- Knapsack generator: profits and weights are independent uniform integers on 1 to n (the range grows with the number of items); capacity is uniform between the smallest weight and total weight minus one. The code comments that the maximum weight would have been a better lower bound. HARD regenerates until density-greedy (sort by value over weight, add what fits) is not optimal. [EHOP repository, `problems/knapsack/generator.py`](https://github.com/coli-saar/ehop)
- Whole-dataset accuracy, textbook presentation: RANDOM knapsack, GPT-4o zero-shot CoT 48.0%, one-shot CoT 50.0%, density-greedy baseline 75.3%; DeepSeek-R1 zero-shot 62.7%; Qwen3-32B thinking 28.7%. HARD knapsack: GPT-4o zero-shot CoT 18.0%; DeepSeek-R1 48.7%; Qwen3-32B thinking 23.3%; weak greedy (highest value first) 61.3%. [EHOP Tables 1, 2, 3](https://arxiv.org/pdf/2502.13776)
- Per-size accuracy is shown only in Figures 3 to 6. **Derived** from the released result files (`data/results/knapsack/knapsack-llm/*/{random,hard}_dataset/consolidated.csv`, textbook presentation, 25 instances per size; my recomputed dataset means match the paper's 48.0, 50.0, 75.3 and 23.3, and are one instance off for Qwen3 RANDOM at 29.3 against 28.7):

| Items | 4 | 8 | 12 | 16 | 20 | 24 |
|---|---|---|---|---|---|---|
| GPT-4o zero-shot CoT, RANDOM, % optimal | 88 | 56 | 64 | 28 | 32 | 20 |
| GPT-4o zero-shot CoT, HARD, % optimal | 76 | 8 | 8 | 0 | 4 | 12 |
| GPT-4o one-shot CoT, RANDOM, % optimal | 88 | 68 | 48 | 52 | 28 | 16 |
| Qwen3-32B thinking, RANDOM, % optimal | 88 | 32 | 36 | 4 | 8 | 8 |
| Qwen3-32B thinking, HARD, % optimal | 100 | 16 | 20 | 0 | 0 | 4 |

- No per-size numbers exist for DeepSeek-R1: the paper gives figures only and the repository has no R1 result files.
- "Even ILP Python with GPT-4o is below 5% optimization accuracy on textbook Graph Coloring instances with 12 and 15 nodes." [EHOP section 5.1](https://arxiv.org/pdf/2502.13776)

**NPPC (April 2025; DeepSeek-R1, o3-mini, o1-mini, Claude-3.7-Sonnet without thinking, GPT-4o, DeepSeek-V3)**

- Decision versions that require a certificate. Each instance has a planted solution; any valid certificate is accepted; solutions are not unique. The prompt includes an in-context example. Offline models ran at temperature 0.6 with `max_tokens` 7,500. Levels were set by experts and then tuned against DeepSeek-R1 and GPT-4o. The authors explicitly reject solver-based calibration. [NPPC sections 4 and 5, A.6](https://arxiv.org/html/2504.11239v2)
- Level parameters ([NPPC Appendix C.1](https://arxiv.org/html/2504.11239v2)):
  - Vertex Cover (nodes / cover size), levels 1 to 10: 4/2, 8/3, 12/4, 16/5, 20/10, 24/12, 28/14, 32/16, 36/18, 40/20.
  - Subset Sum (elements / max value), 13 levels: 5/100, 10/100, 20/200, 40/400, 80/800, 100/1000, 120/1200, 160/1000, 160/1600, 200/2000, 200/1000, 400/2000, 600/2000.
  - Minimum Cover (elements / sets / k), 16 levels: 5/10/3, 10/20/5, 10/30/5, 15/20/8, 15/30/10, 20/40/10, 25/50/10, rising to 70/140/10; k is fixed at 10 from level 5.
  - Bin Packing (items / capacity / bins): 10/20/3, 20/30/3, 30/30/3, 40/30/3, 50/50/5, 60/50/5, 70/50/5, 80/50/5, 80/30/10, 100/50/10.
  - TSP (cities / target): 5/100, 8/100, 10/100, 12/100, 15/100, 17/200, 20/200, 25/200, 30/200, 40/300.
  - 3-SAT (variables / clauses): 5/5, 15/15, 20/20, 25/25, 30/30, 40/40, 50/50, 60/60, 70/70, 80/80.
- Generators ([NPPC repository](https://github.com/SMU-DIGA/nppc)): Vertex Cover plants a random cover of size k, gives each non-cover node one edge to a random cover node, links each cover node to every other node with probability 0.5, and puts no edges among non-cover nodes. Minimum Cover plants a random partition of the universe into k sets and adds distractor subsets of size between n/k and 2n/k. Subset Sum draws integers uniformly on 1 to the max value and sets the target to the sum of a random subset.
- Vertex Cover accuracy (interquartile mean, 90 instances per level), levels 1 to 10 ([NPPC Table 11](https://arxiv.org/html/2504.11239v2)):

| Model | L1 4/2 | L2 8/3 | L3 12/4 | L4 16/5 | L5 20/10 | L6 24/12 | L7 28/14 | L8 32/16 | L9 36/18 | L10 40/20 |
|---|---|---|---|---|---|---|---|---|---|---|
| DeepSeek-R1 | 1.00 | 1.00 | 1.00 | 1.00 | 0.91 | 0.77 | 0.41 | 0.18 | 0.13 | 0.06 |
| o3-mini | 0.82 | 0.89 | 0.89 | 0.80 | 0.59 | 0.52 | 0.19 | 0.13 | 0.11 | 0.07 |
| Claude-3.7-Sonnet | 1.00 | 0.97 | 0.97 | 0.90 | 0.53 | 0.37 | 0.37 | 0.26 | 0.14 | 0.04 |
| o1-mini | 0.74 | 0.77 | 0.78 | 0.91 | 0.58 | 0.31 | 0.13 | 0.13 | 0.08 | 0.02 |
| DeepSeek-V3 | 0.92 | 0.97 | 0.96 | 0.89 | 0.34 | 0.14 | 0.06 | 0.03 | 0.03 | 0.01 |
| GPT-4o | 0.96 | 0.88 | 0.78 | 0.60 | 0.01 | 0.03 | 0.00 | 0.00 | 0.00 | 0.00 |

- Other optimisation-flavoured core problems, DeepSeek-R1, levels 1 to 10: TSP 1.00 / 0.99 / 0.97 / 0.99 / 0.87 / 0.78 / 0.62 / 0.24 / 0.03 / 0.00 ([Table 15](https://arxiv.org/html/2504.11239v2)); Bin Packing 1.00 / 1.00 / 1.00 / 0.98 / 0.80 / 0.64 / 0.49 / 0.29 / 0.06 / 0.03 ([Table 17](https://arxiv.org/html/2504.11239v2)); 3-SAT 1.00 / 1.00 / 0.99 / 0.98 / 0.97 / 0.91 / 0.83 / 0.64 / 0.23 / 0.13 ([Table 10](https://arxiv.org/html/2504.11239v2)).
- No per-level results are published for Subset Sum, Minimum Cover or Set Packing.

**GraphArena (July 2024, ICLR 2025; README updated with DeepSeek-R1, 15 February 2025)**

- Graphs are sampled from real networks by random walk with restart; 500 small and 500 large per task. Clique, Independent Set and Vertex Cover: small 4 to 14 nodes, large 15 to 30. TSP, Graph Edit Distance, Common Subgraph: small 4 to 9, large 10 to 20. One in-context example in the prompt, temperature 0.1, no output length limit, one run. [GraphArena sections 2 and 3](https://arxiv.org/html/2407.00379v2)
- NP-complete tasks, accuracy / feasible / hallucinated %, small then large: Claude-3.5-Sonnet 47.8 / 74.4 / 25.5 then 7.2 / 51.9 / 47.0; GPT-4o 47.3 / 77.0 / 20.2 then 6.3 / 53.4 / 43.6. [GraphArena Table 1](https://arxiv.org/html/2407.00379v2)
- DeepSeek-R1: NP small 87.7%, NP large 43.1% (accuracy only; no feasibility figure). [GraphArena README](https://github.com/squareRoot3/GraphArena)
- Mean instance: Vertex Cover 14.1 nodes (max 30), 23.3 edges, density 0.31. [GraphArena Table 4](https://arxiv.org/html/2407.00379v2)

**MathConstraint (May 2026; GPT-5.5, Claude-Opus-4.7, Gemini-3.1-Pro, Grok-4.20 and others). Satisfaction with witness, not optimisation.**

- Easy split 266 instances, median 17.5 variables and 16.5 constraints; hard split 329 instances, median 46.0 variables and 154 constraints. The hard split admits only candidates at least one frontier model fails. [MathConstraint Table 5, Figure 3, B.2](https://arxiv.org/html/2605.08498)
- No-tools accuracy, Easy then hard: gpt-5.5 87.6 then 66.9; grok-4.20 85.0 then 58.1; gemini-3.1-pro 84.2 then 51.7; claude-opus-4.7 85.3 then 42.6. [MathConstraint Tables 2 and 3](https://arxiv.org/html/2605.08498)
- Per type on the hard split (no tools; gpt-5.5 / opus-4.7 / gemini-3.1-pro / grok-4.20): max clique (26 instances; example 30 nodes, k = 6) 73 / 54 / 65 / 81; max independent set (22 instances, 21 unsatisfiable; example 25 nodes, k = 8) 55 / 5 / 41 / 95; vertex cover (5 instances, all unsatisfiable) 80 / 60 / 60 / 100; number partitioning (10 instances) 40 / 30 / 50 / 50. [MathConstraint Table 29](https://arxiv.org/html/2605.08498). Cell sizes are small.

**ConstraintBench (February 2026; GPT-5.2-pro, GPT-5.2, Claude Opus 4.6 and 4.5, o4-mini, Gemini 3 Pro Preview)**

- 200 scenario tasks over 10 operations-research domains, written by an LLM agent from seeds, with Gurobi-proven optima. **No instance sizes, variable counts or constraint counts are reported**, and the paper lists knapsack among omitted problem types. [ConstraintBench sections 3 and 7](https://arxiv.org/html/2602.22465v2)
- Feasible / jointly feasible and within 0.1% of optimum: GPT-5.2-pro 65.0 / 30.5; GPT-5.2 64.0 / 21.0; Claude Opus 4.6 49.0 / 21.5; Claude Opus 4.5 50.5 / 12.5; o4-mini 50.5 / 8.5; Gemini 3 Pro Preview 44.5 / 8.5. [ConstraintBench Table 3](https://arxiv.org/html/2602.22465v2)

**Forge-Bench (May 2026; DeepSeek-V3.1-Thinking, o3, Qwen3-235B-Thinking)**

- Evaluated tier: knapsack 55 to 80 items with a planted solution of 25 to 35 items, weights 50 to 200, **value-to-weight ratio confined to 1.2 to 1.6**, capacity 1.02 to 1.15 times the planted solution's weight; subset sum 15 to 20 numbers with solution size 10 to 15, values 1 to 15; set cover 30 to 40 elements and 20 to 30 subsets, unweighted. Instances are built from a known valid solution. Tiers were tuned to target success rates on a baseline model. 100 instances per task. [Forge sections 2.2, 2.3, A.5.1 to A.5.3](https://arxiv.org/html/2605.08905)
- Selection category (mean over the three tasks), success rate / quality ratio against a heuristic: DeepSeek-V3.1-Thinking 99.3 / 98.5; o3 87.4 / 87.3; Qwen3-235B-Thinking 98.0 / 97.1; GPT-4o (2024-08-06) 14.7 / 9.3. [Forge Table 2](https://arxiv.org/html/2605.08905)
- The metric is not exact optimality: "QR = 1.0 indicates matching the heuristic baseline". [Forge section 2.3](https://arxiv.org/html/2605.08905)

**NPHardEval (December 2023; GPT-4 Turbo, Claude 2, GPT-3.5 Turbo)**

- 9 tasks × 10 levels × 10 instances. [NPHardEval section 3](https://arxiv.org/html/2312.14890)
- **Derived** from the released knapsack instance files: level L has L + 3 items (4 to 13), weights and values uniform on 1 to n, capacity fixed at 5n. Mean capacity over total weight by level: 2.04, 1.93, 1.37, 1.29, 1.09, 0.97, 0.95, 0.76, 0.73, 0.70. At levels 1 to 5 the knapsack on average holds everything, so the optimum is "take all". [NPHardEval repository, `Data_V1/KSP`, `Data_V2/KSP`](https://github.com/casmlab/NPHardEval)
- Per-level accuracy from the repository's `summary/results.csv`, levels 1 to 10, 10 instances each: knapsack GPT-4 Turbo 0.8 / 0.3 / 0.1 / 0.0 / 0.2 / 0.1 / 0.2 / 0.1 / 0.2 / 0.3; TSP (optimisation) GPT-4 Turbo 0.5 / 0.7 / 0.2 / 0.0 / 0.1 / 0.0 / 0.1 / 0.1 / 0 / 0. [NPHardEval repository](https://github.com/casmlab/NPHardEval)
- No reasoning-model results are in the repository (last commit 26 March 2024).

**End-to-end CO solvers paper (September 2025; baseline rows for GPT-o1, o3-mini, DeepSeek-R1)**

- Independent Set and Vertex Cover instances are Erdős–Rényi or Barabási–Albert graphs with 10 to 100 nodes. Baseline models were prompted with a random feasible solution as a format example and asked to "directly give" a solution. Feasibility / mean optimality gap: Independent Set, o1 82% / 8.03%, o3-mini 66% / 9.23%, DeepSeek-R1 41% / 1.60%, GPT-4o 8% / 11.70%; Vertex Cover, o1 47% / 3.58%, o3-mini 33% / 2.98%, DeepSeek-R1 38% / 4.17%, GPT-4o 6% / 16.67%. [Table 1 and Appendix D](https://arxiv.org/html/2509.16865). Exact-optimal rates are not reported for these baselines, and I did not confirm which size range Table 1's test set uses.

**NLGraph (2023)**

- Hamilton path (find any valid path): easy 5 to 10 nodes, hard 11 to 20. Results are a figure only; no numbers recorded. Models are of the text-davinci-003 generation. [NLGraph Table 1 and Figure 3](https://arxiv.org/html/2305.10037)

#### Inferences

- The nearest published analogue of an 18 to 32 option covering menu is NLCO's unweighted set cover at 19 to 25 elements with about 20 sets, where the all-model mean is still 0.73. That task is unweighted and unfiltered, so it is an upper bound on how easy a covering task can be at that size, not a prediction for a weighted, filtered one. (Confidence: moderate. The all-model mean mixes frontier and small models, so frontier models are likely well above 0.73.)
- NLCO's weighted exact-cover task (Set Partitioning, cost proportional to set size) is the only covering-type task with costs correlated to coverage, and it is the hardest selection task (0.12 at the large tier). It differs from set cover in three ways at once (equality constraints, weights, 30 to 124 sets), so the drop cannot be assigned to cost correlation alone.
- The NPPC vertex-cover ladder has one visible step between level 4 (16 nodes, cover 5) and level 5 (20 nodes, cover 10): GPT-4o 0.60 to 0.01, DeepSeek-V3 0.89 to 0.34, Claude-3.7-Sonnet 0.90 to 0.53, o3-mini 0.80 to 0.59, DeepSeek-R1 1.00 to 0.91. Nodes rise by a quarter while the required set size doubles. This is consistent with answer-set size mattering more than item count, especially for non-reasoning models. It is not a clean test: in the planted generator the number of edges also grows with the cover size.

#### Gaps

- No per-model per-task table for NLCO; frontier-model accuracy on knapsack or set cover by tier is not published.
- No per-size numbers for DeepSeek-R1 on EHOP.
- No published per-level results for NPPC Subset Sum, Minimum Cover or Set Packing.
- ConstraintBench reports no sizes at all.
- No benchmark read uses weakly or strongly correlated knapsack-type instances with exact-optimal scoring. Forge uses a narrow value-to-weight band but scores against a heuristic.
- GraphArena, NLGraph and NPHardEval have no results for 2025 to 2026 frontier reasoning models other than the single DeepSeek-R1 README row.

---

### 3.2 Is there any direct measurement of accuracy against optimal-solution size, tightness, greedy gap or number of near-optimal solutions?

#### Takeaway

No. After reading the papers above in full or in the parts listed, and running five further searches for one-parameter-at-a-time studies, I found **no published paper that reports accuracy of a reasoning model on an optimisation problem as a function of optimal-solution size, constraint tightness, greedy gap or number of near-optimal solutions with size held fixed**. The closest published evidence is one binary contrast (EHOP's greedy filter at fixed sizes) and one satisfiability study that varies the clause-to-variable ratio and reports accuracy against solution count. The only per-parameter numbers I can offer for an optimisation problem are my own breakdown of EHOP's released knapsack data, for a non-reasoning model and a small thinking model under a tight token cap.

#### Cited findings

**Published, measured**

- Greedy filter at fixed sizes (EHOP, knapsack, textbook presentation, RANDOM then HARD): DeepSeek-R1 zero-shot 62.7% then 48.7%; GPT-4o zero-shot CoT 48.0% then 18.0%; GPT-4o one-shot 22.7% then 8.7%; Qwen3-32B thinking 28.7% then 23.3%; Llama 3.1 70B one-shot CoT 37.3% then 31.3%. [EHOP Tables 1, 2, 3](https://arxiv.org/pdf/2502.13776). This is the only published contrast that isolates "greedy solves it" from size on an optimisation problem.
- With an ILP written in Python instead of solving in text, the filter has no effect: DeepSeek-R1 98.0% then 97.3%; GPT-4o 89.3% then 92.0%. [EHOP Tables 1, 2, 3](https://arxiv.org/pdf/2502.13776)
- Satisfiability, one parameter varied (Hazra et al., April 2025; DeepSeek-R1, GPT-4o, Claude 3.7 Sonnet, Gemini 2.0 Flash, DeepSeek V3; 3 to 10 variables, clause-to-variable ratio 1 to 11, 300 formulas per ratio value): all models show an easy-hard-easy pattern around the critical ratio; non-reasoning models drop to "≈10%" in the hard region; R1's hard-region accuracy exceeds the others' easy-region accuracy. Numbers are in figures only. [Hazra et al. section 5.1, Appendix A](https://arxiv.org/html/2504.03930v1)
- Same study, accuracy against solution count (satisfying assignments divided by 2^n, satisfiable instances only): "formulas with more satisfying assignments tend to be easier for LLMs", but "R1 ... maintains consistent accuracy regardless of satisfiability ratio". [Hazra et al. section 5.1 and Figure 11 caption](https://arxiv.org/html/2504.03930v1)
- MathConstraint reports accuracy by backend and by reference-solver time, not by any structural instance parameter: correlation of log solver time with no-tools accuracy −0.15; 61.1% on one backend against 29.0% on the other. [MathConstraint section 4.5](https://arxiv.org/html/2605.08498)
- MathConstraint, Easy split, hinted instances (a partial assignment is fixed, which cuts the number of witnesses) against unhinted satisfiable instances, no tools: gpt-5.5 76 against 95; claude-opus-4.7 75 against 93; gemini-3.1-pro 75 against 91; grok-4.20 75 against 91. [MathConstraint Table 8](https://arxiv.org/html/2605.08498). A trace in Appendix H.3 shows a hinted failure caused by the answer schema, so this is confounded by format.

**Published, authors' interpretation**

- MathConstraint: one backend's instances "admit many witnesses with structural symmetry", the other's "often constrain a unique numeric object". [MathConstraint section 4.5](https://arxiv.org/html/2605.08498). Not measured per instance.
- EHOP: the text-only strategies "primarily follow a greedy strategy". [EHOP section 5.3](https://arxiv.org/pdf/2502.13776)
- GraphArena: "For NP problems, these models typically default to greedy algorithms." [GraphArena section 1](https://arxiv.org/html/2407.00379v2)

**Derived by me from EHOP's released data (not reported by the paper)**

Method: for each of the 300 released knapsack instances (150 RANDOM, 150 HARD) I computed by dynamic programming the optimal value, the size of the optimal set, the number of optimal sets, the number of feasible sets within 5% of the optimum, the capacity as a share of total weight, and the density-greedy value. I joined these to the per-response outcome column in the released result files. Source: [EHOP repository](https://github.com/coli-saar/ehop). Only the "optimal" outcome is used for Qwen3-32B thinking, because its other labels are unreliable (see the caveats below).

Instance statistics by number of items (4 / 8 / 12 / 16 / 20 / 24):

| Statistic | RANDOM | HARD |
|---|---|---|
| Mean size of the optimal set | 2.5 / 4.1 / 5.6 / 9.7 / 10.4 / 12.6 | 2.3 / 3.7 / 6.4 / 8.3 / 11.6 / 13.0 |
| Mean capacity ÷ total weight | 0.62 / 0.42 / 0.39 / 0.52 / 0.41 / 0.44 | – |
| Density-greedy is optimal, % | 88 / 72 / 72 / 92 / 60 / 68 | 0 by construction |
| Mean greedy gap, % | 2.1 / 1.8 / 2.6 / 0.5 / 0.6 / 0.7 | 17.3 / 8.4 / 4.9 / 3.3 / 2.1 / 2.7 |
| Unique optimum, % | 72 / 80 / 64 / 72 / 88 / 84 | 84 / 72 / 84 / 88 / 84 / 80 |
| Median feasible sets within 5% of optimum | 1 / 2 / 2 / 9 / 10 / 58 | 1 / 2 / 6 / 7 / 47 / 143 |

Accuracy against the size k of the optimal set (four standard presentations pooled, 600 responses per model and dataset):

| | k ≤ 3 | k 4–6 | k 7–10 | k ≥ 11 |
|---|---|---|---|---|
| GPT-4o zero-shot CoT, RANDOM, all sizes | 75.5% | 42.2% | 32.5% | 19.8% |
| GPT-4o zero-shot CoT, RANDOM, 16 to 24 items only | 47.5% | 32.7% | 23.1% | 16.0% |
| GPT-4o zero-shot CoT, HARD, all sizes | 51.1% | 17.4% | 4.4% | 3.2% |
| Qwen3-32B thinking, RANDOM, all sizes | 77.3% | 0.8% | 0.0% | 0.0% |
| Qwen3-32B thinking, RANDOM, 16 to 24 items only | 55.0% (n = 40) | 0.0% | 0.0% | 0.0% |

Qwen3-32B thinking, RANDOM, per value of k: k = 1, 97.5% (n = 40); k = 2, 77.8% (72); k = 3, 69.4% (108); k = 4, 0.0% (24); k = 5, 2.1% (48); k ≥ 6, 0%. HARD: k = 1, 100% (20); k = 2, 82.1% (84); k = 3, 61.1% (72); k = 4, 5.4% (56); k ≥ 5, about 0%.

Accuracy against other instance parameters:

- Capacity share, 16 to 24 items, RANDOM. GPT-4o zero-shot CoT: capacity under 25% of total weight 36.7%; 25 to 50%, 16.7%; 50 to 75%, 11.1%; over 75%, 17.7%. Qwen3-32B thinking: under 25%, 18.3%; all other bands 0%.
- Greedy-solvable or not, RANDOM, all sizes. GPT-4o zero-shot CoT: 56.4% where density-greedy is optimal, 16.9% where it is not. GPT-4o one-shot CoT: 60.0% against 12.8%. Qwen3-32B thinking: 31.9% against 18.2%.
- Size of the greedy gap, HARD, 16 to 24 items, GPT-4o zero-shot CoT: gap of 5% or less, 4.3% optimal; gap over 5%, 22.7% (n = 44). A larger greedy gap was **not** harder.
- Number of optimal sets, RANDOM, 16 to 24 items, GPT-4o zero-shot CoT: unique optimum 26.2%; two or three optima 16.1%. No sign that a unique optimum is harder.

Caveats on these derived numbers:

- GPT-4o is a non-reasoning model capped at 1,024 output tokens. Qwen3-32B thinking is a small model capped at about 4,096 tokens.
- In the Qwen3 result files, the rows labelled "suboptimal" are responses cut off in mid-reasoning (median failure length about 10,000 characters against about 5,400 for optimal responses, with tails ending mid-sentence), and the file's suboptimal / incompatible split disagrees with the paper's Table 14 (suboptimal 0%, incompatible 70% on RANDOM). So for Qwen3 the cliff between k = 3 and k = 4 mostly measures whether the model can finish inside about 4,000 tokens.
- Optimal-set size, item count and capacity share are correlated in these instances, and cells are small (25 instances per size). These are observational breakdowns, not a controlled experiment.

#### Inferences

- Whether cheap greedy solves the instance is the single instance property with published causal support, and it moves accuracy by 14 points for a 2025 reasoning model (R1) and 30 points for a non-reasoning model at identical sizes. The planned rejection of greedy-solvable instances is supported. (Confidence: fairly high for the direction; the size of the effect for 2026 frontier models is unmeasured.)
- The greedy filter is binary. In the derived data, a larger greedy gap did not make instances harder for GPT-4o; if anything the reverse. A small gap means the greedy answer is close and many near-optimal sets exist (median 47 to 143 sets within 5% on large HARD instances), which is where a model that stops at a good-looking answer fails under exact scoring. This supports the planned "costs tightly correlated with effects" in spirit, since it creates many near-ties, but the evidence is one non-reasoning model.
- Optimal-set size is associated with accuracy at fixed item count in the only data available (GPT-4o: 47.5% falling to 16.0% within 16 to 24 items). This supports moving from 3 to 4 item optima to 8 to 14. It is observational and comes from a non-reasoning model.
- Tight capacity that forces a small selected set was easier, not harder, for knapsack (36.7% in the under-25% band). For a covering problem the analogue is that thresholds low enough for a few items to suffice are easy; "tightness" helps only when it enlarges the required set and the number of near-feasible alternatives. This is my reading across a packing problem and a covering problem and should be tested, not assumed.
- Hazra et al.'s result that R1's accuracy did not depend on the number of solutions while non-reasoning models' did suggests a unique-optimum requirement costs a reasoning model little by itself. It is a satisfiability result at 10 variables or fewer, so the transfer to optimisation is uncertain.
- Forge's knapsack tier has every property of the planned redesign (25 to 35 chosen items of 55 to 80, value tightly tied to weight, capacity within 2 to 15% of the planted solution) and DeepSeek-V3.1-Thinking still scores a 98.5 quality ratio on the category. Because value-to-weight is confined to 1.2 to 1.6, any near-full knapsack is worth at least 75% of the best possible, so a ratio-to-heuristic metric is easy to satisfy on correlated instances. The same instances under all-or-nothing exact scoring would likely look very different. This cuts in favour of exact scoring for the redesign, and it means Forge is not evidence that large correlated instances are easy.

#### Gaps

- **No published measurement exists** of accuracy against optimal-solution size, against tightness, against greedy gap magnitude or against the number of near-optimal solutions, for any 2025 to 2026 reasoning model on an optimisation problem with size held fixed. Searches run in this pass (generic wording): knapsack benchmarks with correlated instances and capacity tightness; reasoning models with controlled instance parameters on set cover and subset sum; phase transitions and constrainedness for subset sum, knapsack and set cover with named reasoning models; accuracy against number or size of optimal solutions; strongly correlated or Pisinger-hard knapsack instances solved directly by language models. They returned the sources already listed plus rows 12 to 15 of the source table.
- The derived EHOP breakdown cannot be repeated for a frontier reasoning model because no such result files are public. A pilot on the redesigned generator that logs optimal-set size, greedy gap, number of sets within 1% and 5% of the optimum, and slack on each threshold would be the first such measurement.

---

### 3.3 How large is the feasible-but-suboptimal share and how does it grow with size?

#### Takeaway

For 2026 frontier reasoning models on NLCO, the feasible-but-suboptimal share is about 7 to 10 points at 5 to 12 elements, 21 to 26 points at 11 to 20, and 30 to 40 points at 19 to 30, while outright infeasibility stays under 8 points for all of them except Grok-4.1-Fast (16 points at the large tier). Feasible-but-suboptimal is therefore the dominant failure at the sizes the redesign targets. It is larger for knapsack (31 points at the large tier, all-model mean) than for unweighted set cover (10 points).

#### Cited findings

All "share" figures here are **derived** as feasibility minus exact-optimal accuracy from the cited tables.

- NLCO, all tasks, small / medium / large: Gemini-3-Flash 7.2 / 20.7 / 34.5; GPT-5.1 8.0 / 25.2 / 38.3; Claude-Sonnet-4.5 9.7 / 26.3 / 40.2; o4-mini 9.6 / 25.8 / 39.4; DeepSeek-V3.2 10.5 / 27.7 / 38.8; Grok-4.1-Fast 9.6 / 22.7 / 30.3; Qwen3-235B-Instruct 15.2 / 32.7 / 43.4; Qwen3-14B 31.7 / 40.6 / 41.1. [NLCO Table 2](https://arxiv.org/html/2602.02188v2)
- NLCO, per task, all-model mean, small / medium / large: Set Cover 4 / 6 / 10 points; Hitting Set 9 / 13 / 17; Max k-Coverage 3 / 13 / 30; Knapsack 11 / 24 / 31; Set Partitioning 12 / 24 / 32; Vertex Cover 6 / 5 / 12; Bin Packing 4 / 11 / 19; TSP 76 / 77 / 86. [NLCO Table 12](https://arxiv.org/html/2602.02188v2)
- NLCO's gap metric (mean log optimality gap over feasible answers) rises with tier for the same models, small then large: GPT-5.1 0.0056 then 0.1716; Gemini-3-Flash 0.0068 then 0.0899; Claude-Sonnet-4.5 0.0061 then 0.1282. [NLCO Table 2](https://arxiv.org/html/2602.02188v2)
- GraphArena, NP-complete tasks, small then large: Claude-3.5-Sonnet 26.6 then 44.7 points; GPT-4o 29.7 then 47.1. [GraphArena Table 1](https://arxiv.org/html/2407.00379v2)
- GraphArena, GPT-4o against a greedy algorithm (win / tie / lose %): Vertex Cover small 39.8 / 7.0 / 53.2, large 13.6 / 2.6 / 83.8; Independent Set small 0.0 / 63.8 / 36.2, large 0.0 / 5.4 / 94.6; TSP large 18.8 / 4.2 / 77.0. [GraphArena Table 5](https://arxiv.org/html/2407.00379v2)
- EHOP, GPT-4o zero-shot CoT, knapsack, textbook (measured, optimal / suboptimal / erroneous / incompatible %): RANDOM 48 / 44 / 2 / 6; HARD 18 / 72 / 2 / 8. [EHOP Table 10](https://arxiv.org/pdf/2502.13776)
- EHOP, same condition by size (**derived** from the released result files), suboptimal share at 4 / 8 / 12 / 16 / 20 / 24 items: RANDOM 4 / 40 / 36 / 60 / 56 / 68%; HARD 16 / 88 / 88 / 92 / 76 / 72%. [EHOP repository](https://github.com/coli-saar/ehop)
- EHOP, DeepSeek-R1 zero-shot knapsack (measured): RANDOM 62.7 optimal / 37.3 suboptimal / 0 / 0; HARD 48.7 / 51.3 / 0 / 0. [EHOP Table 14](https://arxiv.org/pdf/2502.13776)
- ConstraintBench, feasible but not within 0.1% of optimum: GPT-5.2-pro 34.5 points; GPT-5.2 43.0; Claude Opus 4.6 27.5; Claude Opus 4.5 38.0; o4-mini 42.0; Gemini 3 Pro Preview 36.0. [ConstraintBench Table 3](https://arxiv.org/html/2602.22465v2). How far off: facility location has 102 feasible answers, none within 0.1%, median gap 9.41%; production mix has a median gap of 0.03%. [ConstraintBench Table 5](https://arxiv.org/html/2602.22465v2)
- End-to-end CO solvers paper: when reasoning models return a feasible vertex cover on 10 to 100 node graphs, the mean gap is 3 to 4% (o1 3.58%, o3-mini 2.98%, DeepSeek-R1 4.17%). [Table 1](https://arxiv.org/html/2509.16865)

#### Inferences

- R1's knapsack "suboptimal" share in EHOP is probably not genuine near-miss search. The paper says 93% of reviewed non-optimal R1 zero-shot traces hit the token limit and returned nothing. R1's knapsack failures are all classed suboptimal with none incompatible, while its TSP failures are all classed incompatible with none suboptimal (34.7 / 0 / 0 / 65.3 on RANDOM). An empty knapsack is a feasible, suboptimal answer; an empty tour is not a tour. So the 37 to 51% "suboptimal" is most likely null responses scored as an empty selection. I could not check this because R1's responses are not released. (Confidence: moderate.)
- The same trap applies to a covering problem in reverse: an empty or truncated answer is infeasible there, so truncation would show up as infeasibility. A scoring report that separates "no answer / truncated" from "infeasible" and from "feasible but more expensive" is needed to read the redesigned core's failures.
- For the five frontier models other than Grok-4.1-Fast, at 19 to 30 elements the feasible-but-suboptimal mass (35 to 40 points) is five to nine times the infeasible mass (4.5 to 7.5 points). Grok-4.1-Fast is the exception at 30 points against 16. All-or-nothing scoring will therefore mostly be measuring optimality search, which is the intended construct, provided truncation is kept out of it.

#### Gaps

- No source reports the distribution of the gap among feasible-but-suboptimal answers for knapsack or set cover by size (how many are within 1%, 5%, and so on).
- No source reports how often a reasoning model's suboptimal answer equals the greedy answer.
- NLCO per-task figures are all-model means only.

---

### 3.4 Token use on the hardest tiers and the share of failures that are truncations

#### Takeaway

On the hardest published tiers, 2026 reasoning models average 17,000 to 28,000 output tokens per item on NLCO and 9,000 to 25,000 on MathConstraint's hard split. Where the cap is 16,384 tokens or lower, truncation is the largest single failure class for several models (50 to 77% of their failures). Where the cap is 64,000, truncation is about 1.5% of runs. A 32,000-token cap sits between these, with the heaviest users' means already near it.

#### Cited findings

**Token volumes**

- NLCO large tier, mean output tokens: Gemini-3-Flash 27,700; o4-mini 23,426; Claude-Sonnet-4.5 20,590; DeepSeek-V3.2 19,403; GPT-5.1 16,646; Grok-4.1-Fast 16,641. Small tier: 16,993; 9,544; 10,755; 9,262; 6,573; 6,582. [NLCO Table 2](https://arxiv.org/html/2602.02188v2)
- NLCO per task, all-model mean, large tier: Set Cover 10.8K; Hitting Set 11.0K; Max k-Coverage 13.2K; Knapsack 14.5K; Vertex Cover 17.7K; Set Packing 17.9K; Set Partitioning 25.4K. [NLCO Table 12](https://arxiv.org/html/2602.02188v2)
- NLCO caps: Claude-Sonnet-4.5 64K output with a 60K thinking budget; Grok-4.1-Fast 30K; Qwen3-14B and Qwen3-235B 16,384; several small models 65,536; DeepSeek-V3.2 standard and Llama-4 8,192; GPT-5.1, o4-mini, Gemini-3-Flash and DeepSeek-V3.2 reasoning not stated. [NLCO Appendix E](https://arxiv.org/html/2602.02188v2)
- MathConstraint hard split, no tools, mean completion / reasoning tokens: gpt-5.5 9,119 / 8,849; gemini-3.1-pro 11,504 / 11,082; claude-opus-4.7 16,732 / 2,185; grok-4.20 20,991 / 18,967; deepseek-v4-pro 22,586 / 21,161; kimi-k2.6 24,743 / 17,886; qwen3.6-plus 51,783 / 48,207 (as printed, despite the stated cap); claude-4.6-sonnet 4,259 / 0. [MathConstraint Table 16](https://arxiv.org/html/2605.08498)
- NPPC Vertex Cover, mean completion tokens read by eye from a figure (approximate): DeepSeek-R1 about 2K at level 1, 5K at level 4, 10K at level 5, a peak near 13K at level 7, about 10K at levels 9 and 10; o3-mini under 5K to level 4, about 10K at level 5, 25K at level 7, 30K at levels 8 and 9, with outliers near 70K; Claude-3.7-Sonnet under 2K throughout. [NPPC Figure 28](https://arxiv.org/html/2504.11239v2)
- NPPC 3-SAT: DeepSeek-R1 10,000 to 20,000 tokens on successful solutions; o-series outliers above 40,000; GPT-4o under 2,000; "the number of tokens used first increase then decrease". [NPPC section 5.2 and Figure 9](https://arxiv.org/html/2504.11239v2)
- NPPC total completion tokens over the benchmark: o3-mini 110.9M; DeepSeek-R1 95.9M; o1-mini 35.2M; Claude-3.7-Sonnet 11.2M; GPT-4o 7.8M. [NPPC Table 4](https://arxiv.org/html/2504.11239v2)
- Hazra et al.: R1's generated tokens rise with the clause-to-variable ratio and stay high in the over-constrained region; R1's output tokens grow polynomially with input tokens while other models' stay flat. [Hazra et al. Figures 7 and 14 captions, section 5.2](https://arxiv.org/html/2504.03930v1)

**Truncation as a share of failures**

- MathConstraint, hard split, no tools, cap 16,384 tokens. Failure buckets (accepted / wrong polarity / wrong solution / length / parse / other, of 329) from [Table 22](https://arxiv.org/html/2605.08498); the percentages are **derived**:

| Model | Accepted | Wrong polarity | Wrong solution | Length | Parse | Other | Length as % of failures | Length as % of all runs |
|---|---|---|---|---|---|---|---|---|
| gpt-5.5 | 220 | 10 | 40 | 55 | 0 | 4 | 50% | 17% |
| claude-opus-4.7 | 140 | 12 | 47 | 128 | 0 | 2 | 68% | 39% |
| deepseek-v4-pro | 130 | 20 | 32 | 135 | 2 | 10 | 68% | 41% |
| kimi-k2.6 | 118 | 14 | 23 | 163 | 0 | 11 | 77% | 50% |
| deepseek-v4-flash | 112 | 49 | 90 | 68 | 6 | 4 | 31% | 21% |
| gemini-3.1-pro | 170 | 18 | 51 | 31 | 56 | 3 | 19% | 9% |
| grok-4.20 | 191 | 101 | 32 | 1 | 0 | 4 | 1% | 0.3% |
| claude-4.6-sonnet (no reasoning) | 61 | 75 | 175 | 16 | 2 | 0 | 6% | 5% |

- EHOP: 93% of 100 reviewed non-optimal DeepSeek-R1 zero-shot traces "reach the token limit before settling on a solution, resulting in a null response", at a cap of about 10,240 tokens. [EHOP section 5.6 and Appendix A](https://arxiv.org/pdf/2502.13776)
- EHOP, Qwen3-32B thinking at about 4,096 tokens: paper reports knapsack RANDOM 28.7% optimal, 0% suboptimal, 1.3% erroneous, 70% incompatible. [EHOP Table 14](https://arxiv.org/pdf/2502.13776). My check of the released responses found the failures end mid-reasoning (**derived**).
- NPPC: QwQ-32B hits the 7,500-token limit in 64.53% of cases; raising the limit to 32,768 "did not significantly improve" results. [NPPC Appendix M](https://arxiv.org/html/2504.11239v2)
- ConstraintBench, cap 64,000 output tokens with 55,000 for reasoning: 22 errors in 1,200 evaluations, 18 of them `max_tokens` stops (1.5% of runs); Claude Opus 4.6 has 13 of the 22. [ConstraintBench Appendix B](https://arxiv.org/html/2602.22465v2)
- NLCO: "Unsolvable" (not solved under the token limit) is 12.6% of infeasible outputs pooled over all models. [NLCO Figure 3](https://arxiv.org/html/2602.02188v2). Authors' interpretation: feasibility saturates as the token budget grows while optimality plateaus lower. [NLCO Figure 4 and section 4](https://arxiv.org/html/2602.02188v2)

#### Inferences

- Truncation share is governed by the cap relative to each model's spending habit, not by problem difficulty alone. gpt-5.5 averages 9,100 tokens and loses 17% of runs to a 16,384 cap; kimi-k2.6 averages 24,700 and loses 50%. On NLCO's large tier the heaviest spender (Gemini-3-Flash) averages 27,700 tokens for 19 to 30 element instances. If the redesigned core (36 to 48 options, optimum of 8 to 14) is harder than that, a 32,000-token cap will truncate a meaningful share of runs for heavy-spending models, and model rankings will partly reflect verbosity. (Confidence: moderate to high.)
- Each of the three benchmarks that looked hardest for reasoning models in the first pass turns out to be cap-limited in part: MathConstraint (16,384), EHOP R1 (about 10,240), NPPC offline models (7,500). The first pass read these mainly as reasoning failures.
- The currently observed 640 reasoning tokens at 88% accuracy is one twentieth to one fortieth of what frontier models spend on NLCO's large tier and about a fifth of the all-model mean for NLCO's smallest set cover tier (3.25K). That is consistent with the current items needing almost no search.
- Reported per-response stop reason, plus a separate "truncated" outcome, is the minimum needed to keep truncation out of the accuracy construct. Running a sample at a higher cap would show whether accuracy at 32,000 is cap-bound.

#### Gaps

- No source reports truncation share by instance size or tier for a frontier model on an optimisation problem.
- NLCO does not give per-model truncation counts, and its caps for GPT-5.1, o4-mini and Gemini-3-Flash are not stated.
- The NPPC Vertex Cover token figures are read off a plot and are approximate.
- Forge-Bench's evaluation token settings were not found.

---

### 3.5 What the evidence does and does not support for the planned redesign

These are inferences drawn across sections 3.1 to 3.4, not findings from any one source.

| Planned change | Evidence | Strength |
|---|---|---|
| Reject greedy-solvable instances | EHOP: at identical sizes, removing greedy-solvable instances costs DeepSeek-R1 14 points and GPT-4o 30 points; density-greedy alone solves 75.3% of unfiltered random knapsack instances. | **Published, controlled contrast.** One 2025 reasoning model. |
| Larger optimal sets (8 to 14 of 36 to 48) | NPPC vertex cover step when cover size doubles from 5 to 10 (confounded with edge count). Derived EHOP data: GPT-4o accuracy falls with optimal-set size at fixed item count. | **Suggestive only.** No controlled measurement exists; none for a frontier reasoning model. |
| Costs tightly correlated with effects | No benchmark with exact scoring uses correlated costs. NLCO's cost-proportional exact cover is very hard (0.12) but differs in other ways. Forge uses near-proportional values but scores against a heuristic. Derived EHOP data: instances with many near-optimal sets and small greedy gaps were the hard ones for GPT-4o. | **Untested in the literature.** The redesign would be the first measurement. |
| Tight thresholds | No measurement for covering. Derived EHOP data: knapsack capacity that forces a small selected set was easier. | **Untested; direction depends on whether tightness enlarges the required set.** |
| Unique optimum, all-or-nothing scoring | Hazra et al.: R1's accuracy did not depend on solution count; non-reasoning models' did. Derived EHOP data: unique-optimum instances were not harder for GPT-4o. Forge shows a ratio metric saturates on correlated instances. | **Weak support that uniqueness is not itself a difficulty lever; good support for exact scoring over ratio scoring.** |
| 32,000 output-token cap | Frontier means of 17K to 28K at 19 to 30 elements; 17 to 50% of runs truncated at a 16,384 cap; 1.5% at 64,000. | **Strong evidence that the cap will matter and must be reported separately.** |

Suggested pilot measurements that would fill the gaps found here: log for every generated instance the optimal-set size, the gap of each greedy variant, the count of feasible sets within 1% and 5% of the optimal cost, and the minimum slack over thresholds at the optimum; then report accuracy against each with menu size held fixed. No published source provides this for any model newer than GPT-4o.
