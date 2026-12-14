# What makes combinatorial search and optimisation hard for reasoning LLMs (no tools): empirical evidence as of December 2026

Reading notes for the report writer:

- Research date: 2026-12-14. All numbers below were extracted from the primary pages (arXiv HTML) by an automated page reader unless marked "secondary". I did not re-read tables by eye. Anything marked "derived" is my arithmetic on the reported figures.
- Where a paper's HTML was longer than one fetch, only the first 100,000 characters were read. Affected papers are flagged in the Gaps of each section.
- "Reasoning model" means a model with thinking enabled. "No tools" means no code execution or solver calls.
- Papers named in the brief that I did not reach: NPHardEval (only its design surfaced), NLGraph, PUZZLES, Kakuro work, OptiBench-style solve-not-formulate work, and "A Knapsack by Any Other Name" (page returned 404). These are gaps, not negative findings.

## Q1. How does accuracy fall with solution size, variables, constraints, tightness, search-space size, backtracking, arithmetic load and number of steps?

### Takeaway
Across benchmarks, accuracy falls steeply with instance size, but the size numbers at which frontier reasoning models fail are far above a 3-4 item answer from a menu of 18-32: frontier models still hold 53-61% exact optimality on natural-language optimisation instances with 19-30 elements and lose most accuracy only where search space reaches about 10^10 or more, variables reach about 46 with about 150 constraints, or answers contain tens of items. Tightly constrained instances with few valid solutions are hard at small size, while long but mechanical traces are not.

### Cited Findings

