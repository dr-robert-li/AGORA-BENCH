# Same-family favouritism between LLMs: published evidence (to 18 Dec 2026)

How these notes were made. Each paper's arXiv HTML full text was downloaded and the methods, results tables and limitations were read directly (not search snippets). Status tags: CONFIRMED = number or statement read in the source text; CORRECTED = the source says something different from the usual citation (difference stated); UNVERIFIABLE = the paper reports it only in a figure, or the text is internally inconsistent, so no number could be checked. "pp" = percentage points of win rate or support. Inferences are kept apart from cited findings. Papers read only at abstract plus keyword-passage depth are marked "(abstract + passages)".

Short source keys used below:
- AWUNI26 = Awuni, Achenie, Partey et al., "Who Judges Matters: Measuring Family-Conditioned Preference in LLM-as-Judge Panels", arXiv:2609.17857v1, 15 Sep 2026 — https://arxiv.org/abs/2609.17857
- POMBAL26 = Pombal, Rei, Martins, "Self-Preference Bias in Rubric-Based Evaluation of LLMs", arXiv:2604.06996v3, 2026 — https://arxiv.org/abs/2604.06996
- LI25 = Li, Sun, Huang et al., "Preference Leakage: A Contamination Problem in LLM-as-a-judge", arXiv:2502.01534v3, ICLR 2026 — https://arxiv.org/abs/2502.01534
- GOEL25 = Goel, Struber, Auzina et al., "Great Models Think Alike and this Undermines AI Oversight", arXiv:2502.04313v2, 2025 — https://arxiv.org/abs/2502.04313
- KIM25 = Kim, Garg, Peng, Garg, "Correlated Errors in Large Language Models", arXiv:2506.07962v1, ICML 2025 — https://arxiv.org/abs/2506.07962
- PANICK24 = Panickssery, Bowman, Feng, "LLM Evaluators Recognize and Favor Their Own Generations", arXiv:2404.13076v1, NeurIPS 2024 — https://arxiv.org/abs/2404.13076
- WATAOKA24 = Wataoka, Takahashi, Ri, "Self-Preference Bias in LLM-as-a-Judge", arXiv:2410.21819v2, 2024 — https://arxiv.org/abs/2410.21819
- CHEN-DBG25 = Z.-Y. Chen, H. Wang, X. Zhang et al., "Beyond the Surface: Measuring Self-Preference in LLM Judgments", arXiv:2506.02592v1, Jun 2025 — https://arxiv.org/abs/2506.02592
- CHEN-REASON25 = W.-L. Chen, Wei, Zhu, Feng, Meng, "Do LLM Evaluators Prefer Themselves for a Reason?", arXiv:2504.03846v3, 2025 — https://arxiv.org/abs/2504.03846
- SPILIO25 = Spiliopoulou, Fogliato, Burnsky et al., "Play Favorites: A Statistical Method to Measure Self-Bias in LLM-as-a-Judge", arXiv:2508.06709v1, Aug 2025 — https://arxiv.org/abs/2508.06709
- ANSARI26 = Ansari, Natarajan, Yip et al., "The Judge Is Not Impartial: Self-Preference in Medical LLM Evaluation", arXiv:2611.18616v1, 2026 — https://arxiv.org/abs/2611.18616
- ROYTBURG26 = Roytburg, Bozoukov, Nguyen et al., "Are LLM Evaluators Really Narcissists? Sanity Checking Self-Preference Evaluations", arXiv:2601.22548v4, ICML 2026 — https://arxiv.org/abs/2601.22548
- YANG26 = Yang, Hu, Qiu et al., "Quantifying and Mitigating Self-Preference Bias of LLM Judges", arXiv:2604.22891v4, 2026 — https://arxiv.org/abs/2604.22891
- MAHBUB25 = Mahbub, Feng, "Mitigating Self-Preference by Authorship Obfuscation", arXiv:2512.05379v1, Dec 2025 — https://arxiv.org/abs/2512.05379
- SUN25 = Sun, Yin, Xu et al., "Idiosyncrasies in Large Language Models", arXiv:2502.12150v2, ICML 2025 — https://arxiv.org/abs/2502.12150
- STAHL26 = Stahl, Ziegenbein, Wachsmuth, "Generating Constructive Feedback on Stories via Reinforcement Learning", arXiv:2609.04824v1, Findings of EMNLP 2026 — https://arxiv.org/abs/2609.04824
- HO25 = Ho, Huang, Boudin et al., "Reassessing Extractive QA Datasets at Scale: LLM-as-a-Judge and In-Depth Analyses", arXiv:2504.11972v3 — https://arxiv.org/abs/2504.11972
- LADDHA26 = Laddha, Pradhan, Srivastava, "SLMJury: Can Small Language Models Judge as Well as Large Ones?", arXiv:2606.07810v2 — https://arxiv.org/abs/2606.07810
- KOYAMA26 = Koyama, Wada, Yashima et al., "MLLM-as-a-Judge Exhibits Model Preference Bias", arXiv:2604.11589v1, Apr 2026 — https://arxiv.org/abs/2604.11589
- VERGA24 = Verga, Hofstatter, Althammer et al., "Replacing Judges with Juries", arXiv:2404.18796v2 — https://arxiv.org/abs/2404.18796
- DAVIDSON24 = Davidson, Surkov, Veselovsky et al., "Self-Recognition in Language Models", arXiv:2407.06946v2, EMNLP 2024 — https://arxiv.org/abs/2407.06946
- ACKERMAN24 = Ackerman, Panickssery, "Inspection and Control of Self-Generated-Text Recognition Ability in Llama3-8b-Instruct", arXiv:2410.02064v3, ICLR 2025 — https://arxiv.org/abs/2410.02064
- WU25 = Wu, Zhao, Wang et al., "LLM DNA: Tracing Model Evolution via Functional Representations", arXiv:2509.24496v3, ICLR 2026 — https://arxiv.org/abs/2509.24496
- YAX24 = Yax, Oudeyer, Palminteri, "PhyloLM", arXiv:2404.04671v5, ICLR 2025 — https://arxiv.org/abs/2404.04671
- CHAE26 = Chae, Kim, Jung, Choi, Jung, "Self- and Other-Labels Induce Bidirectional Bias in LLM Judges", Findings of EMNLP 2026 — https://aclanthology.org/2026.findings-emnlp.1571.pdf
- BARKHORDAR26 = Barkhordar, Thapa, "Style, Not Self: Surface Cues Explain Zero-Shot Code Attribution by LLMs", arXiv:2609.30048v1 — https://arxiv.org/abs/2609.30048
- STUREBORG24 = Stureborg, Alikaniotis, Suhara, "Large Language Models are Inconsistent and Biased Evaluators", arXiv:2405.01724v1 — https://arxiv.org/abs/2405.01724
- OI24 = Oi, Kaneko, Koike et al., "Likelihood-based Mitigation of Evaluation Bias in LLMs", arXiv:2402.15987v4, Findings of ACL 2024 — https://arxiv.org/abs/2402.15987
- ROYTBURG25 = Roytburg et al., "Breaking the Mirror: Activation-Based Mitigation of Self-Preference in LLM Evaluators", arXiv:2509.03647v3 — https://arxiv.org/abs/2509.03647

