# Puzzle and constraint-satisfaction scaling: accuracy curves and hardness proxies (second pass, primary sources)

Date of this pass: 2026-12-14. Scope: text-only evaluation without tools or code execution unless a row says otherwise.

Method. Every paper below was downloaded as a PDF from arXiv, converted to text and read directly. No number in this note comes from a search summary or an abstract. Results that exist only as plotted curves are described as "figure only" and no number is taken from them. "Derived" marks arithmetic done here on numbers printed in a source.

Abbreviations for the first-pass notes: LHE = `llm_hardness_evidence.md`, BDP = `benchmark_design_pitfalls.md`; "LHE:24" means line 24 of that file.

## 1. Sources and how much of each was read

| # | Source | Version read | Read depth | Remarks |
|---|--------|--------------|------------|---------|
| 1 | ZebraLogic, [arXiv 2502.01100](https://arxiv.org/abs/2502.01100) | v2, 15 Jul 2025 (only v1 and v2 exist) | Full text and appendix (17 pp) | Conflict-versus-accuracy relation is in Figures 1, 4, 7 only |
| 2 | ZebraLogic leaderboard file, [ZeroEval `zebra-grid.summary.md`](https://github.com/WildEval/ZeroEval/blob/main/result_dirs/zebra-grid.summary.md) | last commit 14 Apr 2025 | Top 28 of 69 rows | Repository data, not peer reviewed; nothing newer than April 2025 |
| 3 | Blackboard Intelligence / ZebraLogic-Hard, [arXiv 2609.38806](https://arxiv.org/abs/2609.38806) | v2, 1 Oct 2026 | Body plus appendices C, D.1, D.7, E.2, F, H (32 pp; other appendices not read) | |
| 4 | QuestBench, [arXiv 2503.22674](https://arxiv.org/abs/2503.22674) | version dated Oct 2025 | Body only (sections 3.4, 5.1, 5.2, Tables 2 to 4); appendix D not read | Task is choosing a clarifying question, not solving |
| 5 | Pencil Puzzle Bench, [arXiv 2603.02119](https://arxiv.org/abs/2603.02119) | v1, 2 Mar 2026 | Full text and appendix (24 pp) | `runs.jsonl` on the dataset hub not fetched |
| 6 | Solver-Hard Is Not Model-Hard, [arXiv 2607.17047](https://arxiv.org/abs/2607.17047) | v1, 19 Jul 2026 | Full text and appendix (13 pp) | Source of the +0.15 correlation |
| 7 | MathConstraint, [arXiv 2605.08498](https://arxiv.org/abs/2605.08498) | v1, 8 May 2026 | Body section 4 plus appendix Tables 5 and 24 (45 pp; rest of appendix not read) | Source of the -0.15 correlation |
| 8 | Enigmata, [arXiv 2505.19914](https://arxiv.org/abs/2505.19914) | May 2025 | Body plus Appendix E (Tables 10 to 13) | Code repository (numeric difficulty parameters) not checked |
| 9 | KORGym, [arXiv 2505.14552](https://arxiv.org/abs/2505.14552) | May 2025 | Body; appendix result tables skimmed | No accuracy by difficulty level is reported |
| 10 | Sudoku-Bench, [arXiv 2505.16135](https://arxiv.org/abs/2505.16135) | 21 May 2025 | Body only (Table 1, sections 3.4 and 4) | Online leaderboard not checked |
| 11 | PUZZLES (Tatham collection), [arXiv 2407.00401](https://arxiv.org/abs/2407.00401) | NeurIPS 2024 | Full text searched for language-model evaluation only | Reinforcement-learning benchmark; language models appear only in related work. Nothing else recorded |
| 12 | Reasoning Gym, [arXiv 2505.24760](https://arxiv.org/abs/2505.24760) | May 2025 | Section 3 plus Appendix A.3 to A.5 (per-task heatmap values and configurations) | Heatmap column labels are not in the text layer; see note in Q1 |
| 13 | BeyondBench, [arXiv 2509.24210](https://arxiv.org/abs/2509.24210) | ICLR 2026 | Body, Tables 3, 4, 24, 43, Appendix O.5 and O.6 (136 pp; most appendices not read) | Per-size curves and hard-suite budget curves are figures only |
| 14 | Hazra et al., [arXiv 2408.07215](https://arxiv.org/abs/2408.07215) | v2, 22 Oct 2024 (only v1 and v2 exist) | Body only (sections 4 to 6) | All results are figures; only numbers stated in prose are used |
| 15 | Hazra et al. follow-up, [arXiv 2504.03930](https://arxiv.org/abs/2504.03930) | v1, 4 Apr 2025 | Body only (sections 4 to 7) | Figures only, as above |
| 16 | Satisfiability Solving with LLMs, [arXiv 2605.28602](https://arxiv.org/abs/2605.28602) | v1, 27 May 2026 | Body only (sections 3 to 6) | Curves are figures; numbers stated in prose are used |
| 17 | NPPC, [arXiv 2504.11239](https://arxiv.org/abs/2504.11239) | v2, TMLR Feb 2026 | Level definitions plus Appendix G Tables 10, 11, 17; body passages on calibration, seeds and tokens | Not on the brief's list; read because it closes a first-pass gap |
| 18 | Es-sebbani et al., parameterised 2-CNF, [arXiv 2602.12665](https://arxiv.org/abs/2602.12665) | v1, 13 Feb 2026 | Body only (sections 3.2, 4, 5.1, Tables 1, 3, 4, one row of Table 6) | Effect directions are in Figures 3 and 4 (images) |
| 19 | EHOP, [arXiv 2502.13776](https://arxiv.org/abs/2502.13776) | Findings of EMNLP 2025 version | Body Tables 1 to 3, sections 5.3 to 5.6, appendix on generation settings and Table 4 | Not on the brief's list; read because it is the only greedy-filter study |
| 20 | NLCO, [arXiv 2602.02188](https://arxiv.org/abs/2602.02188) | v2, 9 Apr 2026 | Table 2, section 4.3 (part), Table 3, Table 5, Table 12 (most rows) | Not on the brief's list; closes the first-pass per-task gap |
| 21 | HardcoreLogic, [arXiv 2510.12563](https://arxiv.org/abs/2510.12563) | v3, 28 Feb 2026 (ICLR 2026) | Sections 2.2, 2.3, 3.1, 3.2 (part), Appendix B.4, C.1, D.1, D.2 (Tables 5 to 7, 10 to 20) | Frontier-model accuracies are figures only |
| 22 | SATBench, [arXiv 2505.14615](https://arxiv.org/abs/2505.14615) | v2, 22 Sep 2025 | Table 3 and its surrounding text | |
| 23 | TopoBench, [arXiv 2603.12133](https://arxiv.org/abs/2603.12133) | v1, 12 Mar 2026 | Dataset construction, execution settings, Table 3 (frontier rows) | Appendix B.1 (deduction depth) not read |
| 24 | Optimization-like Reasoning over Expanding Search Spaces, [arXiv 2606.05464](https://arxiv.org/abs/2606.05464) | v2, 17 Nov 2026 | Pages 1 to 5 and a full-text search | Training paper on 3B to 7B models. Kakuro, KenKen and Nonogram appear only in a task-taxonomy table. No evidence recorded |
| 25 | Complexity-Induced Limits, [arXiv 2604.13371](https://arxiv.org/abs/2604.13371) | v1, 15 Apr 2026 | Downloaded, not read | Nothing recorded |
| 26 | Jiang and Cai, "Beyond Clause Count" (ICLR 2026 workshop) | none | Not retrievable in this pass (only a conference listing found) | Nothing recorded |
| 27 | SATQuest, arXiv 2509.00930 | none | Not attempted | Nothing recorded |
| 28 | Sudoku-Bench public leaderboard and the alphaXiv listing | none | Not checked | The "GPT-5 High about 33%" claim stays unverified |

No Kakuro, KenKen or nonogram study with accuracy by grid size for language models was found (one targeted search). Pencil Puzzle Bench is the nearest: it reports per-variety best scores but no per-size breakdown.

## 2. Corrections to the first pass

Verdicts: CONFIRMED (locator given), CORRECTED (right value and locator), UNVERIFIABLE (not found in the text read, or source not reached).

### ZebraLogic (LHE Q1 and Q3 passages; BDP:8, BDP:213 to 220)

| First-pass claim | Verdict | Locator and detail |
|---|---|---|
| All Table 1 accuracies quoted (o1 81.0 overall and 42.5 X-Large; DeepSeek-R1 78.7 and 28.5; o1-preview 71.4; GPT-4o 31.7; Claude 3.5 Sonnet 36.2; Llama 8B / 70B / 405B 12.8 / 24.9 / 32.6, Medium 0.7 / 10.4 / 22.5) | CONFIRMED | Table 1 |
| Cell-level versus puzzle-level pairs (o1 78.7 vs 81.0; GPT-4o 50.3 vs 31.7; Claude 54.3 vs 36.2; GPT-4o-mini 41.3 vs 20.1; Gemma-2-27B 41.2 vs 16.3; Llama-8B 13.7 vs 12.8) | CONFIRMED | Table 1. o1 cell-level below puzzle-level is as printed; the paper does not explain it |
| "Most models struggle" past 10^7 search space or more than 20 Z3 conflicts | CONFIRMED | Introduction. This is a prose statement; there is no table of accuracy by conflict bin and no fitted statistic |
| About 400 hidden reasoning tokens per conflict below 20 conflicts, plateau above 30; about 5,000 hidden tokens on average | CONFIRMED | Section 6.1 (o1-mini 5,144.6, o1-preview 5,346.3; GPT-4o 543.7) |
| GPT-4o 31.7 to 60.3 (oracle best-of-32) to 69.1 (oracle best-of-128); majority vote 38.0 / 37.6; self-verify 33.0 | CONFIRMED | Table 2 |
| 1,000 puzzles, 25 grid sizes times 40; Z3 conflicts averaged over 32 runs; o1 run three times and best taken | CONFIRMED | Sections 2.4, 2.5, 3 |
| LHE:50 "the 2025 leaders scored 28-43%" on X-Large | CORRECTED | True for the paper's models only. The benchmark's own results file (14 Apr 2025) lists o3-mini-high at 75.5 and grok-3-mini-fast-beta-high at 76.5 on X-Large |
| BDP:8 "solver backtracking explains accuracy beyond raw size" | UNVERIFIABLE as a controlled result | The paper never holds size fixed while varying conflicts; the claim rests on figures and the authors' reading |

Two points in the paper that the first pass could not see. The tier bounds differ between the table header (10^6 to 10^9, above 10^9) and section 2.5 (10^6 to 10^10, at least 10^10); no grid size falls between 10^9 and 10^10, so the two are equivalent (derived). Algorithm 1 as printed has a `break` after the first successful clue removal, which contradicts the text ("terminates when no additional clue can be removed").

### Blackboard Intelligence / ZebraLogic-Hard (LHE:96)

| First-pass claim | Verdict | Locator and detail |
|---|---|---|
| Average 59.4 conflicts against 28.9 for the official benchmark | CONFIRMED | Table 2, "Overall" row |
| Diffusion-based method at 90.4% | CONFIRMED | Table 5, LLaDA-8B Blackboard |
| "frontier model names and scores not obtained" | Gap now closed | Table 5: GPT-5.4 Thinking 73.2, Gemini 2.5 Pro 54.4, GPT-5.4 standard 24.4. Full rows in Q1 |
| "similar search-space size" | CORRECTED in degree | Table 2: the Hard set is 0.2 to 1.1 log10 units larger per tier (overall 6.69 against 5.92), so size is close but not held fixed |

### QuestBench (LHE:102)

| First-pass claim | Verdict | Locator and detail |
|---|---|---|
| Brute-force and backward-search runtimes are "moderately good approximations" of difficulty | CORRECTED in strength | Table 3. Spearman correlations with accuracy on Logic-Q are -0.11 to -0.41 (strongest: o1-preview, expected brute-force guesses, -0.41). The phrase is the authors' wording. The task is picking the right clarifying question, not solving |

### Pencil Puzzle Bench (LHE:124, LHE:140, LHE:157 and the "move count explains 9%" statement)

| First-pass claim | Verdict | Locator and detail |
|---|---|---|
| GPT-5.2 single-shot by effort: 0.33 / 2.3 / 9.3 / 20.7 / 27.0 | CONFIRMED | Table 5 |
| Claude Opus 4.6 0.3% default against 27.3% with thinking; Gemini 3.1 Pro 20.0% | CONFIRMED | Table 6 (1/300, 82/300, 60/300) |
| Move count explains about 9% of variance; compression ratio 0.385; with area terms 0.415 | CONFIRMED | Section 6.1 (adjusted R^2 0.092, 0.385, 0.415; with variety dummies 0.621; variety alone eta^2 0.242) |
| Opus 4.6 default beats maximum effort | CONFIRMED with scope | Agentic strategy, 30-puzzle subset: 30.0% against 23.3% |
| About 35% of GPT-5.2 xhigh single-shot requests failed, clustering at 2 to 3 hours | CORRECTED | The prose and the Figure 3 caption say 35%, but Table 6 gives 132 errors of 300 = 44.0% and the figure labels read 44.0%. All failures fall between 1 and 4 hours, 62% in the 2 to 3 hour range |
| Models before late 2024 score 0% or near it | CONFIRMED | Table 6 (GPT-4o 0, GPT-4.1 0, o1 2/300) |

### MathConstraint (LHE Q1 and Q3 passages)

| First-pass claim | Verdict | Locator and detail |
|---|---|---|
| Hard split medians 46 variables, 154 constraints; frontier mean 80.5 falling to 42.0; per-model accuracies | CONFIRMED | Tables 2, 3, 5 |
| Log solver time correlates -0.15 with no-tools accuracy | CONFIRMED with two caveats | Section 4.4. The correlation type is not stated. Instances enter the hard release only if at least one frontier model fails them (Figure 3 loop), so the range of difficulty is restricted by selection |
| Backend split 61.1% against 29.0%; witness gaps +53.5 / +51.4 / +54.4 | CONFIRMED | Section 4 and Table 24 |

### Solver-Hard Is Not Model-Hard (LHE Q3 passage)

| First-pass claim | Verdict | Locator and detail |
|---|---|---|
| r = +0.15 between correctness and log conflicts; pooled gap +1.7 points (p = .74); random-UNSAT accuracy .27 / .00 / .02; relabelled pigeonhole 1.00 to .067; token-spend correlation .33 to -.01 after length control; 28 of 28 rows at the cap with .036 accuracy; 26.3% censored; 29.2% abstention; 12 to 30 variables | CONFIRMED | Table 1, sections 4 to 6, appendix. Per-model r is +0.03, +0.28, +0.16 |

### Satisfiability Solving with LLMs (LHE:24, 25, 38, 76, 100, 157, 183)

| First-pass claim | Verdict | Locator and detail |
|---|---|---|
| Sharp drop in UNSAT detection at N of 25 or more; GPT-5 pair accuracy 0.79 at N=25 and 0.35 at N=50 with about 20% of runs completing; 2-SAT statements; ratio results at N=75; "SAT" bias; self-reported branch counts excluded | CONFIRMED | Sections 4 to 6. Nuance: the UNSAT-only experiment uses low-ratio formulas (3.5 to 4.0) |
| "12 models" | UNVERIFIABLE | Model count not located in the text read |

### Sudoku-Bench (LHE:46)

| First-pass claim | Verdict | Locator and detail |
|---|---|---|
| Strongest model solved fewer than 15% of 100 puzzles | CONFIRMED | Table 1: o3-mini-high 14.0% single-shot |
| GPT-5 High about 33% single-shot (alphaXiv listing) | UNVERIFIABLE | Not in the paper; leaderboard not checked |

### BeyondBench (LHE:128)

| First-pass claim | Verdict | Locator and detail |
|---|---|---|
| GPT-5 and o3 stay near 97% regardless of thinking budget; weaker models such as GPT-5-nano gain up to 42 points on hard tasks | CORRECTED | Appendix O.5: the 97% figure is on the Easy suite. GPT-5-nano rises from 52% (minimal) to 96% (high), "+44%", also on the Easy suite. The main text says hard tasks gain "+24-44% for weak models" and o3 gains at most 4%. "42" does not appear. Hard-suite budget curves are figures only |
| (implicit) leaderboard numbers are no-tool | CORRECTED | Table 3 note: "GPT-5 family results include tool-augmented evaluation". No-tools GPT-5 is 88.4 / 61.6 / 50.3 on Easy / Medium / Hard (Table 4), against 97.3 / 81.7 / 71.7 with all tools |

### Enigmata, KORGym, Reasoning Gym (LHE:61; BDP:46 to 52)

| First-pass claim | Verdict | Locator and detail |
|---|---|---|
| Enigmata uses only o4-mini-high and o3-mini-high as strongest baselines | CORRECTED | Table 4 also has o1, DeepSeek-R1, Gemini-2.5-Pro and Claude-3.7-Sonnet-Thinking |
| Enigmata: 36 tasks, 4,758 instances, 50 per task per level | CONFIRMED | Main text, benchmark description |
| KORGym: 51 games, 19 language models | CONFIRMED in substance | The paper text says "over fifty games"; the figure 51 was not located |
| Reasoning Gym hard averages 63.5 / 59.5 / 55.1 / 40.3; o3-mini drops -71.9 / -33.8 / -33.1 / -25.6; 50-problem sets | CONFIRMED | Section 3; averages re-derived from the Figure 8 heatmap values |
| Reasoning Gym "three runs" (BDP:216) | UNVERIFIABLE | Not located in the text read |

### Hazra et al. (BDP:85)

| First-pass claim | Verdict | Locator and detail |
|---|---|---|
| Accuracy drops in the hard region around ratio 4.27 | CONFIRMED | Paper gives the critical ratio as about 4.267; GPT-4 Turbo accuracy "drops to ≈10%" for the search task |
| Quoted phrase "where statistical features are largely absent" | UNVERIFIABLE as an exact quote | The paper discusses statistical features (sections 1 and 6) but the exact phrase was not located |

### NPPC (LHE:26, 59, 127, 159, 182; BDP:12 to 18, 138)

| First-pass claim | Verdict | Locator and detail |
|---|---|---|
| Level 1 above 90% and level 10 below 10% as the calibration rule | CONFIRMED | Main text, benchmark construction (verbatim: "level 1 problems achieve >90% success and level 10 problems achieve <10% success") |
| 3SAT from (5,5) to (80,80); Vertex Cover from (4,2) to (40,20); 30 instances times seeds 42, 53, 64 | CONFIRMED | Appendix level tables; experiment configuration |
| Subset Sum up to (600,2000) over 13 levels; Bin Packing endpoints; Minimum Cover 16 levels up to (70,140,10) | UNVERIFIABLE in this pass | Lower levels confirmed; upper endpoints not re-read |
| "Every API model except DeepSeek-R1 falls to near 0% by level 10" on 3SAT; DeepSeek-R1 at most 15% | CORRECTED | Appendix G Table 10: at level 10 DeepSeek-R1 is 0.13 and o3-mini 0.12 (not near zero and equal to R1 within noise); o1-mini 0.00, Claude-3.7-Sonnet 0.02 |
| DeepSeek-R1 uses 10,000 to 20,000 tokens on successes; o-series outliers above 40,000; QwQ-32B at a 7,500-token cap | CONFIRMED | Main-text token analysis; configuration table (`max_tokens 7500`) |
| "Per-level numeric accuracy ... not read" (LHE:59) | Gap now closed | See Q1 |

### EHOP (BDP:27 to 30, 73 to 78, 133, 137, 167, 192 to 195)

| First-pass claim | Verdict | Locator and detail |
|---|---|---|
| Knapsack sizes 4 to 24 items, colouring and TSP 4 to 9 nodes, 25 instances per size, 150 per problem | CONFIRMED | Section 3, Figure 3 axes |
| DeepSeek-R1 knapsack 62.7% (random) against 48.7% (greedy-resistant); GPT-4o zero-shot CoT 48.0% against 18.0%; greedy 75.3% (knapsack) and 98.0% (colouring) | CONFIRMED | Tables 1, 2, 3 |
| With solver code DeepSeek-R1 reaches 98.0% and 97.3% | CONFIRMED | Table 3 |
| DeepSeek-R1 names the textbook problem in about 70% of traces, 69% on inverted variants | CONFIRMED | Section 5.4 |
| Costume and inversion deltas (GPT-4o TSP -8.3, Llama colouring -17.8, GPT-4o colouring inverted -59.4; R1 knapsack costumed -0.3, inverted +4.6); 10% and 16% of wrong answers optimal for the textbook problem | CONFIRMED | Tables 1 and 3, section 5.5 |
| BDP:133 "93% of reviewed DeepSeek-R1 knapsack failures hit the token limit" | CORRECTED | Section 5.6: 93% of 100 reviewed zero-shot non-optimal traces; the text does not restrict them to knapsack |
| BDP:137 token limits "scaled up by a factor of 4 for thinking models" | CORRECTED | Appendix: DeepSeek-R1's limit was scaled by a factor of 10; Qwen3 in thinking mode by a factor of 4 |

### NLCO (LHE:29, 30, 58, 69, 70, 122, 127, 155; BDP:32 to 35, 113, 140, 144, 168, 196)

| First-pass claim | Verdict | Locator and detail |
|---|---|---|
| 43 problems, 3 tiers, 50 instances, 6,450 total; knapsack 5-10 / 11-20 / 21-30 items; set tasks 8-12 / 13-18 / 19-25 | CONFIRMED | Section 3, Table 5 |
| All Table 2 accuracy, feasibility and token figures quoted | CONFIRMED | Table 2 |
| LHE:122 "four frontier reasoning models" in the 88.2 to 91.6 band | CORRECTED | Six reasoning configurations sit in that band on Set-S (DeepSeek-V3.2 88.2, Grok-4.1-Fast 88.7, Claude-Sonnet-4.5 89.0, o4-mini 89.3, GPT-5.1 90.9, Gemini-3-Flash 91.6) and in 53.0 to 60.9 on Set-L |
| GPT-5.1 77% / 83% / 56% on linear / quadratic / bottleneck objectives | CONFIRMED | Section 4.3 |
| 12.6% of failures unsolved under the token limit; prompt length 190 to 10,022 words; cosine threshold 0.7 | CONFIRMED | Main text (dataset construction and failure analysis) |
| Gemini-3-Flash 83.77% when writing solver code "on the large tier" | CONFIRMED for the number | Table 3. Which tier Table 3 covers was not re-checked |
| "Per-problem results for knapsack and set covering by tier were not in the text read" | Gap now closed | Table 12, see Q1 |

## 3. Findings

### Q1. Accuracy-versus-size curves for the strongest models, and where the cliff sits

#### Takeaway

On logic-grid puzzles the size at which the best reasoning model falls below roughly 60% moved from about 10^6 to 10^10 candidates (o1, DeepSeek-R1, December 2024 to January 2025) to beyond 10^12 with about 160 solver conflicts (GPT-5.4 Thinking, March 2026 snapshot). A candidate space of 10^3 to 10^6 has been above 88% for every reasoning model since o1-preview, which is the band the current covering items occupy. Where the answer must be an exact optimum, 2026 frontier models still fall to 50 to 60% at 19 to 30 decision elements, and to zero on 8-by-8 job-shop instances.

#### Cited Findings

Logic-grid puzzles, official ZebraLogic set (1,000 puzzles, 40 per grid size, search space (N!)^M, one-shot, puzzle-level accuracy). Tiers: Small below 10^3, Medium 10^3 to 10^6, Large 10^6 to 10^10, X-Large 10^10 and up.

| Model (date) | Overall | Small | Medium | Large | X-Large | Source |
|---|---|---|---|---|---|---|
| GPT-4o (Aug 2024) | 31.7 | 80.0 | 19.6 | 2.5 | 0.5 | [ZebraLogic Table 1](https://arxiv.org/abs/2502.01100) |
| Claude 3.5 Sonnet (Oct 2024) | 36.2 | 84.7 | 28.9 | 4.0 | 1.0 | same |
| o1-mini (Sep 2024) | 59.7 | 87.5 | 76.8 | 39.0 | 12.0 | same |
| o1-preview (Sep 2024) | 71.4 | 98.1 | 88.2 | 59.5 | 17.0 | same |
| DeepSeek-R1 (Jan 2025) | 78.7 | 98.4 | 95.7 | 73.5 | 28.5 | same |
| o1 (Dec 2024, best of 3 runs) | 81.0 | 97.2 | 92.1 | 78.0 | 42.5 | same |
| o3-mini low (Jan 2025) | 74.8 | 99.4 | 91.1 | 64.5 | 23.0 | [ZeroEval results file](https://github.com/WildEval/ZeroEval/blob/main/result_dirs/zebra-grid.summary.md) |
| o3-mini medium | 88.9 | 99.7 | 97.9 | 88.0 | 60.0 | same |
| o3-mini high | 91.7 | 99.7 | 97.1 | 87.5 | 75.5 | same |
| grok-3-mini-fast-beta low (Apr 2025) | 80.7 | 98.8 | 96.4 | 77.0 | 33.5 | same |
| grok-3-mini-fast-beta high | 92.6 | 98.8 | 96.4 | 93.5 | 76.5 | same |

- The same results file lists three o1-mini entries on the same 1,000 puzzles at 52.6, 56.8 and 59.7 overall (X-Large 3.5, 7.5, 12.0). The file does not say what differs between the entries — [ZeroEval results file](https://github.com/WildEval/ZeroEval/blob/main/result_dirs/zebra-grid.summary.md)
- The paper states that scaling model size (Llama 8B, 70B, 405B) helps only below 10^6 — [ZebraLogic section 4](https://arxiv.org/abs/2502.01100)

ZebraLogic-Hard (500 held-out puzzles, 125 per tier, generated with higher Z3 conflict targets; GPT-5.4 snapshot `gpt-5.4-2026-03-05`, accessed 2 May 2026). Mean log10 search space and mean Z3 conflicts per tier: Small 2.37 / 6.0, Medium 4.35 / 19.8, Large 7.45 / 50.2, X-Large 12.60 / 161.4 — [Blackboard Intelligence Table 2](https://arxiv.org/abs/2609.38806)

| Model and mode | Small | Medium | Large | X-Large | All |
|---|---|---|---|---|---|
| GPT-5.4, no reasoning | 60.8 | 27.2 | 9.6 | 0.0 | 24.4 |
| GPT-5.4, chain-of-thought prompt | 66.4 | 50.4 | 21.6 | 3.2 | 35.4 |
| GPT-5.4 Thinking | 76.8 | 84.8 | 72.8 | 58.4 | 73.2 |
| Gemini 2.5 Pro (thinking) | 88.8 | 74.4 | 46.4 | 8.0 | 54.4 |

Source: [Blackboard Intelligence Table 5](https://arxiv.org/abs/2609.38806). GPT-5.4 Thinking is lower on Small than on Medium, as printed.

Other constraint families in the same paper:

- Nurse rostering, banded by Z3 conflicts 0-1 / 2-4 / 5-9 / 10-31 (125 instances each): GPT-5.4 Thinking 92.0 / 90.4 / 84.0 / 77.6; GPT-5.4 with a chain-of-thought prompt 91.2 / 67.2 / 31.2 / 14.4; GPT-5.4 without reasoning 52.0 / 8.0 / 3.2 / 0.0; Gemini 2.5 Pro 73.6 / 41.6 / 14.4 / 8.0 — [Blackboard Intelligence Table 15](https://arxiv.org/abs/2609.38806)
- Job-shop scheduling, percentage of answers that are exactly optimal, sizes 3x3 / 4x3 / 4x4 / 5x4 / 5x5 / 6x6 / 8x8: GPT-5.4 Thinking 100 / 96 / 94 / 79 / 73 / 40 / 0; Gemini 2.5 Pro 88 / 46 / 43 / 15 / 7 / 2 / 0. GPT-5.4 Thinking is within 5% of optimal on 90.2% of instances while exactly optimal on 77.0% — [Blackboard Intelligence Tables 18 and 26](https://arxiv.org/abs/2609.38806)

Combinatorial optimisation with exact-optimality scoring (NLCO, 16 model configurations, no code or solvers, 50 instances per task per tier):

- Aggregate accuracy Set-S / Set-M / Set-L: Gemini-3-Flash (reasoning) 91.6 / 76.8 / 60.9; GPT-5.1 (reasoning) 90.9 / 72.8 / 57.2; o4-mini 89.3 / 70.7 / 53.1; Claude-Sonnet-4.5 (reasoning) 89.0 / 70.4 / 53.0 — [NLCO Table 2](https://arxiv.org/abs/2602.02188)
- Per task, averaged over all 16 configurations (not per model), accuracy at S / M / L with sizes from Table 5:

| Task | Size S / M / L | Accuracy S / M / L | Feasibility S / M / L | Mean output tokens S / M / L |
|---|---|---|---|---|
| Set Cover | 8-12 / 13-18 / 19-25 | 0.92 / 0.84 / 0.73 | 0.96 / 0.90 / 0.83 | 3.25K / 7.06K / 10.8K |
| Hitting Set | 8-12 / 13-18 / 19-25 | 0.87 / 0.79 / 0.60 | 0.96 / 0.92 / 0.77 | 3.37K / 6.41K / 11.0K |
| Max k-Coverage | 8-12 / 13-18 / 19-25 | 0.96 / 0.85 / 0.66 | 0.99 / 0.98 / 0.96 | 2.17K / 7.87K / 13.2K |
| Set Packing | 8-12 / 13-18 / 19-25 | 0.86 / 0.79 / 0.75 | 0.88 / 0.83 / 0.83 | 10.2K / 15.2K / 17.9K |
| Set Partitioning | 8-12 / 13-18 / 19-25 | 0.68 / 0.41 / 0.12 | 0.80 / 0.65 / 0.44 | 11.2K / 19.7K / 25.4K |
| Knapsack | 5-10 / 11-20 / 21-30 items | 0.85 / 0.68 / 0.52 | 0.96 / 0.92 / 0.83 | 6.57K / 11.4K / 14.5K |
| Quadratic Knapsack | 5-10 / 11-15 / 16-25 items | 0.75 / 0.48 / 0.29 | 0.94 / 0.90 / 0.85 | 8.65K / 14.7K / 16.1K |
| Minimum Vertex Cover | 8-12 / 13-18 / 19-25 vertices | 0.80 / 0.72 / 0.54 | 0.86 / 0.77 / 0.66 | 9.15K / 13.2K / 17.7K |
| Job-Shop Scheduling | (not re-read) | 0.59 / 0.12 / 0.00 | 0.71 / 0.48 / 0.44 | 8.54K / 15.2K / 12.9K |

Source: [NLCO Tables 5 and 12](https://arxiv.org/abs/2602.02188). The average includes weak models (three non-reasoning models score 4 to 8% overall on Set-L), so frontier models are above these task means.

Knapsack with and without a greedy filter (EHOP, 4 to 24 items, 25 instances per size): DeepSeek-R1 zero-shot 62.7% on random instances and 48.7% on greedy-resistant ones; GPT-4o zero-shot chain-of-thought 48.0% and 18.0% — [EHOP Tables 1 to 3](https://arxiv.org/abs/2502.13776)

Mixed constraint problems (MathConstraint, May 2026, temperature 0, 16,384 maximum tokens). Easy split (median 17.5 variables, 16.5 constraints, log10 space 8.68) against hard split (median 46 variables, 154 constraints, log10 space 18.7), no tools: GPT-5.5 87.6 to 66.9; Claude Opus 4.7 85.3 to 42.6; Gemini 3.1 Pro 84.2 to 51.7; Grok 4.20 85.0 to 58.1; Claude Sonnet 4.6 75.2 to 18.5 — [MathConstraint Tables 2, 3, 5](https://arxiv.org/abs/2605.08498)

Pencil puzzles (300 human-authored puzzles, 20 varieties, median 54 moves and 100 cells, single run, direct ask): GPT-5.2 at xhigh 27.0%; Claude Opus 4.6 with thinking 27.3%; GPT-5.2 at high 20.7%; Gemini 3.1 Pro 20.0%; o3 3.0%; Gemini 2.5 Pro 0.3% — [Pencil Puzzle Bench Table 6](https://arxiv.org/abs/2603.02119)

Sudoku variants (100 human-authored puzzles, single-shot solve rate at 4x4 / 6x6 / 9x9, May 2025): o3-mini-high 73.3 / 6.7 / 2.9; Gemini 2.5 Pro 60.0 / 13.3 / 0.0; DeepSeek R1 40.0 / 0 / 0; Claude 3.7 Sonnet Thinking 33.3 / 0 / 0 — [Sudoku-Bench Table 1](https://arxiv.org/abs/2505.16135)

Topology puzzles from the Tatham generator (50 per family per tier, board 5x5 / 7x7 / 10x10 for most families, highest reasoning setting, up to 100,000 tokens, no code). Average accuracy Easy / Medium / Hard: GPT-5-mini-high 0.71 / 0.44 / 0.24; Gemini 3 Flash 0.60 / 0.35 / 0.09; DeepSeek V3.2 0.58 / 0.37 / 0.10. Loopy and Galaxies are at 0.00 for all three beyond the easy tier — [TopoBench Table 3](https://arxiv.org/abs/2603.12133)

BeyondBench (44 algorithmic tasks, 32,768 maximum tokens). No-tools accuracy Easy / Medium / Hard: GPT-5 88.4 / 61.6 / 50.3; GPT-5-mini 91.7 / 64.4 / 41.4; Gemini-2.5-pro 82.4 / 58.7 / 42.1. GPT-5 hard-suite tasks without tools: Sudoku 9x9 12.3%, N-Queens 28.1%, Logic Grid 31.2%, Tower of Hanoi 34.2%, Boolean SAT 41.2%, Cryptarithmetic 45.6%, Constraint Optimisation 48.2%, Graph Colouring 52.4% — [BeyondBench Tables 4 and 43](https://arxiv.org/abs/2509.24210)

Satisfiability:

- NPPC 3SAT, levels defined as (variables = clauses) 5, 15, 20, 25, 30, 40, 50, 60, 70, 80; interquartile-mean accuracy by level, 90 instances per level. DeepSeek-R1: 1.00, 1.00, 0.99, 0.98, 0.97, 0.91, 0.83, 0.64, 0.23, 0.13. o3-mini: 0.93, 0.82, 0.72, 0.77, 0.82, 0.71, 0.60, 0.30, 0.13, 0.12. o1-mini: 0.92, 0.91, 0.92, 0.81, 0.67, 0.20, 0.03, 0, 0, 0. Claude-3.7-Sonnet: 1.00, 0.89, 0.62, 0.54, 0.36, 0.19, 0.14, 0.08, 0.03, 0.02 — [NPPC Appendix G Table 10](https://arxiv.org/abs/2504.11239)
- NPPC Vertex Cover, levels (nodes, cover size) from (4,2) to (40,20): DeepSeek-R1 1.00, 1.00, 1.00, 1.00, 0.91, 0.77, 0.41, 0.18, 0.13, 0.06; Claude-3.7-Sonnet 1.00, 0.97, 0.97, 0.90, 0.53, 0.37, 0.37, 0.26, 0.14, 0.04 — [NPPC Appendix G](https://arxiv.org/abs/2504.11239)
- Random 3-SAT, matched SAT/UNSAT pairs: GPT-5 scores 0.79 at 25 variables and 0.35 at 50 variables, where about 20% of runs completed; non-reasoning models are often below 0.2 from 25 variables — [Satisfiability Solving with LLMs, section 5](https://arxiv.org/abs/2605.28602)
- SATBench (story-wrapped SAT, 2,100 puzzles), overall accuracy at Easy (4-19 clauses) / Medium (20-30) / Hard (31-50): o4-mini 97.6 / 92.4 / 78.0; DeepSeek-R1 96.5 / 88.3 / 78.6; Claude-3.7-Sonnet 91.1 / 70.5 / 62.9. o4-mini on hard UNSAT instances: 65.0, with chance at 50 — [SATBench Table 3](https://arxiv.org/abs/2505.14615)
- Structured 2-CNF, open reasoning models, February 2026: decision accuracy on the UNSAT family at 5 / 10 / 15 / 20 / 50 / 75 / 100 clauses is 100 / 98.3 / 96.7 / 96.7 / 81.7 / 73.3 / 76.7 for Qwen3-Next-80B and 91.7 / 95.0 / 93.3 / 93.3 / 56.7 / 45.0 / 40.0 for GPT-OSS-120B. On a satisfiable family the validity of the returned assignment falls from 91.7 at 10 clauses to 8.3 at 50 for Qwen3-Next-80B while its yes/no decision stays near 100 — [Es-sebbani et al. Table 1](https://arxiv.org/abs/2602.12665)

Reasoning Gym (50 problems per configuration, May 2025). Per-task values for the first two heatmap columns, easy to hard: zebra puzzles 4x4 to 5x5: 100 / 100 to 92.0 / 76.0; n-queens 100 / 72.0 to 70.0 / 18.0; Tower of Hanoi (3-7 to 5-10 disks) 92.0 / 96.0 to 54.1 / 31.7; maze (grid 5-10 to 25-50) 100 / 94.0 to 5.3 / 8.0 — [Reasoning Gym Appendix A](https://arxiv.org/abs/2505.24760). The column labels are missing from the text layer. In the hard figure the column means reproduce the stated model averages (63.5 o3-mini, 59.5 DeepSeek-R1), so the two columns are o3-mini and DeepSeek-R1 there; the easy-figure columns are assumed to be in the same order.

Enigmata and KORGym report no accuracy by difficulty tier for frontier models. Enigmata's only per-tier numbers are GPT-4o pass@1 used to set the tiers (Sudoku 79.5 / 44.0 / 1.9; Zebra Logic 74.6 / 11.6 / 0.1; Magic Square 85.0 / 46.3 / 1.6 at Easy / Medium / Hard) — [Enigmata Table 13](https://arxiv.org/abs/2505.19914); KORGym offers a level parameter but reports no per-level results — [KORGym](https://arxiv.org/abs/2505.14552)

#### Inferences

- The current effective search of 4,000 to 40,000 candidate sets is 10^3.6 to 10^4.6, inside ZebraLogic's Medium tier, where o1-preview (September 2024) already scored 88.2% and every later reasoning model scored 92 to 98%. The observed ease of the current items agrees with this.
- For thinking-enabled models the half-way point on logic-grid puzzles is now beyond 10^12 candidates. Reaching an equivalent regime by enlarging the menu alone would need on the order of 40 free binary choices, and menu size is not the same as effective search (see Q2).
- NPPC's 3SAT ladder keeps clauses equal to variables, a ratio of 1, far below the hard ratio of about 4.27. A random assignment satisfies such a formula with probability (7/8)^80, about 2e-5, at the top level, so solutions are abundant (derived). The collapse of DeepSeek-R1 from 0.64 to 0.13 between 60 and 80 variables is therefore more plausibly a long-bookkeeping limit than a search-hardness limit. This reading is mine, not the authors'.
- Exact optimality falls much faster than near-optimality: GPT-5.4 Thinking is exactly optimal on 40% of 6x6 job-shop instances while 90.2% of its answers overall are within 5%. A unique-optimum, all-or-nothing item is scored on the steep curve.

#### Gaps

- No per-model, per-task numbers for set cover or knapsack from a 2026 frontier model were found; NLCO's per-task table is an average over 16 configurations.
- No source reports late-2026 models (GPT-5.4 and later, Claude Opus 4.7, Gemini 3.1 Pro) on the official ZebraLogic set, so the Hard-set numbers cannot be compared with the 2025 curve on identical puzzles.
- Pencil Puzzle Bench has no per-size or per-length breakdown in the paper, and no Kakuro, KenKen or nonogram scaling study was found.
- BeyondBench per-size curves, Hazra et al.'s curves and the 3-SAT curves in the May 2026 study are figures only.

### Q2. Which proxy predicts accuracy within a family, and how well

#### Takeaway

No published study shows a classical solver-effort measure predicting reasoning-model accuracy well. Where a statistic is reported it is weak: rank correlations of -0.1 to -0.4 for search depth and brute-force cost, -0.15 for log solver time, +0.15 for log conflicts on proof-hard formulas, and 9% of variance for solution length. Raw search-space size is a reliable ordering variable within one puzzle family, and solver conflicts add to it in some families (logic grids, Binario, rostering) but not others (Kakurasu, Tseitin formulas). The two fixed-size manipulations that moved accuracy are a "greedy heuristic fails" filter (-14 to -30 points on knapsack) and solution multiplicity for older models.

#### Cited Findings

Measured relationships, in the order of how directly they bear on the question:

| Study, models, date | Proxy | Reported strength | Size held fixed? |
|---|---|---|---|
| [EHOP](https://arxiv.org/abs/2502.13776), DeepSeek-R1 and GPT-4o, 2025 | Instance not solved by a density-greedy heuristic | Knapsack, same sizes: R1 62.7 to 48.7; GPT-4o zero-shot CoT 48.0 to 18.0; GPT-4o one-shot 22.7 to 8.7. With solver code: 98.0 to 97.3 (no effect) | Yes for knapsack (4 to 24 items in both sets); colouring loses sizes 4 and 5 |
| [Solver-Hard Is Not Model-Hard](https://arxiv.org/abs/2607.17047), Llama 3.3 70B, Llama 4 Maverick, Mistral Large 3, Jul 2026 | Glucose conflicts (expander against ladder Tseitin formulas, conflict ratio 3.3x to 51.4x) | Pooled accuracy gap +1.7 points (p = .74); per model +.20, -.32, +.17. Point-biserial r between correctness and log10(1+conflicts) +0.15 pooled (+0.03, +0.28, +0.16) | Yes: clause density about 2.67, clause width 3, 12 to 30 variables |
| [Es-sebbani et al.](https://arxiv.org/abs/2602.12665), seven open reasoning models 14B to 120B, Feb 2026 | Structural parameters of 2-CNF at fixed clause count | Free-to-bound variable ratio (sets the model count 2^f): Friedman p = 2.754e-5, described as "very striking and consistent". Backbone fraction: significant, about a 10-point drop between extremes. Literal polarity: not significant (p > 0.9) | Yes: clause count fixed, one parameter swept |
| [HardcoreLogic](https://arxiv.org/abs/2510.12563), 12 open reasoning models, ICLR 2026 | log10 search space; Z3 conflicts and decisions | Search space: significant for every model in Binario, Crypto, Hitori and Sudoku (p from 3e-4 down to 2e-119); in Minesweeper not significant for minimax-m1 (p = .53). Conflicts: significant for all 12 models in Binario and Zebra; in Kakurasu for 3 of 12 at p < .05; mixed in Skyscraper and Navigation. Only p-values are given, no effect sizes | Partly: Table 20 compares Hitori at the same grid size |
| [Pencil Puzzle Bench](https://arxiv.org/abs/2603.02119), per-puzzle solve rate (the paper does not say which of its 51 models are pooled), Mar 2026 | Required move count; compression ratio of the solution move sequence; grid area; puzzle variety | Adjusted R^2: move count 0.092; compression ratio 0.385; plus area terms 0.415; plus variety 0.621. Variety alone eta^2 0.242 | No |
| [MathConstraint](https://arxiv.org/abs/2605.08498), 12 models, May 2026 | log solver time | -0.15 with no-tools cross-model accuracy; -0.14 with tools | No; and the hard set admits only instances that at least one frontier model failed |
| [QuestBench](https://arxiv.org/abs/2503.22674), o1-preview, Gemini 2.0 Flash Thinking, Claude 3.5 Sonnet, GPT-4o | Backward-search depth d, variables, constraints, expected brute-force guesses | Spearman on Logic-Q: d -0.19 to -0.23; variables -0.15 to -0.27; constraints -0.11 to -0.23; brute-force guesses -0.26 to -0.41. On Planning-Q depth is near zero (-0.11 to +0.07) while brute-force guesses reach -0.54 for o1-preview | No |
| [Hazra et al. 2024](https://arxiv.org/abs/2408.07215), GPT-4 Turbo | Clause-to-variable ratio; satisfiability ratio (model count over 2^n) | Accuracy "drops to ≈10%" in the hard region for the search task; "formulas with more satisfying assignments tend to be easier" in both regions. Figures only | No (1 to 10 variables) |
| [Hazra et al. 2025](https://arxiv.org/abs/2504.03930), DeepSeek R1 and four non-reasoning models | Same | "R1, however, maintains consistent accuracy regardless of satisfiability ratio"; R1 in the hard region beats the other models in the easy region. Figures only | No |
| [ZebraLogic](https://arxiv.org/abs/2502.01100), 2024 models | Search space; Z3 conflicts | Prose thresholds only (10^7; 20 conflicts). No statistic, no size-controlled test | No |
| [Blackboard Intelligence](https://arxiv.org/abs/2609.38806), GPT-5.4, Gemini 2.5 Pro, 2026 | Z3 conflict bands (rostering) | Monotone in every model; GPT-5.4 Thinking 92.0 to 77.6 across bands 0-1 to 10-31 | No (roster sizes vary) |

Further measured details:

- HardcoreLogic, same grid size, more cells to determine (Hitori): gpt-oss-120b 91.0 to 90.5 at 4x4 and 81.5 to 84.0 at 5x5; qwen3-8b 68.0 to 62.5 and 29.5 to 21.5. The authors conclude the effect exists only for small models — [HardcoreLogic Table 20](https://arxiv.org/abs/2510.12563)
- HardcoreLogic counter-example to solver effort: a Minesweeper rule variant needs fewer Z3 decisions than the original because extra clues are added to keep the solution unique, yet "large models show lower accuracy on this modified dataset" — [HardcoreLogic section 2.3](https://arxiv.org/abs/2510.12563)
- Doubling conflicts at similar size (official-style set against ZebraLogic-Hard) left a fine-tuned diffusion model nearly unchanged under greedy decoding: 96.6 / 89.6 / 74.5 / 50.0 (overall 80.9) against 100 / 94.4 / 68.0 / 51.2 (overall 78.4). No frontier model was run on both sets — [Blackboard Intelligence Tables 5 and 13](https://arxiv.org/abs/2609.38806)
- On EHOP's greedy-resistant knapsack set a deliberately weak greedy (highest value first) is optimal on 61.3% of instances, above DeepSeek-R1 zero-shot (48.7%) and GPT-4o zero-shot chain-of-thought (18.0%) — [EHOP Tables 2 and 3](https://arxiv.org/abs/2502.13776)
- Relabelling a memorised family removes the solver-hardness signal entirely: Llama 3.3 70B goes from 1.00 to .067 on pigeonhole formulas after variable relabelling — [Solver-Hard Is Not Model-Hard](https://arxiv.org/abs/2607.17047)
- MathConstraint's largest split is by encoding backend, 61.1% against 29.0% all-model mean, not by solver time — [MathConstraint section 4](https://arxiv.org/abs/2605.08498)

Authors' interpretations (not measurements):

- "Classical hardness is a property of an instance–solver pair" and should not be assumed to transfer to models — [Solver-Hard Is Not Model-Hard](https://arxiv.org/abs/2607.17047)
- The backend gap arises because one backend's instances "admit many witnesses with structural symmetry" while the other's "often constrain a unique numeric object" — [MathConstraint](https://arxiv.org/abs/2605.08498)
- In QuestBench's logic task "brute-force and backwards search are moderately good approximations" of model difficulty — [QuestBench section 5.2](https://arxiv.org/abs/2503.22674)
- Purely model-based approaches "primarily follow a greedy strategy" — [EHOP section 5.3](https://arxiv.org/abs/2502.13776)
- TopoBench attributes the tier collapse to the "deduction depth required by the solver", but board size and the generator's depth dial are scaled together, so the two are not separated — [TopoBench results discussion](https://arxiv.org/abs/2603.12133)

#### Inferences

- For the four gate statistics under consideration: candidate-space size has within-family support as an ordering variable but its thresholds are model-generation specific; greedy gap has the only clean fixed-size evidence on a selection problem, from 2025 models; exact-solver node count has no direct support and two cautionary results (r = +0.15 and -0.15); number of near-optimal sets has no direct test at all.
- The best single predictor reported anywhere is not a solver statistic but the incompressibility of the solution sequence in Pencil Puzzle Bench (R^2 0.385 against 0.092 for length). The analogue for a covering item is the amount of distinct, non-repeating comparison work needed to certify the optimum, which is closer to "number of feasible sets within a small cost margin that must each be ruled out" than to raw candidate count.
- Solver conflicts track accuracy where the model's procedure resembles the solver's (propagate, guess, backtrack on a grid). For a min-cost cover a model is more likely to enumerate small subsets or follow a ratio rule than to run branch and bound, so branch-and-bound node count should be treated as unvalidated until a pilot shows a correlation.
- A weak correlation inside an adversarially filtered set (MathConstraint) says little about the unfiltered population; it should not be cited as evidence that solver time is uninformative in general.

#### Gaps

- No study regresses frontier reasoning-model accuracy on several instance features at once with size as a covariate. Pencil Puzzle Bench comes closest and pools 51 models.
- No study correlates model accuracy with branch-and-bound nodes, LP-relaxation gap, or the count of near-optimal solutions on covering or knapsack programs.
- The direction and size of the free-variable (solution multiplicity) effect in Es-sebbani et al. is in a figure and was not extractable.
- HardcoreLogic does not state which statistical test produced its p-values in the text read, and gives no effect sizes.
- The greedy-filter result has not been repeated on any 2026 frontier model.

### Q3. How thinking budget and reasoning effort change the curves

#### Takeaway

Reasoning effort does almost nothing at small sizes and moves the large-size end by 50 points or more: effort is what relocates the cliff. The same setting brings request failures, timeouts and output-cap truncation that are easily miscounted as wrong answers, and at a cap near 32,000 tokens 2025-2026 OpenAI reasoning models at high effort already overrun on logic puzzles.

#### Cited Findings

- ZebraLogic official set, o3-mini (January 2025) at low / medium / high effort: Small 99.4 / 99.7 / 99.7; Medium 91.1 / 97.9 / 97.1; Large 64.5 / 88.0 / 87.5; X-Large 23.0 / 60.0 / 75.5. grok-3-mini-fast-beta low / high: X-Large 33.5 / 76.5 — [ZeroEval results file](https://github.com/WildEval/ZeroEval/blob/main/result_dirs/zebra-grid.summary.md)
- ZebraLogic-Hard, GPT-5.4 (March 2026 snapshot) without reasoning / with a chain-of-thought prompt / with thinking: overall 24.4 / 35.4 / 73.2; X-Large 0.0 / 3.2 / 58.4; median output tokens 965 / 2,207 / 3,934; median latency 16.2 s without reasoning and 72.9 s with thinking. Gemini 2.5 Pro: 54.4% at a median of 11,000 tokens — [Blackboard Intelligence Tables 5 and 24](https://arxiv.org/abs/2609.38806). The authors state the comparison is "not compute-normalized" (Appendix H).
- Pencil puzzles, GPT-5.2 direct ask at none / low / medium / high / xhigh: 0.33 / 2.3 / 9.3 / 20.7 / 27.0% — [Pencil Puzzle Bench Table 5](https://arxiv.org/abs/2603.02119)
- At xhigh 132 of 300 requests returned no response (44.0%), all after 1 to 4 hours; at high 3 of 300 — [Pencil Puzzle Bench Table 6](https://arxiv.org/abs/2603.02119). Derived: among responses that returned, xhigh is correct on 81 of 168 (48.2%) and high on 62 of 297 (20.9%).
- Claude Opus 4.6 direct ask: 0.3% without extended thinking, 27.3% with it. In the agentic setting on a 30-puzzle subset its default effort (30.0%) beat maximum effort (23.3%) — [Pencil Puzzle Bench](https://arxiv.org/abs/2603.02119)
- BeyondBench Easy suite: GPT-5 and o3 hold 97% at every budget; GPT-5-nano goes from 52% (minimal) to 96% (high); Gemini-2.5-pro 90% to 88% — [BeyondBench Appendix O.5](https://arxiv.org/abs/2509.24210)
- Output caps: "GPT-5, GPT-5 mini, and o4 mini tend to exceed the 32,768 token budget more often when choosing the 'high' reasoning level", so the authors ran them at medium — [HardcoreLogic Appendix C.1](https://arxiv.org/abs/2510.12563)
- Mean output tokens on NLCO's largest tier: Gemini-3-Flash 27,700; o4-mini 23,426; Claude-Sonnet-4.5 20,590; DeepSeek-V3.2 (reasoning) 19,403; GPT-5.1 16,646. 12.6% of failures are instances left unsolved under the token limit — [NLCO Table 2 and section 4.4](https://arxiv.org/abs/2602.02188)
- Cap censoring is under-reported by stop flags: for Nemotron 3 Ultra at a 16,384-token cap, 45 of 171 rows (26.3%) reached at least 95% of the cap while the interface's length flag marked none; all 28 non-abstaining random-UNSAT rows hit the cap, with accuracy .036 — [Solver-Hard Is Not Model-Hard](https://arxiv.org/abs/2607.17047)
- DeepSeek-R1 on EHOP, with its token limit already raised tenfold: 93% of 100 reviewed non-optimal zero-shot traces "reach the token limit before settling on a solution" — [EHOP section 5.6 and appendix](https://arxiv.org/abs/2502.13776)
- GPT-5 on 50-variable 3-SAT pairs completed about 20% of runs because of timeouts — [Satisfiability Solving with LLMs](https://arxiv.org/abs/2605.28602)
- Hidden reasoning tokens grow with solver conflicts up to a point: o1-preview spends about 400 hidden tokens per Z3 conflict below 20 conflicts and plateaus above 30 — [ZebraLogic section 6.1](https://arxiv.org/abs/2502.01100)
- Sampling without a reliable selector does not substitute for reasoning: GPT-4o majority vote over 128 samples scores 37.6% against 31.7% greedy, while an oracle picking the best of 128 would score 69.1% — [ZebraLogic Table 2](https://arxiv.org/abs/2502.01100)

#### Inferences

- A difficulty ladder calibrated at one effort setting is not calibrated at another. On the same puzzles o3-mini's X-Large accuracy ranges from 23 to 75.5 across effort levels, wider than the gap between any two adjacent size tiers at fixed effort.
- With a 32,000-token output limit, harder covering items will convert some reasoning failures into truncations for models run at high effort. Reporting needs stop reason, reasoning-token count and a near-cap rule (for example at least 95% of the cap), not only the interface's length flag.
- Because effort has no measurable effect below 10^3 to 10^6 candidates, comparing effort settings on the current items would show little; the comparison becomes informative only once items sit where low-effort accuracy has fallen.

#### Gaps

- BeyondBench's hard-suite budget curves are figures only; the "+24-44% for weak models, o3 at most 4%" statement could not be tied to a table.
- No source gives accuracy against an explicit thinking-token budget (as opposed to a named effort level) for a constraint-satisfaction family on a 2026 frontier model.
- No source measures effort scaling on set cover, knapsack or another selection problem.

### Q4. How benchmarks obtain uniquely solvable instances, and whether uniqueness makes instances harder

#### Takeaway

Generated benchmarks get uniqueness by starting from a full clue set and deleting clues while a solver confirms the solution stays unique; curated ones take human-authored puzzles and verify uniqueness with a solver. None of the benchmarks read tests whether unique instances are harder than multi-solution ones of the same size. The only direct evidence is from satisfiability: more solutions meant higher accuracy for GPT-4 Turbo (2024), and no effect for DeepSeek-R1 (2025).

#### Cited Findings

- ZebraLogic: sample a solution, generate all clues consistent with it, then repeatedly remove a sampled clue if a SAT check confirms the solution remains unique; sampling is weighted toward removing simpler clue types. Resulting puzzles have a mean of 10.4 clues — [ZebraLogic section 2.3, Algorithm 1](https://arxiv.org/abs/2502.01100)
- ZebraLogic-Hard: adapts the Enigmata generator with "higher Z3 conflict targets"; uniqueness verified with Z3; multi-solution or over-budget instances are rejected. The mechanism for reaching a conflict target is not described beyond that phrase — [Blackboard Intelligence, benchmark construction](https://arxiv.org/abs/2609.38806)
- Pencil Puzzle Bench: 62,231 human-authored puzzles with unique solutions verified by a SAT-based solver; no generation — [Pencil Puzzle Bench](https://arxiv.org/abs/2603.02119)
- Sudoku-Bench: human-authored variants with unique solutions — [Sudoku-Bench](https://arxiv.org/abs/2505.16135)
- BeyondBench: solutions are unique or fully enumerated with CSP solvers — [BeyondBench](https://arxiv.org/abs/2509.24210)
- HardcoreLogic: the search-space transformation removes "as many digits as possible while ensuring a unique solution"; in one rule variant "more clues are added to ensure unique solutions", which reduced solver decisions but not model difficulty — [HardcoreLogic section 2.2 and 2.3](https://arxiv.org/abs/2510.12563)
- NPPC takes the opposite route: instances "are guaranteed to have at least one solution and not necessarily to have a unique solution", so answers are checked as certificates, not matched to one reference — [NPPC](https://arxiv.org/abs/2504.11239)
- Enigmata states uniqueness as a puzzle rule for some tasks and sets tiers empirically from GPT-4o pass rates; it has no analysis of uniqueness against difficulty — [Enigmata Appendix E](https://arxiv.org/abs/2505.19914)
- Solution count and accuracy, measured: for GPT-4 Turbo on random 3-SAT with at most 10 variables, "formulas with more satisfying assignments tend to be easier" in both the easy and hard regions (figure only) — [Hazra et al. 2024](https://arxiv.org/abs/2408.07215)
- For DeepSeek R1 on the same data, accuracy is "consistent ... regardless of satisfiability ratio" (figure only) — [Hazra et al. 2025](https://arxiv.org/abs/2504.03930)
- At fixed clause count, the parameter that sets the number of models of a 2-CNF formula has a significant effect on open reasoning models (Friedman p = 2.754e-5) — [Es-sebbani et al., section 5.1 and Table 6](https://arxiv.org/abs/2602.12665)
- Authors' interpretation, not a controlled result: MathConstraint's harder backend "often constrain[s] a unique numeric object" (29.0% against 61.1%) — [MathConstraint](https://arxiv.org/abs/2605.08498)

#### Inferences

- Clue-removal to a minimal unique set and "delete until no clue can be removed" push instances toward the hard end of their size class, because every remaining clue is needed. The covering analogue is to tighten thresholds or prices until the optimum is unique and no constraint is slack, then check the gate statistics, instead of sampling instances and discarding those with ties.
- A unique optimum does not by itself imply a hard instance: the HardcoreLogic Minesweeper case shows that adding information to force uniqueness can shrink the search. A uniqueness filter should be paired with a check that the second-best feasible set is close in cost, or the filter will select instances with a dominant answer.
- For 2025-and-later reasoning models there is no evidence that fewer solutions means lower accuracy in a decision or witness task. For an optimisation item the relevant count is near-optimal feasible sets, which no source measures.

#### Gaps

- No benchmark read compares unique-solution and multi-solution instances at matched size for a frontier reasoning model.
- No source studies how the number of optimal or near-optimal solutions affects exact-optimality accuracy in an optimisation task.
- Enigmata's numeric generator parameters per tier are in its code repository, which was not checked.

## 4. Conflicts between sources

- Pencil Puzzle Bench contradicts itself on the xhigh request-failure rate: 35% in prose, 44.0% in Table 6 and in the figure labels. The table is used here.
- BeyondBench reports o3 at 90.00 on Sudoku averaged across variants (Table 24) and GPT-5 at 12.3 on 9x9 Sudoku without tools (Table 43); the tables use different suites and tool settings and the paper does not reconcile them.
- Solver conflicts track accuracy in ZebraLogic, Binario and rostering (ZebraLogic, HardcoreLogic, Blackboard Intelligence) and fail to in Tseitin formulas, Kakurasu and one Minesweeper variant (Solver-Hard Is Not Model-Hard, HardcoreLogic). The studies differ in model tier (frontier against open mid-size), answer format (full solution against verdict) and family, so they are not strictly in contradiction; the supported reading is that the relation is family-specific.
- Solution multiplicity helps GPT-4 Turbo (Hazra et al. 2024) and does not affect DeepSeek R1 (Hazra et al. 2025) on the same data.
- Reasoning Gym's "hard" configuration is not harder for some tasks: mini-sudoku has fewer blanks in the hard configuration (6-10 against 8-12), and sudoku uses 30-50 blanks in both, yet the first-column score moves from 96.1 to 81.9 between the two samples of 50, which indicates the size of sampling noise at that sample size.