Search-space size and backtracking (logic grid puzzles)
- ZebraLogic (Lin et al., ICML 2025; models from late 2024 to early 2025) bins puzzles by search-space size: Small <10^3, Medium 10^3-10^6, Large 10^6-10^10, X-Large >=10^10 (the table caption uses 10^6-10^9 and >10^9, an inconsistency in the paper). Puzzle-level accuracy, Small / Medium / Large / X-Large: o1-full 97.2 / 92.1 / 78.0 / 42.5; DeepSeek-R1 98.4 / 95.7 / 73.5 / 28.5; o1-preview 98.1 / 88.2 / 59.5 / 17.0; o1-mini 87.5 / 76.8 / 39.0 / 12.0; Claude 3.5 Sonnet 84.7 / 28.9 / 4.0 / 1.0; GPT-4o 80.0 / 19.6 / 2.5 / 0.5; GPT-4o-mini 58.8 / 4.6 / 0.0 / 0.0 — [ZebraLogic](https://arxiv.org/html/2502.01100v2)
- The paper states most models struggle once search space passes about 10^7 (for example 4x5 grids) or once Z3 conflicts exceed 20; puzzles with zero conflicts are usually solvable by forward chaining — [ZebraLogic](https://arxiv.org/html/2502.01100v2)
- Scaling model size (Llama-3.1 8B / 70B / 405B: 12.8 / 24.9 / 32.6 overall; Medium tier 0.7 / 10.4 / 22.5) helps only up to about 10^6 search space — [ZebraLogic](https://arxiv.org/html/2502.01100v2)

Variables and constraints (satisfaction problems)
- MathConstraint (arXiv, 8 May 2026; models accessed 27-28 April 2026, temperature 0): the Easy split has median 17.5 variables, 16.5 constraints, log10 search space 8.68; the hard split has median 46 variables, 154 constraints, log10 search space 18.7. No-tools accuracy Easy -> hard: gpt-5.5 87.6 -> 66.9; gemini-3.1-pro 84.2 -> 51.7; claude-opus-4.7 85.3 -> 42.6; grok-4.20 85.0 -> 58.1; qwen3.6-plus 81.2 -> 47.4; deepseek-v4-pro 82.7 -> 39.5; claude-4.6-sonnet 75.2 -> 18.5; gemini-3.1-flash-lite 72.6 -> 24.9; llama-3.3-70b 22.9 -> 8.5. Mean frontier no-tools accuracy falls from 80.5% to 42.0% — [MathConstraint](https://arxiv.org/html/2605.08498)
- Random 3-SAT (arXiv 2605.28602, May 2026; 12 models including GPT-5, o1, o3-mini, deepseek-reasoner, claude-opus-4): UNSAT detection drops sharply once N >= 25 variables; on matched SAT/UNSAT pairs (differing by one edit), non-reasoning models fall below 0.2 pair-accuracy by N >= 25; GPT-5 scores 0.79 at N=25 and 0.35 at N=50, where only about 20% of runs completed — [Satisfiability Solving with LLMs](https://arxiv.org/html/2605.28602)
- Same paper: 2-SAT (polynomial) stays easy for GPT-5 above 50 variables, while deepseek-reasoner becomes unstable at N=25 and claude-opus-4's pair accuracy fails almost entirely beyond N=10 — [Satisfiability Solving with LLMs](https://arxiv.org/html/2605.28602)
- NPPC (Yang et al., arXiv April 2025, v2 Feb 2026, TMLR 2026; models: DeepSeek-R1, o3-mini, o1-mini, Claude-3.7-Sonnet, GPT-4o, DeepSeek-V3 and others): 25 NP-complete problems, each with 10 difficulty levels calibrated so level 1 gets >90% and level 10 <10%. On 3-SAT most online models fall from >=80% to near 0% at the top level; DeepSeek-R1 declines slowest but still reaches <=15%. DeepSeek-R1 ranks first on aggregate, then o3-mini, then Claude-3.7-Sonnet — [NPPC](https://arxiv.org/html/2504.11239v2)

Instance size on natural-language optimisation
- NLCO (arXiv 2602.02188, Feb 2026; 43 problems x 3 size tiers x 50 instances; code and solvers prohibited). Size tiers S / M / L: knapsack 5-10 / 11-20 / 21-30 items; set covering, set packing, set partitioning, hitting set, max k-coverage 8-12 / 13-18 / 19-25 elements. Exact-optimal accuracy Set-S -> Set-L: Gemini-3-Flash (reasoning) 91.6 -> 60.9; GPT-5.1 (reasoning) 90.9 -> 57.2; Claude-Sonnet-4.5 (reasoning) 89.0 -> 53.0; DeepSeek-V3.2 (reasoning) 88.2 -> 54.1; Qwen3-235B-Instruct 80.1 -> 36.3; Qwen3-14B (non-reasoning) 38.7 -> 7.8; Nemotron3-Nano-30B 26.8 -> 4.0. Best Set-M accuracy is 76.8% (Gemini-3-Flash) — [NLCO](https://arxiv.org/html/2602.02188)
- Same paper, by structure: set-based tasks (knapsack, covering) are the easiest family with high feasibility and optimality; graph problems are more error-prone; packing problems have the highest variance and heaviest failure tail. By objective type for GPT-5.1: about 77% (linear), 83% (quadratic), 56% (bottleneck, i.e. min-max) — [NLCO](https://arxiv.org/html/2602.02188)
- GraphArena (Tang et al., ICLR 2025; GPT-4o, Claude-3.5-Sonnet era, no reasoning models): NP-complete tasks on small graphs (4-14 nodes for clique / independent set / vertex cover; 4-9 for TSP / graph edit distance / common subgraph) vs large (15-30; 10-20). Accuracy small -> large: GPT-4o 47.3 -> 6.3; Claude-3.5-Sonnet 47.8 -> 7.2. All models are under 10% on large NP tasks — [GraphArena](https://arxiv.org/html/2407.00379v2)

Solution size (items in the answer)
- Forge-Bench (arXiv 2605.08905, May 2026) uses much larger answers than a 3-4 item set: subset sum 15-20 numbers with target solution size 10-15; knapsack 55-80 items with solution size 25-35; set cover 30-40 universe elements and 20-30 subsets; TSP 45-55 cities. Even so, on the "Selection" category (subset sum, set cover, knapsack) feasibility / quality-vs-heuristic are 99.3 / 98.5 for DeepSeek-V3.1-Thinking, 87.4 / 87.3 for o3, 98.0 / 97.1 for Qwen3-235B-Thinking, against 14.7 / 9.3 for GPT-4o (2024-08-06). "Planning" (TSP, Hamiltonian cycle) is hardest: o3 74.0 / 65.1, DeepSeek-V3.1-Thinking 61.9 / 54.3 — [Forge](https://arxiv.org/html/2605.08905)

Tightness and solution count
- "Rethinking the Illusion of Thinking" (arXiv 2507.01231, July 2025; Gemini 2.5 Pro only): once unsolvable River Crossing configurations are excluded, the model reliably solves very large instances (N=100 pairs, boat capacity 4, up to 200 moves). The hardest cases are small ones, N=4 and especially N=5 with capacity 3, which use the most tokens; the authors attribute this to few valid solutions needing precise planning and compare it to a phase-transition region — [Rethinking the Illusion of Thinking](https://arxiv.org/html/2507.01231v1)
- Random 3-SAT at N=75 across clause/variable ratio 3.5-5.5: most models are near 1.0 accuracy at ratio <=3.5 and collapse toward 0 at ratio >=5.0, where almost all instances are UNSAT; GPT-5 and o1 stay substantially higher. Most models show a strong "SAT" bias, so the drop reflects failure to prove infeasibility — [Satisfiability Solving with LLMs](https://arxiv.org/html/2605.28602)

Number of steps (plan or trace length)
- "The Illusion of Thinking" (Shojaee et al., Apple, June 2025; Claude 3.7 Sonnet thinking, DeepSeek-R1, o3-mini; 64k token budget; 25 samples per instance): accuracy collapses to zero past a model-specific size. Tower of Hanoi (2^N-1 moves) is near zero for N>=8; Claude 3.7 Sonnet thinking is near-perfect at N=5 (31 moves) and its first error at N=10 often comes around move 100. On River Crossing the same model fails at N=3 (11-move solution) with valid moves ending by about move 4 — [The Illusion of Thinking](https://arxiv.org/html/2506.06941v1)
- PlanBench successor (Valmeekam, Stechly, Kambhampati, Sept 2024; o1-preview): 97.8% on standard Blocksworld; a secondary write-up reports 23.63% on problems needing 20-40 steps, and the authors say performance "degrades quickly with length". Mystery Blocksworld is reported as 41.6% in one reading of the paper and 52.8% (37.3% randomised) in secondary coverage; the exact figure is unsettled — [LLMs Still Can't Plan; Can LRMs?](https://arxiv.org/pdf/2409.13373); secondary figures from [The Decoder](https://the-decoder.com/researchers-put-openais-o1-through-its-paces-exposing-both-breakthroughs-and-limitations/)
- Pencil Puzzle Bench (arXiv 2603.02119, March 2026; 51 models; 300 puzzles, median 54 moves, median grid area 100): move count explains little of solve rate (adjusted R^2 = 0.092); solution compression ratio does better (0.385); adding area brings it to 0.415 — [Pencil Puzzle Bench](https://arxiv.org/html/2603.02119v1)

Sudoku-type puzzles
- Sudoku-Bench (Sakana AI, May 2025): without tools the strongest model evaluated solved fewer than 15% of 100 variant puzzles — [Sudoku-Bench](https://arxiv.org/html/2505.16135v1). A secondary, undated listing gives GPT-5 High about 33% single-shot and says most models score 0% on 9x9 — [alphaXiv listing](https://alphaxiv.org/benchmarks/sakana-ai/sudoku-bench)
- Pencil Puzzle Bench: GPT-5.2 at its highest reasoning effort solved about a third of Sudoku puzzles (secondary summary of the paper) — [Pencil Puzzle Bench](https://arxiv.org/pdf/2603.02119)

### Inferences
- The redesign target is well outside the current instance range. Published instances where frontier reasoning models drop to roughly 50-60% have 19-30 elements with answers checked for exact optimality (NLCO Set-L), or about 46 variables and 154 constraints (MathConstraint hard), or search space of 10^10 and up (ZebraLogic X-Large, where the 2025 leaders scored 28-43%). A menu of 18-32 with a 3-4 item optimum gives an effective search of 4,000-40,000 sets, which sits in ZebraLogic's Medium tier, where reasoning models scored 77-96% already in early 2025. The observed 88% is consistent with that.
- Menu size is the wrong knob when the optimum stays at 3-4 items: C(32,4) is about 36,000, still Medium tier. This matches the observation that the biggest menu is no harder than the smallest. Search space grows fast only when the optimal cardinality grows with the menu.
- Set-cover and knapsack structure with a linear objective is the easiest family measured (NLCO, Forge "Selection"). Bottleneck (min-max) objectives, packing/partition structure and tightly coupled global constraints are measurably harder at the same size.
- Tightness matters independently of size: the hardest River Crossing cases are small ones with few valid solutions, and 3-SAT accuracy collapses in the over-constrained region. Instances where few feasible sets exist and the cheapest ones are near-ties should be harder than instances with many feasible sets.
- Long mechanical traces (Hanoi, large solvable River Crossing) are a weaker difficulty source than they look: models execute about 100 moves correctly, and failure there is confounded with output length.

### Gaps
- No paper found isolates solution cardinality (number of items in the optimum) as an independent variable while holding menu size fixed. Forge-Bench reports solution sizes but only for one tier, and not per task.
- NLCO per-problem results for knapsack and set covering by tier were not in the text read (the results tables sit past the portion fetched). The family-level statement that set-based tasks are easiest is the only evidence obtained.
- NPPC per-level numeric accuracy and per-problem parameter values (set cover, subset sum, vertex cover, hitting set) are in figures and Appendix C.1, not read. NPPC does not test GPT-5, Gemini 2.5 or Claude 4 generation models.
- No evidence found on numeric magnitude or arithmetic load as an isolated driver in optimisation items. One paper on arithmetic procedures (Q5) touches it.
- NPHardEval, NLGraph, PUZZLES, Kakuro benchmarks and Enigmata per-difficulty tables were not retrieved. Enigmata is known only to use o4-mini-high and o3-mini-high as its strongest baselines — [Enigmata](https://arxiv.org/abs/2505.19914)

## Q2. Optimisation versus satisfaction versus verification; how often are answers feasible but suboptimal?

### Takeaway
Feasibility is nearly solved for frontier reasoning models while exact optimality is not: on natural-language optimisation at 19-30 elements they are feasible 93-95% of the time but optimal only 53-61%, so about 35-40 points of answers are feasible-but-suboptimal, and that gap grows with instance size. Constructing a verifiable witness is also much harder than deciding that one exists.

### Cited Findings
- NLCO (Feb 2026, no tools), feasibility rate Set-S -> Set-L vs optimality rate: Gemini-3-Flash 98.8 -> 95.4 vs 91.6 -> 60.9; GPT-5.1 98.9 -> 95.5 vs 90.9 -> 57.2; Claude-Sonnet-4.5 98.7 -> 93.2 vs 89.0 -> 53.0; DeepSeek-V3.2 98.7 -> 92.9 vs 88.2 -> 54.1; Qwen3-235B-Instruct 95.3 -> 79.7 vs 80.1 -> 36.3; Qwen3-14B 70.4 -> 48.9 vs 38.7 -> 7.8 — [NLCO](https://arxiv.org/html/2602.02188)
- Derived from those figures, feasible-but-suboptimal share (feasibility minus optimality): Gemini-3-Flash about 7 points on Set-S and about 35 on Set-L; GPT-5.1 about 8 and 38; Claude-Sonnet-4.5 about 10 and 40; Qwen3-14B about 32 and 41 — [NLCO](https://arxiv.org/html/2602.02188)
- NLCO token profiles: feasibility saturates with token budget, while optimality plateaus well below it — [NLCO](https://arxiv.org/html/2602.02188)
- GraphArena (ICLR 2025, non-reasoning models), accuracy / feasible / hallucinated on NP tasks: GPT-4o small 47.3 / 77.0 / 20.2, large 6.3 / 53.4 / 43.6; Claude-3.5-Sonnet small 47.8 / 74.4 / 25.5, large 7.2 / 51.9 / 47.0. Derived suboptimal share: about 27-30 points on small graphs, 45-47 on large — [GraphArena](https://arxiv.org/html/2407.00379v2)
- GraphArena: "For NP problems, these models typically default to greedy algorithms." GPT-4o is comparable to greedy on small graphs but on large TSP loses to greedy 77.0% of the time and to an approximation algorithm 88.8% — [GraphArena](https://arxiv.org/html/2407.00379v2)
- Forge-Bench (May 2026): on the Partition category several models reach 100% feasibility with quality around half of the heuristic baseline (o3 100.0 / 51.4; GPT-4o 100.0 / 53.0). Overall feasibility / quality: o3 91.5 / 76.9; DeepSeek-V3.1-Thinking 88.8 / 79.9; GPT-4o 62.1 / 36.2 — [Forge](https://arxiv.org/html/2605.08905)
- MathConstraint (May 2026), decide versus construct: the "witness gap" (accuracy on the SAT/UNSAT call minus accuracy of the verified witness, no tools) is +53.5 points for claude-4.6-sonnet, +51.4 for gemini-3.1-flash-lite and +54.4 for llama-3.3-70b. The paper's summary: "Deciding existence is easier than constructing an object that survives exact verification." — [MathConstraint](https://arxiv.org/html/2605.08498)
- 3-SAT study (May 2026): most models are biased toward answering "satisfiable"; precision on SAT claims collapses to near 0 at clause/variable ratio >=5.0 for most models, with GPT-5 and deepseek-reasoner retaining non-trivial precision. Proving infeasibility is the weak side — [Satisfiability Solving with LLMs](https://arxiv.org/html/2605.28602)
- o1 planning study (Sept 2024): strong feasibility on Blocksworld but weaker optimality and generalisation — [On the Planning Abilities of OpenAI's o1 Models](https://export.arxiv.org/pdf/2409.19924) (search-snippet level only)

### Inferences
- For a "cheapest set meeting every red line" item, the dominant frontier-model error at harder sizes should be a valid set that is not the cheapest, not an invalid set. An all-or-nothing optimality check therefore bites exactly where models are weak, provided the instance has near-optimal feasible decoys.
- What determines feasible-but-suboptimal: instance size (the gap grows about fivefold from S to L for frontier models), and the tendency to stop at a greedy or first-found solution. This suggests generating instances where the greedy choice (for example best coverage-per-cost first) is feasible but strictly worse than the optimum, and where several feasible sets sit within a small cost margin of the optimum.
- Proving optimality is an implicit infeasibility proof for every cheaper set. The SAT-bias and witness-gap results suggest models are weak at exhaustive "no better exists" arguments, so the number of cheaper candidate sets that must be ruled out should matter more than the number of feasible sets.

### Gaps
- No source measured directly how often a reasoning model's suboptimal answer equals the greedy solution. GraphArena's greedy-default statement is qualitative and predates reasoning models.
- No source separates "found the optimum but could not prove it" from "never found it".
- No direct verification-only (check a given solution) numbers were retrieved for the 2025-2026 generation.

## Q3. Which proxy predicts LLM difficulty: search-space size, classical solver effort, greedy gap, or trace length?

### Takeaway
No single classical proxy transfers reliably. Search-space size and solver conflicts track accuracy inside one puzzle family (ZebraLogic), but across families solver effort is a weak or wrong-signed predictor (correlations of about -0.15 and +0.15 in two 2026 studies), and move count explains under 10% of solve-rate variance on pencil puzzles.

### Cited Findings
- ZebraLogic (2025): both search-space size and Z3 conflict count are used as complexity measures, with thresholds of about 10^7 and about 20 conflicts. For o1-preview, hidden reasoning tokens scale at about 400 per conflict below 20 conflicts, then plateau beyond 30 conflicts. The paper gives no verdict on which measure predicts better — [ZebraLogic](https://arxiv.org/html/2502.01100v2)
- A Sept 2026 follow-up builds a ZebraLogic-Hard variant with much higher conflict counts at similar search-space size (average 59.4 conflicts against 28.9 for the official benchmark) and reports that tested frontier LLMs are surpassed by a diffusion-based search method at 90.4% — [Blackboard Intelligence](https://arxiv.org/abs/2609.38806) (abstract and search snippet only; frontier model names and scores not obtained)
- "Solver-Hard Is Not Model-Hard" (arXiv 2607.17047, July 2026; Llama 3.3 70B, Llama 4 Maverick, Mistral Large 3 at temperature 0; SAT/UNSAT verdicts on 12-30 variable formulas, no tools): correctness never showed the predicted negative association with Glucose conflict counts; pooled correlation on UNSAT rows is r = +0.15 (wrong sign). The pooled accuracy gap between a solver-easy and a solver-hard family is +1.7 points (p = .74). Random-UNSAT, the easiest UNSAT family for the solver, was answered worst or near-worst by every model (accuracy .27, .00, .02) — [Solver-Hard Is Not Model-Hard](https://arxiv.org/html/2607.17047v1)
- Same paper, surface form: 15 proof-preserving relabelings of pigeonhole formulas dropped Llama 3.3 from 1.00 to .067. Token spend correlated .33 with hardness raw and -.01 after controlling for formula length. Authors' statement: "Classical hardness is a property of an instance-solver pair, not an automatic measure of model difficulty." — [Solver-Hard Is Not Model-Hard](https://arxiv.org/html/2607.17047v1)
- MathConstraint (May 2026): log reference-solver time correlates only -0.15 with no-tools accuracy. The modelling backend (a proxy for problem family) matters far more: 61.1% mean no-tools accuracy on one family against 29.0% on the other — [MathConstraint](https://arxiv.org/html/2605.08498)
- 3-SAT study (May 2026): solver branch counts peak at the phase transition (ratio about 4.26), but LLM self-reported branches show no such peak, and the authors excluded them from analysis — [Satisfiability Solving with LLMs](https://arxiv.org/html/2605.28602)
- Pencil Puzzle Bench (March 2026): move count gives adjusted R^2 = 0.092 for solve rate; solution compression ratio gives 0.385; adding grid area 0.415 — [Pencil Puzzle Bench](https://arxiv.org/html/2603.02119v1)
- QuestBench (2025): on its logic task, brute-force and backward-search runtimes are moderately good approximations of LLM difficulty, varying by model — [QuestBench](https://arxiv.org/pdf/2503.22674) (search-snippet level only)

### Inferences
- Within one fixed problem family and presentation, search-space size is a usable difficulty dial (ZebraLogic's tiers order every model's accuracy monotonically, and the benchmark's own sibling tier with 3^12-3^22 spaces bites). Across families it is not comparable, so the generator should be calibrated empirically per family rather than set from a solver statistic.
- Solver effort is a poor proxy on its own because modern solvers exploit structure (propagation, learned clauses) that a model reasoning in text does not, and models exploit surface regularity that solvers ignore. The evidence against solver conflicts comes from non-reasoning mid-tier models on tiny SAT formulas; it weakens rather than refutes the ZebraLogic link for reasoning models.
- The low explanatory power of move count and the higher power of compressibility suggest that what matters is how much irreducible case analysis the answer needs, not how long the answer is. For a covering item this points at the number of candidate sets that cannot be dismissed by a simple dominance or bound argument.
- Greedy gap is the least-tested proxy and plausibly the most relevant to a "cheapest set" item, given the greedy-default behaviour in Q2.

### Gaps
- No study found correlates LLM accuracy with branch-and-bound node counts or LP-relaxation gap on covering or knapsack programs.
- No study found measures greedy-to-optimum gap as a predictor.
- The solver-hardness null result used no frontier reasoning models (its one reasoning model, Nemotron 3 Ultra, was used only for token-spend analysis).

## Q4. Frontier versus mid-tier reasoning models on these curves; where is the cliff; how does the thinking budget interact?

### Takeaway
Frontier models shift the cliff outward by several orders of magnitude of search space or roughly a doubling of instance size, and the gap to mid-tier models is widest on the hardest tier (for example 66.9% against 18.5% on the same hard set in April 2026). Reasoning effort is a first-order variable: the same model went from 0.3% to 27% across effort settings, and thinking tokens rise with difficulty and then fall or plateau near the model's limit.

### Cited Findings
- Same-benchmark spread on the hard split of MathConstraint (April 2026, no tools): gpt-5.5 66.9; grok-4.20 58.1; gemini-3.1-pro 51.7; qwen3.6-plus 47.4; claude-opus-4.7 42.6; deepseek-v4-pro 39.5; kimi-k2.6 35.9; deepseek-v4-flash 34.0; gemini-3.1-flash-lite 24.9; claude-4.6-sonnet 18.5; llama-3.3-70b 8.5. On the Easy split the same models span only 72.6-87.6 (excluding llama at 22.9) — [MathConstraint](https://arxiv.org/html/2605.08498)
- NLCO (Feb 2026): the four frontier reasoning models are within 4 points of each other on Set-S (88.2-91.6) and within 8 on Set-L (53.0-60.9), while a large open non-reasoning model is at 36.3 and small models at 4-8 on Set-L — [NLCO](https://arxiv.org/html/2602.02188)
- ZebraLogic (early 2025): reasoning models hold 73-78% in the 10^6-10^10 tier where non-reasoning frontier models of the time scored 2.5-4%; the reasoning models' own cliff is the >=10^10 tier (12-42.5%) — [ZebraLogic](https://arxiv.org/html/2502.01100v2)
- Reasoning effort, Pencil Puzzle Bench (March 2026), GPT-5.2 single-shot without tools: none 0.33%, low 2.3%, medium 9.3%, high 20.7%, xhigh 27.0%. Claude Opus 4.6: 0.3% default against 27.3% with thinking. Gemini 3.1 Pro 20.0%. Models released before late 2024 score 0% or near it — [Pencil Puzzle Bench](https://arxiv.org/html/2603.02119v1)
- Same paper: more effort is not uniformly better; Opus 4.6 at default effort beat its maximum-effort setting on the baseline puzzles in the agentic mode (secondary summary of the paper) — [Pencil Puzzle Bench](https://arxiv.org/pdf/2603.02119)
- Thinking tokens rise then fall: in "The Illusion of Thinking" (June 2025), token use grows with complexity and then drops near the collapse point although the 64k limit is far from reached, most strongly for o3-mini — [The Illusion of Thinking](https://arxiv.org/html/2506.06941v1). NPPC reports the same rise-then-fall pattern for reasoning models qualitatively — [NPPC](https://arxiv.org/html/2504.11239v2). Gemini 2.5 Pro on stepwise Hanoi shows per-request tokens rising while it still succeeds and dropping once it fails (around N=8) — [Rethinking the Illusion of Thinking](https://arxiv.org/html/2507.01231v1)
- Token volumes at the hard end: NLCO Gemini-3-Flash about 17,000 output tokens on Set-S and 27,700 on Set-L; DeepSeek-V3.2 about 9,000 to 19,400; Qwen3-14B 2,500 to 3,300 — [NLCO](https://arxiv.org/html/2602.02188). NPPC 3-SAT: DeepSeek-R1 uses about 10,000-20,000 tokens on successful solutions, o-series outliers exceed 40,000, GPT-4o stays under 2,000 — [NPPC](https://arxiv.org/html/2504.11239v2)
- BeyondBench (ICLR 2026): GPT-5 and o3 stay near 97% regardless of thinking budget while weaker models such as GPT-5-nano gain up to 42 points on hard tasks (search-snippet level only) — [BeyondBench](https://proceedings.iclr.cc/paper_files/paper/2026/file/22b4e30a7a660b17f1fb58ab49671e77-Paper-Conference.pdf)
- Three regimes (June 2025): at low complexity non-thinking variants match or beat thinking ones; at medium complexity thinking pulls ahead; at high complexity both collapse, with thinking delaying the collapse — [The Illusion of Thinking](https://arxiv.org/html/2506.06941v1)

### Inferences
- A frontier model answering in about 750 output tokens at 88% is in the "low complexity" regime: it is not searching at length. Published hard tiers where frontier models sit at 50-65% cost them roughly 10,000-30,000 output tokens per item. A redesigned top level should expect, and budget for, that order of thinking; 32,000 max output tokens is close to the range where truncation starts to be a confound (see Q5).
- Hard tiers separate models better than easy ones: the spread between frontier and mid-tier is about 15 points on easy sets and about 50 points on hard sets in the April 2026 data. This matches the sibling tier's 56-78% against 17%.
- The cliff moves with model generation by roughly one size tier per year in these data (2025 leaders failed at >=10^10; early-2026 leaders hold 50-67% at median 10^18.7 on a different family). Difficulty parameters should be exposed as generator knobs, not fixed.
- Because reasoning effort changes scores by tens of points, the benchmark must pin and report effort and token caps per model, or results are not comparable.

### Gaps
- No single study runs the full 2025-2026 frontier (GPT-5 family, Gemini 3, Claude 4.x, DeepSeek) on one size-parameterised optimisation family with fine-grained size steps; cliffs must be read from three-tier or two-split designs.
- No per-size-tier solve rates in Pencil Puzzle Bench. All its results are single runs.
- The BeyondBench and "Opus default beats max effort" statements were not verified against the paper body.

## Q5. Do models "simulate an algorithm", at what trace length does this break, and what is the evidence on token exhaustion and truncation?

### Takeaway
Models can execute roughly 100 dependent steps of a known procedure reliably and degrade steadily beyond that (63% at 5 steps to 20% at 95 steps averaged over 15 models in one 2026 study), but reported "collapses" on long traces are substantially confounded by output-length limits, self-truncation and run failures: 12.6% of failures on one optimisation benchmark were budget exhaustion and 35% of maximum-effort requests failed to return at all on another.

### Cited Findings
- Tower of Hanoi (June 2025): Claude 3.7 Sonnet thinking's first error at N=10 typically comes around move 100; models exceed 50% accuracy on instances needing about 10^2 moves yet fail River Crossing instances needing about 10^1 moves. Supplying the recursive algorithm in the prompt did not meaningfully move the collapse point — [The Illusion of Thinking](https://arxiv.org/html/2506.06941v1)
- Rebuttal (Lawsen, June 2025): the Hanoi collapse coincides with output-token limits; models state in their output that they are stopping to avoid excessive length; the collapse before N=9 occurs before the theoretical context limit, suggesting models choose to truncate; unsolvable River Crossing instances (N>=6 with capacity 3) were scored as failures; asked for a program instead of a move list, the same models handled 15 disks — [The Illusion of the Illusion of Thinking](https://arxiv.org/html/2506.09250v2)
- Second response (July 2025, Gemini 2.5 Pro): with stepwise prompting Hanoi still fails consistently around N=8; with solvable-only River Crossing, 200-move solutions are produced reliably. The authors conclude difficulty is not driven by size or output length but by structure — [Rethinking the Illusion of Thinking](https://arxiv.org/html/2507.01231v1)
- Arithmetic procedural execution (arXiv 2605.00817, 2026; 15 models): average first-answer accuracy falls from 63% on 5-step procedures to 20% on 95-step procedures; errors at high step counts are attributed mainly to incomplete execution of the procedure, not wrong arithmetic (search-snippet level) — [When LLMs Stop Following Steps](https://arxiv.org/html/2605.00817)
- L0-Bench (2025): all models degrade as trace steps increase; in one setting trace accuracy falls from about 75% on short traces to about 1.5% on extra-long ones (about 3.1K tokens) (search-snippet level) — [L0-Reasoning Bench](https://arxiv.org/html/2503.22832v2)
- DuET (2026): LLM pseudocode execution stays effective for traces up to roughly 100 steps (search-snippet level) — [DuET](https://arxiv.org/pdf/2604.11514)
- NPPC failure analysis of DeepSeek-R1 reasoning traces: cascading assumptions with placeholder or guessed answers; manual computation errors and skipped steps; over-reliance on the prompt's example; repetitive loops. Claude-3.7-Sonnet: concise reasoning that omits checks, uses approximate calculation and claims validation it did not perform — [NPPC](https://arxiv.org/html/2504.11239v2)
- Budget exhaustion: on NLCO, instances unsolved because the token budget ran out account for 12.6% of failures — [NLCO](https://arxiv.org/html/2602.02188)
- Budget exhaustion: a reasoning model (Nemotron 3 Ultra) hit a 16,384-token cap on all 28 non-abstained random-UNSAT rows, scoring .036; 26.3% of rows were censored by the cap under the authors' rule, while the API's length flag marked none — [Solver-Hard Is Not Model-Hard](https://arxiv.org/html/2607.17047v1)
- Run failures at maximum effort: about 35% of GPT-5.2 xhigh single-shot requests failed before returning a response, clustering at 2-3 hours — [Pencil Puzzle Bench](https://arxiv.org/html/2603.02119v1). On 3-SAT at N=50 only about 20% of GPT-5 runs completed — [Satisfiability Solving with LLMs](https://arxiv.org/html/2605.28602)
- Capped output hurts reasoning models more: with output capped, reasoning models suffer sharp drops while non-reasoning models stay stable (search-snippet level) — [Do LLMs Overthink Basic Math Reasoning?](https://arxiv.org/pdf/2507.04023)
- Local models: QwQ-32B with a 7,500-token context cap often hit the limit, and format errors dominate its failures — [NPPC](https://arxiv.org/html/2504.11239v2)

### Inferences
- Mental enumeration is cheap for reasoning models up to roughly 10^2 checked candidates and unreliable well before 10^3 explicit steps. A 3-4 item optimum from a pruned menu can be settled in a few dozen checks after dominance pruning, which fits the 750-token answers. To force real search, the instance must defeat pruning (few dominated measures, no measure that single-handedly satisfies a party) so that the needed case analysis exceeds about 100 genuinely distinct candidates.
- Difficulty that comes from requiring a long written answer is a measurement artefact, per the Hanoi exchange. A set-of-items answer avoids it: the output is short and all difficulty is in the search. That is a design advantage to keep.
- Under a 32,000 output-token cap, hard instances will cause some truncation for heavy-thinking models (frontier models already spend 17,000-28,000 tokens on 19-30 element instances). Truncations should be logged and reported separately from wrong answers, using token counts rather than relying on the API's finish reason.

### Gaps
- No study found traces a reasoning model running dynamic programming or systematic subset enumeration on knapsack or set cover and reports the step count at which it breaks.
- Several items in this section are search-snippet level only (2605.00817, L0-Bench, DuET, 2507.04023) and need a direct read before quoting.
- The Illusion of Thinking rebuttal's figures were taken from search summaries of the paper, not a full read.

## Q6. Scoring design: all-or-nothing versus partial credit, variance, guess rates

### Takeaway
Benchmarks in this area that inform redesign report feasibility, exact optimality and an optimality gap as separate metrics, because all-or-nothing accuracy hides a large feasible-but-suboptimal mass; all-or-nothing scoring is defensible for a unique-optimum item but needs enough instances per level (about 90 in NPPC) and a paired or chance-corrected design wherever a guess can score.

### Cited Findings
- NLCO scoring: feasibility rate (any constraint violation or unparseable output counts as infeasible); accuracy (feasible and matching the reference objective within tolerance); mean log optimality gap over feasible outputs, log(1 + (f - f*) / max(|f*|, eps)); average output tokens; and performance profiles of success against token budget. Example of the gap metric separating models: Qwen3-14B goes 0.17 -> 0.73 from Set-S to Set-L, Qwen3-235B 0.02 -> 0.22 — [NLCO](https://arxiv.org/html/2602.02188)
- GraphArena sorts each response into four bins: correct, suboptimal (feasible, not optimal), hallucinatory (well-formed, infeasible), missing — [GraphArena](https://arxiv.org/html/2407.00379v2)
- Forge-Bench reports success rate (feasibility) and a quality ratio against a heuristic baseline, with infeasible answers scored 0 — [Forge](https://arxiv.org/html/2605.08905)
- ZebraLogic, puzzle-level versus cell-level (partial) accuracy: Claude 3.5 Sonnet 36.2 vs 54.3; GPT-4o 31.7 vs 50.3; GPT-4o-mini 20.1 vs 41.3; Gemma-2-27B 16.3 vs 41.2. Partial credit compresses the spread between weak and strong models (o1-full 81.0 vs 78.7 as extracted, which is an oddity worth checking) — [ZebraLogic](https://arxiv.org/html/2502.01100v2)
- ZebraLogic sampling: GPT-4o rises from 31.7 to 60.3 with oracle best-of-32 and 69.1 with best-of-128, but only to 38.0 with majority vote and 33.0 with self-verification; correct answers are often sampled but the model cannot pick them — [ZebraLogic](https://arxiv.org/html/2502.01100v2)
- NPPC: 3 seeds x 30 instances = 90 instances per level per model; aggregates are interquartile mean, mean, median and optimality gap with stratified bootstrap confidence intervals, following the rliable methodology — [NPPC](https://arxiv.org/html/2504.11239v2)
- Guess rates in binary decision formats: for 3-SAT at N>=25 most accuracies cluster around 0.5 (chance), and standard metrics are inflated by class skew and the "satisfiable" bias. The authors score matched SAT/UNSAT pairs and count a pair only if both are right — [Satisfiability Solving with LLMs](https://arxiv.org/html/2605.28602)
- MathConstraint: verifier acceptance of the witness is the main metric, with polarity-only accuracy reported separately; each cell is one run, binomial standard error at most 2.8 points at n=329 — [MathConstraint](https://arxiv.org/html/2605.08498)
- Abstentions should stay in the denominator; one mid-tier model abstained on 29.2% of items and two candidate models were excluded for abstaining on 73-78% — [Solver-Hard Is Not Model-Hard](https://arxiv.org/html/2607.17047v1)
- Small per-cell samples: with 15 puzzles per variety a single solve moves the rate 6.7 points, and all results are single runs without confidence intervals — [Pencil Puzzle Bench](https://arxiv.org/html/2603.02119v1)

### Inferences
- For a unique-optimum set-selection item the guess rate under exact-match scoring is negligible (one in thousands), so all-or-nothing is sound as the headline score. The risk is not guessing but loss of diagnostic signal: log feasibility and cost gap as secondary fields so that a feasible-but-suboptimal answer is distinguishable from an infeasible one.
- Partial credit (per-item overlap or cost ratio) would compress the frontier-to-mid-tier spread, as ZebraLogic's cell-level numbers show, which works against a tier meant to discriminate.
- Per-level sample size drives the noise: at 60% accuracy the binomial standard error is about 5 points at n=90 and about 9 points at n=30 (my arithmetic), so differences such as "biggest menu no harder than smallest" need about 90 items per level to be read confidently.
- Truncated and abstained responses should be counted as wrong in the headline score and also reported as their own category.

### Gaps
- No controlled comparison found of all-or-nothing against partial-credit scoring on the same optimisation items for ranking stability or variance.
- No published run-to-run variance figures for frontier reasoning models on these tasks; most 2026 papers report single runs.