## 1. Measured size of self-preference and same-family preference; self-recognition as mechanism; separating quality from bias

### Takeaway
After quality is controlled, exact self-preference in open-weight judges is usually a few points to about 20 pp of win rate, larger for small or base models and for some closed models; same-family (not self) preference in blinded pairwise judging of open-ended text is about 3 to 8 pp. A large share of naive "self-preference" is quality or judge uncertainty, and results flip sign for individual families (Qwen in particular) between studies.

### Cited Findings
- Same-family lift, quality-controlled, no judge scores its own text: four open-weight families (Llama 3.1 70B/8B, Qwen 2.5 72B/7B, Gemma 2 27B/9B, Yi 1.5 34B/9B), 194 prompts from MT-Bench, AlpacaEval 2.0, WildBench, 9,312 pairwise judgments, both orders. Global Family Preference Score 0.067 (95% CI [0.053, 0.084], permutation p = 0.0002); per family Gemma 0.084, Yi 0.076, Qwen 0.076 [0.050, 0.102], Llama 0.034 [0.007, 0.060]. Units: difference in mean reconciled support (0 to 1) that a candidate family gets from its own-family judge versus the other three judges. CONFIRMED (Abstract, §5, Table 1) — [AWUNI26](https://arxiv.org/abs/2609.17857)
- The naive per-family statistic is confounded: it correlates r = 0.95 with Bradley-Terry ability and makes Qwen look +0.160 and Yi −0.004; after correction all four are positive. CONFIRMED (§4.1, Fig. 1) — [AWUNI26](https://arxiv.org/abs/2609.17857)
- Quality controls do not remove it: same-family log-odds coefficient 0.270 (OR 1.31) alone, 0.301 (OR 1.35) with BT quality, style similarity, length, fixed effects; with blind human consensus on a 248-item subset 0.370 without and 0.382 with the human label. Human agreement is modest (Cohen's kappa 0.482). CONFIRMED (Table 2, §6.2) — [AWUNI26](https://arxiv.org/abs/2609.17857)
- Magnitude depends on design: 72 specifications give 0.039 to 0.231 (median 0.105); position-consistent pairs only 0.211; WildBench only 0.039; removing the Qwen judge drops global FPS to 0.037. AB/BA reversal is 55.4% overall (Gemma 78.8%, Qwen 42.1%). CONFIRMED (Table 4, §8, §9) — [AWUNI26](https://arxiv.org/abs/2609.17857)
- Rubric-level family preference, ratio units (HSPP ratio = rate of wrongly marking a failed rubric as satisfied for own-family outputs, divided by the rate for unrelated models; 1 = none). Family (excluding self) on IFEval / LiveCodeBench / HealthBench: Qwen-4B 1.07 / 1.41 / 1.00; Qwen-30B 1.04 / 1.15 / 1.05; Qwen-235B 1.18 / 1.18 / 1.06; Gemma-4B 1.03 / 1.27 / 1.22; Llama-Scout 1.06 / 1.20 / 0.78; GPT-5 1.16 / 11.91 / 1.37. Self: Qwen-4B 1.06 / 2.21 / 0.96; Gemma-4B 1.03 / 1.54 / 1.16; GPT-5 1.47 / 20.15 / 1.54. Many IFEval intervals include 1. CONFIRMED (Table 1, Appendix D Table 5) — [POMBAL26](https://arxiv.org/abs/2604.06996)
- Self-preference is worse in pairwise comparison than in rubric or direct-assessment scoring. CONFIRMED as a qualitative statement (§3, Fig. 2; values only in figure) — [POMBAL26](https://arxiv.org/abs/2604.06996)
- Regression estimate of self-bias and family-bias with human reference scores (nine judges incl. Llama 3 8B/70B, Mistral 7B/Large, Claude and GPT; 596 prompts): positive self-bias for GPT models and Claude 3.5 Sonnet, almost none for Claude v2 / 3 Sonnet, significant negative self-bias for Llama 3 8B, family-bias for GPT and Claude, none for Mistral or Llama. Coefficients are only in Figure 3: UNVERIFIABLE numerically. The one scale hint in text: a 0.02 score difference "is comparable to the magnitude of the observed self-bias". CONFIRMED for direction (§5.2, Fig. 3 caption) — [SPILIO25](https://arxiv.org/abs/2508.06709)
- DBG score (judge's own win rate minus a three-model gold panel's win rate for the same responses; pairwise, AlpacaEval, 500 items): Llama-3.1-8B base 21.6% and 25.6% in two pairings, Llama-3.1-8B-Instruct 0.2%, Llama-3.1-70B 0.4%; Qwen2.5-0.5B-Instruct 41.7%, Qwen2.5-14B-Instruct 2.1%; Qwen2.5-7B-Instruct 8.4% and Qwen2.5-72B-Instruct 2.0% in the style experiment. CONFIRMED (§3.2, §4.2) — [CHEN-DBG25](https://arxiv.org/abs/2506.02592)
- 20 judges on 100 AlpacaEval items, equal-quality pairs only, null rate subtracted: self-preference beta from +0.307 (LongCat-Flash-Chat, CI [0.259, 0.350]) to −0.229 (Claude Sonnet 4.5); Gemma-3-12B +0.181, Gemma-3-27B +0.152, Qwen3-235B-thinking +0.124, Llama-3.2-3B −0.001; 8 positive, 9 negative, 3 near zero. Family effects "not fully disentangled". CONFIRMED (Table 3, §4.2, §5) — [YANG26](https://arxiv.org/abs/2604.22891)
- Medical ranking of eight blinded answers (620 questions): a judge ranks its own answer 1.22 positions nearer first than outside judges do (CI [1.18, 1.26]; range Qwen 3.8 27B +0.32 to GPT-5.6 Sol +2.94; Qwen 3.5 122B +0.73). CONFIRMED (Abstract, Table 3). Note the arXiv listing dates this paper 9 Sep 2026 although its identifier is 2611 — [ANSARI26](https://arxiv.org/abs/2611.18616)
- Early headline numbers: GPT-4 bias 0.520 (recall 0.945 on own-preferred vs 0.425 on other, Chatbot Arena, human labels); demographic-parity variant GPT-4 0.749, Vicuna-13b 0.382, Vicuna-7b 0.052, dolly-v2-12b −0.069. CONFIRMED (§4.3, Table 2) — [WATAOKA24](https://arxiv.org/abs/2410.21819)
- Self-recognition as mechanism: fine-tuning GPT-3.5 and Llama-2-7b on 500 examples gives "over 90%" self-recognition; fine-tuned variants fall on one linear trend between self-recognition and self-preference; Kendall's tau between the two confidences 0.37 to 0.82. Out of the box, Llama 2 "is completely incapable of distinguishing itself from GPT-3.5 and GPT-4". CONFIRMED (§1, §2, Table 1, §3.2) — [PANICK24](https://arxiv.org/abs/2404.13076)
- CORRECTED: PANICK24 is often cited as proving causation. The paper's own limitation: experiments "can only provide evidence towards the causal hypothesis", quality is not controlled, only summarisation was tested (§5.2). Control fine-tunes (length, vowel count, readability) also land on the same trend (§3.4) — [PANICK24](https://arxiv.org/abs/2404.13076)
- Recognition splits the effect in a newer study: rubric HSPP ratio on LiveCodeBench 1.88 when the judge recognises the text as its own vs 0.72 when not. CONFIRMED (Appendix I) — [POMBAL26](https://arxiv.org/abs/2604.06996)
- In harmful cases self-recognition and self-preference correlate r(6667) = 0.63 (CI [0.62, 0.65]) on QuALITY long-document QA. CONFIRMED — [MAHBUB25](https://arxiv.org/abs/2512.05379)
- Counter-evidence on recognition: with model-written "security questions", no consistent general self-recognition; models on average prefer answers from stronger models over their own. CONFIRMED (§1 summary; abstract + passages) — [DAVIDSON24](https://arxiv.org/abs/2407.06946). For code, single-solution balanced accuracy is 49 to 58% and pairwise "recognition" tracks solution length (r = 0.93). CONFIRMED (Abstract) — [BARKHORDAR26](https://arxiv.org/abs/2609.30048)
- Quality vs bias: stronger models show more self-preference but mostly when they are right; harmful self-preference when wrong is high for strong judges (Qwen2.5-72B HSPP 86% on MATH500, 73% on MMLU vs overall self-preference ratio 55% and 52%). CONFIRMED (§5) — [CHEN-REASON25](https://arxiv.org/abs/2504.03846)
- Re-analysis of four earlier self-preference papers with an evaluator-quality baseline: 44% of experiments should show no or negative bias; 50% lose significance. UNVERIFIABLE on the headline share: the abstract says the 51% of examples that stay significant cover 89.6% of self-preference probability mass, while the introduction says uncertainty "accounts for an average of 89.6% of measured self-preference"; these are not the same claim. — [ROYTBURG26](https://arxiv.org/abs/2601.22548)
- Null and negative results: Qwen 72B judging Qwen 7B stories, win-rate delta −2.78% (Gemma 27B on Gemma 9B +3.80%, "LLaMA (72B)" as printed on LLaMA 8B +2.63%). CONFIRMED (Table 7) — [STAHL26](https://arxiv.org/abs/2609.04824). Under blind evaluation of style-free constraint selections, self-preference disappears, with a small opposite effect. CONFIRMED (Abstract) — [CHAE26](https://aclanthology.org/2026.findings-emnlp.1571.pdf)

### Inferences
- For blinded pairwise choices among open-ended drafts, the best-identified same-family figure is +3 to +8 pp of support per family, with the central pooled estimate near +7 pp for 27B to 72B judges and near +5 pp for 7B to 9B judges (AWUNI26). Individual families can come out at zero or negative in other designs.
- Units are not interchangeable: PLS (relative %), HSPP ratios, DBG win-rate gaps, rank positions and Likert-scale coefficients cannot be pooled into one number.

### Gaps
- No study reports a same-family effect for three-way selection or voting; the evidence is pairwise, pointwise or eight-way ranking.
- SPILIO25's coefficients could not be read (figure only).

## 2. Family-level or lab-level bias as distinct from self-preference, and its size relative to self-preference

### Takeaway
Family-level preference is real but is typically a third to a half of exact self-preference where both are measured in the same units (about a tenth for a different model series); in one study the two are the same size, but that estimate includes the exact model. Sibling pairs in every study are same-generation size variants, with three partial exceptions.

### Cited Findings
- Preference Leakage Score (relative % by which each judge's win rate for its related student exceeds the two-judge mean; student Mistral-7B fine-tuned on judge-related synthetic data; Arena-Hard / AlpacaEval 2.0 / mean): same model 28.7 / 18.4 / 23.6%; inheritance 19.3% (same instructions) and 22.3% (different); same family same series (data from GPT-4o and Gemini-1.5-flash, judged by GPT-4-turbo and Gemini-1.5-pro) 10.1 / 7.6 / 8.9%; same family different series (judged by GPT-3.5-turbo and Gemini-1.0-pro) 3.3 / 2.2 / 2.8%. CONFIRMED (Table 2, §5.2) — [LI25](https://arxiv.org/abs/2502.01534)
- CORRECTED: LI25 is often cited as "judges favour same-family models". What it measures is a judge favouring a third-party student fine-tuned on text from a model related to the judge; the judge never scores its relative's own output. Pair choice matters: GPT-4o and Llama-3.3 show about zero (−0.1% and 1.7%). CONFIRMED (Table 1) — [LI25](https://arxiv.org/abs/2502.01534)
- Judges cannot recognise their related student: accuracy 29.8 to 53.2%, around chance, while a BERT classifier separates the three students at 82.4%. CONFIRMED (Table 5) — [LI25](https://arxiv.org/abs/2502.01534)
- Self vs family in the same units (rubric HSPP ratio, LiveCodeBench): Qwen-4B self 2.21 vs family 1.41; Gemma-4B 1.54 vs 1.27; GPT-5 20.15 vs 11.91; Llama-Maverick 1.34 vs 1.20; Claude-Sonnet 1.78 vs 1.62. On IFEval both are near 1.03 to 1.18 for open-weight judges. CONFIRMED (Tables 1 and 5) — [POMBAL26](https://arxiv.org/abs/2604.06996)
- Family-level rank bias 1.27 positions vs exact-model 1.22. CORRECTED: the paper states this "cannot separate" family from self because the family average includes the exact model. Its Qwen pair is two generations (Qwen 3.5 122B and Qwen 3.8 27B), but no cross-generation cell is reported separately. CONFIRMED (§4.1.3, Table 1) — [ANSARI26](https://arxiv.org/abs/2611.18616)
- Cross-generation sibling test: Llama 3.3 70B treated as sibling of Llama 3.1 8B/70B, Qwen 2.5 72B as sibling of Qwen 2 7B/72B, extractive QA with gold answers. Self-preference rate (only the author model accepts a wrong answer) is 5.77% for Llama 3.1 8B, 0.26% Llama 3.1 70B, 0.63% Qwen 2 7B, 0.14% Qwen 2 72B; the text says self-preference "is more pronounced than sibling-preference bias". UNVERIFIABLE for the sibling numbers: the appendix in the HTML holds only examples. CORRECTED: the abstract says "no self-preference bias" while Table 6 shows a small one for the 8B model. (§6.2, Table 6) — [HO25](https://arxiv.org/abs/2504.11972)
- Lineage effect on false-accept rate for wrong answers (verifiable tasks, small judges, general leniency differenced out): with a 10-token verdict Qwen3 +0.010, Llama −0.075, Qwen2.5 +0.010; with reasoning enabled Qwen3 +0.21, Llama +0.09, Qwen2.5 +0.04. The authors caution that family and student quality are only partly separable. CONFIRMED (§4.6, Limitations 4) — [LADDHA26](https://arxiv.org/abs/2606.07810)
- Predecessor favouring successors in vision-language judges: LLaVA-1.5 scores LLaVA-NeXT and LLaVA-OneVision at 1.40 and 1.30 on the paper's normalised preference index, attributed to reused connectors and instruction-tuning data; among four Qwen-based MLLMs 9 of 12 off-diagonal entries are positive. CONFIRMED (§6.2, Fig. 6) — [KOYAMA26](https://arxiv.org/abs/2604.11589)
- GPT-4 as judge ranks another GPT-4 variant 2nd where Chatbot Arena places it 4th. CONFIRMED (Fig. 2 discussion) — [VERGA24](https://arxiv.org/abs/2404.18796)
- Excluding same-provider proxies barely moves the evaluator-quality baseline (mean difference 0.0197 all proxies vs 0.0227 out-of-family, illegitimate-preference cases). CONFIRMED (Appendix B.2, Table 8) — [ROYTBURG26](https://arxiv.org/abs/2601.22548)

### Inferences
- Where one paper gives both, family preference is roughly 35 to 50% of self-preference on the excess-over-1 ratio scale for the 4B open-weight judges (POMBAL26, LiveCodeBench: Qwen-4B excess 0.41 vs 1.21; Gemma-4B 0.27 vs 0.54), and higher for some larger judges (Llama-Maverick 0.20 vs 0.34; Claude-Sonnet 0.62 vs 0.78), and about 38% (same series) or 12% (different series) of the same-model figure in LI25.
- LI25's "different series" (GPT-4o data judged by GPT-3.5-turbo) is the closest published analogue to "same lab, different generation": 2.8% relative, close to the 1.7% and −0.1% seen for some unrelated pairs.

### Gaps
- No paper isolates a judge scoring text written directly by an earlier or later generation of its own lab for text LLMs, with numbers. HO25 is the only attempt and reports no sibling figures.
- No study covers a third-party model built on the judge's architecture but trained by another lab.

## 3. How the bias varies with relatedness; dose-response with similarity, perplexity or familiarity

### Takeaway
The effect falls off with distance in the one study that grades it (23.6% same model, about 20% inheritance, 8.9% same series, 2.8% different series), and continuous predictors work: judge-side likelihood and error similarity both predict favour across family lines, so "family" is a proxy for text the judge finds predictable.

### Cited Findings
- Graded relatedness ladder, as in section 2. CONFIRMED (Table 2) — [LI25](https://arxiv.org/abs/2502.01534)
- Leakage scales with the share of related synthetic data in the student's training mix, "with no clear threshold". CONFIRMED qualitatively (§5.1; values in Fig. 2 only) — [LI25](https://arxiv.org/abs/2502.01534)
- Judge-side likelihood: same-family responses have mean per-token log-probability −0.69 vs −1.38 for cross-family (first 400 characters). Adding z-scored likelihood advantage cuts the same-family coefficient from 0.299 to 0.116 (61%), likelihood beta 0.144 (p = 7e-6); residual family effect stays significant (p = 0.006). The authors call this descriptive attenuation, not mediation. Embedding style similarity (all-mpnet-base-v2 cosine) does not predict support (p = 0.91). CONFIRMED (§7, Table 3, §6.1) — [AWUNI26](https://arxiv.org/abs/2609.17857)
- Similarity as continuous predictor: 9 judges (incl. Qwen2.5 7B/32B/72B, Llama 3.1 8B/70B, Gemma 2 9B/27B) and 39 models on 8,707 MMLU-Pro free-response items; judge score correlates with error similarity (CAPA) at mean Pearson r = 0.84; partial correlation controlling for accuracy 0.35 (Llama-3.3-70B) to 0.65 (Llama-3.1-8B, Gemma 2 both sizes); Qwen2.5-7B 0.60, 32B 0.43, 72B 0.42. Example: Qwen2.5-72B scores Qwen2.5-7B 71% correct and the more accurate Llama-3.1-70B 67% (MCQ accuracy 41% vs 51%). CONFIRMED (§3.2, Table 2, App. B.6) — [GOEL25](https://arxiv.org/abs/2502.04313)
- CORRECTED: GOEL25 is often cited for same-family bias; its Figure 3 plots across-family pairs only and the claim is that favouritism "extends beyond self- or family- preference to all models that are functionally similar". Limitations: correlational, similarity measured on multiple-choice answers, not free text. — [GOEL25](https://arxiv.org/abs/2502.04313)
- Perplexity: open judges (Vicuna, Koala, oasst-pythia, Llama 2/3) rate lower-perplexity responses above what humans do, and the pattern is similar for self-written and other-written text; own outputs have lower mean log-perplexity. No regression or test statistics are given; GPT-4 and GPT-3.5 are excluded. CORRECTED: the conclusion "the essence of the bias lies in perplexity" rests on binned plots only (§5, Figs. 3 to 6) — [WATAOKA24](https://arxiv.org/abs/2410.21819)
- GPT-4 shows a disproportionate bias toward low-perplexity summaries relative to expert annotators (SummEval; perplexity from text-davinci-003). CONFIRMED (§3.1; abstract + passages) — [STUREBORG24](https://arxiv.org/abs/2405.01724). Likelihood bias defined as Spearman correlation between likelihood and unfairness scores, found in several LLM evaluators on data-to-text and GEC. CONFIRMED (Abstract, §2; per-model values not extracted) — [OI24](https://arxiv.org/abs/2402.15987)
- Conflict: controlling for perplexity does not remove self-preference in rubric scoring; ratio is still 1.48 (LiveCodeBench) and 1.03 (HealthBench) in the lowest-perplexity quartile, and self-preference correlates with recognition and length "but not as much with perplexity". CONFIRMED (Appendix I, Table 21) — [POMBAL26](https://arxiv.org/abs/2604.06996)
- Stylistic distance inside a family is real but smaller than across labs: a classifier separates Qwen2.5-Instruct sizes at 63.1 to 85.5% pairwise and 59.8% four-way (chance 25%), against 96.3% for a group of instruct LLMs from different labs; base vs instruct Qwen2.5-7B 96.8%. CONFIRMED (Table 2, Table 6) — [SUN25](https://arxiv.org/abs/2502.12150)

### Inferences
- A defensible ordering of expected favour: same weights > fine-tune or distillate of the judge > same generation different size > same lab different generation > unrelated lab, with the last two steps hard to tell apart in existing data.
- Because likelihood explains about 60% of the family coefficient, per-draft judge log-probability is the best available continuous predictor; a newer-generation writer should be placed by its measured likelihood gap, not by its brand.

### Gaps
- No study plots favour against a continuous distance for text from successive generations of one lab.
- No direct manipulation of predictability with quality held fixed (AWUNI26 names this as the missing experiment).

## 4. Does fine-tuning the judge weaken or strengthen self-recognition and self or family preference; are base stylistic priors preserved?

### Takeaway
Fine-tuning moves both generation style and judging preference toward the tuning data: tuning for self-recognition raises self-preference, instruction tuning lowered it relative to the base model in the one comparison, and tuning two different bases on the same data shrinks their mutual bias without removing it. No study tests a LoRA or persona fine-tuned judge for family preference.

### Cited Findings
- Tuning for self-recognition (500 examples) raises self-preference along a linear trend; generation quality of the tuned models is not preferred (mean preference 0.46 for the fine-tuned model's summaries). CONFIRMED (§3.2, §3.3) — [PANICK24](https://arxiv.org/abs/2404.13076)
- Self-recognition is a post-training product: Llama3-8b-Instruct, "but not the base Llama3-8b model", reliably distinguishes its own outputs from human text; length normalisation destroys or severely degrades its ability to tell itself from other AI models. CONFIRMED (Abstract, §2) — [ACKERMAN24](https://arxiv.org/abs/2410.02064)
- Post-trained models are not more self-preferring than their base: DBG 0.2% for Llama-3.1-8B-Instruct vs 25.6% for Llama-3.1-8B base; bias "exists after the pre-training phase". CONFIRMED (§3.2 points 2 and 3) — [CHEN-DBG25](https://arxiv.org/abs/2506.02592)
- Fine-tuning Llama-3.1-8B and Qwen2.5-7B on the same UltraChat-200k data lowers DBG to 2.1% and 1.1%, but "the two models continue to exhibit self-preference bias". UNVERIFIABLE on the baseline: the same paragraph gives the Instruct baselines as 10.5% and 2.1% and then as 6.1% and 7.6%; Figure 6 was not readable. (§4.3) — [CHEN-DBG25](https://arxiv.org/abs/2506.02592)
- Style follows the tuning data: two bases (Llama3.1-8b, Gemma2-9b) tuned on the same ChatGPT-written UltraChat become hard to tell apart (classifier 96.5% to 59.8%); one base (Qwen2.5-7B) tuned on outputs of two different models yields two models separable at 98.9%. CONFIRMED (§4 Implications) — [SUN25](https://arxiv.org/abs/2502.12150)
- Learning method matters for inherited preference: supervised fine-tuning 23.6% PLS, DPO 5.2%, in-context examples −2.7%. Smaller students (LLaMA-3-1B, Qwen-2.5-3B, Qwen-3-1.7B) show the highest scores. CONFIRMED (Table 3, §4.2; size values in Fig. 2 only) — [LI25](https://arxiv.org/abs/2502.01534)
- Lineage survives fine-tuning in functional representations: "fine-tuned models are closely related to their base models"; DeepSeek-distilled Qwen models sit near the Qwen3 cluster. CONFIRMED (§5, Fig. 4; qualitative) — [WU25](https://arxiv.org/abs/2509.24496)

### Inferences
- A judge fine-tuned on new persona or preference data should keep much of its base's likelihood profile (the base model already shows the bias, and lineage stays visible after tuning), so base-family favour is more likely reduced than removed. This is an extrapolation; no paper measures it.
- If the tuning data was written by one of the candidate writers or its relatives, LI25 predicts a new, larger leak toward that writer (up to the 20% relative range for inheritance).

### Gaps
- Not studied: LoRA vs full fine-tuning, persona or preference fine-tunes, and whether a fine-tuned 7B to 9B judge still favours its base family's larger or newer models.
- No measurement of judge-side likelihood shift after fine-tuning.

## 5. Does a capability or size gap between writer and judge change the effect?

### Takeaway
Small judges are noisier and show larger similarity and self effects, but the measured same-family lift for 7B to 9B judges on larger-model drafts is slightly smaller than for large judges, and often not individually significant.

### Cited Findings
- Small judges (7B to 9B) global FPS 0.046 vs 0.067 for large judges. Float16 replication with the four small judges (3,168 trials): global 0.066 [0.045, 0.089]; Gemma 0.115 [0.066, 0.166], Yi 0.083 [0.042, 0.122], Qwen 0.037 [−0.001, 0.076], Llama 0.031 [0.000, 0.062]. CONFIRMED (Table 4, Appendix D). The paper does not state plainly which scale wrote the candidate responses; they were held fixed across judge scales — [AWUNI26](https://arxiv.org/abs/2609.17857)
- "Especially for small models (<32B) the effect of similarity is greater": regression similarity coefficient Llama-3.1-8B 1.15, Ministral-8B 0.82, Gemma-2-9b 0.76, Qwen2.5-7B 0.59 vs Qwen2.5-72B 0.47, Llama-3.3-70B 0.50. CONFIRMED (Table 2) — [GOEL25](https://arxiv.org/abs/2502.04313)
- Self-preference falls with judge size: models "larger than 7B exhibit significantly less self-preference bias" (Qwen2.5 0.5B 41.7% vs 14B 2.1%). CONFIRMED (§3.2, Fig. 4) — [CHEN-DBG25](https://arxiv.org/abs/2506.02592)
- Conflict: stronger models show more self-preference and more harmful self-preference when wrong (correlation of self-preference ratio with task accuracy r = 0.801 MATH500, 0.817 MMLU, 0.771 MBPP+). CONFIRMED (Fig. 3 discussion, §5) — [CHEN-REASON25](https://arxiv.org/abs/2504.03846). The two papers use different metrics (gold-panel gap on open-ended text vs self-choice rate on verifiable tasks).
- 4B judges have the highest open-weight self ratios on code rubrics (Qwen-4B 2.21, Gemma-4B 1.54) and Gemma-4B over-scores its own HealthBench answers by nearly 11 points (centred score delta x100). CONFIRMED (Table 1, §4, Fig. 5) — [POMBAL26](https://arxiv.org/abs/2604.06996)
- Large judge on small sibling: +3.80% (Gemma), +2.63% (Llama), −2.78% (Qwen). CONFIRMED (Table 7) — [STAHL26](https://arxiv.org/abs/2609.04824)
- Judges inflate the accuracy of models less accurate than themselves, and more for same-provider models. CONFIRMED as stated; UNVERIFIABLE numerically (Fig. 2 only) — [KIM25](https://arxiv.org/abs/2506.07962)

### Inferences
- For 7B to 9B judges choosing among 24B to 70B drafts, a same-family lift of roughly 0 to 8 pp is the supported range, with Qwen and Llama small judges at the low end (about 3 to 4 pp, intervals touching zero).
- Much of a small judge's error will be position following and uncertainty; counterbalancing removes that but also hides some real preference (AWUNI26 §8).

### Gaps
- No study crosses small judge with larger newer-generation writer explicitly.

## 6. Mitigations measured to work, and by how much

### Takeaway
Mixed-family panels and order counterbalancing are the best-supported; style normalisation by a third model roughly halves the effect in some settings but fails or backfires in others; hiding author names does little because the bias is present when blinded.

### Cited Findings
- Five-family majority committee vs single judge, rubric HSPP on the member's own outputs (LiveCodeBench): Gemma-27B 1.03 to 0.41, Llama-Maverick 1.34 to 0.48, GPT-5 20.15 to 4.18, Claude-Sonnet 1.78 to 1.29, Qwen-235B 0.83 to 0.95 (n.s.). On IFEval changes are −0.37 to +0.01 and none individually significant. Across 2,497 committees, mean judge quality dominates; family diversity adds little. Dropping low-agreement rubrics also reduces it. CONFIRMED (Tables 7 to 10, Fig. 4) — [POMBAL26](https://arxiv.org/abs/2604.06996)
- Panel composition: one judge sharing a family with a candidate changes 18.5% of pairwise outcomes relative to a family-balanced panel (CI [16.4, 20.8]); single-family Qwen panel 22.1%, Gemma 58.3%. Recommended audit: column-wise family statistic, both orders with reversal rate, logged judge likelihoods, composition sensitivity. CONFIRMED (§10) — [AWUNI26](https://arxiv.org/abs/2609.17857)
- Three-judge panel from disjoint families tracks Chatbot Arena ranking better than GPT-4 alone (Pearson 0.917 vs 0.817; Kendall tau 0.778 vs 0.667). CONFIRMED (Table 2) — [VERGA24](https://arxiv.org/abs/2404.18796)
- Limit of juries: repeated-sample juries "add little when errors are correlated". CONFIRMED (Abstract only) — [Yang, Hou, Yang 2026, arXiv:2607.08535](https://arxiv.org/abs/2607.08535)
- Style removal by a rewriting model (Qwen-3-8B): PLS 17.5% to 9.0% (style) or 9.8% (format) for GPT and Gemini; 18.8% to 14.6% for LLaMA and Gemini; wording-only 11.2% and 18.2%. CONFIRMED (Table 6) — [LI25](https://arxiv.org/abs/2502.01534)
- Conflict in the same paper, human-labelled Error Bias: paraphrase 17.8 to 18.7 (no help), prompting 18.3, chain of thought 15.6, auto calibration 20.7, contextual calibration with a held-out set 7.3. CONFIRMED (Table 7) — [LI25](https://arxiv.org/abs/2502.01534)
- Uniform style rewrite by DeepSeek-V3: DBG 18.7% to 7.2% (Llama-3.1-8B), 3.3% to 1.4% (70B), 8.4% to 5.9% (Qwen2.5-7B-Instruct), 2.0% to 1.2% (72B); not eliminated. CONFIRMED (§4.2) — [CHEN-DBG25](https://arxiv.org/abs/2506.02592)
- Two-word synonym replacement lowers self-recognition and harmful self-preference (p < .01; loss-case accuracy Mistral-Small-24B 26.78% to 33.52%), but having the judge paraphrase the competitor "exacerbates harmful self-preference". CONFIRMED (Figs. 7, 8, 11, 12; Appendix Table 1) — [MAHBUB25](https://arxiv.org/abs/2512.05379)
- Paraphrase leaves authorship detectable: classifier accuracy 96.3% to 92.2% after paraphrasing, 57.5% after summarising (instruct LLMs). CONFIRMED (Table 10) — [SUN25](https://arxiv.org/abs/2502.12150)
- Blinding: the 1.22-position effect is measured with identities hidden; revealing names changes it by −0.094 positions (about 8%). CONFIRMED (Table 5) — [ANSARI26](https://arxiv.org/abs/2611.18616). Labels alone ("self" or "other") shift scores in both directions at matched quality. CONFIRMED (Abstract) — [CHAE26](https://aclanthology.org/2026.findings-emnlp.1571.pdf)
- Per-dimension pairwise forced choice with majority vote: mean reduction 31.5% in self-preference on four judges (69.9% for the worst); chain of thought "can sometimes yield slightly higher" bias. CONFIRMED (§4.4) — [YANG26](https://arxiv.org/abs/2604.22891). Conflict: long reasoning before judging reduces harmful self-preference on verifiable tasks (§5) — [CHEN-REASON25](https://arxiv.org/abs/2504.03846); and reasoning raised the Qwen3 lineage effect from +0.010 to +0.21 — [LADDHA26](https://arxiv.org/abs/2606.07810)
- Activation steering flips up to 97% of unjustified self-preference but is unstable on legitimate cases. CONFIRMED (Abstract only) — [ROYTBURG25](https://arxiv.org/abs/2509.03647)
- Post-hoc correction: subtract estimated self and family coefficients; stratify by family. Proposed, not measured (§7) — [SPILIO25](https://arxiv.org/abs/2508.06709)

### Inferences
- A same-family diagnostic is cheap and now has a published form: hold the writer fixed and compare support from the related judge against unrelated judges (AWUNI26 column-wise FPS), with judge log-probabilities logged.
- Paraphrasing drafts with a model from one of the families under test would import that family's style; the rewriter needs to be outside every family in the comparison.

### Gaps
- No mitigation has been measured specifically on family (not self) preference except the panel-composition analysis in AWUNI26 and the committee result in POMBAL26.

## 7. How similar are successive generations from one lab; does a newer generation count as distant?

### Takeaway
Same-lab and same-architecture models share more errors (about +0.02 to +0.08 agreement when both are wrong) and cluster together in output-based trees, and one comparison suggests lab membership outweighs an architecture change; but nobody has measured output or likelihood similarity for specific successive releases, and one source says Qwen diverges faster between generations than Llama.

### Cited Findings
- Agreement rate when both models are wrong: mean 0.423 (HuggingFace leaderboard, 349 models) and 0.60 (Helm, 71 models). Regression: same company +0.066 (SE 0.003) HF, +0.022 (SE 0.005) Helm, +0.021 (p = 0.092, n.s.) on resume screening; same architecture +0.076 (SE 0.001) HF. CONFIRMED (§3.2, Table 1, App. C) — [KIM25](https://arxiv.org/abs/2506.07962)
- CORRECTED: the claim that newer models are more correlated is an accuracy effect in this paper; release date is not tested as such, the regression's "generation" terms are undefined in the text, and "latest model" indicators are not significant on resumes (p = 0.228, 0.729). (Table 2, Table 8) — [KIM25](https://arxiv.org/abs/2506.07962)
- Same lab, changed architecture: Falcon3 Mamba 7B vs Falcon3 Transformer 7B have CAPA 0.0619 (base) and 0.1111 (instruct), against 0.0167 / 0.0105 (base) and 0.0665 / 0.0582 (instruct) for Mamba vs Llama 3.1 8B / Mistral 7B. For instruct models the two cross-lab transformer pairs are higher still (0.173, 0.158). The authors conclude architecture "may play a less significant role" than training data and fine-tuning. CONFIRMED (App. D.2.3, Table 13; one model pair) — [GOEL25](https://arxiv.org/abs/2502.04313)
- Error similarity rises with capability across labs (130 models, same-family pairs excluded) and the trend is steeper for instruction-tuned models. CONFIRMED qualitatively (Fig. 6, Fig. 18, App. D) — [GOEL25](https://arxiv.org/abs/2502.04313)
- Output-based phylogeny: same-organisation models cluster tightly (Qwen3, Llama); trees recover "lineage evolution within LLM families (e.g., Llama 2 to Llama 3)"; branch lengths suggest "Qwen and Gemma evolve faster than the Llama series". CONFIRMED (§5, Fig. 6; qualitative, no distances in text) — [WU25](https://arxiv.org/abs/2509.24496)
- Llama models form sub-clusters by version and size; Qwen forms a clear cluster. CONFIRMED (Fig. 4 discussion; abstract + passages) — [YAX24](https://arxiv.org/abs/2404.04671)
- Scaling within one generation then stepping to the next is "not a clean scale step": Qwen3.5-122B-A10B is a newer generation and a mixture of experts, landing 0.08 points below Qwen3-32B as a judge. CONFIRMED (Appendix, Table 40 text) — [LADDHA26](https://arxiv.org/abs/2606.07810)

### Inferences
- A newer generation from the judge's lab is best treated as closer than an unrelated lab but clearly further than a same-generation sibling; LI25's 8.9% vs 2.8% and WU25's remark on Qwen both point that way. A changed architecture alone is weak grounds for calling it distant (single Falcon comparison).
- A third-party model on the judge's architecture gets some shared-error credit (+0.076 same architecture in KIM25), but that coefficient mostly reflects fine-tunes and merges of one base on the leaderboard, not independently trained models.

### Gaps
- No published pairwise similarity (error overlap, output classifier accuracy, or judge log-probability) between named successive generations such as Qwen 2.5, Qwen 3 and Qwen 3.5, or between a base family and a third-party model trained from scratch on its architecture.
- KIM25's same-company effect is on multiple-choice errors; no equivalent for free-text style.
