# Long step-by-step computation in text, token limits and long tables: second pass on primary sources

Research date: 2026-12-14. Scope: text-only evaluation without tools or code execution, unless a line says otherwise.

How to read this file:

- Every number comes from a paper's full text, a table, or a figure that was opened and looked at. No search summary or abstract is used as a source.
- "Plot reading" means the paper gives the value only as a point on a chart and it was read by eye from an enlarged crop. Treat these as accurate to about 2 to 5 points (or about 10% for token counts).
- "Measured" is what the source reports. "Authors' interpretation" is what the source's authors conclude from it. "Inference" is mine.
- "Reader" in the source table says who read the source: "main" is the author of these notes, "delegated A/B1/B2/C" is one of four delegated readers working to the same rule (full text, exact numbers with locators). Key numbers from delegated readers were spot-checked against the downloaded paper text.
- "Derived" marks arithmetic done on a source's reported numbers; the source does not print the derived value.
- A scanning hook flagged "invisible unicode" in the converted text of some PDFs. These were judged to be artefacts of the PDF-to-text conversion. Text inside downloaded files was treated as data throughout and no instruction in it was acted on.

## 1. Sources and how much of each was read

| # | Source | Version read | How much was read | Reader |
|---|---|---|---|---|
| 1 | Shojaee et al., "The Illusion of Thinking" — [arXiv 2506.06941](https://arxiv.org/abs/2506.06941v3) | v3, 20 Nov 2025 (the first pass cited v1) | Full text and appendix; Figures 5, 6, 18 opened and enlarged | main |
| 2 | Lawsen, "The Illusion of the Illusion of Thinking" — [arXiv 2506.09250](https://arxiv.org/abs/2506.09250v2) | v2, 16 Jun 2025 | Full text and appendix | main |
| 3 | Dellibarda Varela et al., "Rethinking the Illusion of Thinking" — [arXiv 2507.01231](https://arxiv.org/abs/2507.01231v1) | v1, 1 Jul 2025 | Full text; Figures 2 to 4 opened and enlarged | main |
| 4 | Valmeekam, Stechly, Kambhampati, "LLMs Still Can't Plan; Can LRMs?" — [arXiv 2409.13373](https://arxiv.org/abs/2409.13373v1) | v1, 20 Sep 2024 | Body, all tables, Figures 1 to 3; the prompt appendix only in part | main |
| 5 | Valmeekam et al., "Planning in Strawberry Fields" (extended version of 4) — [arXiv 2410.02162](https://arxiv.org/abs/2410.02162v1) | v1, 3 Oct 2024 | Body and appendices A to F; prompt appendices G to Q not read | main |
| 6 | Journal version of 5 (TMLR), named in the PlanBench repository | — | Not retrievable: the journal site returned a browser-verification page to both a PDF download and a page fetch. Nothing is recorded from it | main |
| 7 | PlanBench repository README and leaderboard — [github.com/karthikv792/LLMs-Planning](https://github.com/karthikv792/LLMs-Planning) | fetched 14 Dec 2026 | Full README | main |
| 8 | Wang et al., "On the Planning Abilities of OpenAI's o1 Models" — [arXiv 2409.19924](https://arxiv.org/abs/2409.19924v4) | v4, 14 Oct 2024 | Body through the results and generalisation sections; closing summary and references not read | main |
| 9 | Corrêa, Pereira, Seipp, "Frontier Large Language Models Rival State-of-the-Art Planners" — [arXiv 2511.09378](https://arxiv.org/abs/2511.09378v2) | v2, 15 May 2026 | Full text and appendix; Figure 3 opened | main |
| 10 | Estermann and Wattenhofer, "Reasoning Effort and Problem Complexity" — [arXiv 2503.15113](https://arxiv.org/abs/2503.15113v1) | v1, 19 Mar 2025 | Full text and appendix; all figures opened | main |
| 11 | Tomlinson, Schnabel et al., "BAPO Bounds on Chain-of-Thought Token Complexity" — [arXiv 2602.02909](https://arxiv.org/abs/2602.02909v2) | v2, 27 May 2026 | Experiments (Section 6) and Appendix E.1 to E.2 only; Figure 2 opened; theory and proofs not read | main |
| 12 | Goebel and Zips, "Can LLM-Reasoning Models Replace Classical Planning?" — [arXiv 2507.23589](https://arxiv.org/abs/2507.23589v1) | v1, 31 Jul 2025 | Body through Section 4.2; later sections not read | main |
| 13 | Khan et al., commentary on the Hanoi debate — [arXiv 2506.18957](https://arxiv.org/abs/2506.18957) | v1 | Skimmed only. It uses models with a code tool, which is outside the frame. Nothing is recorded from it | main |
| 14 | Kazemi et al., "BIG-Bench Extra Hard" — [arXiv 2502.19187](https://arxiv.org/abs/2502.19187) | version dated 7 May 2025 | Passages only: model list, the paragraph under Table 2, footnote 4, and the object-switching task description in the appendix | main |
| 15 | "Enigmata" — [arXiv 2505.19914](https://arxiv.org/abs/2505.19914) | v-latest on 14 Dec 2026 | Passages only: evaluation setup paragraph and Table 3 | main |
| 16 | Chollet et al., "ARC-AGI-2" — [arXiv 2505.11831](https://arxiv.org/abs/2505.11831) | v-latest on 14 Dec 2026 | Passages only: Section 6 (state of the art, Table 1) and the leaderboard paragraph | main |
| 17 | ARC Prize "Official Testing Policy" — [arcprize.org/policy](https://arcprize.org/policy) | page as of 14 Dec 2026 | Full page | main |
| 18 | ARC-AGI benchmarking repository, model configuration file — [github.com/arcprize/arc-agi-benchmarking](https://github.com/arcprize/arc-agi-benchmarking) | `models.yml` as of 14 Dec 2026 (1,824 lines) | Token-limit fields tallied by script; two blocks read by eye | main |
| 19 | ARC Prize leaderboard data file — [arcprize.org/media/data/evaluations.json](https://arcprize.org/media/data/evaluations.json) | as of 14 Dec 2026 (1,421 rows) | Parsed by script; the ARC-AGI-2 Semi-Private rows grouped by model family were read | main |
| 20 | White et al., "LiveBench" — [arXiv 2406.19314](https://arxiv.org/abs/2406.19314) and [repository](https://github.com/LiveBench/LiveBench) | paper v-latest; repository `v1/` tree as of 14 Dec 2026 | Paper: setup passages only. Repository: the `--max-tokens` argument and token fields of the Anthropic, OpenAI and Google model configuration files, tallied by script | main |
| 21 | Panda et al., "When LLMs Stop Following Steps" — [arXiv 2605.00817](https://arxiv.org/abs/2605.00817v5) | v5, 26 Nov 2026 | Full text and appendices A to J; Figures 2 to 7 opened | delegated A |
| 22 | Sun et al., "L0-Reasoning Bench" — [arXiv 2503.22832](https://arxiv.org/abs/2503.22832v2) | v2, 10 Apr 2025 | Full text and appendices A to I | delegated A |
| 23 | Han et al., "DuET" — [arXiv 2604.11514](https://arxiv.org/abs/2604.11514v1) | v1, 13 Apr 2026 | Full text and appendices A to N; Figure 6 opened | delegated A |
| 24 | Patil et al., "Beyond Accuracy: Diagnosing Algebraic Reasoning Failures" — [arXiv 2604.06799](https://arxiv.org/abs/2604.06799v1) | v1, 8 Apr 2026 | Full text and appendices A to B; result figures opened | delegated A |
| 25 | Markeeva et al., "CLRS-Text" — [arXiv 2406.04229](https://arxiv.org/abs/2406.04229v1) | v1, 6 Jun 2024 | Full text and appendices A to C; Figures 2 and 6 opened | delegated A |
| 26 | Hou et al., "A Quantitative Study of Sustained Focus in Large Language Models" — [arXiv 2511.00763](https://arxiv.org/abs/2511.00763v3) | v3, 30 Sep 2026 (the first pass cited v2) | Full text and appendices A to D | delegated A |

| 27 | Jiang et al., "NLCO" — [arXiv 2602.02188](https://arxiv.org/abs/2602.02188v2) | v2, 9 Apr 2026 | Main text Sections 1 to 5; Appendix E (configurations) and F (additional results); Tables 2, 5, 9, 12; Figures 3 and 4 opened. Other appendices skimmed | delegated B2 |
| 28 | Tso et al., "ConstraintBench" — [arXiv 2602.22465](https://arxiv.org/abs/2602.22465v2) | v2, 27 Feb 2026 | Full text and all appendices | delegated B2 |
| 29 | Duchnowski, Pavlick, Koller, "A Knapsack by Any Other Name" (EHOP) — [arXiv 2502.13776](https://arxiv.org/abs/2502.13776v2) | v2, 18 Oct 2025 | Main text; Appendix A and E to K; Table 14. Appendices B to D (examples, prompts) skimmed | delegated B2 |
| 30 | Yang et al., "NPPC" — [arXiv 2504.11239](https://arxiv.org/abs/2504.11239v2) | v2, 8 Feb 2026 | Sections 4.2 to 7; Appendices A.7, C.2 to C.3, F, M; Table 10; token figures 9 and 27 to 34 opened. Sections 1 to 4.1 and other appendices skimmed | delegated B2 |
| 31 | Lin et al., "ZebraLogic" — [arXiv 2502.01100](https://arxiv.org/abs/2502.01100v2) | v2, 15 Jul 2025 | Sections 1 to 6.1 and all appendices; Figures 4 and 5 opened. Sections 6.2 to 8 partly read | delegated B2 |
| 32 | Verma, "Solver-Hard Is Not Model-Hard" — [arXiv 2607.17047](https://arxiv.org/abs/2607.17047v1) | v1, 19 Jul 2026 | Full text and all appendices | delegated B2 |
| 33 | Zhang, Chen, Chen, "Satisfiability Solving with LLMs" — [arXiv 2605.28602](https://arxiv.org/abs/2605.28602v1) | v1, 27 May 2026 | Sections 3.2 to 5.6, 9, 11 to 12. Sections 1 to 2 and 6 to 8 skimmed | delegated B2 |
| 34 | Pati et al., "MathConstraint" — [arXiv 2605.08498](https://arxiv.org/abs/2605.08498v1) | v1, 8 May 2026 | Sections 1 and 3 to 5; Appendices A to F including Tables 5 to 8 and 10 to 23. Related work, per-type tables and problem catalogue skimmed | delegated B2 |
| 35 | Waugh, "Pencil Puzzle Bench" — [arXiv 2603.02119](https://arxiv.org/abs/2603.02119v1) | v1, 2 Mar 2026 | Full text and Appendices A to E. The reader also tabulated the paper's published run index (17,032 run records); numbers from that tabulation are marked "run index" and are not in the paper | delegated B1 |
| 36 | Srivastava et al., "Do LLMs Overthink Basic Math Reasoning?" — [arXiv 2507.04023](https://arxiv.org/abs/2507.04023v3) | v3, 23 Apr 2026 | Full text and Appendices A to U | delegated B1 |
| 37 | Srivastava et al., "BeyondBench" (ICLR 2026) — [arXiv 2509.24210](https://arxiv.org/abs/2509.24210v2) | v2, 4 Mar 2026 | Full text, 136 pages; reference list not read. The definitional and prompt appendices were read by a second-level reader and every number used from them was re-checked by reader B1 | delegated B1 |
| 38 | Rodríguez Salgado, "From Pixels to BFS" — [arXiv 2603.26839](https://arxiv.org/abs/2603.26839v2) | v2, 12 May 2026 | Full text and appendix. Main input is an image of a maze; a text-grid variant exists | delegated B1 |
| 39 | Hazra et al., "Have Large Language Models Learned to Reason? A Characterization via 3-SAT Phase Transition" — [arXiv 2504.03930](https://arxiv.org/abs/2504.03930v1) | v1, 4 Apr 2025 | Full text and Appendices A to D | delegated B1 |
| 40 | Su et al., "Broken Chains: The Cost of Incomplete Reasoning in LLMs" — [arXiv 2602.14444](https://arxiv.org/abs/2602.14444v1) | v1, 16 Feb 2026 | Full text and appendix (6 pages). Mathematics, not search | delegated B1 |
| 41 | Wang et al., "NeedleInATable" (NeurIPS 2025) — [arXiv 2504.06560](https://arxiv.org/abs/2504.06560v4) | v4, 28 Oct 2025 | Full text and appendix | delegated C |
| 42 | Xing et al., "MMTU" (NeurIPS 2025) — [arXiv 2506.05587](https://arxiv.org/abs/2506.05587v4) | v4, 9 Mar 2026 | Full text and appendix; Figures 6, 7, 8, 11 opened | delegated C |
| 43 | Wolff and Hulsebos, "How well do LLMs reason over tabular data, really?" — [arXiv 2505.07453](https://arxiv.org/abs/2505.07453v3) | v3, 4 Nov 2025 | Full text and appendix | delegated C |
| 44 | Sui et al., "Table Meets LLM" (WSDM 2024) — [arXiv 2305.13062](https://arxiv.org/abs/2305.13062v5) | v5, 17 Jul 2024 | Body and appendix Tables 8 to 9 | delegated C |
| 45 | Singha et al., "Tabular Representation, Noisy Operators, and Impacts on Table Structure Understanding Tasks in LLMs" — [arXiv 2310.10358](https://arxiv.org/abs/2310.10358v1) | v1, 16 Oct 2023 | Full text | delegated C |
| 46 | Kim, Kang, Jung, "LTEM" — [arXiv 2610.29188](https://arxiv.org/abs/2610.29188v2) | v2, 24 Oct 2026 | Body and Appendices A, B, E to J. Appendix D and most of C not read | delegated C |
| 47 | Gu et al., "RADAR" (NeurIPS 2025) — [arXiv 2506.08249](https://arxiv.org/abs/2506.08249) | v-latest on 14 Dec 2026 | Body; Appendix A task table, C.1 prompts, E results. About 35 pages of case-study appendices not read | delegated C |
| 48 | Li et al., "LongTableBench" (Findings of EMNLP 2025) — [ACL Anthology](https://aclanthology.org/2025.findings-emnlp.638) | published version | Body only. Appendices with the full per-format tables not read | delegated C |

Downloaded but not read, so nothing is recorded from them: arXiv 2512.19585, 2605.16938, 2603.15617, 2507.07313, 2608.03420, 2601.03969, 2611.10844 (candidate effort and budget studies); 2312.16702, 2411.10541, 2408.09174, 2411.19504, 2509.22983 (candidate table studies).

Sources named in the brief that could not be covered: later replications of the Illusion of Thinking with 2026 frontier models (none found in three searches), and 2025 to 2026 updates of PlanBench beyond the repository leaderboard (none found).

## 2. Corrections to the first pass

Each line is a numeric or factual claim in one of the two first-pass notes that comes from a source in the table above. Status is CONFIRMED (with where it is in the source), CORRECTED (with the right figure and where it is), or UNVERIFIABLE.

### 2.1 Claims in `llm_hardness_evidence.md`

**The Illusion of Thinking (source 1).** The first pass cited v1. The current version is v3 (20 Nov 2025), which changed the experiments: Tower of Hanoi sizes above N=12 were removed, River Crossing analysis was restricted to N below 6, and a temperature-0 ablation and a QwQ-32B comparison were added (Appendix A.1).

| First-pass claim | Status | Detail and locator |
|---|---|---|
| "64k token budget; 25 samples per instance" | CONFIRMED | Section 4.1 and Appendix A.3: maximum generation budget 64,000 tokens, 25 samples per size, temperature 1.0 |
| "Tower of Hanoi ... near zero for N>=8" | CORRECTED (small) | At N=8 accuracy is low but not zero: Claude 3.7 Sonnet thinking about 10%, DeepSeek-R1 18.2% (stated in Appendix A.1), o3-mini high about 4% (Figures 5 and 6, plot readings). It is zero from N=9 (DeepSeek-R1, o3-mini) or N=10 (Claude) |
| "Claude 3.7 Sonnet thinking is near-perfect at N=5 (31 moves)" | CONFIRMED | Text of Section 4.4; Figure 6 shows about 93% (plot reading) |
| "its first error at N=10 often comes around move 100" | CONFIRMED | Section 4.4 and Appendix A.1 |
| "On River Crossing the same model fails at N=3 (11-move solution) with valid moves ending by about move 4" | CONFIRMED, with a limit | True for Claude 3.7 Sonnet thinking (Section 4.4) and DeepSeek-R1. Not true for o3-mini high, which is at about 79% at N=3, 82% at N=4 and 32% at N=5 (Figure 5, plot readings) |
| "models exceed 50% accuracy on instances needing about 10^2 moves yet fail River Crossing instances needing about 10^1 moves" | CONFIRMED | Appendix A.4.2 |
| "Supplying the recursive algorithm in the prompt did not meaningfully move the collapse point" | CONFIRMED | Section 4.4, Figure 8 (Hanoi and Checker Jumping) |
| "token use grows with complexity and then drops near the collapse point although the 64k limit is far from reached, most strongly for o3-mini" | CONFIRMED, with one exception | Section 4.2.2 and Figure 18. Exception: on River Crossing o3-mini high's tokens rise at the largest size (about 40,000 at N=5, plot reading) instead of falling |
| "Three regimes" | CONFIRMED | Section 4.2.1 |

**Lawsen rebuttal (source 2).**

| First-pass claim | Status | Detail and locator |
|---|---|---|
| "the Hanoi collapse coincides with output-token limits" | CONFIRMED as the paper's argument | Sections 2 and 4. The paper has no accuracy measurements of its own on this |
| "models state in their output that they are stopping to avoid excessive length" | CONFIRMED, but second-hand | Section 2 quotes a replication posted on social media by a third party. It is not the paper's own data |
| "the collapse before N=9 occurs before the theoretical context limit" | CONFIRMED | Section 4: at about 10 tokens per move the 64,000 limit corresponds to N of 12 to 13, and the paper itself says the collapse comes well before that |
| "unsolvable River Crossing instances (N>=6 with capacity 3) were scored as failures" | CONFIRMED | Section 3 |
| "asked for a program instead of a move list, the same models handled 15 disks" | CONFIRMED, weak | Section 5. No numbers are reported ("very high accuracy", "under 5,000 tokens"), and a footnote says there were not enough trials for a powered sample. The test asks for code, which is outside the no-code frame |

**Rethinking the Illusion of Thinking (source 3).** One model only (Gemini 2.5 Pro), 10 trials per configuration, no token cap stated.

| First-pass claim | Status | Detail and locator |
|---|---|---|
| "once unsolvable River Crossing configurations are excluded, the model reliably solves very large instances (N=100 pairs, boat capacity 4, up to 200 moves)" | CORRECTED | Success is 9 of 10 trials at N=100, 8 of 10 at N=50 and N=20, 7 of 10 at N=10, 10 of 10 at N=5 with capacity 4 (Figure 3). "Reliably" overstates 70 to 90% on 10 trials |
| "The hardest cases are small ones, N=4 and especially N=5 with capacity 3, which use the most tokens" | CONFIRMED | Figure 3: N=4, capacity 3 is 20%; N=5, capacity 3 is 0%; N=3, capacity 2 is 50%. Mean tokens peak at about 30,000 at N=5, capacity 3 (plot reading) |
| "with stepwise prompting Hanoi still fails consistently around N=8" | CONFIRMED | Figure 2: stepwise success 20% at N=8, 0% at N=9 and N=10 |
| "The authors conclude difficulty is not driven by size or output length but by structure" | CORRECTED (wording) | The paper's statement on Hanoi is that failure is "not purely result of output constraints, but also partly a result of cognition limitations" (abstract and Section V). The structure argument is made for River Crossing only |
| "Gemini 2.5 Pro on stepwise Hanoi shows per-request tokens rising while it still succeeds and dropping once it fails (around N=8)" | CONFIRMED | Figure 4 (plot reading): per-request tokens of about 3,000 to 4,500, falling once the model fails |

**PlanBench with o1 (sources 4, 5, 7).**

| First-pass claim | Status | Detail and locator |
|---|---|---|
| "97.8% on standard Blocksworld" | CONFIRMED | 2409.13373 Table 2: o1-preview zero-shot 587/600 |
| "a secondary write-up reports 23.63% on problems needing 20-40 steps" | CONFIRMED in the primary | 2409.13373 Section 3 and Figure 3: 110 instances, 6 to 20 blocks, optimal plans of 20 to 40 steps |
| "Mystery Blocksworld is reported as 41.6% in one reading of the paper and 52.8% (37.3% randomised) in secondary coverage; the exact figure is unsettled" | SETTLED: both figures are correct | 2409.13373 Table 2 and 2410.02162 Table 2: o1-preview Mystery Blocksworld one-shot 247/600 = 41.6%; zero-shot 317/600 = 52.8%; Randomized Mystery zero-shot 224/600 = 37.3%. They are different prompting conditions, not conflicting readings |
| "performance degrades quickly with length" | CONFIRMED | 2409.13373 Figure 1 caption and Section 3 |

**Other sources read by the main reader.**

| First-pass claim | Status | Detail and locator |
|---|---|---|
| o1 planning study: "strong feasibility on Blocksworld but weaker optimality and generalisation" (2409.19924) | CONFIRMED, weak | Table 1: each domain has 10 problems. o1-preview solves 10 of 10 Blocksworld; Grippers 90% success with 70% optimal; Tyreworld falls from 100% to 20% when symbols are randomised |

**Procedural execution papers (sources 21 to 26, delegated reader A; spot-checked).**

| First-pass claim | Status | Detail and locator |
|---|---|---|
| 2605.00817: "15 models"; "63% on 5-step procedures to 20% on 95-step procedures" | CONFIRMED | Table 1; abstract and Section 1 |
| 2605.00817: "errors at high step counts are attributed mainly to incomplete execution of the procedure, not wrong arithmetic" | CORRECTED | Section 5.3.4: "Arithmetic slips are the most common first error". What rises with length is the share of incorrect answers with no parseable answer (28.8% at 5 steps to 43.1% at 95) and the share of first errors that are state-tracking errors (22.5% to 36.3%). No commercial frontier model was tested |
| L0-Bench: "all models degrade as trace steps increase" | CONFIRMED, with a limit | Tables 7 and 8. The best models degrade little: Claude 3.7 Sonnet thinking 98.6% on 13-step traces to 87.8% on 246-step traces |
| L0-Bench: "trace accuracy falls from about 75% on short traces to about 1.5% on extra-long ones (about 3.1K tokens)" | CORRECTED | These are 75.3 and 1.5 in the 64-shot column of Table 2 for Llama-3.1-70B-Instruct only. The 64-shot extra-long prompt is 208K input tokens, beyond that model's 128K context. It is a context-overflow artefact, not a trace-length result. 3.1K is the target trace length. The same model with 4 demonstrations goes from 58.2% to 34.6% |
| DuET: "LLM pseudocode execution stays effective for traces up to roughly 100 steps" | CONFIRMED as the authors' sentence; overstated | Section 6.3 and Figure 6 (plot readings): about 81.5% at about 82 steps, 72% at 103, 65.5% at 165. One non-reasoning model (GPT-4-Turbo), 76 problems, 10-sample voting |
| 2604.06799: "most models failing by about seven dependent steps and none retaining accuracy at twelve" | CORRECTED | The sentence is in Section 4.2, but the paper's own Figures 3 and A3 show Qwen3 235B at 25% at level 12 and 50% at level 10. Cells hold about 4 items, a "level" is several operations (level 4 is 10 operations), and no reasoning model was tested |
| Hou et al.: "a sharp double-exponential drop beyond a characteristic length scale" | CORRECTED for v3 | Section 3.1 and Table 2: independent per-step errors are rejected on all 19 curves, but the data "do not discriminate between crossover forms"; a stretched exponential fits best on 14 of 19 curves |
| Hou et al.: models gpt-5, gemini-2.5-pro, gemini-2.5-flash, grok-4, claude-4-sonnet, tools disabled | CONFIRMED | Section 2. gpt-5 was run on one task only |
| Hou et al.: "a divide-and-conquer prompt extends the cliff length" | CONFIRMED on one task | Section 4, Pauli-string task only: Gemini 2.5 Pro 50% length about 80 to 136 to 155 for 1, 2, 3 levels of splitting |

**Optimisation and satisfaction benchmarks (sources 27 to 34, delegated reader B2; spot-checked).**

| First-pass claim | Status | Detail and locator |
|---|---|---|
| NLCO accuracy and feasibility by tier (for example Gemini-3-Flash 91.6 to 60.9, feasibility 98.8 to 95.4; best Set-M 76.8%); tier sizes (knapsack 5-10 / 11-20 / 21-30 items; set covering 8-12 / 13-18 / 19-25 elements) | CONFIRMED | Table 2; Table 5 |
| NLCO output tokens: Gemini-3-Flash about 17,000 (Set-S) and 27,700 (Set-L); DeepSeek-V3.2 about 9,000 to 19,400; Qwen3-14B 2,500 to 3,300 | CONFIRMED | Table 2: 16,993 / 24,325 / 27,700; 9,262 / 15,484 / 19,403; 2,492 / 3,053 / 3,328 |
| NLCO: "instances unsolved because the token budget ran out account for 12.6% of failures" | CONFIRMED, with the denominator | Section 4.3 and Figure 3. The denominator is infeasible outputs pooled over all 16 model configurations and tiers. That is about 2.4% of all runs (derived from the per-model infeasible counts in Figure 6). How "unsolved under the token limit" was detected is not stated |
| NLCO token limit (the first pass gave none) | CORRECTED | Appendix E: there is no single limit. Each model got its API maximum: 8,192 (DeepSeek-V3.2 standard, Llama-4-Maverick), 16,384 (Qwen3-14B, Qwen3-235B), 30K (Grok-4.1-Fast), 64K with a 60k thinking budget (Claude-Sonnet-4.5), 65,536 (Ministral, Nemotron, MiMo), and unset for DeepSeek-V3.2 reasoning, o4-mini, GPT-5.1 and Gemini-3-Flash |
| ZebraLogic accuracy by search-space tier (o1 97.2 / 92.1 / 78.0 / 42.5 and the other rows) | CONFIRMED | Table 1 |
| ZebraLogic: o1-preview about 400 hidden reasoning tokens per Z3 conflict below 20 conflicts, plateau beyond 30; o1 models average about 5,000 hidden tokens | CONFIRMED | Section 6.1, Figure 4; means 5,144.6 (o1-mini) and 5,346.3 (o1-preview) |
| MathConstraint medians (17.5 variables, 16.5 constraints, log10 search space 8.68 on Easy; 46, 154 and 18.7 on the hard split) and no-tools accuracies (gpt-5.5 87.6 to 66.9 and the other rows read) | CONFIRMED | Table 5; Tables 2 and 3 |
| MathConstraint token cap and truncation (the first pass recorded none) | CORRECTED | Appendix E: max_tokens 16,384 for every model. Table 22 has a "Length" failure bucket: 607 of 3,948 no-tools runs (15.4%, derived), from 0 of 329 (GPT-OSS-120B) to 163 of 329 (Kimi-K2.6); GPT-5.5 55 of 329, Claude-Opus-4.7 128 of 329. The bucket is not defined or discussed in the paper's prose |
| 3-SAT study: GPT-5 pair accuracy 0.79 at N=25 and 0.35 at N=50, where only about 20% of runs completed | CONFIRMED | Figure 3 caption. The stated cause is timeouts. No timeout value and no token cap are given, and the N=50 point was left out of the plot |
| Solver-Hard: a reasoning model hit a 16,384-token cap on all 28 non-abstained random-UNSAT rows, scoring .036; 26.3% of rows censored; the API's length flag marked none | CONFIRMED | Section 7 and Appendix C. 26.3% is 45 of 171 rows with a token count; the rule is finish reason "length" or tokens at 95% of the cap or more |
| NPPC: token use of Claude-3.7-Sonnet and DeepSeek-R1 "first increases and then decreases" | CONFIRMED as the authors' sentence, with limits | Abstract and Section 5.2. These are completion tokens, and the paper classes Claude-3.7-Sonnet as non-reasoning. It is not universal: DeepSeek-R1 plateaus on Bin Packing and o3-mini plateaus on 3SAT (plot readings, Figures 9 and 34) |
| NPPC: "failed attempts usually use more tokens than successes" | CORRECTED | The sentence is about the two offline models (QwQ-32B, DeepSeek-R1-32B). For API models the figures do not show it uniformly: o1-mini's failures on 3SAT at levels 6 to 10 sit near 0 to 2,000 tokens, below its successes (plot reading) |
| NPPC: DeepSeek-R1 about 10,000 to 20,000 tokens on successful 3-SAT solutions; o-series outliers above 40,000 | CONFIRMED as text | Section 5.2. The outliers above 40,000 are on other problems (for example Vertex Cover, Figure 28), not in the 3SAT panels |
| NPPC: QwQ-32B with a 7,500-token cap often hit the limit | CONFIRMED, with the share | Section 5.3 and Appendix M: the limit is reached in 64.53% of cases. Raising it to 32,768 "did not significantly improve overall reasoning success rates" (no numbers) |
| NPPC and ZebraLogic maximum-token settings for API models | UNVERIFIABLE | Not stated in either paper. NPPC lists max_tokens 7,500 for offline models only (Table 9) |

**Effort and budget papers (sources 35 to 37, delegated reader B1; spot-checked).**

| First-pass claim | Status | Detail and locator |
|---|---|---|
| Pencil Puzzle Bench: 51 models; 300 puzzles, median 54 moves, median area 100; move count adjusted R² 0.092, compression ratio 0.385, with area 0.415 | CONFIRMED | Section 4.3; Table 1; Section 6.1 |
| Pencil Puzzle Bench: GPT-5.2 without tools none 0.33%, low 2.3%, medium 9.3%, high 20.7%, xhigh 27.0%; Opus 4.6 0.3% default against 27.3% with thinking; Gemini 3.1 Pro 20.0% | CONFIRMED | Tables 5 and 6. Opus "default" is effort high without extended thinking |
| "about 35% of GPT-5.2 xhigh single-shot requests failed before returning a response, clustering at 2-3 hours" | CORRECTED | Table 6 and the bar label in Figure 3 give 132 of 300 = 44.0% (81 correct, 87 incorrect, 132 failed). The Figure 3 caption and Section 6.2 say 35%, an inconsistency inside the paper. Section 6.2: all failures fall between 1 and 4 hours, 62% between 2 and 3 hours |
| "GPT-5.2 at its highest reasoning effort solved about a third of Sudoku puzzles" | CORRECTED for the no-tools frame | Table 2's 33.3% is the best rate "across all strategies". In the run index, GPT-5.2 xhigh solved 3 of 15 Sudoku puzzles without tools (20%) and 3 of 3 with tools |
| "Opus 4.6 at default effort beat its maximum-effort setting on the baseline puzzles in the agentic mode" | CONFIRMED; outside the frame | Section 5.2, Table 6: 9 against 7 solved of 30, with 20 and 18 runs ending in errors. The agentic mode uses tools |
| Pencil Puzzle Bench: 15 puzzles per variety, single runs, no confidence intervals | CONFIRMED | Section 7 |
| BeyondBench: "GPT-5 and o3 stay near 97% regardless of thinking budget while weaker models such as GPT-5-nano gain up to 42 points on hard tasks" | CORRECTED | Appendix O.5 to O.6, Figures 8 to 10. "Near 97% regardless" holds for the Easy suite only, and for GPT-5 only from low effort up (minimal effort is 84.0% in the same group's Table 9 of 2507.04023). Gains from minimum to maximum budget: GPT-5 +13 Easy, +10 Medium, +24 Hard; o3 0, 0, +4; GPT-5-nano +44, +35, +42. The Table 3 note says GPT-5 family results "include tool-augmented evaluation", so this is not clean no-tool evidence. Without tools GPT-5 scores 88.4 / 61.6 / 50.3 on Easy / Medium / Hard (Table 40) |
| 2507.04023: "with output capped, reasoning models suffer sharp drops while non-reasoning models stay stable" | CORRECTED (half supported) | The reasoning half is measured: at a 1,024-token cap nine open-weight reasoning models lose 18.75 to 53.91 points (Table 11). The non-reasoning half is asserted only: no non-reasoning model was run with a cap (Appendix E.1). No frontier model was capped |

**Table papers (sources 41 and 42, delegated reader C; spot-checked).** See 2.2.

### 2.2 Claims in `benchmark_design_pitfalls.md`

| First-pass claim | Status | Detail and locator |
|---|---|---|
| Lawsen: "at about 10 tokens per move, a full Tower of Hanoi move list fits only up to 12 or 13 disks in 64,000 tokens" | CONFIRMED | Section 4, equations 3 and 4 |
| Lawsen: "models state they are stopping 'to avoid making this too long'" | CONFIRMED, second-hand | Section 2, quoting a third party's replication |
| Lawsen: "asked instead for a generating function they succeed at 15 disks in under 5,000 tokens (described as preliminary)" | CONFIRMED, weak | Section 5; no numbers reported; asks for code |
| Lawsen: Tower of Hanoi has branching factor 1 and an O(1) decision per move; Blocks World has branching factor O(N^2) | CONFIRMED | Table 1 |
| Dellibarda Varela et al.: failures are "not purely result of output constraints, but also partly a result of cognition limitations" (marked snippet only) | CONFIRMED from the full text | Abstract and Section V |
| BBEH: some scores fall below random because models "started degenerating after a point, so no final answer could be extracted"; one task excluded from an analysis because models ran out of tokens | CONFIRMED | Paragraph under Table 2; footnote 4. Addition: the appendix description of the object-switching task says Gemini 2.0 Flash "runs out of output tokens for 25% of the problems". The paper states no token cap |
| ARC-AGI-2: "cost per task reported with score" (marked snippet only) | CONFIRMED | Leaderboard paragraph: "organized as a 2×2 matrix with axes for cost per task and score". Other ARC-AGI-2 claims in that line (participant counts and so on) were not checked in this pass |
| Enigmata, KORGym, NPHardEval, DyVal, LiveBench lines marked snippet only | NOT CHECKED in this pass | Outside this pass's question except for token caps (see section 4) |
| Hou et al. and the algebra study (2604.06799) | See 2.1 | |

Further claims in `benchmark_design_pitfalls.md`, checked by delegated readers B2 and C:

| First-pass claim | Status | Detail and locator |
|---|---|---|
| ConstraintBench: 64,000 max output tokens; 55,000 reasoning tokens for OpenAI models at high effort; temperature 0; one trial; 18 of 22 errors were max-token stops; Claude Opus 4.6 accounts for 13 errors; errors scored infeasible | CONFIRMED | Tables 3, 7 and 8; Sections 4.3 and 6.1. Additions: up to 3 retries on a parse failure; the paper does not say how many of the 13 Opus 4.6 errors were token exhaustion. 18 of 1,200 model-task runs is 1.5% (derived) |
| Section 4 takeaway: "93% of reviewed DeepSeek-R1 knapsack failures in EHOP hit the token limit" | CORRECTED | Section 5.6: the review covers 100 non-optimal zero-shot DeepSeek-R1 traces and does not say they are knapsack traces. In Table 14 DeepSeek-R1's zero-shot knapsack failures are classed as suboptimal answers (37.3% and 51.3%), with 0% "incompatible" (unparseable); the "incompatible" rate is 65 to 68% on TSP. The paper does not say which class a null response falls in. The 93% figure should not be tied to knapsack |
| EHOP: "token limits were scaled up by a factor of 4 for thinking models" | CORRECTED | Appendix A: a factor of 10 for DeepSeek R1 (base 1,024, so 10,240, derived), because "performance was near zero without this extension". The factor of 4 applies only to Qwen3 32B in thinking mode |
| EHOP: DeepSeek-R1 knapsack 62.7% (random) and 48.7% (hard); 98.0% and 97.3% when writing solver code; sizes 4 to 24 items | CONFIRMED | Table 3; Section 4.1 |
| NLCO: Gemini-3-Flash 60.9% end-to-end against 83.77% writing solver code on the large tier | CONFIRMED | Tables 2 and 3 |
| NPPC, ZebraLogic and NLCO token statements in Section 4 | See 2.1 | |
| NeedleInATable: "models do much better on cell-lookup than on cell-locating questions in long tables" (marked snippet only) | CONFIRMED in direction; CORRECTED on "long" | Table 1: locating against lookup accuracy is 26.00 against 68.30 (GPT-4o) and 65.91 against 80.99 (DeepSeek-R1). The tables are of ordinary size: flat tables average 26.24 rows by 6.38 columns (Table 5). Accuracy by table size exists for cell-locating only (Table 7) |
| MMTU: "row/column index misalignment is the largest table-related error category for o4-mini, with numerical errors about 1.4% of incorrect answers" (marked snippet only) | CONFIRMED, with limits | Appendix F, Table 7: 28.3% and 1.4% of the roughly 11,000 questions o4-mini got wrong, labelled by o4-mini itself. "Numerical errors" there means an imprecise imputed value, not an addition slip. The parent category is given as 25.6% (Table 6), lower than its own sub-category, which the paper does not explain |

## 3. Findings

### 3.1 At what number of exact sequential steps does accuracy fall below 50%, and is the limit about steps, output length or state size?

#### Takeaway
There is no single step limit. For the strongest models tested in each study the 50% point runs from about 7 plan steps (o1-preview on obfuscated Blocksworld, September 2024) through about 100 to 250 moves (Tower of Hanoi, 2025 models) to beyond 246 trace steps (program execution with thinking, early 2025) and valid plans of several hundred steps (Gemini 3.1 Pro, May 2026). The step count at failure depends far more on how much state each step must track and how many alternatives each step has than on the length of the output.

#### Cited findings

Fifty-percent points for the strongest model in each study. "Step" is defined per row.

| Study (date) | Strongest model tested | Task and what one step is | Where accuracy crosses 50% | Locator |
|---|---|---|---|---|
| Valmeekam et al. (Sep 2024) | o1-preview, zero-shot | Mystery Blocksworld (obfuscated names); one plan action | Between 6 and 8 plan steps: about 66% at 6, 45% at 8, 24% at 10, 16% at 12, 0% at 14 | [2409.13373](https://arxiv.org/abs/2409.13373v1) Figure 1, plot readings |
| Valmeekam et al. (Sep 2024) | o1-preview | Plain Blocksworld, 6 to 20 blocks; one plan action | Between 22 and 24 plan steps: about 60 to 70% at 20 to 22 steps, 40% at 24 to 26, 10% or less from 28. About 10 instances per length. Overall 23.63% on the 110 instances | [2409.13373](https://arxiv.org/abs/2409.13373v1) Figure 3 and Section 3 |
| Shojaee et al. (Jun 2025, v3 Nov 2025) | Claude 3.7 Sonnet thinking | Tower of Hanoi; one disk move in a full move list | Between N=7 (127 moves, about 72%) and N=8 (255 moves, about 10%) | [2506.06941](https://arxiv.org/abs/2506.06941v3) Figure 6, plot readings |
| same | o3-mini high | Tower of Hanoi | Between N=6 (63 moves, about 75%) and N=7 (127 moves, about 46%) | same, Figure 5 |
| same | DeepSeek-R1 | Tower of Hanoi | Between N=5 (31 moves, about 85%) and N=6 (63 moves, about 35%) | same, Figure 6 |
| same | o3-mini high | Checker Jumping; one move | At about N=8 (80 moves, about 50%); about 59% at N=7 (63 moves), 11% at N=10 (120 moves) | same, Figure 5 |
| same | Claude 3.7 Sonnet thinking | Checker Jumping | Between N=2 (8 moves, about 58%) and N=3 (15 moves, about 7%) | same, Figure 6 |
| same | o3-mini high | River Crossing, capacity 3 | Between N=4 (about 82%) and N=5 (about 32%) | same, Figure 5 |
| same | Claude 3.7 Sonnet thinking, DeepSeek-R1 | River Crossing | Between N=2 (about 83 to 90%) and N=3 (11 moves, 0%) | same, Figure 6 |
| same | o3-mini high | Blocks World | About 50% at N=15 to 20 blocks, 29% at N=30, 5% at N=40 | same, Figure 5 |
| Dellibarda Varela et al. (Jul 2025) | Gemini 2.5 Pro | Tower of Hanoi, moves requested in batches | Between N=7 (127 moves, 50 to 60%) and N=8 (255 moves, 20%); 0% at N=9 and N=10. The paper's Figure 2a and Figure 4a disagree on N=7 (about 50% and about 60%) | [2507.01231](https://arxiv.org/abs/2507.01231v1) Figures 2 and 4 |
| same | Gemini 2.5 Pro | River Crossing, solvable configurations only | Not a function of length: 90% at N=100 (up to 200 moves), but 0% at N=5 with capacity 3 and 20% at N=4 with capacity 3 | same, Figure 3 |
| L0-Bench (Apr 2025) | Claude 3.7 Sonnet thinking | Write the full execution trace of a small program; one trace line | Not reached: 87.8% on traces averaging 246 steps (o1 82.6%, DeepSeek-R1 77.0%). o3-mini crosses 50% between 80 and 164 steps (67.2% to 46.2%) | [2503.22832](https://arxiv.org/abs/2503.22832v2) Tables 7 and 8 |
| Goebel and Zips (Jul 2025) | o1, Claude 3.7 Sonnet thinking | Five classical planning domains; one plan action | Both 63.44% overall; 100% on Blocks (reference plan about 27 steps) and Elevator, 5.3% on Tidybot (about 40 steps), 7 to 29% on Barman (about 99 steps). About 19 to 20 valid actions on average before the first violation | [2507.23589](https://arxiv.org/abs/2507.23589v1) Table 3 |
| Hou et al. (Nov 2025, v3 Sep 2026) | gpt-5 | Shift each letter of a string; one output position | 167 positions (letter task, 13-letter alphabet). Other models on the same task: grok-4 55, gemini-2.5-pro 21, claude-4-sonnet 16 | [2511.00763](https://arxiv.org/abs/2511.00763v3) Table 2 |
| same | gemini-2.5-pro | Add two N-digit integers; one digit | 344 digits (claude-4-sonnet 244, grok-4 73) | same |
| Panda et al. (2026, v5 Nov 2026) | Kimi-K2.5, gpt-oss-120b, DeepSeek-V3.2 (open models only) | Chained arithmetic; one binary operation | Pooled over all 55 datasets: between 45 and 65 steps (plot reading). On addition-only and subtraction-only chains: never, 97.5 to 100% across 5 to 95 steps | [2605.00817](https://arxiv.org/abs/2605.00817v5) Figures 2 and 6 |
| Corrêa, Pereira, Seipp (Nov 2025, v2 May 2026) | Gemini 3.1 Pro | Eight planning-competition domains, any valid plan accepted; one plan action | No accuracy-by-length curve is reported. 245 of 360 tasks solved (best classical planner 234); 231 of 360 with obfuscated names. Valid plans of up to about 800 to 900 steps for Gemini 3.1 Pro (plot reading), and one 1,729-step valid plan from GPT-5 | [2511.09378](https://arxiv.org/abs/2511.09378v2) Tables 1 and 2, Figure 3 |
| Estermann and Wattenhofer (Mar 2025) | o3-mini | Tents puzzle; size is grid cells, not steps | 100% up to about 50 cells, about 35 to 65% at 64 to 81 cells, 0% at 100 cells and above (plot readings). Instances per size not stated | [2503.15113](https://arxiv.org/abs/2503.15113v1) Figures 2 to 4 |
| Tomlinson, Schnabel et al. (Feb 2026, v2 May 2026) | GPT-5.2, any reasoning effort above none | Majority, three-number match and graph reachability over a list of n items in the prompt, n up to 101 | Not reached: near-perfect at every size up to 101 items, 250 positive and 250 negative instances per size | [2602.02909](https://arxiv.org/abs/2602.02909v2) Section 6, Figure 2 |

Evidence on what the limit is about:

- Measured: the same model fails at very different lengths on different puzzles. Claude 3.7 Sonnet thinking produces about 100 correct Tower of Hanoi moves at N=10 before its first error but produces only about 4 valid River Crossing moves at N=3 — [The Illusion of Thinking](https://arxiv.org/abs/2506.06941v3), Section 4.4.
- Measured: the position of the first wrong Hanoi move is not a fixed number. It is around move 100 at N=10 and below move 50 at N=12 (Figure 9); for N=8 the paper gives about move 40 in Appendix A.1 and about move 50 in Appendix A.6 — [The Illusion of Thinking](https://arxiv.org/abs/2506.06941v3).
- Measured: giving the solving algorithm in the prompt does not move the collapse size on Hanoi or Checker Jumping — [The Illusion of Thinking](https://arxiv.org/abs/2506.06941v3), Figure 8.
- Measured: sampling settings move the collapse. DeepSeek-R1 at temperature 0 collapses at Hanoi N=8 (18.2% with sampling) and at Blocks World N=4 (44.1% with sampling; collapse at N=30 with sampling) — [The Illusion of Thinking](https://arxiv.org/abs/2506.06941v3), Appendix A.1, Figure 13.
- Measured: hiding the meaning of names costs much more than adding steps. o1-preview is 97.8% on Blocksworld and 52.8% on the obfuscated version of the same instances (plans of 2 to 16 steps) — [2409.13373](https://arxiv.org/abs/2409.13373v1), Table 2. Twenty months later the cost of obfuscation is small for the best model: Gemini 3.1 Pro 245 to 231 solved; GPT-5 205 to 152 — [2511.09378](https://arxiv.org/abs/2511.09378v2), Tables 1 and 2.
- Measured: state size has its own effect. In L0-Bench, indexing a 50 to 55 element list defeats gpt-4o early (3.2 of 5.3 target steps) although the trace is short — [L0-Bench](https://arxiv.org/abs/2503.22832v2), Appendix B, Table 5. In the arithmetic study, accuracy by distance of the operands falls from 79.4% (operand is the previous result) to 36.7% (operand up to seven results back) for Kimi-K2.5, and accuracy averaged over 13 models falls from 59.6% to 18.9% at 5 to 15 steps as the largest intermediate value grows from under 10^2 to above 10^13 — [2605.00817](https://arxiv.org/abs/2605.00817v5), Figure 17 and Table 13.
- Measured: with thinking switched off the same model fails the same traces. QwQ-32B scores 86.6% with thinking and 23.3% without — [L0-Bench](https://arxiv.org/abs/2503.22832v2), Table 3.
- Authors' interpretation (Lawsen): solution length "poorly predicts problem difficulty"; Hanoi has one legal sensible move per step, Blocks World has O(N^2) — [2506.09250](https://arxiv.org/abs/2506.09250v2), Table 1.
- Authors' interpretation (Dellibarda Varela et al.): River Crossing difficulty comes from configurations with few valid solutions, not from size, and they compare these to "phase transition" regions — [2507.01231](https://arxiv.org/abs/2507.01231v1), Section V.
- Authors' interpretation (Hou et al.): errors along a long output are correlated, not independent per step, and the mechanism "remains open"; context length is ruled out as the main cause because the 50% lengths are far inside the context window — [2511.00763](https://arxiv.org/abs/2511.00763v3), Sections 1 and 3.2.

#### Inferences
- Read as "exact steps with a small tracked state and one obvious next step", late-2025 and 2026 frontier models sustain a few hundred steps: 246-step traces at 83 to 88% in early 2025, 100-item list operations near-perfect in early 2026, valid plans of several hundred steps in May 2026.
- Read as "steps that each require choosing among alternatives under interacting constraints", the 2024 to 2025 evidence puts the 50% point at 10 to 25 steps (Blocksworld) or fewer (River Crossing, Mystery Blocksworld). No 2026 study retrieved reports a per-length curve for this kind of step with a current frontier model.
- For a covering item with a short set answer the relevant quantity is therefore not output length. It is how many candidate combinations must be checked with a running total over 4 to 8 figures each. The Hanoi-style evidence (hundreds of mechanical steps) is the optimistic bound for that; the Blocksworld and River Crossing evidence (tens of steps with choice) is the pessimistic one.
- Every study before late 2025 used models now two generations old. The planning result of May 2026 shows the limits moved a long way, so the 2025 cliffs should not be used to set difficulty for 2026 frontier models without a pilot.

#### Gaps
- No replication of the Illusion of Thinking puzzles with GPT-5, Gemini 3 or Claude 4.5 and later was found in three searches. The Hanoi and River Crossing cliffs are known only for Claude 3.7 Sonnet, DeepSeek-R1, o3-mini and Gemini 2.5 Pro.
- No o3, GPT-5 or Gemini 2.5 and later results on Mystery Blocksworld were found; the PlanBench leaderboard's newest entry is DeepSeek-R1 (99.1% Blocksworld, 43.3% Mystery, 53.6% on the 110 hard instances) — [PlanBench repository](https://github.com/karthikv792/LLMs-Planning).
- No study read traces a reasoning model doing dynamic programming or systematic subset enumeration and reports the step at which it breaks.
- The 2026 planning study reports no accuracy by plan length and accepts any valid plan, not an optimal one.

### 3.2 What separates "ran out of tokens" from "reasoned wrongly", and what shares are reported?

#### Takeaway
Few studies separate the two, and those that do report shares that depend on the cap and above all on the model: about 1.5% of runs at a 64,000 cap (ConstraintBench), 15% of runs and a quarter of failures at 16,384 (MathConstraint, with single models from 0% to 50%), and most failures of a verbose model at about 10,000 or below (EHOP, NPPC). In the Illusion of Thinking, where token use peaks at a third to a half of the 64,000 cap, the collapse is a reasoning failure, sometimes with the model stopping early. At the highest effort settings the limit that binds is request time, not tokens.

#### Cited findings
- Measured: in the Illusion of Thinking no model's mean thinking-token use approaches the 64,000 cap. Peaks (Figure 18, plot readings): Claude 3.7 Sonnet thinking about 20,000 on Hanoi (at N=10), about 30,500 on Checker Jumping, about 27,000 on River Crossing, about 23,000 on Blocks World; DeepSeek-R1 about 6,800, 11,500, 13,500 and 13,000; o3-mini high about 19,500, 24,500, 40,000 and 22,000. Accuracy has already collapsed at sizes where token use is at or below its peak — [The Illusion of Thinking](https://arxiv.org/abs/2506.06941v3), Section 4.2.2, Figure 18.
- Measured (arithmetic in the rebuttal): a full Hanoi move list costs about 10 tokens per move, so the answer alone exceeds 64,000 tokens only from N of 12 to 13. The collapse at N=8 to 9 therefore cannot be a hard-limit effect, which the rebuttal itself states — [2506.09250](https://arxiv.org/abs/2506.09250v2), Section 4. The answer at N=8 is about 2,550 tokens and at N=10 about 10,230 tokens (my arithmetic from the 10 tokens per move figure).
- Authors' interpretation (Lawsen): models decide to stop writing long outputs; the evidence offered is a quoted third-party replication, not a measurement — [2506.09250](https://arxiv.org/abs/2506.09250v2), Section 2.
- Measured: asking for the moves in batches, which removes the long single answer, leaves the Hanoi cliff in the same place for Gemini 2.5 Pro (20% at N=8, 0% at N=9) — [2507.01231](https://arxiv.org/abs/2507.01231v1), Figure 2. Authors' interpretation: failure is "not purely result of output constraints, but also partly a result of cognition limitations".
- Measured: o1-preview's reasoning tokens level off at about 8,000 on Mystery Blocksworld plans of 10 to 12 steps and stay near 6,200 to 8,800 on Blocksworld plans of 20 to 40 steps, while accuracy falls to zero (Figure 2, plot readings). Authors' interpretation: the model "seems to be limited in the number of reasoning tokens it uses per problem", which "may be artificially deflating both the total cost and maximum performance" — [2409.13373](https://arxiv.org/abs/2409.13373v1), Section 3.
- Measured: on unsolvable Blocksworld instances o1-preview said so 27% of the time, returned an empty plan 19% and a full (necessarily invalid) plan 54%; on solvable Randomized Mystery instances it wrongly declared 11.5% unsolvable — [2409.13373](https://arxiv.org/abs/2409.13373v1), Table 3. This is a third outcome besides truncation and wrong work: wrongly giving up.
- Measured: BBEH states no cap but reports that below-random scores are "mostly cases where models could not solve the problem in their effective output token lengths and started degenerating after a point", and that on the object-switching task "Gemini 2.0 Flash runs out of output tokens for 25% of the problems" — [BBEH](https://arxiv.org/abs/2502.19187), paragraph under Table 2 and appendix task description.
- Measured: in the planning comparison of July 2025, "the two Gemini models failed to generate plans in some cases due to their limited maximum output tokens"; no share is given — [2507.23589](https://arxiv.org/abs/2507.23589v1), results discussion.
- Measured: in May 2026 Gemini 3.1 Pro's reasoning on obfuscated planning tasks is "sometimes even reaching the reasoning token limit of 65 536 tokens"; Figure 3b shows a visible cluster of runs at the limit. No share is given and those runs are not separated in the solved counts — [2511.09378](https://arxiv.org/abs/2511.09378v2), Section 2 and Figure 3b.
- Measured: in the arithmetic study (cap 32,768 tokens, rerun at maximum context if the cap is hit with no answer), responses with no parseable answer are 28.8% of incorrect answers at 5 steps and 43.1% at 95 steps; the share of runs that hit the cap is not reported — [2605.00817](https://arxiv.org/abs/2605.00817v5), Sections 4.3 and 5.3.4.
- Measured: in L0-Bench (cap set at 20 times the target trace length) one small model "often fails to exit the 'thought' process" and scores 0.00 on the longest traces; no shares — [L0-Bench](https://arxiv.org/abs/2503.22832v2), Section 3 footnote 2.
- Measured: Hou et al. exclude unparseable or empty replies, which are 0 to 9% of batches depending on model and mostly at large N; counting them as wrong moves the 50% lengths by at most 5% — [2511.00763](https://arxiv.org/abs/2511.00763v3), Section 2.


Shares reported by benchmarks of search and optimisation items (all without tools):

| Benchmark (date) | Cap | Share that ran out of budget | Denominator and how detected | Locator |
|---|---|---|---|---|
| NPPC (2025), QwQ-32B | 7,500 | 64.53% | All runs of that model; token count at the limit | [NPPC](https://arxiv.org/abs/2504.11239v2), Appendix M |
| EHOP (2025), DeepSeek-R1, zero-shot | 10,240 (derived: 1,024 × 10) | 93% | 100 manually reviewed non-optimal traces | [EHOP](https://arxiv.org/abs/2502.13776v2), Section 5.6 |
| From Pixels to BFS (May 2026), GPT-5.5 medium, ten 20×20 mazes | 8,192 | 2 of 10 items (of the 6 failures: 2 truncated, 3 wrong path, 1 wrongly "unreachable") | All ten items | [2603.26839](https://arxiv.org/abs/2603.26839v2), Section 5.6, Table 4 |
| Solver-Hard (Jul 2026), Nemotron 3 Ultra | 16,384 | 26.3% (45 of 171); 28 of 28 on one family | Rows with a token count; finish reason "length" or tokens at 95% of cap or more. The API's own length flag marked 0 of 171 | [2607.17047](https://arxiv.org/abs/2607.17047v1), Section 7, Appendix C |
| MathConstraint (May 2026), 12 models, hard split | 16,384 | 15.4% of runs; 25.2% of failures (both derived). By model: Kimi-K2.6 49.5% of runs, DeepSeek-V4-Pro 41.0%, Claude-Opus-4.7 38.9%, GPT-5.5 16.7%, Gemini-3.1-Pro 9.4%, Grok-4.20 0.3% | 329 items per model; "Length" failure bucket, not defined in the prose | [MathConstraint](https://arxiv.org/abs/2605.08498v1), Table 22 |
| NLCO (Feb 2026), 16 model configurations | Per-model API maximum, 8,192 to 65,536 or unset | 12.6% of infeasible outputs, about 2.4% of all runs (derived) | Infeasible outputs pooled over models and tiers; detection not stated | [NLCO](https://arxiv.org/abs/2602.02188v2), Section 4.3, Figures 3 and 6 |
| ConstraintBench (Feb 2026), 6 models | 64,000 (55,000 reasoning) | 18 of 1,200 runs (1.5%, derived); 18 of 22 errors | Stop reason "max tokens". One model (Claude Opus 4.6) has 13 of the 22 errors | [ConstraintBench](https://arxiv.org/abs/2602.22465v2), Section 6.1, Table 3 |

- Measured: the limit that binds can be time, not tokens. With GPT-5.2 at the highest effort and no reported token cap, 132 of 300 single-shot puzzle requests (44.0%) failed before returning anything, all between 1 and 4 hours; 27.0% were correct and 29.0% returned a wrong answer — [Pencil Puzzle Bench](https://arxiv.org/abs/2603.02119v1), Table 6 and Section 6.2. In the paper's published run index, the request-failure share rises with puzzle length: 12% for puzzles of under 30 moves, 37% for 30 to 59, 64% for 60 to 119 and 75% for 120 or more (delegated reader's tabulation of the run index; not in the paper).
- Measured: GPT-5 on matched 3-SAT pairs completed only about 20% of runs at 50 variables because of timeouts, and the authors left that point out of the plot — [2605.28602](https://arxiv.org/abs/2605.28602v1), Figure 3 caption.
- Measured (run index, not in the paper): a returned but empty answer is the main failure of OpenAI models below the highest effort on the puzzle benchmark. Of 300 responses, empty move lists number 136 for GPT-5.2 medium, 82 for GPT-5.2 high, 3 for GPT-5.2 xhigh, 0 for Claude Opus 4.6 with thinking and 2 for Gemini 3.1 Pro. For GPT-5.2 medium the empty share rises from 9 of 75 on the shortest puzzles to 26 of 28 on the longest while median response time falls from 660 s (30 to 59 moves) to 171 s (120 or more) — [Pencil Puzzle Bench run index](https://arxiv.org/abs/2603.02119v1).
- Measured: the same nominal cap does not bind equally across providers. Under max_tokens 16,384, six models have mean completion tokens above 16,384 on the hard split (for example Qwen3.6-Plus 51,783 and Grok-4.20 20,991) and yet Qwen3.6-Plus and Grok-4.20 have one "Length" failure each, while Kimi-K2.6 (mean 24,743) has 163 — [MathConstraint](https://arxiv.org/abs/2605.08498v1), Tables 16 and 22.
- Measured: a provider's length flag can be silent. At a 16,384 cap "the provider returned no length flags even when counts reached the cap" — [2607.17047](https://arxiv.org/abs/2607.17047v1), Appendix C.

#### Inferences
- Budget exhaustion is model-specific far more than benchmark-specific: at one cap on one item set it ranges from 0% to 50% of runs (MathConstraint). A pooled share hides this.
- Three outcomes need separate counting, not two: (a) the response hit the cap before an answer; (b) the model stopped early or declared the task impossible well inside the cap; (c) the model finished and was wrong. The 2024 to 2025 puzzle literature mostly shows (b) and (c); (a) appears when the cap is within about twice the model's typical use.
- A drop in reasoning tokens at sizes where accuracy is near zero is the signature of (b). It was observed for o3-mini and, more weakly, Claude 3.7 Sonnet and DeepSeek-R1 in 2025. Whether 2026 frontier models still do this is not reported in anything read.

#### Gaps
- No study read reports, for a current frontier model, the share of failures that are cap hits as a function of instance size.
- Several studies mention truncation without a count (2507.23589, 2511.09378, L0-Bench).

### 3.3 How do reasoning tokens scale with instance size up to the cliff, and what happens after?

#### Takeaway
While a model is still solving, reasoning tokens grow about linearly with instance size, with a slope that differs by an order of magnitude between models and effort settings. At the cliff the curve either flattens or falls; in the one study that shows it clearly (o3-mini on a grid puzzle) token use peaks at the first unsolvable size and then drops by a factor of four or more.

#### Cited findings
- Measured: Tents puzzle, successful runs only, reasoning tokens against grid cells are fitted by a line with R² of 0.833 for o3-mini medium, 0.813 for o3-mini high, 0.667 for DeepSeek-R1, 0.489 for o3-mini low and 0.087 for QwQ-32B-Preview. For o3-mini medium the fitted line runs from about 3,000 tokens at 16 to 20 cells to about 15,000 to 19,000 at about 80 cells (plot reading) — [2503.15113](https://arxiv.org/abs/2503.15113v1), Section 4, Figures 2 and 5.
- Measured: after the largest solvable size, o3-mini's reasoning tokens on failed Tents runs peak at about 40,000 to 52,000 around 100 cells and then fall to about 5,000 to 12,000 at 150 to 400 cells (plot readings). The authors call this a "frustration" effect and say the "same behavior could not be observed for other models" — [2503.15113](https://arxiv.org/abs/2503.15113v1), Section 4.
- Measured: higher reasoning effort for o3-mini extends the largest solvable Tents size (to 10 by 10) and gives a steeper token slope — [2503.15113](https://arxiv.org/abs/2503.15113v1), Section 4.
- Measured: GPT-5.2 reasoning tokens grow linearly with list length n on three exact tasks. At n=101 (plot readings): majority about 730 (low effort), 790 (medium), 1,330 (high); three-number match about 520, 730, 2,150; reachability about 920, 1,430, 3,180. Accuracy is near-perfect at all three efforts. Gemini 2.5 Pro uses 8,000 to 9,000 tokens at n=101 on two of the tasks and falls to about 0.75 accuracy on majority — [2602.02909](https://arxiv.org/abs/2602.02909v2), Section 6, Figure 2.
- Measured: o1-preview on Mystery Blocksworld, reasoning tokens rise from about 3,100 at plan length 2 to about 7,000 at length 8 and level off near 8,100 at lengths 10 to 12 (Figure 2a, plot readings) — [2409.13373](https://arxiv.org/abs/2409.13373v1).
- Measured: Illusion of Thinking, mean thinking tokens by size (Figure 18, plot readings). Hanoi: Claude 3.7 Sonnet thinking rises to about 20,000 at N=10 then falls to about 14,000 at N=12 (accuracy collapsed at N=8); o3-mini high peaks at about 19,500 at N=7 and falls to about 8,500 at N=8 and about 2,500 at N=11 to 12; DeepSeek-R1 is flat at about 5,000 to 6,800 from N=4 to N=12. River Crossing: all three jump between N=2 and N=3 (Claude about 14,500 to 27,000; DeepSeek-R1 about 3,900 to 13,500; o3-mini high about 4,000 to 26,000) — [The Illusion of Thinking](https://arxiv.org/abs/2506.06941v3).
- Measured: Gemini 2.5 Pro on River Crossing uses the most tokens at the hardest small configuration (about 30,000 at N=5, capacity 3, 0% success) and fewer at much larger easy ones (about 21,000 to 24,500 at N=20 to 100, 80 to 90% success) (Figure 3, plot readings) — [2507.01231](https://arxiv.org/abs/2507.01231v1).
- Measured: thought tokens of open reasoning models on L0-Bench do not grow with trace length beyond the medium bin: QwQ-32B 3,360 / 7,388 / 6,793 / 6,830 for traces of 13 / 80 / 164 / 246 steps — [L0-Bench](https://arxiv.org/abs/2503.22832v2), Table 10.
- Measured: Gemini 3.1 Pro uses more reasoning tokens on obfuscated planning tasks than on the standard ones, up to the 65,536 limit — [2511.09378](https://arxiv.org/abs/2511.09378v2), Figure 3b.

- Measured: on natural-language optimisation items, average output tokens (reasoning included) rise with the size tier for every model and do not plateau inside the tested range. Set-S / Set-M / Set-L: GPT-5.1 6,573 / 12,823 / 16,646; Claude-Sonnet-4.5 10,755 / 16,802 / 20,590; o4-mini 9,544 / 19,118 / 23,426; DeepSeek-V3.2 9,262 / 15,484 / 19,403; Gemini-3-Flash 16,993 / 24,325 / 27,700; Qwen3-14B without reasoning 2,492 / 3,053 / 3,328. By task, averaged over all models: set cover 3.25K / 7.06K / 10.8K at 8-12 / 13-18 / 19-25 elements; knapsack 6.57K / 11.4K / 14.5K at 5-10 / 11-20 / 21-30 items; set partitioning 11.2K / 19.7K / 25.4K — [NLCO](https://arxiv.org/abs/2602.02188v2), Tables 2, 5 and 12.
- Measured: on satisfaction items, mean tokens per item rise by a factor of 2.4 to 4 between a split with median 17.5 variables and log10 search space 8.68 and a split with median 46 variables and log10 search space 18.7. Mean reasoning tokens on the hard split: GPT-5.5 8,849; Gemini-3.1-Pro 11,082; Kimi-K2.6 17,886; Grok-4.20 18,967; DeepSeek-V4-Pro 21,161; Qwen3.6-Plus 48,207; Claude-Opus-4.7 2,185 under an 8k thinking budget — [MathConstraint](https://arxiv.org/abs/2605.08498v1), Tables 5, 12, 14 and 16.
- Measured: o1-preview spends about 400 hidden reasoning tokens per solver conflict up to 20 conflicts and its average then stays near 10,000 to 11,000 from 30 to 80 conflicts, where almost all its answers are wrong. The stronger o1 keeps rising to about 18,700 at 80 conflicts and still has correct answers there (Figure 4, plot readings) — [ZebraLogic](https://arxiv.org/abs/2502.01100v2), Section 6.1.
- Measured: on 3SAT with 5 to 80 variables, DeepSeek-R1's mean completion tokens rise from about 5,500 at 5 variables to about 14,000 at 50 variables and fall to about 11,000 at 80 variables as accuracy goes from 0.83 to 0.13; o1-mini peaks near 6,500 at 30 variables and falls to about 1,000 where its accuracy is 0; o3-mini rises to about 11,000 and stays flat (Figure 9, plot readings; accuracy from Table 10) — [NPPC](https://arxiv.org/abs/2504.11239v2).
- Measured: on random 3-SAT with at most 10 variables, DeepSeek-R1's mean output rises from about 5,500 to about 11,000 tokens with the clause ratio and then stays flat; single instances reach about 20,000 (Figures 7 and 14, plot readings) — [2504.03930](https://arxiv.org/abs/2504.03930v1).
- Measured: tokens per solved maze (thinking plus output), 5×5 to 13×13 mazes given as images: GPT-5.5 at medium effort 2,172; GPT-5.4 medium 2,913; Gemini 3.1 Pro 9,250; Gemini 3 Flash 15,171; Claude Opus 4.7 medium 17,239 — [2603.26839](https://arxiv.org/abs/2603.26839v2), Table 3.
- Measured: average output tokens on a hard suite of ten puzzle and search tasks: GPT-5 4,526; o3 5,585; o3-mini 5,426; GPT-5-nano 7,078 (the GPT-5 family rows include runs with tools) — [BeyondBench](https://arxiv.org/abs/2509.24210v2), Table 3.

#### Inferences
- Slopes derived from the plots and tables (my arithmetic): o3-mini medium on Tents about 200 to 250 tokens per grid cell; o1-preview on Mystery Blocksworld about 600 to 700 tokens per plan step up to 8 steps; all models pooled on NLCO about 650 tokens per extra set-cover element and about 440 per extra knapsack item; GPT-5.2 on list tasks about 5 to 30 tokens per list item.
- Token use grows with the number of elements, not with the number of candidates. Ten orders of magnitude of search space cost a factor of 2.4 to 4 in tokens (MathConstraint); doubling to tripling the element count costs a factor of 1.6 to 2.5 (NLCO).
- The MathConstraint comparison is between two splits with different problem types and counts prompt plus completion tokens, so it is an order-of-magnitude guide, not a controlled size sweep.
- On the same items the most and least verbose current models differ by a factor of 5 to 8 (8,849 against 48,207 mean reasoning tokens on MathConstraint; 2,172 against 17,239 tokens per solved maze).
- Token use tracks difficulty, not size: the peak sits at the hardest configuration, which is not the largest one (River Crossing).
- After the cliff, a falling token count is model-specific (strong for o3-mini, weak or absent for DeepSeek-R1 and QwQ). It cannot be assumed as a general "giving up" signal.

#### Gaps
- No token-against-size curve was found for any late-2026 frontier model on a search or optimisation task.
- Token counts for Claude models are not comparable with the others in at least one study, which notes that Claude models "do not expose the number of reasoning tokens" and require a minimum thinking budget of 1,024 — [2602.02909](https://arxiv.org/abs/2602.02909v2), Appendix E.

### 3.4 What token caps do comparable benchmarks set, and what do they recommend reporting?

See section 4, "Token cap policy", which answers this in full.

### 3.5 How large is table-lookup error at 30 to 60 rows, and which format minimises it?

#### Takeaway
No study read measures lookup or summing error for a current frontier reasoning model on a clean table of 24 to 48 rows, so the size of this error for the planned menus is not known from the literature. The nearest measurements put single-cell lookup error at about 6 to 8% for GPT-5 on much larger tables and at 19% for a 2025 reasoning model on 26-row tables, with aggregation over rows more error-prone than lookup wherever both are reported. Among Markdown, CSV and HTML the format is worth under one point for 2025 to 2026 models; the number of columns and addressing cells by position matter much more.

#### Cited findings

Single-cell lookup:

- Measured: on the benchmark's two single-cell retrieval tasks ("retrieve cell content in a table" and "retrieve index based on cell value"; listed in the results as Table-needle-in-a-haystack and Table-Locate-by-Row-Col), on tables of at least 50 rows and 50 columns (11K to 72K tokens), GPT-5 scores 0.920 and 0.941; DeepSeek-R1 0.703 and 0.710; GPT-5-Chat (no reasoning) 0.546 and 0.570; DeepSeek-V3 0.446 and 0.517 — [MMTU](https://arxiv.org/abs/2506.05587v4), Tables 1 and 5 and Appendix E. These are the only frontier reasoning-model numbers, and the tables are far larger than a 48-row menu.
- Measured: for a model the paper describes only as "frontier models like GPT-4o", accuracy at 20 to 50 rows is 0.81 to 0.91 with 5 columns (9 to 19% error) and 0.59 to 0.74 with 10 columns (26 to 41% error); at 5 rows and 50 columns it is 0.43 — [MMTU](https://arxiv.org/abs/2506.05587v4), Figure 11. The paper does not make clear whether the axes are table sizes or positions of the target cell inside a larger table.
- Measured: on Markdown tables averaging 26.24 rows by 6.38 columns (843 tokens), accuracy on a natural-language question whose answer is one cell is 81.00% for DeepSeek-R1, 78.87% for Qwen3-30B-A3B, 61.50% for GPT-4o and 48.78% for QwQ-32B. Asking for the cell by position ("3rd row, 4th column") is much worse: 76.20%, 23.17%, 38.50% and 63.76% — [NeedleInATable](https://arxiv.org/abs/2504.06560v4), Tables 1 and 5. No GPT-5, Gemini 2.5 or Claude model was tested.
- Measured: accuracy by table size exists only for the by-position task. From 8×8 to 32×32 cells: DeepSeek-R1 73.33, 64.63, 64.60, 41.87, 38.07, 54.06, 51.17; GPT-4o 50.21, 33.36, 30.89, 24.15, 27.54, 26.01, 17.32; QwQ-32B 51.15 down to 6.56 — [NeedleInATable](https://arxiv.org/abs/2504.06560v4), Table 7. 15 tables per size.
- Measured: on small synthetic tables (4 to 16 rows on average), five models averaged (GPT-5, Gemini 2.5 Pro, DeepSeek-R1, Llama-4-Maverick, Qwen3-235B), strict exact match on lookup questions is 0.83 to 0.84 in Markdown, CSV and HTML. The prompt forbids any working ("Respond with ONLY the final answer value") — [LTEM](https://arxiv.org/abs/2610.29188v2), Table 17 and Appendix E.

Aggregation over rows:

- Measured: filter-and-aggregate questions over a clean CSV table of 8K tokens and 10 columns, with the instruction "Do NOT write or execute any code": o4-mini (high) 83.0% exact match, o3-mini (high) 73.6%, Gemini 2.5 Pro 71.7%, DeepSeek-R1 34.0%, GPT-4.1 17.0%. 53 items per model; a re-run gives o4-mini 81% with a 95% interval of 71 to 91 — [RADAR](https://arxiv.org/abs/2506.08249), Tables 2 and 6. The row count of that configuration is not stated (the benchmark's median is 81 rows), and the system prompt tells the model to look for data faults even in clean tables.
- Measured: accuracy "decreases substantially as the table size increases ... By 16K tokens, exact match accuracy drops to nearly zero", and at the same token count models do better on wider tables with fewer rows. Shown only as colour maps for tables with injected faults — [RADAR](https://arxiv.org/abs/2506.08249), Section 5.
- Measured: on the small synthetic tables above, aggregation questions score 0.53 strict exact match against 0.83 for lookup, 0.92 for counting and 0.95 for comparison (five-model mean, no working allowed) — [LTEM](https://arxiv.org/abs/2610.29188v2), Table 17.
- Measured: GPT-4o-mini, the strongest model in a study of small models, sums correctly 54.50% of the time on 1K-token inputs and 37.76% on 2K-token inputs, falling to 14.80% at 8K — [Wolff and Hulsebos](https://arxiv.org/abs/2505.07453v3), Appendix A. Multi-table inputs, row counts not given, answers judged by another model.
- Measured: exact operations over a 101-item list in the prompt (majority of bits, find three numbers matching a condition, graph reachability) are near-perfect for GPT-5.2 with any reasoning effort above none, and at chance with reasoning off — [2602.02909](https://arxiv.org/abs/2602.02909v2), Section 6. This is a list, not a table, but it is the only 2026 frontier result on exact computation over about 100 in-prompt items.

Format, order and shape:

- Measured: same content in several formats, 2025 to 2026 models. GPT-5: CSV 0.816, Markdown 0.816, HTML 0.822, LaTeX 0.809. Gemini 2.5 Pro: 0.823, 0.824, 0.825, 0.822. DeepSeek-R1: 0.827, 0.828, 0.831, 0.825 — [LTEM](https://arxiv.org/abs/2610.29188v2), Figure 5. JSON and prose were not tested.
- Measured: all 25 tasks pooled, Markdown / CSV / JSON / HTML (chart readings): GPT-5 0.685 / 0.68 / 0.65 / 0.68; GPT-5-Chat 0.555 / 0.52 / 0.60 / 0.545; DeepSeek-R1 0.595 / 0.58 / 0.63 / 0.585 — [MMTU](https://arxiv.org/abs/2506.05587v4), Figure 8. JSON is about 3 points worse than Markdown for GPT-5 and about 4 to 5 points better for the other three models.
- Measured: for 2024 models on long tables (8K to 128K tokens) Markdown beats JSON by 6.7 to 12.1 F1 points and CSV by 1.2 to 2.8 (GPT-4o, Claude 3.5 Sonnet, DeepSeek-R1, DeepSeek-V3) — [LongTableBench](https://aclanthology.org/2025.findings-emnlp.638), Table 1. This is the opposite sign to the MMTU result for non-reasoning models.
- Measured: shuffling costs GPT-5 about 3 points for rows, 3.5 for columns and 7 for both, all tasks pooled (chart readings) — [MMTU](https://arxiv.org/abs/2506.05587v4), Figure 7.
- Measured: for 2022 to 2023 models format mattered a great deal and inconsistently. text-davinci-003 scores 48.71 in Markdown against 71.43 in JSON on returning a cell given its coordinates — [Singha et al.](https://arxiv.org/abs/2310.10358v1), Table 1. For GPT-4 the spread across five formats on cell lookup is 5.0 points — [Sui et al.](https://arxiv.org/abs/2305.13062v5), Table 2.
- Measured: the largest table-related error category for o4-mini is "row/column index misalignment", 28.3% of the roughly 11,000 questions it got wrong, as labelled by o4-mini itself — [MMTU](https://arxiv.org/abs/2506.05587v4), Appendix F, Table 7.
- Authors' interpretation (NeedleInATable): models "can retrieve answer cells ... using the attention mechanism, but they struggle in interpreting the basic two-dimensional table structures".

#### Inferences
- All the measured error rates above are upper bounds for a clean 24 to 48 row menu with a handful of numeric columns, read by a model that is allowed to reason. Each mixes in something the menu does not have: much larger tables, strict string matching, question or label noise, several tables, or a ban on working.
- The evidence does support an ordering: aggregation over many rows is more error-prone than single-cell lookup in both studies that report the two side by side (LTEM; Wolff and Hulsebos from 2K tokens up), and column count hurts more than row count (MMTU Figure 11).
- For the menu: a Markdown or CSV table with a header and an explicit option identifier in the first column is the low-variance choice. Refer to options by identifier and to figures by column name, never by ordinal position. Keep the number of columns small; with 4 to 8 figures plus cost this is 6 to 10 columns, which is the range where the one row-by-column map available shows error rising for a 2024-class model. No measured result supports JSON records or prose for reasoning models, and the two recent studies of JSON disagree on the sign.
- Because the literature cannot supply the number, the table-reading error has to be measured directly: a paired probe on the same menus (state the cost and effects of option K; total the cost and each figure for a given set) run on the same models, by menu size.

#### Gaps
- No measurement of lookup or summing error for GPT-5-class, Gemini 3-class or Claude models on a clean table of 24, 36 or 48 rows with 5 to 9 numeric columns.
- No accuracy-by-row-count curve for lookup by key for any current model.
- No test of sparse effect tables, where each option touches only a few of the columns, which is the planned menu shape.
- No comparison of a table against prose or a list of records for the same content with current reasoning models.
- No split of aggregation errors into misread cells and arithmetic slips.
- LongTableBench, RADAR and LTEM were read in part only (see the source table).

## 4. Token cap policy

Question from the coordinator: should the output-token cap scale with difficulty level, and is a fixed 32,000 cap (reasoning included) too restrictive at the harder levels?

Short answer (inference, argued in 4.5): keep one cap for every level, make it generous (64,000), and report truncation as its own outcome. No levelled benchmark read scales its cap by level. A fixed 32,000 is not shown to bind for a terse frontier model, but it already censors the mid-tier and open reasoning models at the current top levels and would censor them more at the redesigned ones.

### 4.1 Caps that comparable benchmarks set

"Fixed" means the same cap at every size or level. "Not stated" means the full text gives no cap; for sources read only in part this is marked.

| Benchmark or study (date) | Cap on output, reasoning included unless noted | Reasoning setting | Fixed or scaled | Reason given by the authors | Locator |
|---|---|---|---|---|---|
| The Illusion of Thinking (Jun 2025; v3 Nov 2025) | 64,000 for Claude 3.7 Sonnet (API) and for the DeepSeek models (local, maximum length 64,000) | Thinking on or off; o3-mini medium and high | Fixed across all puzzle sizes | None beyond stating it as the maximum budget | [2506.06941](https://arxiv.org/abs/2506.06941v3), Section 4.1, Appendix A.3 |
| Lawsen rebuttal (Jun 2025) | No experiment with a cap. Argues the 64,000 cap binds a Hanoi move list from N of 12 to 13 | — | — | Evaluations should "distinguish between reasoning capability and output constraints" | [2506.09250](https://arxiv.org/abs/2506.09250v2), Sections 4 and 7 |
| Rethinking the Illusion of Thinking (Jul 2025) | Not stated | Gemini 2.5 Pro | — | — | [2507.01231](https://arxiv.org/abs/2507.01231v1) |
| PlanBench with o1 (Sep to Oct 2024) | Not stated; the authors note o1-preview appears to limit its own reasoning tokens | Default | — | — | [2409.13373](https://arxiv.org/abs/2409.13373v1), Section 3 |
| Frontier LLMs against classical planners (May 2026) | "The maximum output token limit is not set, and we use the provider's default maximum output length in all cases". Gemini 3.1 Pro runs reach a reasoning limit of 65,536 | Provider defaults | Fixed (provider default) | None | [2511.09378](https://arxiv.org/abs/2511.09378v2), experimental setup details; Section 2 for the 65,536 limit |
| NPPC (Apr 2025; v2 Feb 2026) | 7,500 for the two locally run models. Not stated for API models | Not stated | Fixed across 10 levels | None. Raising the local cap to 32,768 "did not significantly improve overall reasoning success rates" | [NPPC](https://arxiv.org/abs/2504.11239v2), Table 9, Appendix M |
| NLCO (Feb 2026; v2 Apr 2026) | No common cap. Each model's API maximum: 8,192; 16,384; 30K; 64K with a 60k thinking budget (Claude-Sonnet-4.5); 65,536; unset for o4-mini, GPT-5.1, Gemini-3-Flash and DeepSeek-V3.2 reasoning | Gemini-3-Flash high; o4-mini high; GPT-5.1 medium | Fixed across the three size tiers; differs by model | "allowing the API to utilize its full supported output range" | [NLCO](https://arxiv.org/abs/2602.02188v2), Appendix E |
| EHOP (Feb 2025; v2 Oct 2025) | 1,024 for non-reasoning models; ×10 for DeepSeek R1 (10,240, derived); ×4 for Qwen3 32B thinking (4,096, derived) | DeepSeek R1; Qwen3 thinking | Fixed across sizes (4 to 24 items); scaled by model type | "to allow reasoning traces to complete"; "performance was near zero without this extension" | [EHOP](https://arxiv.org/abs/2502.13776v2), Appendix A |
| ConstraintBench (Feb 2026) | 64,000 | OpenAI: 55,000 reasoning tokens, effort high. Anthropic: extended thinking, same budget. Gemini: default | Fixed | None | [ConstraintBench](https://arxiv.org/abs/2602.22465v2), Tables 7 and 8 |
| ZebraLogic (Feb 2025) | Not stated | Not stated | — | — | [ZebraLogic](https://arxiv.org/abs/2502.01100v2), Section 3 |
| MathConstraint (May 2026) | max_tokens 16,384 for every model. Mean completion tokens exceed this for six models, so it did not bind total output for them | Effort high for six models, medium for one; Claude-Opus-4.7 thinking budget 8k | Fixed across the Easy and hard splits | None | [MathConstraint](https://arxiv.org/abs/2605.08498v1), Appendix E, Tables 10 and 16 |
| Solver-Hard Is Not Model-Hard (Jul 2026) | 16,384; a follow-up on larger fresh instances at 32,768 | Nemotron 3 Ultra (reasoning) | Raised once, together with instance size | Analysis gate: a model arm is usable only if at most 30% of rows are censored by the cap | [2607.17047](https://arxiv.org/abs/2607.17047v1), Section 7, Appendix D |
| Satisfiability Solving with LLMs (May 2026) | Not stated; runs ended by timeouts | Not stated | — | — | [2605.28602](https://arxiv.org/abs/2605.28602v1) |
| L0-Bench (Apr 2025) | For long-reasoning models, 20 times the length of the ground-truth trace | Thinking on for nine models | Scaled with instance size by design | None stated beyond capping long reasoning | [L0-Bench](https://arxiv.org/abs/2503.22832v2), Section 3 |
| Arithmetic procedures (2026) | 32,768; an item that hits the cap with no answer is rerun at the model's maximum context | Not stated | Fixed across 5 to 95 steps, with a rescue rerun | None | [2605.00817](https://arxiv.org/abs/2605.00817v5), Section 4.3 |
| BeyondBench (ICLR 2026) | "Maximum token limit was set to 32,768" (Appendix A); Section 4.1 says the model's maximum (inconsistent). Instances are sized so the estimated answer stays within 0.85 of the model's output window | Maximum effort for the OpenAI reasoning models | Fixed; the instance is fitted to the cap, not the cap to the instance | "to accommodate complex reasoning traces" | [BeyondBench](https://arxiv.org/abs/2509.24210v2), Appendix A, Sections 1 and 3.2 |
| Pencil Puzzle Bench (Mar 2026) | None reported. The binding limit was a server-side timeout at about 2.5 to 3 hours | GPT-5.2 none to xhigh; Claude with and without thinking | — | — | [Pencil Puzzle Bench](https://arxiv.org/abs/2603.02119v1), Section 6.2 |
| Do LLMs Overthink Basic Math Reasoning? (v3 Apr 2026) | Model maximum; reasoning models also at 1,024 as a constrained condition | Effort and thinking-budget sweeps for closed models | Fixed | The constrained run tests dependence on long reasoning | [2507.04023](https://arxiv.org/abs/2507.04023v3), Appendix E.1 |
| From Pixels to BFS (May 2026) | 8,192 | GPT-5.5 and GPT-5.4 none, low, medium; others low or default | Fixed across maze sizes | None | [2603.26839](https://arxiv.org/abs/2603.26839v2), Section 5.6 |
| 3-SAT phase transition (Apr 2025) | 8,000 to 16,000 by model; DeepSeek R1 "8000 (up to 32,000 for CoT)" | — | Fixed across instance sizes; larger for the reasoning model | None | [2504.03930](https://arxiv.org/abs/2504.03930v1), Table 2 |
| BIG-Bench Extra Hard (Feb 2025) | Not stated in the passages read; reports models running out of "effective output token lengths" | o3-mini high | — | — | [BBEH](https://arxiv.org/abs/2502.19187) (passages only) |
| Enigmata (May 2025) | Not stated in the evaluation setup paragraph, which gives only temperature 1.0 | o4-mini-high and o3-mini-high named | — | — | [Enigmata](https://arxiv.org/abs/2505.19914) (passages only) |
| ARC-AGI-1 and ARC-AGI-2 official testing (policy as of Dec 2026) | No single cap. Each model gets a configuration "that specifies the model name, reasoning levels, and token limits". In the public configuration file the most frequent limits, counted across the three field names used, are 100,000 (37 entries) and 64,000 (23 entries); the largest is 1,000,000 (one entry) | The same model is run at several reasoning levels or thinking budgets as separate entries (for example Claude Opus 4.5 at thinking budgets 1,024, 8,000, 16,000, 32,000 and 63,999 with max_tokens 64,000 throughout) | Fixed across tasks; varied as an explicit axis across entries | "We are interested in assessing performance across different levels of reasoning." Spend is capped at $10,000 per run and cost per task is reported with every score | [ARC Prize testing policy](https://arcprize.org/policy); [configuration file](https://github.com/arcprize/arc-agi-benchmarking) (tallied by script) |
| LiveBench (paper Jun 2024; repository Dec 2026) | The paper states only single-turn evaluation at temperature 0. The repository's runner defaults to 4,096 new tokens and overrides it per model; in the Anthropic, OpenAI and Google configuration files the most frequent explicit values are 128,000 (25 entries), 65,536 (26) and 64,000 (8), and 102 entries leave the limit unset | Per-model entries by effort level; Claude "thinking-64k" entries use a 63,000 thinking budget inside max_tokens 64,000 | Fixed across questions; differs by model | None found | [LiveBench repository](https://github.com/LiveBench/LiveBench) (argument default and configuration tallies only) |

What this table shows:

- Measured practice: no levelled benchmark in the table changes the cap by difficulty level. Two designs tie the cap to instance size: L0-Bench (20 times the trace the model must write, so the cap follows the length of the required output) and the Solver-Hard follow-up (cap doubled together with larger instances). Two scale it by model type (EHOP) or use each model's API maximum (NLCO).
- Measured practice: for reasoning models in 2025 to 2026 the most common explicit cap is 64,000 to 65,536; leaderboards that run many models use 64,000 to 128,000 or leave the limit unset.
- Six of the benchmarks named in the brief state no cap for API models (NPPC, ZebraLogic, Pencil Puzzle Bench, BBEH, Enigmata, LiveBench's paper).

### 4.2 What happens to accuracy when the cap or thinking budget is raised

Same items rerun at several budgets or effort levels:

| Study | Items | Setting varied | Result | Plateau? | Locator |
|---|---|---|---|---|---|
| ARC-AGI-2 official leaderboard (data file, 14 Dec 2026) | 120 semi-private tasks, one run per entry; abstract grid puzzles, not combinatorial search | Claude Opus 4.5 thinking budget: none, 1k, 8k, 16k, 32k, 64k (output cap 64,000 throughout) | 7.8%, 9.4%, 13.9%, 22.8%, 30.6%, 37.6%; cost per task $0.22 to $2.40 | No plateau by 64k | [ARC Prize leaderboard data](https://arcprize.org/media/data/evaluations.json) |
| same | same | Claude Sonnet 4.5: none, 1k, 8k, 16k, 32k | 3.8%, 5.8%, 6.9%, 6.9%, 13.6% | No | same |
| same | same | Claude Opus 5.5 effort: low, medium, high, xhigh, max | 70.1%, 87.5%, 93.3%, 92.5%, 91.7%; cost per task $0.24 to $1.85 | Yes, at "high"; the two highest settings score lower | same |
| same | same | Gemini 4 Carbon effort: low, medium, high | 49.6%, 94.2%, 92.1% | Yes, at "medium" | same |
| Pencil Puzzle Bench (Mar 2026) | 300 puzzles, no tools | GPT-5.2 effort: none, low, medium, high, xhigh | 0.33%, 2.3%, 9.3%, 20.7%, 27.0% correct; relative cost 1, 7, 28, 62, 81. At xhigh 44.0% of requests never return | No plateau in correct answers, but at the top setting the gain is paid for with missing answers | [Pencil Puzzle Bench](https://arxiv.org/abs/2603.02119v1), Tables 5 and 6 |
| From Pixels to BFS (May 2026) | 100 mazes (image input), no tools, cap 8,192 | GPT-5.5 effort: none, low, medium | 15, 92, 96 solved; 668, 1,096, 2,172 tokens per solved maze | Nearly flat from low to medium | [2603.26839](https://arxiv.org/abs/2603.26839v2), Tables 1 to 3 |
| Do LLMs Overthink Basic Math Reasoning? | 14 basic operations on lists of 8 to 64 numbers; 100 samples per task for closed models | GPT-5 effort: minimal, low, medium, high | 84.0, 96.0, 97.0, 97.0 | Yes, from low | [2507.04023](https://arxiv.org/abs/2507.04023v3), Table 9 |
| same | same | Gemini 2.5 Pro thinking budget: 128; 6,554; 12,979; 19,405; 25,830; 32,256; dynamic | 90.0, 82.0, 71.0, 89.0, 89.0, 88.0, 90.0 | Flat and non-monotone | same |
| same | 14 tasks, open-weight reasoning models | Output cap: model maximum against 1,024 | Qwen3-32B 84.13 to 30.22; Qwen3-14B 86.52 to 35.18; Phi-4-reasoning 72.23 to 53.48. Share of responses with a parsable answer roughly halves for Qwen3 (99.27% to 49.89% for Qwen3-14B) | Cap set at a third to a sixth of mean natural use | same, Table 11 |
| BeyondBench (ICLR 2026) | Hard suite of ten puzzle and search tasks; GPT-5 family rows include runs with tools | Thinking budget from minimum to maximum | Gain on Hard: GPT-5 +24 points, o3 +4, GPT-5-nano +42, Gemini-2.5-pro +4 (plot readings) | Strong models gain little; weak ones gain a lot | [BeyondBench](https://arxiv.org/abs/2509.24210v2), Figures 8 to 10 |
| BAPO experiments (Feb 2026) | Three exact tasks over lists of up to 101 items | GPT-5.2 effort: none, low, medium, high | Chance with none; near-perfect at low, medium and high, with tokens rising about 2 to 4 times from low to high | Yes, from low | [2602.02909](https://arxiv.org/abs/2602.02909v2), Section 6 |
| Tents puzzle (Mar 2025) | Grid puzzles of growing size | o3-mini effort: low, medium, high | Higher effort extends the largest solvable grid (to 10 by 10) | No plateau reported | [2503.15113](https://arxiv.org/abs/2503.15113v1), Section 4 |
| NPPC | 25 problems, 10 levels | QwQ-32B output cap: 7,500 against 32,768 | "did not significantly improve overall reasoning success rates"; no numbers | Reported as flat | [NPPC](https://arxiv.org/abs/2504.11239v2), Appendix M |
| EHOP | Knapsack, TSP, graph colouring | DeepSeek R1 output cap: 1,024 against 10,240 | "performance was near zero" at the lower cap; 62.7% on knapsack at the higher | Lower cap far below natural use | [EHOP](https://arxiv.org/abs/2502.13776v2), Appendix A, Table 3 |
| Broken Chains (Feb 2026) | Mathematics items, not search; item counts and enforcement method not stated | Reasoning cut to 10, 30, 50, 70% of each model's natural use | DeepSeek-V3.2 at 50%: 17% with truncated reasoning against 53% with no reasoning at all | A cut-off chain can be worse than none | [2602.14444](https://arxiv.org/abs/2602.14444v1) |

Success against budget computed after the fact from token logs (not a rerun):

- Measured: NLCO plots, for each model, the share of instances solved feasibly within a token budget B, pooled over the three size tiers. Most top reasoning models are near their plateau by about 30,000 to 40,000 tokens. Gemini-3-Flash reaches its plateau only near 45,000 to 50,000 and at about 32,000 is at roughly 65 to 75% against a plateau near 97%; Nemotron3-Nano keeps rising to about 65,000 (plot readings by the delegated reader, approximate) — [NLCO](https://arxiv.org/abs/2602.02188v2), Figure 4.

Signs of "giving up" inside the cap:

- Measured: reasoning tokens fall past the collapse size for o3-mini on Tower of Hanoi (about 19,500 at N=7 to about 2,500 at N=11 to 12) and on Tents (about 40,000 to 52,000 near 100 cells to about 5,000 to 12,000 beyond 150 cells) — [2506.06941](https://arxiv.org/abs/2506.06941v3), Figure 18; [2503.15113](https://arxiv.org/abs/2503.15113v1), Section 4. Plot readings.
- Measured: o1-mini on 3SAT falls from about 6,500 completion tokens to about 1,000 where its accuracy is 0; DeepSeek-R1 falls from about 14,000 to about 11,000 as accuracy goes from 0.83 to 0.13 — [NPPC](https://arxiv.org/abs/2504.11239v2), Figure 9 (plot readings) and Table 10.
- Measured: other models level off instead of falling: o1-preview near 10,000 to 11,000 hidden tokens beyond 30 solver conflicts — [ZebraLogic](https://arxiv.org/abs/2502.01100v2), Figure 4; o1-preview near 8,000 on plans of 10 or more steps — [2409.13373](https://arxiv.org/abs/2409.13373v1), Figure 2; DeepSeek-R1 near 11,000 on small random 3-SAT — [2504.03930](https://arxiv.org/abs/2504.03930v1), Figure 7.
- Measured (run index, not in the paper): for GPT-5.2 at medium effort, returned-but-empty answers rise from 9 of 75 on the shortest puzzles to 26 of 28 on the longest, while median response time falls from 660 s to 171 s — [Pencil Puzzle Bench](https://arxiv.org/abs/2603.02119v1).
- Measured: wrongly declaring a solvable item impossible: o1-preview on 11.5% of solvable Randomized Mystery Blocksworld instances — [2409.13373](https://arxiv.org/abs/2409.13373v1), Table 3; GPT-5.5 on 1 of 10 of the largest mazes — [2603.26839](https://arxiv.org/abs/2603.26839v2), Table 4.

What this shows:

- Raising the budget helps most when the cap sits below the model's natural use, and for weaker models. For the strongest models on items within their reach, accuracy is flat from a low setting upward.
- On hard items the published curves disagree: no plateau up to a 64,000 thinking budget for a late-2025 model on ARC-AGI-2, a plateau or a small decline at the top effort settings for late-2026 models on the same tasks, and reliability loss at the highest effort on puzzles.
- No study read reruns the same combinatorial search or optimisation items at several output caps for a 2026 frontier model. The nearest evidence is NLCO's after-the-fact profile.

### 4.3 Measurement-validity arguments for and against a cap that varies with level

Positions and practices found in the sources:

- Distinguish capability from output limits. Lawsen's recommendation is that evaluations "distinguish between reasoning capability and output constraints" — [2506.09250](https://arxiv.org/abs/2506.09250v2), Section 7.
- Report truncation next to the score. "We report error counts alongside all metrics to enable alternative analyses"; errors count as failures over the full denominator — [ConstraintBench](https://arxiv.org/abs/2602.22465v2), Section 4.3. MathConstraint tabulates a "Length" bucket separately from wrong answers and parse failures — [MathConstraint](https://arxiv.org/abs/2605.08498v1), Table 22. NPPC, NLCO and EHOP likewise keep no-answer outcomes in the denominator as failures.
- Treat capped runs as censored, not as wrong reasoning. Censored values "are unmeasurable, not zero"; a model arm is analysed only if at most 30% of its rows are censored; abstentions stay in the denominator — [2607.17047](https://arxiv.org/abs/2607.17047v1), Section 7 and Appendix D.
- Do not trust the API's stop flag alone. At a 16,384 cap the provider flagged 0 of 171 rows as length-stopped while 45 were at the cap; the authors' rule is flag or tokens at 95% of the cap or more — [2607.17047](https://arxiv.org/abs/2607.17047v1), Appendix C.
- Make budget an explicit axis. NLCO reports success against token budget as a profile — [NLCO](https://arxiv.org/abs/2602.02188v2), Figure 4. ARC Prize reports cost per task with every score, repeats the same model at several reasoning levels, and commits to saying so when a level is left out — [ARC Prize testing policy](https://arcprize.org/policy). Two other papers recommend reporting tokens per solve and failure mode with accuracy — [2603.26839](https://arxiv.org/abs/2603.26839v2); [2507.04023](https://arxiv.org/abs/2507.04023v3).
- Report sensitivity when unusable replies are dropped. Hou et al. exclude unparseable replies (0 to 9% of batches) and state that counting them as wrong moves the result by at most 5% — [2511.00763](https://arxiv.org/abs/2511.00763v3), Section 2.
- Counter-examples, where the confound was left in or removed by dropping data: the 3-SAT study omits the point where only about 20% of GPT-5 runs completed — [2605.28602](https://arxiv.org/abs/2605.28602v1), Figure 3 caption; BBEH drops one task from an analysis because truncation "was adding noise" — [BBEH](https://arxiv.org/abs/2502.19187), footnote 4; the 2026 planning study notes runs at the 65,536 reasoning limit but does not separate them in the solved counts — [2511.09378](https://arxiv.org/abs/2511.09378v2).

Measured facts that bear on fairness between models and providers:

- The same items cost very different numbers of tokens by model: mean reasoning tokens on one hard split range from 8,849 (GPT-5.5) to 48,207 (Qwen3.6-Plus) — [MathConstraint](https://arxiv.org/abs/2605.08498v1), Table 16; tokens per solved maze range from 2,172 (GPT-5.5 medium) to 17,239 (Claude Opus 4.7 medium) — [2603.26839](https://arxiv.org/abs/2603.26839v2), Table 3. Any single cap is tight for one model and loose for another.
- The same nominal cap is not the same constraint across providers: under max_tokens 16,384 two models average more than 20,000 completion tokens with one length failure each, and a third with a similar average has 163 — [MathConstraint](https://arxiv.org/abs/2605.08498v1), Tables 16 and 22.
- Reasoning tokens are not counted alike: Claude models "do not expose the number of reasoning tokens" and need a minimum thinking budget of 1,024 — [2602.02909](https://arxiv.org/abs/2602.02909v2), Appendix E; one study counts only visible tokens for closed models — [2507.04023](https://arxiv.org/abs/2507.04023v3), Appendix F.5.
- A cap sets the cost ceiling, not the cost: on easy items models stop far below any of the caps above. On basic list arithmetic non-reasoning models average 89 to 432 tokens and open-weight reasoning models about 2,800 to 6,800 — [2507.04023](https://arxiv.org/abs/2507.04023v3), Table 2. Runaway generation is rare: pathological non-stopping is under 2% of traces — [2507.04023](https://arxiv.org/abs/2507.04023v3), Section 5.8.

Arguments weighed (inference; no source read argues the level-scaling question directly):

- For scaling the cap with level: the tokens a solving model needs do rise with instance size (4.4), so a cap sized for the lower levels censors the upper ones. L0-Bench is a precedent for a size-proportional cap.
- Against, comparability: if the cap changes with level, a drop in accuracy between two levels mixes "harder item" with "different budget". The level ladder is the thing being validated, so the budget should be held constant across it.
- Against, it is unnecessary: an output cap is a ceiling the model does not see. With one generous cap and total tokens logged per response, accuracy under any smaller cap, including any level-by-level schedule, can be computed afterwards by treating every response above that budget as truncated. The reverse cannot be done. One generous cap therefore contains every scaled schedule as a by-product. This does not apply to effort or thinking-budget settings, which the model does respond to and which must be pinned.
- Against, the L0-Bench precedent does not transfer: there the required output itself grows with size. A set-selection item has a short answer at every level, so there is no output-length reason for the cap to grow.
- Against, cost is a weak reason: a cap only costs money on the responses that reach it, which are the hard-level ones in either design.
- Against, a schedule fitted to pilot data would be fitted to noise if the pilot has one scenario per cell and token use is not monotone in level, as in the probe.
- Remaining point for a fixed tight cap: comparability with earlier runs at 32,000. This is met by reporting accuracy within 32,000 as a second column computed from the logs.

### 4.4 How token use grows with instance size, for deriving a cap from data

The measurements are in 3.3. The ones usable for sizing a cap:

| Source | Model (date) | Size variable | Tokens (mean unless noted) | Growth |
|---|---|---|---|---|
| [NLCO](https://arxiv.org/abs/2602.02188v2), Tables 2, 5 | GPT-5.1, medium effort (Feb 2026) | Set-S, Set-M, Set-L; for set covering 8-12, 13-18, 19-25 elements | 6,573 / 12,823 / 16,646 | ×2.5 from S to L |
| same | Claude-Sonnet-4.5, 60k thinking budget | same | 10,755 / 16,802 / 20,590 | ×1.9 |
| same | Gemini-3-Flash, high | same | 16,993 / 24,325 / 27,700 | ×1.6 |
| same, Table 12 | All 16 configurations pooled | Set covering | 3.25K / 7.06K / 10.8K | About 650 tokens per extra element (derived) |
| same | same | Knapsack 5-10, 11-20, 21-30 items | 6.57K / 11.4K / 14.5K | About 440 tokens per extra item (derived) |
| [MathConstraint](https://arxiv.org/abs/2605.08498v1), Tables 5, 12, 14 | Nine reasoning models (Apr 2026) | Median 17.5 variables, log10 search space 8.68, against median 46 variables, log10 search space 18.7 | For example GPT-5.5 3,249 to 10,880; DeepSeek-V4-Pro 7,620 to 23,822; Qwen3.6-Plus 21,593 to 52,707 (prompt plus completion) | ×2.4 to ×4 for ten more orders of magnitude of search space |
| [ZebraLogic](https://arxiv.org/abs/2502.01100v2), Section 6.1 | o1-preview (2024) | Solver conflicts | About 400 per conflict up to 20 conflicts | Linear, then flat near 10,000 to 11,000 |
| [2503.15113](https://arxiv.org/abs/2503.15113v1) | o3-mini medium (Mar 2025) | Tents grid cells | About 3,000 at 16 to 20 cells to 15,000 to 19,000 at 80 cells (plot reading) | About 200 to 250 per cell (derived), linear fit R² 0.833 |
| [NPPC](https://arxiv.org/abs/2504.11239v2), Figure 9 | DeepSeek-R1 (2025) | 3SAT variables 5 to 80 | About 5,500 to a peak of about 14,000 at 50 variables (plot reading) | About 190 per variable up to the peak (derived), then falling |
| [2602.02909](https://arxiv.org/abs/2602.02909v2), Figure 2 | GPT-5.2 (Dec 2025) | Items in a list, up to 101 | 520 to 3,180 at 101 items depending on task and effort (plot reading) | Linear; 5 to 30 per item (derived) |

Tail above the mean:

- Measured: with a mean of 9,119 completion tokens on the hard split, GPT-5.5 has 55 of 329 responses (16.7%) in the "Length" bucket at a 16,384 cap; Claude-Opus-4.7, mean 16,732, has 38.9% — [MathConstraint](https://arxiv.org/abs/2605.08498v1), Tables 16 and 22. So about a sixth of a frontier model's responses exceeded 1.8 times its mean (derived). The paper does not define the bucket, so this assumes it means stopped at the token limit.
- Measured: single River Crossing runs of o3-mini high reach about 70,000 thinking tokens where the mean is about 40,000 (plot reading) — [2506.06941](https://arxiv.org/abs/2506.06941v3), Figure 18.

### 4.5 Reading the probe against this evidence, and recommendation

Everything in this subsection is inference from the probe figures supplied by the coordinator and the evidence above.

Probe figures as supplied: cap 32,000 including reasoning; one scenario per cell; candidate space about 10^4 at the current top levels.

| Model class | Tokens per item | Truncation at 32,000 |
|---|---|---|
| Frontier model A | Mean 470 to 2,290 at levels 5 to 10; maximum 8,973 | None |
| Mid-tier reasoning model | Mean about 5,300 to 6,900 at level 1, 14,000 to 20,000 at levels 5 to 10; p90 16,000 to 30,000; maximum 33,127; not monotone in level | One hard truncation; at levels 6 to 9 about 5 to 30% of items exceed 24,000 |
| Two other frontier models, levels 4 to 5 | Means 3,300 to 13,500 | One truncation each per 18 items in one tier |
| Local 20B open model, levels 1 to 5 | Means 1,600 to 14,700 | 3 of 18 and 2 of 18 at levels 4 and 5 of one tier |
| Small local model, level 5 | — | 5 of 6 |
| Non-reasoning 2024 models | A few hundred to about 1,200 at every level | None |

How this compares with the literature:

- The mid-tier model's means (14,000 to 20,000) are in the range published for reasoning models on optimisation items of 19 to 30 elements (16,600 to 27,700 on NLCO Set-L) and on the MathConstraint hard split (reasoning means 8,800 to 21,000, one model at 48,000). Its use is ordinary for this kind of item.
- Frontier model A's means are far below anything published for a hard optimisation tier. That matches the first pass's reading that it is not searching at length on the current items. If the redesign forces real search, its token use should be expected to move toward the published 9,000 to 17,000 range for frontier models, with a tail: GPT-5.5 had a sixth of its responses stopped at 16,384.
- A truncation rate of 1 in 18 (5.6%) to 3 in 18 (16.7%) at 32,000 at the present top levels is already above ConstraintBench's 1.5% at 64,000 and similar to MathConstraint's 15.4% at 16,384.

Projection to the redesigned levels (about 10^5, 10^8 and 10^11 candidates; menus of 24, 36 and 48):

- Two published scalings bracket the multiplier. Search space: ×2.4 to ×4 per ten orders of magnitude (MathConstraint) is ×1.09 to ×1.15 per order, so about ×1.1, ×1.4 to ×1.7 and ×1.9 to ×2.6 for one, four and seven more orders. Menu size: ×1.6 to ×2.5 for 2.2 to 3.4 times as many elements (NLCO), which as a power law gives roughly ×1.2 to ×1.6 for going from about 32 to 48 options. So the top redesigned level should cost a still-solving model between about 1.2 and 2.6 times the tokens of the present top levels.
- Applied to the mid-tier model's present p90 of 16,000 to 30,000, the top redesigned level gives a p90 of roughly 19,000 to 80,000: 30,000 to 80,000 on the search-space scaling and 19,000 to 48,000 on the menu-size scaling. Applied to frontier model A's present maximum of about 9,000, the top level gives roughly 11,000 to 24,000, unless its behaviour changes regime as above.
- These are upper-side estimates for a model that is still solving. A model past its limit may level off or stop early instead (4.2), which lowers token use without making the answer right.
- The probe has one scenario per cell and is not monotone in level, so it cannot support a per-level formula. The projection is a range, not a schedule.

Is a fixed 32,000 too restrictive at the harder levels?

- For frontier model A: nothing in the probe or the projection says so.
- For the mid-tier reasoning model, the other two frontier models and the open models: yes. It already truncates 1 in 18 to 3 in 18 items in some present cells, 5 to 30% of the mid-tier model's items at levels 6 to 9 are already above 24,000, and the projected p90 at the top redesigned level is above 32,000 over most of its range. At 32,000 the top-level score for these models would be partly a measurement of the token budget.

Recommendation (inference): a generous single cap with truncation reported separately. Not a cap scaled by level, and not a fixed 32,000 as the only cap.

1. One cap for all levels and all models: 64,000 output tokens including reasoning. Where a model's own maximum is lower (some open models and local context windows), use that maximum, state it per model, and flag the model as run under a lower cap. Support: 64,000 to 65,536 is the most common explicit cap for reasoning models (Illusion of Thinking, ConstraintBench, NLCO's Claude and open-model settings, the 65,536 provider limit seen in the 2026 planning study); at 64,000 ConstraintBench lost 1.5% of runs to exhaustion; the projected mid-tier p90 at the top level (19,000 to 80,000) lies mostly below it, which is why step 2 is needed.
2. Before freezing, run a pilot of about 30 items at each of the top three levels at 64,000 for the mid-tier model and one frontier model. If more than about 10% of a model's responses at the top level reach the cap, raise the single cap to 128,000 for every level (the next common value in leaderboard configurations) or keep 64,000 and mark that model's top-level cells as censored. Do not raise it for the top level only. The 10% threshold is a judgement; the one published gate is 30% (Solver-Hard), which is loose for a headline score.
3. Enforce and detect truncation in the harness, not through the API flag: count a response as truncated if the stop reason is length or if total output tokens are at 95% of the cap or more, and log reasoning and visible tokens separately where the provider exposes them.
4. Report, per model and level: accuracy with every item in the denominator and truncated or empty responses counted as wrong (headline); truncation rate; rate of complete responses with no usable answer; accuracy among completed responses; median and p90 total tokens. Mark any cell above the pilot threshold as censored.
5. Report budget as an explicit axis instead of varying the cap: from the logged token counts, give accuracy within 16,000, 32,000 and 64,000 tokens for each level. The 32,000 column keeps continuity with the probe.
6. Pin and publish the reasoning effort or thinking budget per model, since it moves both accuracy and token use by large factors (GPT-5.2 from 0.33% to 27.0% across effort settings; tokens per solved maze ×3 from none to medium for GPT-5.5). Avoid the very highest effort settings unless request timeouts are also logged as their own outcome, given the 44.0% no-response rate reported for one of them.
7. Keep the answer short at every level (identifiers and a total), so that the cap never truncates the answer itself. This is already the design and is what makes a level-scaled cap unnecessary.

What would change this recommendation: a pilot showing that the mid-tier model's token use at the top levels levels off below 32,000 (then 32,000 is adequate and cheaper), or showing more than 10% truncation at 128,000 (then the top level is beyond what that model class can attempt and should be reported as such, not rescued with a larger cap).

### 4.6 Gaps

- No study read reruns the same search or optimisation items at several output caps for a 2026 frontier model.
- No benchmark read reports results at exactly 32,000 for frontier models with truncation counts. The arithmetic-procedure study and BeyondBench use 32,768 but report no share of capped runs.
- The ARC configuration file and the LiveBench configuration files were tallied by script, not read line by line, and the LiveBench, BBEH, Enigmata and ARC-AGI-2 papers were read only in the passages listed in the source table. A cap stated elsewhere in those papers would have been missed.
- The MathConstraint "Length" bucket is not defined in the paper. Its use here as a truncation count is an assumption.
- The Pencil Puzzle Bench figures marked "run index" come from a delegated reader's tabulation of the published run records and were not re-derived by the main reader.

## 5. Summary for the designers

- Steps: current frontier models sustain a few hundred mechanical steps with small state. Steps that require choosing among alternatives under interacting constraints broke 2024 to 2025 reasoning models at 10 to 25 steps; there is no per-length curve for 2026 frontier models on that kind of step.
- Token exhaustion: expect it to be a model-specific share, from none to half of a model's responses at a tight cap. It must be counted per model and level.
- Cap: 64,000 for every level, with truncation reported separately and accuracy within 32,000 as a secondary column.
- Tables: the error a 24 to 48 row numeric menu adds for a reasoning frontier model has not been measured in anything read. The nearest figures are upper bounds of about 6 to 19% for lookup. A paired reading probe on the benchmark's own menus is the only way to get the number.

