# Validity of a separate reasoning-capability screen for frozen open-weight synthesizer candidates

Scope note: state of knowledge as of December 2026. Almost all sources are 2024 to 2026; the two older ones are flagged. Several are arXiv preprints and are marked as such. Where a number came from a search-result summary and not from reading the paper itself, it is marked "(snippet only)". Everything under "Inferences" is my reasoning, not something a source states.

Overall verdict (inference, supported by the sections below): the premise "models are used unchanged, so native ability matters" is true but does not by itself justify a *general* reasoning screen. The literature supports a narrow version of the step: a small, answer-keyed, as-served, long-context, constraint-shaped probe used only as a coarse floor (remove clearly weak candidates), never as a ranking among the survivors. It does not support judging "reasoning capability" by rubric, reusing published leaderboard numbers, or using a general score to choose the final two or three.

## 1. How well do general reasoning benchmark scores predict performance on specific downstream tasks?

### Takeaway
General benchmark scores separate weak models from strong ones across a wide capability range, but agreement between benchmarks is poor among closely matched models, and the link from a benchmark to a real downstream task is rarely demonstrated. A general score is a weak basis for picking between similar candidates for a specific job.

### Cited Findings
- A systematic review of 445 LLM benchmarks (NeurIPS 2025 Datasets and Benchmarks) found 78.2% define the phenomenon they measure, but 47.8% of those definitions are contested; only 53.4% present any evidence of construct validity; only 16.0% use statistical testing or uncertainty estimates; 27.0% use convenience sampling; 42.6% reuse data from existing benchmarks. Reasoning is the single most common target phenomenon (18.5% of benchmarks). — [Measuring what Matters: Construct Validity in LLM Benchmarks](https://arxiv.org/html/2511.04703v1)
- The same review reports that fewer than 10% of benchmarks use complete real-world tasks and only a minority compare benchmark results against more realistic settings (the paper's own figures for this differ between main text, 31.2%, and codebook, 23 benchmarks). It treats the link from benchmark to downstream performance as something a benchmark must justify, and does not itself test it. — [Measuring what Matters](https://arxiv.org/html/2511.04703v1)
- Its eight recommendations: define the phenomenon; measure only the phenomenon (control for confounding sub-tasks, test format constraints, validate output parsing); build a representative dataset; acknowledge limits of reused data; prepare for contamination (held-out set); use statistical methods to compare models; do error analysis; justify construct validity. — [Measuring what Matters](https://arxiv.org/html/2511.04703v1)
- Benchmark agreement is high over a broad range of models and low among closely ranked ones. Kendall-tau between two well-known benchmarks ranged from about 0.65 to 0.99 depending only on which models were included; by tier, agreement was just below 0.5 (bottom tier), below 0.2 (middle tier) and around 0.3 (top tier); "the top 3 models are almost never in agreement across benchmarks". — [Benchmark Agreement Testing Done Right](https://arxiv.org/html/2407.13696v2)
- With few models, agreement estimates are "highly unreliable, with a standard deviation approaching 0.25"; the paper recommends at least 10 models, an aggregate reference benchmark and a data-driven threshold. Choice of reference benchmark alone moved one benchmark's agreement from 0.57 to 0.82. — [Benchmark Agreement Testing Done Right](https://arxiv.org/html/2407.13696v2)
- A 2025 paper (ICLR 2026 per its OpenReview version) argues that under direct evaluation of unchanged models, benchmarks give unreliable guidance for choosing between models, and that rankings only harmonise across benchmarks after every model is fine-tuned on task data first. (snippet only) — [Train-before-Test Harmonizes Language Model Rankings](https://arxiv.org/html/2507.05195v2)
- A 2026 preprint on aligning benchmarks with pairwise preferences reports that higher benchmark rankings do not reliably mean better downstream results. (snippet only) — [Aligning Language Model Benchmarks with Pairwise Preferences](https://arxiv.org/html/2602.02898v1)
- Counter-evidence: model-by-task score matrices are low-rank, many benchmarks are redundant, and multiple-choice scores can recover rankings on free-form generation tasks. (snippet only) — [AACL 2026 paper](https://aclanthology.org/2026.aacl-long.55.pdf); [From Benchmarks to Skills: Low-Rank Factors for LLM Evaluation](https://arxiv.org/pdf/2507.20208)
- Long-context reasoning is not predicted by long-context retrieval. Several benchmarks report that models near-saturated on needle-in-a-haystack retrieval degrade sharply on reasoning over the same length of context (multi-hop, aggregation, state tracking). (snippet only) — [LongReason](https://arxiv.org/html/2501.15089v3); [MLRBench motivating experiment](https://arxiv.org/pdf/2504.12845); [GSM-Infinite](https://arxiv.org/html/2502.05252v1); [NeedleBench](https://arxiv.org/html/2407.11963v3)

### Inferences
- The "train-before-test" result is the most directly relevant: it says the frozen, unchanged setting is exactly where cross-benchmark rankings are *least* stable. So "used unchanged" strengthens the case for testing the model on the real task, and weakens the case for trusting a general proxy.
- The 18 candidates sit in one size band (20B to 70B, same quantisation), so they are the "closely ranked" regime where benchmark agreement is weakest (tau roughly 0.2 to 0.5 in the cited study). A general reasoning score is unlikely to order them the way the task battery will.
- The long-context findings identify a real gap in the existing initial screen: retrieval from 48K tokens was checked, reasoning over 48K tokens was not. That gap is a legitimate thing to probe now, and it is a narrower and better-defined construct than "general reasoning".
- A defensible use is as a floor: a coarse screen can remove candidates that are far below the rest, because separation over a wide range is what benchmarks do reliably.

### Gaps
- I found no study that measures how well any general reasoning benchmark predicts multi-constraint legislative or policy drafting specifically. The transfer claim for this exact task is untested in the literature I found.
- The "benchmark lottery" paper (2021, older than the preferred window) was not retrieved; its argument (rankings depend on which benchmarks are chosen) is consistent with the agreement-testing findings above but is not cited here.
- Three of the findings above are from search summaries only and should be read in full before being quoted in a report.

## 2. Is "reasoning capability" a single coherent construct for LLMs?

### Takeaway
Statistically, a dominant general factor usually appears across LLM benchmark results (about two thirds to three quarters of variance), but studies disagree on whether a separate reasoning factor exists, the result depends on which models and benchmarks are included, and the factor is better read as "overall achievement" than as a reasoning faculty.

### Cited Findings
- (All in this list are snippet only.) Confirmatory factor analysis of 12 benchmarks found a general factor accounting for around 66% of test variance, which the authors say is better described as achievement than intelligence. — [search summary of Ilić & Gignac 2024, via](https://arxiv.org/html/2507.20208v1)
- An exploratory factor analysis of 156 LLMs on 10 benchmarks found a single-factor solution explaining 75% of variance. — [A Neuropsychologically Grounded Evaluation of LLM Cognitive Abilities](https://arxiv.org/pdf/2603.02540)
- An earlier study (2023, 29 models, 27 tasks; older source) found three separable factors, one labelled "Reasoning" that loads on mathematical reasoning benchmarks. — [Burnell et al., arXiv 2306.10062](https://arxiv.org/pdf/2306.10062.pdf)
- A TACL 2026 study of 60 LLMs on 44 benchmarks found a low-rank structure. — [TACL 2026](https://aclanthology.org/2026.tacl-1.75.pdf)
- A confirmatory analysis of 4,000+ models on an open leaderboard found a bifactor structure (general factor plus specific factors). — [arXiv 2605.25272](https://arxiv.org/html/2605.25272)
- A 2026 critique argues the psychometric general factor is a statistical regularity and should be distinguished from a mechanistic general factor with a shared underlying cause. — [arXiv 2604.09911](https://arxiv.org/html/2604.09911)
- The construct-validity review notes that "mathematical reasoning" blurs into "logical reasoning" unless scope is stated, and recommends measuring sub-components separately. — [Measuring what Matters](https://arxiv.org/html/2511.04703v1)

### Inferences
- A general factor explaining 66% to 75% of variance across heterogeneous model pools is mostly driven by the spread between small and large, old and new models. Within a narrow band (same size class, same generation) the general factor shrinks and the specific factors and noise dominate. This is the standard range-restriction effect; none of the sources tests it for an 18-model pool.
- "Reasoning" as a single screen score therefore has two problems: across wide pools it is nearly indistinguishable from general capability (so it mostly re-measures size and recency), and within narrow pools the task-specific part is what differs, and that part is by definition not transferable from a generic test.
- If a probe is added, it should be defined as the specific sub-skill the job needs (holding many simultaneous constraints while drafting from a long input), not as "reasoning".

### Gaps
- I did not find a factor or IRT study that splits LLM reasoning by type (deductive, constraint satisfaction, multi-hop, numerical, planning) and reports correlations between those sub-scores. The question of fragmentation by reasoning type is not directly answered by the sources retrieved.
- IRT work on LLM benchmarks (item-level discrimination, small anchor sets) was not retrieved.

## 3. Contamination and saturation of static reasoning benchmarks

### Takeaway
Contamination is real and uneven across model families, so it changes rankings, not just levels; the size of the effect is contested once proper statistics are applied. Accepted mitigations are fresh or rotating questions with objective answers, newly written held-out sets, and perturbed variants, with the caveat that perturbation can introduce its own confounds.

### Cited Findings
- A freshly human-written replica of a popular grade-school maths benchmark (1,250 new items) showed accuracy drops of up to 8% (13% in the first version of the paper) for some model families, with certain open-weight families the most overfit (almost 10% drops) and frontier closed models showing little or none. The gap correlated with a model's probability of regenerating original benchmark items (Spearman r squared 0.36). (snippet only) — [A Careful Examination of LLM Performance on Grade School Arithmetic](https://arxiv.org/abs/2405.00332v1)
- A 2026 re-evaluation of a templated-variant benchmark retested 20 open-weight models with generalised linear mixed models and found only half show statistically significant performance changes; it also found the variant set had systematically larger integers than the base set, a confound. (snippet only) — [arXiv 2605.28700](https://arxiv.org/html/2605.28700)
- A contamination-limited live benchmark sources questions from recent maths competitions, arXiv papers and news, updates monthly, and scores every question against objective ground truth without an LLM judge. (snippet only) — [LiveBench](https://arxiv.org/abs/2406.19314v2)
- The construct-validity review recommends that benchmark builders test for contamination, keep a held-out set, and check for pre-exposure in training corpora. — [Measuring what Matters](https://arxiv.org/html/2511.04703v1)
- NIST's draft benchmark-evaluation practice flags contamination as a threat to benchmark integrity (in the context of internet access during evaluation). (snippet only) — [NIST AI 800-2 draft, via news summary](https://www.executivegov.com/articles/nist-public-comment-ai-benchmark-test)

### Inferences
- Because overfitting differs by family (up to about 10 points in the cited case), any public static reasoning set would add a family-dependent bias of the same order as the differences being looked for among 18 same-band candidates.
- For a one-off internal screen, the cheapest accepted mitigation is privately written or programmatically generated items with checkable answers. Generated constraint problems also allow exact scoring, which serves section 6.
- Fine-tunes and merges in an 18-candidate open-weight pool have unknown training data, so contamination status is not knowable per candidate; only fresh items remove the question.

### Gaps
- I found no late-2026 survey quantifying how much contamination reorders open-weight model rankings in general. The evidence is case-specific (one maths benchmark).
- I found no source on saturation levels of specific reasoning benchmarks for 20B to 70B models as of late 2026.

## 4. Effect of 4-bit quantisation on reasoning scores and rankings

### Takeaway
At 20B to 70B, 4-bit weight-only quantisation typically costs around one point or less on average, but the loss is larger on harder, longer-reasoning tasks, varies by model family and quantisation scheme, and can lengthen reasoning traces. Published full-precision numbers are therefore approximately right for level but not safe for ranking close candidates; models should be tested as served.

### Cited Findings
- Study of quantised reasoning models (1.5B to 70B) on five maths, science and code benchmarks: "For weight-only quantization, 4-bit is nearly lossless, but 3-bit becomes risky." Average drop at 4-bit weight-only (AWQ): 0.4 points for a 32B model, 2.1 for 1.5B and 7B models, 3.9 for an 8B model. — [Quantization Hurts Reasoning?](https://arxiv.org/html/2504.04823v2)
- Degradation grows with task difficulty: for a 32B model under 4-bit weight-activation-KV quantisation, drops were 3.9% on the hardest maths set, 1.2% on a mid-difficulty set and 0.0% on the easiest. — [Quantization Hurts Reasoning?](https://arxiv.org/html/2504.04823v2)
- Robustness to quantisation differs between model families and the ordering flips with the quantisation type (one 7B family more robust than an 8B family to weight-only, less robust to KV and W4A4). Calibration data choice changed GPTQ accuracy by 9.8 points on average. — [Quantization Hurts Reasoning?](https://arxiv.org/html/2504.04823v2)
- llama.cpp GGUF study on one 8B instruct model: Q4_K_M vs FP16 was 77.41 vs 77.63 (GSM8K), 62.43 vs 63.50 (MMLU), 79.06 vs 78.93 (IFEval), average 69.15 vs 69.47. Standard errors were 0.4 to 1.2 points, so most gaps are within noise. "The quantization format matters, not just the nominal bit-width." (Preprint, single model, single author.) — [Which Quantization Should I Use?](https://arxiv.org/html/2601.14277v1)
- A 2026 preprint reports that INT4/INT3 quantisation can preserve accuracy while increasing reasoning-token usage (longer chains of thought, more repetition). No numbers in the abstract. — [Quantization Inflates Reasoning](https://arxiv.org/abs/2606.25519)
- The earlier study partly disagrees: "quantized models do not exhibit increased output lengths", except under aggressive low-bit settings. — [Quantization Hurts Reasoning?](https://arxiv.org/html/2504.04823v2); contradicted in part by [Quantization Inflates Reasoning](https://arxiv.org/abs/2606.25519)
- A benchmark study found 70B models usually maintain performance at 4 bits while smaller models can drop significantly, especially with GPTQ. (snippet only) — [arXiv 2409.11055](https://arxiv.org/pdf/2409.11055v3)
- The GGUF paper notes that practical guidance on which GGUF quantisation to use is dominated by anecdote and perplexity measurements. (snippet only) — [Which Quantization Should I Use?](https://arxiv.org/html/2601.14277v1)

### Inferences
- The quantisation penalty (roughly 0 to 4 points, larger on hard long-chain tasks, family-dependent) is the same order as plausible true differences among same-band candidates. So leaderboard numbers measured at full precision, through a different runtime and chat template, cannot be reused to rank them. This is the strongest part of the original argument: if anything is measured, it must be measured on the served GGUF.
- The drafting task is long-input and multi-constraint, which is the "harder, longer" regime where quantisation loss concentrates. The cited studies measure short-context maths and code, so the loss at 48K tokens of context is unmeasured and may be larger.
- If thinking-mode candidates inflate their reasoning length under quantisation, a fixed output cap will truncate them more often as served than published numbers imply (links to section 5).

### Gaps
- No study found that measures Q4_K_M specifically on reasoning benchmarks for 20B to 70B models, or any quantisation effect on long-context (tens of thousands of tokens) reasoning.
- No study found that reports rank correlation between full-precision and 4-bit rankings across a pool of comparable models.

## 5. Thinking versus non-thinking models

### Takeaway
Scores of thinking-mode models are highly sensitive to the token cap and to answer extraction, and the sensitivity differs by model, so any comparison across thinking and non-thinking candidates must fix and report the budget, the tokens actually spent, and the truncation rate.

### Cited Findings
- (All snippet only; all 2025 to 2026 preprints.) Applying 1K to 32K caps to six models, accuracy fell steeply under tighter caps and the degradation rate "varies markedly across models"; models with shorter traces degraded more gracefully. — [On the Token Value Inequality in Efficient Reasoning](https://arxiv.org/pdf/2609.33970)
- Reporting a budget setting without reporting tokens actually spent "tells a reader very little", because a cap that models never approach cannot change behaviour. — [ReasonLab](https://arxiv.org/pdf/2607.14109)
- On basic maths, accuracy collapsed from 72% to 44% under a 1,024-token limit; the paper also flags unreliable answer parsing as a fairness problem. — [Do LLMs Overthink Basic Math Reasoning?](https://arxiv.org/html/2507.04023v2)
- With a shared output budget and visible chain of thought, thinking mode on one 8B model could not match non-thinking mode even with answer buffers and double the budget. — [The Coupling Tax](https://arxiv.org/pdf/2605.07686)
- Some open reasoning models lack native budget control, so studies truncate traces at fixed limits to compare fairly. — [Thinking Budget in Medical Reasoning](https://arxiv.org/pdf/2508.12140)
- Longer reasoning helps quantised models less than full-precision ones: "the increasing rates of quantized LLMs are generally lower than that of BF16". — [Quantization Hurts Reasoning?](https://arxiv.org/html/2504.04823v2)
- The construct-validity review recommends testing the effect of format constraints and validating automated output parsing. — [Measuring what Matters](https://arxiv.org/html/2511.04703v1)

### Inferences
- With a 48K-token input, the context left for thinking plus a long structured JSON bill is tight. A short-prompt reasoning benchmark gives thinking models room they will not have in the real task, so it would flatter them. The budget in any probe should match what the real task leaves available.
- Truncated-before-answer must be recorded as its own outcome, not folded into "wrong", or the screen measures budget fit and not reasoning.
- Score the final answer only, strip the reasoning channel with a parser validated per chat template, and report mean reasoning tokens per candidate.

### Gaps
- I found no formal evaluation guideline from a standards body or lab that prescribes how to equalise thinking budgets; the evidence is research papers. The NIST draft may cover reporting of such settings, but I could not confirm it from the pages retrieved.

## 6. Rubric-based LLM-as-judge scoring versus answer keys

### Takeaway
LLM judges can agree with experts about as well as experts agree with each other, but only with detailed, modular rubrics on well-specified criteria; they carry systematic position and self-preference biases and are prompt-sensitive. For a "reasoning" screen, where correct answers can be made checkable, answer-key scoring is preferable; rubric judging belongs to the later drafting-quality battery and needs human calibration.

### Cited Findings
- Position bias across 15 judges is not due to random chance, varies by judge and task, and is strongly affected by the quality gap between candidates (largest when candidates are close). — [Judging the Judges: Position Bias in LLM-as-a-Judge](https://arxiv.org/html/2406.07791v9)
- A 2026 preprint argues that standard metrics cannot separate self-preference from genuine quality and describes judges that recognise quality yet systematically favour their own outputs. (snippet only) — [arXiv 2604.23178](https://arxiv.org/html/2604.23178)
- A systematic evaluation found prompt templates significantly affect judge performance and reported mediocre alignment between tested LLM judges and humans. (snippet only) — [Systematic Evaluation of LLM-as-a-Judge in LLM Alignment Tasks](https://arxiv.org/html/2408.13006v1)
- Legal-domain evidence (all snippet only): closed-source judges reached Krippendorff's alpha of about 0.62 to 0.74 with lawyers under modular rubrics, smaller open-weight judges scored lower, and coarse Likert scoring limited agreement. — [Evaluating Legal Reasoning Traces with Legal Issue Tree Rubrics](https://arxiv.org/pdf/2512.01020)
- Human baselines on rubric items are themselves modest: attorneys matched the majority label on 83.4% of items with Cohen's kappa 0.644 in one benchmark; 79.36% agreement and kappa 0.589 in another. — [Legal Research Bench](https://arxiv.org/pdf/2610.00609); [LexRubric](https://arxiv.org/pdf/2606.09389)
- On rubric-silent items a human expert panel split (alpha = -0.34) while LLM judges converged (alpha = 0.68); selecting a judge by agreement with a human panel bakes in the majority reading. Agreement is highest on structured criteria and lowest on presentation and form. — [arXiv 2605.25240](https://arxiv.org/html/2605.25240v1)
- In the 445-benchmark review, 81.3% of benchmarks use exact match at least partly and only 17.1% use an LLM judge at all (3.1% exclusively). — [Measuring what Matters](https://arxiv.org/html/2511.04703v1)
- The live benchmark cited above was designed so every question has an objective ground truth specifically to avoid an LLM judge. — [LiveBench](https://arxiv.org/abs/2406.19314v2)

### Inferences
- Position bias being largest when candidates are close is the worst case for this use: 18 similar candidates, small expected gaps.
- Judging "reasoning capability by rubric" stacks an ill-defined construct (section 2) on a noisy, biased instrument. Constraint-satisfaction, multi-hop and consistency items can be written with machine-checkable answers, so there is no need for a judge at the screen stage.
- If a judge is ever used here: it must not be one of the candidates or share a family with any candidate (self-preference), order must be randomised or both orders run, rubric items should be binary and modular, and a human-labelled subset is needed to report agreement.
- Even-handedness across political sides is a criterion where judge bias would be hardest to detect; this argues for keeping judge-based scoring out of the screen and validating it carefully in the later battery.

### Gaps
- Quantitative self-preference effect sizes were not retrieved (the primary study linking self-preference to self-recognition was only referenced indirectly).
- No source found on LLM-judge reliability for legislative drafting specifically.

## 7. Sample sizes needed to separate 18 candidates

### Takeaway
Detecting a 3-point accuracy difference takes roughly 1,000 questions; a few hundred items can only separate candidates that differ by around 8 to 13 points even with paired analysis. A small screen can support a coarse floor, not a ranking.

### Cited Findings
- Standard error of a binary-scored eval is sqrt(p(1-p)/n); report it with the mean; use clustered standard errors when questions share a passage or template (naive errors were up to about 3 times too small in one real case). — [Adding Error Bars to Evals](https://arxiv.org/html/2411.00640v1)
- Compare models on the same questions using paired differences; variance falls whenever per-question scores are positively correlated (correlation 0.5 cut variance by about a third in the paper's example). Report pairwise differences, their standard errors and the score correlation. — [Adding Error Bars to Evals](https://arxiv.org/html/2411.00640v1)
- Power analysis worked example: detecting a 3-point difference at alpha 0.05 and 80% power needs about 969 questions; the paper suggests new evals have at least about 1,000. A second example: with n = 198, the minimum detectable effect was 13.2% with one sample per question and 7.5% with ten resamples per question. — [Adding Error Bars to Evals](https://arxiv.org/html/2411.00640v1)
- Resampling each question K times reduces variance (up to a ceiling); do not lower temperature just to reduce variance. A 164-question eval has a standard error of about 3%. — [Adding Error Bars to Evals](https://arxiv.org/html/2411.00640v1)
- A 2025 position paper argues CLT-based intervals "usually dramatically underestimat[e] uncertainty" for evals with fewer than a few hundred datapoints and recommends alternative frequentist and Bayesian intervals. — [Don't use the CLT in LLM evals with fewer than a few hundred datapoints](https://arxiv.org/abs/2503.01747)
- Only 16.0% of reviewed benchmarks report any statistical testing or uncertainty. — [Measuring what Matters](https://arxiv.org/html/2511.04703v1)
- Benchmark-level standard errors in one GGUF study were 0.4 to 1.2 points, comparable to the quantisation effects being measured. — [Which Quantization Should I Use?](https://arxiv.org/html/2601.14277v1)

### Inferences
- My arithmetic from the cited formula, at 70% accuracy: 95% half-width is about ±9.0 points at n = 100, ±6.4 at n = 200, ±4.0 at n = 500, ±2.8 at n = 1,000.
- 18 candidates give 153 pairwise comparisons. Without multiple-comparison correction about 7 or 8 pairs would look "significantly different" at the 5% level by chance alone; with correction the detectable gap grows further.
- Each item in the real setting is expensive (48K-token input, 20B to 70B model). A 1,000-item long-context probe times 18 candidates is a large compute bill; a 100 to 200 item probe gives a minimum detectable difference near 10 points. That resolution is enough to drop clear outliers and not enough to pick the top three.
- Consequence for design: pre-register a single floor threshold (for example, "drop candidates whose upper confidence bound is below the pool median"), use paired analysis and exact (non-CLT) intervals, and state in advance that the screen will not be used to rank survivors.

### Gaps
- The second cited paper's specific recommended interval methods were not confirmed beyond "alternative frequentist and Bayesian"; I could not verify from the abstract whether it names Wilson or Clopper-Pearson intervals.

## 8. What established frameworks and guidance recommend

### Takeaway
Guidance converges on: start from the evaluation objective, choose or build measures that match the construct of interest, state the limits of generalisation, and report uncertainty. None of the guidance I retrieved recommends a general-capability benchmark as a required screen before task-specific evaluation; the nearest support is that automated benchmarks are a useful tool when the task is structured and verifiable and resources are limited.

### Cited Findings
- NIST's Center for AI Standards and Innovation released an initial public draft, NIST AI 800-2 "Practices for Automated Benchmark Evaluations of Language Models", on 30 January 2026 (comments closed 31 March 2026). It is voluntary, and organised as: defining evaluation objectives and selecting benchmarks; implementing and running evaluations; analysing and reporting results. It states automated benchmarks "cannot meet all AI evaluation objectives" but are useful when time, expertise or resources are limited. — [NIST AI 800-2 draft page](https://www.nist.gov/node/1905466)
- Press summaries of the draft say it holds that automated benchmarks work best when tasks are structured, verifiable and stable over time and less well for subjective or dynamic evaluations, and that organisations should make qualified claims and avoid generalising benchmark outcomes beyond their intended scope. (secondary source) — [ExecutiveGov summary](https://www.executivegov.com/articles/nist-guidance-ai-benchmark-evaluations)
- A companion NIST publication (AI 800-3) introduces a formal framework for interpreting benchmark results and measuring uncertainty. (snippet only) — [NIST CAISI guidelines](https://nist.gov/caisi/guidelines)
- The NeurIPS 2025 construct-validity review supplies an eight-item checklist (listed in section 1) intended for both designing and auditing benchmarks. — [Measuring what Matters](https://arxiv.org/html/2511.04703v1)
- A lab-published statistics guide recommends standard errors, clustered errors, paired comparisons and power analysis before running an eval to check it can detect the difference of interest. — [Adding Error Bars to Evals](https://arxiv.org/html/2411.00640v1); [accompanying post](https://www.anthropic.com/engineering/statistical-approach-to-model-evals)
- Practitioner writing (opinion, not authoritative) consistently advises choosing models on evaluations built from one's own input distribution and success criteria, with objective automated checks for structure and rule conformance and human review for nuanced judgement. — [Task-Specific LLM Evals that Do & Don't Work](https://eugeneyan.com/writing/evals); [Why Custom Evals Matter](https://randalolson.com/2025/12/22/why-custom-evals-matter-for-production-llms/)

### Inferences
- Applying the NIST structure: the step should begin from a written objective ("which candidates cannot hold N simultaneous constraints over a 48K-token input as served") and a benchmark chosen to match it. "Judge general reasoning" is not an objective in that sense.
- Applying the construct-validity checklist to the proposed step, it currently fails items 1 (phenomenon undefined), 2 (would also measure format handling, budget fit and quantisation robustness), 5 (contamination, if public sets are used) and 6 (sample size). A redesigned probe can pass all of these.
- A defensible form of the step, consistent with every section above: (a) name it a "long-context constraint-reasoning probe", not a reasoning-capability assessment; (b) privately generated items with machine-checkable answers, embedded in task-length context; (c) run on the served Q4_K_M GGUF through the production runtime and template; (d) fixed, reported token budget with truncation counted separately; (e) paired analysis with exact intervals; (f) used only as a pre-registered floor; (g) later, check its rank correlation with the task battery and report it, which converts the screen from an assumption into a measured validity result.
- The cost of skipping the step is low: the task-specific battery will measure the property that actually matters. The main practical argument for doing something now is to cut 18 candidates before the expensive battery is built and run, and that argument is about compute, not validity.

### Gaps
- I did not read the full NIST AI 800-2 draft PDF, so its exact wording on benchmark selection, generalisation, uncertainty and reporting of inference settings is unconfirmed; I also could not confirm whether a final version has been issued.
- No guidance from the UK AI Security Institute (Inspect documentation), OpenAI or Google was retrieved. Their positions are not represented here and should not be assumed.
- No guidance document was found that directly addresses "general capability benchmark as a screen before task-specific evaluation" as a named practice, for or against.
