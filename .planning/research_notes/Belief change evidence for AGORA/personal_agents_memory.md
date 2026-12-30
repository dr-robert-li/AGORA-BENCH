# Personal agents, layered belief memory and occasional fine-tuning

Status: complete, 2026-12-30.

**How to read this.** "Cited Findings" are what a source reports. Page numbers are PDF pages of the version linked. Tags: **[C]** confirmed by me in the source text; **[X]** corrected (the source, or a common reading of it, needs a correction, which is stated); **[U]** unverifiable (I could not read the source; do not rely on it). Everything under "Inferences", and every verdict, is my own judgement. "Preprint" means the version I read has not been peer reviewed as far as I could tell. The end table says how much of each source was read; most were read in the main text, not every appendix.

**Verdicts on the four parts, plus consent (inference)**

| Part | Verdict | Deciding evidence | Simpler alternative |
|---|---|---|---|
| (a) Classifier labels evidence as superficial belief / value / intrinsic belief | **Contradicted as designed.** Finding the topic or value a text appeals to is feasible at modest accuracy. Finding how deep it sits for this reader is not, because that is a fact about the person. | Best macro-F1 for values in arguments is 0.56, falling to 0.34 on news text. Moral conviction is a perception people hold, which differs between people on the same issue. | Ask the person, per issue: one or two moral-conviction items, plus importance and certainty as separate items. Use the classifier only to route by topic. |
| (b) Bronze/silver/gold memory, promoted by repeated consistent answers | **Storage partly supported; promotion rule contradicted as a test of belief.** | Raw records plus an index beat records replaced by summaries. A flat file beat more elaborate stores on one benchmark. Consistent answers are the normal state, and can also come from answering habits. | One append-only dated log of raw answers, each marked current / superseded / unknown. A "stable" label only after three or more spaced waves. |
| (c) Lock the change in with a personal LoRA adapter | **Benefit mixed and small; "lock in" contradicted; following a person through change untested.** | Per-user LoRA against retrieval goes both ways across studies. On survey opinions at one time point it averages about level. Repeated updates fell below the untuned model. | Versioned memory in the prompt. If tuning is wanted, tune one shared adapter across people. |
| (d) Memory and adapter together | **Partly supported for writing and tagging tasks; untested for beliefs.** | +15.98% against +14.92% for retrieval alone in one study; +2.48% relative in another. | Memory only, until a held-out test on this person's own later answers shows a gain. |
| Consent at the "lock in" step | **Weak protection as designed.** | Acceptance moved from 0.16% to 83.55% with the default. 8 of 91 users of the closest system ever revised an opinion. | No default; show old answer, new answer, source and date; offer "the agent was wrong", "I changed my mind", "neither"; allow undo. |

**The largest gap.** I found no study that follows real people for months as their beliefs change and measures whether an agent representing them keeps up. The nearest evidence (question 2) says that models which look accurate on fixed opinions can be poor at predicting change.

## 1. Can a model tell from text whether something touches a superficial belief, a value or a core belief?

### Takeaway
A model can label which value or moral theme a text invokes, with modest accuracy that drops outside its training domain. Depth belongs to the person, not the topic, so it has to be asked.

### Cited Findings
- **[C]** ValueEval'23: 9,324 arguments, 20 value categories, three annotators each. Best macro-F1 was 0.56 on the main test, 0.40 on a religious-text set and 0.34 on New York Times text. BERT scored 0.42, 0.28 and 0.24; answering "yes" to everything scored 0.26, 0.13 and 0.15 (Table 3 p6, p8). [Kiesel et al. 2023](https://aclanthology.org/2023.semeval-1.313.pdf)
- **[C]** The ValueEval labels record which values an *argument* resorts to. They do not record what a reader holds (p3-5). [Kiesel et al. 2023](https://aclanthology.org/2023.semeval-1.313.pdf)
- **[C]** Moral Foundations Reddit Corpus: 16,123 comments, 3 to 5 trained annotators. Fine-tuned BERT F1: Care .62, Equality .58, Purity .51, Loyalty .45, Authority .40, Proportionality .37 (Table 3 p8). [MFRC](https://arxiv.org/abs/2208.05545)
- **[C]** Raw human agreement in that corpus was mostly low. It reached "medium to high" only after adjusting for how rare the labels are (p5). Trained on one corpus and tested on another, F1 was .28 to .53 (Tables 5-6 p8). The authors say it should not be used to profile individuals (p10). [MFRC](https://arxiv.org/abs/2208.05545)
- **[C]** Morality "is not an essential feature of some decisions"; it is "a meta-perception people have" that varies in strength (p4). The person has to be asked (p3). Thirty-one per cent of Americans say abortion is not a moral issue (p13, citing Pew). [Skitka et al. 2021](https://www.annualreviews.org/doi/10.1146/annurev-psych-063020-030612)
- **[C]** The usual measure is 1 to 4 plain self-report items on 5- or 9-point scales, such as how connected feelings about an issue are to "core moral beliefs or convictions" (Fig. 2 p5). Importance, certainty and centrality are different things and should not stand in for it (p6). [Skitka et al. 2021](https://www.annualreviews.org/doi/10.1146/annurev-psych-063020-030612)
- **[C]** Moral conviction predicts resistance to majority influence (p7) and unwillingness to compromise (p10). It is not fixed: emotion can raise it (p12). [Skitka et al. 2021](https://www.annualreviews.org/doi/10.1146/annurev-psych-063020-030612)
- **[C]** Core beliefs "will not be consistent across people" (p7). [Kiley & Vaisey 2020](https://krkiley.github.io/publication/measuring-change-and-stability-in-personal-culture-using-panel-data/measuring-change-and-stability-in-personal-culture-using-panel-data.pdf)
- **[C] Evidence for the idea:** at population level, some specific policy items were updated more and answered less consistently than others (p21), so topic carries some signal about how movable people are on average. [Kiley & Vaisey 2020](https://krkiley.github.io/publication/measuring-change-and-stability-in-personal-culture-using-panel-data/measuring-change-and-stability-in-personal-culture-using-panel-data.pdf)
- **[C] Evidence for inferring values from answers, not from topics:** a model given a person's survey answers placed unseen people on its main value axis at r = 0.73 (World Values Survey) and 0.59 (a second survey). About 8 of 131 questions gave 94% of the gain available from the full questionnaire (p6-8). [VISTA](https://arxiv.org/abs/2610.23702)
- **[X] Read that 94% with care:** it is 94% of a small gain. Knowing the person added 1.56 accuracy points over knowing only the population (64.87 against 63.31), and 3.55 points on contested items (Table 5 p18). [VISTA](https://arxiv.org/abs/2610.23702)

### Inferences
- A depth label applied to incoming evidence would be wrong for everyone whose depth on that topic differs from the average. If the label also sets how much evidence is required, errors would hide or delay evidence unevenly between people.
- A topic-level prior is defensible as a starting value, replaced by the person's own answer once given.
- A short set of well-chosen questions looks more promising than reading depth from text.

### Gaps
- I found no dataset labelling the same text for superficial belief, value and core belief, nor one that checks such labels against readers' own ratings.
- The language models tested in the moral-foundations corpus are small and dated. Newer models may score better, but that would not change whose property depth is.

## 2. How accurately can agents represent individuals, and what happens as the person changes?

### Takeaway
Agents given rich self-reports beat demographics-only agents in some studies and not in others, and usually do worse at telling people apart than raw accuracy suggests. Accuracy on fixed opinions says little about accuracy on change.

### Cited Findings
- **[C] Best case:** 1,052 US adults. Accuracy on General Social Survey items: demographics 60.4%, interview 69.4%, surveys 69.3%, both 72.8%. The most common answer scored 59.3%, and people repeating their own answers two weeks later 79.5% (p3, p6). [Park et al.](https://arxiv.org/abs/2411.10109)
- **[C]** A 27B open model with one LoRA trained *across* participants reached 75.2%, against 69.0% untuned. Tuned on demographics alone it reached 62.2%, so the gain came from the self-reports (p6, Table S14 p77). Tuning can hurt outside the training items (p13, p76). Authors hold equity in a company selling this (p17). [Park et al.](https://arxiv.org/abs/2411.10109)
- **[C]** In the same study, cutting 80% of the interview still gave 67.1%, and a bullet summary 68.7% (p10, p92). Interviews gave no gain in economic games (p9). [Park et al.](https://arxiv.org/abs/2411.10109)
- **[C] Contrary case:** 19 preregistered studies, 164 outcomes. Accuracy with a full personal record was 0.748 against 0.746 with demographics (p = .37). Mean correlation with the real person was 0.197 against 0.145 (p8-11). Twins varied too little in 154 of 164 outcomes (p14), and did worse in politics (p13). A fine-tuned version was no better (p11-12). [Digital Twins are Funhouse Mirrors](https://arxiv.org/abs/2509.19088)
- **[C]** 500 Germans with 728 answers each as context: best accuracy 0.788, best correlation 0.590 (Table 2 p21). Going from demographics to all data added 5.2 points of accuracy and 21.9 points of correlation (p22-23). The amount of data mattered; which items did not (p24). Raw questions and answers beat a prose summary by 6.2 and 7.2 points for two of three models (p27-29). [SOEP twins](https://arxiv.org/abs/2606.04592)
- **[C]** 5,775 debate-site users, split by time: macro-F1 50.5 with no information, 56.0 with demographics, 56.5 with prior stances, 57.8 with both (Table 4 p15). In politics, prior stances added little or nothing (p13). [Prior stances](https://arxiv.org/abs/2511.18616)
- **[C]** Twins scored 67.8 to 72.0% accuracy, but item correlations were mostly below 0.30 (p7). Telling the model the date and current events barely changed accuracy on a panel collected over time (p8). [Psychometric comparability](https://arxiv.org/abs/2601.14264)
- **[C] Most relevant to change:** 59,508 people in 62 countries, 11 interventions. Model error on fixed answers was 1.07 times that of simple regression, but error on the *change* caused by an intervention was 2.10 times (p2). How realistic a model looked was almost unrelated to how well it predicted effects (rank correlation 0.10, p4). Choosing the prompt with the best static fit made change estimates worse in 8 of 9 cases (p4). The models were small and older. [Ji & Li](https://arxiv.org/abs/2604.02458)
- **[C] Group bias:** in all six models tested in Brazil, predictions were more accurate for liberals and the college-educated (p9). [Augmented democracy](https://arxiv.org/abs/2405.03452)
- **[C]** With interview plus survey data the accuracy gap across ideologies was 5.2 points, the same as in people's own retest (p10), so richer data can narrow such gaps. [Park et al.](https://arxiv.org/abs/2411.10109)

### Inferences
- The two-week retest in Park et al. measures noise, not change. High scores there are not evidence that an agent will follow a person.
- A record of past answers will tend to predict "no change". That is right most of the time (question 5), so an agent can score well while missing exactly the changes this design cares about. Changed items should be scored separately, against the baseline "same answer as last time".

### Gaps
- No longitudinal test of agent accuracy as real people's beliefs change was found.
- **[U]** A 2026 clinical-twin paper reportedly found no language-model condition beat "same as last time". I saw only a search snippet.

## 3. Memory versus fine-tuning for personalisation

### Takeaway
The evidence is mixed. Retrieval is strong with little data; per-user LoRA catches up or wins for very active users on narrow tasks. For survey opinions the one study I found shows them about level, at a single time point. Memory is clearly easier to inspect, correct and undo.

### Cited Findings
**For memory**
- **[C]** Seven tasks, 37,560 per-user adapters. Average gain over no personalisation: retrieval +14.92%, per-user LoRA +1.07%, both +15.98% (Table 4 p7). The LoRA gain rises with more personal data and the retrieval gain falls (Fig. 1 p8). Tasks are writing, tagging and rating. [Salemi & Zamani 2025](https://arxiv.org/abs/2409.09510)
- **[C] Repeated small updates:** a per-user adapter updated naively over successive periods fell from ROUGE-1 0.319 to 0.282, below the untuned 0.298 (Table 2 p7). Updating only on the 30% most novel samples did better than using all (0.324 against 0.300; Table 4 p8). [SPRInG](https://arxiv.org/abs/2601.09974)
- **[C]** In models of 1B parameters or fewer trained on three tasks in sequence, average accuracy fell from 0.547 to 0.320 in the worst case; two of three models ended below their base (Table 3 p9). These were tasks, not people. [Sequential LoRA](https://arxiv.org/abs/2606.27634)

**For fine-tuning**
- **[C]** For the 100 most active users per task, retrieval plus a personal adapter beat retrieval alone by 2.48% (relative) and the adapter alone by 1.93% (p4). The adapter held up when the person's history was irrelevant to the question, while retrieval did not (Table 3 p5). The advantage shrinks as more items are retrieved (p6). [OPPU](https://arxiv.org/abs/2402.04401)
- **[C]** A later comparison on the same kind of benchmark has private adapters beating retrieval on five of six tasks (for example .619 against .552 accuracy on movie tagging) and losing on news categories (.801 against .817) (Tables 1-2 p7). [LINEUP](https://arxiv.org/abs/2610.02353)

**On opinions specifically**
- **[C]** Five US survey sets, 200 of the most responsive people each, about 50 answered questions per person. Private adapters on Mistral-7B against GPT-5 with five retrieved answers: .673/.638, .785/.700, .637/.617, .493/.521, .432/.511 (Tables 1-2 p7, p16). My averages: private adapter .604 (Mistral) and .580 (Llama-2); retrieval .597; one shared adapter .567 and .552. [Aplaud](https://arxiv.org/abs/2609.04738)
- **[X]** The authors claim "clear superiority" over retrieval. Their own tables show retrieval ahead on two of the five survey sets even against their best method. The comparison also mixes different base models, and each person has only a handful of test questions. On the General Social Survey set, one non-personal tuning variant (.565, Mistral) beat every personal one (Table 2 p7). [Aplaud](https://arxiv.org/abs/2609.04738)
- **[C]** With only 10% of a person's data, personal tuning did worse than the shared adapter (.633 against .652, and .691 against .721; Table 7, p18). [Aplaud](https://arxiv.org/abs/2609.04738)

**A middle way: mostly shared, slightly personal**
- **[C]** A shared bank of components plus eight numbers per person beat private adapters of 4.19 million parameters on all 12 metrics (p2, p7). Thirty-two shared directions captured 54 to 68% of other users' adapter updates (p4). [LINEUP](https://arxiv.org/abs/2610.02353)
- **[C]** With the same survey answers as evidence, a shared network that steers a frozen model beat putting the answers in the prompt by 2.61 points on one survey and tied on the other (p6, Table 5 p18). It uses an 8B model and changes no weights per person. [VISTA](https://arxiv.org/abs/2610.23702)

**Correcting and deleting**
- **[C]** Eight approximate methods for removing data from a trained model: only one avoided severe privacy leakage; usefulness fell by 24.2 to 100% (p9). They degrade with repeated requests (p9). [MUSE](https://arxiv.org/abs/2407.06460)
- **[C]** "Deleting information from an ML model is not like deleting data from a database" (p2). Retraining without the data is the "gold standard" (p5). Whether European erasure rights reach model weights is still debated (p3, note 5). [Cooper et al.](https://arxiv.org/abs/2412.06966)

### Inferences
- The erasure objection is weaker for a small personal adapter than for a shared model: it can be deleted whole, or rebuilt from the log without the erased item. That needs the log anyway, so the log is the real record and the adapter only a derived copy.
- A single belief cannot be read out of an adapter, edited or shown to the person. That conflicts with the aim of human control.
- An adapter trained in March and a memory updated in June can disagree. I found no test of which wins.
- If an adapter is used at all: rebuild it from the full log each time, never stack updates; accept it only if it beats memory alone on the person's held-out answers; keep the previous version.
- The gap between the two large LaMP results (+1.07% and most tasks won) probably reflects base model, prior task tuning and choosing the most active users. That is a guess.

### Gaps
- No study read compares per-user LoRA with a complete personal memory, using the same base model, on beliefs or values over time. This is a cheap experiment and would settle part (c).

## 4. Long-term memory for language-model agents

### Takeaway
Dated raw records with an index are the best-supported design. Agent memory remains poor at noticing that an old fact no longer holds, and more elaborate stores have not reliably helped.

### Cited Findings
- **[C]** 500 questions about long chat histories: a commercial assistant's memory scored 0.577, against 0.918 for the same model reading the full history (Fig. 3a p6). It "tended to overwrite crucial information" (p6). Systems date from 2024. [LongMemEval](https://arxiv.org/abs/2410.10813)
- **[C]** Replacing raw records with extracted facts or summaries lowered accuracy, except for questions spanning sessions (p8). Keeping the raw record and adding facts as search keys raised recall 9.4% and accuracy 5.4% (p9). Indexing by time raised recall 6.8 to 11.3% on time questions (p9). [LongMemEval](https://arxiv.org/abs/2410.10813)
- **[C]** 400 cases where a stored fact had become outdated without anyone saying so: the best model scored 55.2%. Most memory frameworks scored 5 to 8%, below the 8.7% of the plain model they were built on; one reached 17.8% (Table 2 p7). [STALE](https://arxiv.org/abs/2605.06527)
- **[C]** Marking each entry at writing time as keep, stale, replace or unknown raised that from 8.7% to 68.0% (p9), on the authors' own benchmark. [STALE](https://arxiv.org/abs/2605.06527)
- **[C]** Six memory designs on 100 synthetic histories: a flat text file scored best (0.42), a wiki of compiled, layered notes 0.10, a knowledge graph 0.03 (Table 2 p6). Updating things that depend on a changed fact scored 0.03 on average. Compiling logs into higher-level articles lost the change event (p7). A stronger model helped at about 23 times the cost (Table 4 p9). [MEME](https://arxiv.org/abs/2605.12477)
- **[C]** Weak source, one vendor author: 92% with full context, 77% when the model rewrites its own bounded memory, over 78 updates (Table 1 p5). [Supersede](https://arxiv.org/abs/2606.27472)
- **[C]** Weak source, partly synthetic: retrieval improved tracking of revised beliefs by 0.09 but resistance to drift by only 0.02 (p10); politics was hardest (Table 6 p11). [BeliefShift](https://arxiv.org/abs/2603.23848)

### Inferences
- The medallion idea is sound where it keeps bronze untouched and treats silver and gold as derived. It is risky if promotion compresses or replaces the raw answers.
- Belief change is the hard case for these systems: nobody announces it, and other beliefs depend on it. "Unknown, ask again" should be a normal state.
- A personal log of answers may fit entirely in a modern context window. In that case retrieval and tiers are unnecessary at first.

### Gaps
- The better benchmarks cover facts about life events and possessions, not beliefs or values. No strong benchmark for belief memory was found.

## 5. Is consistency a good promotion rule?

### Takeaway
No, not alone. Consistent answers are the default for most people on most items, about half of apparent changes reverse, and repeated agreement can be habit. Being shown a false record of one's own opinion can also move the opinion.

### Cited Findings
- **[C]** 183 survey items over three waves: about 40% show no sign of lasting change. For most items fewer than 1% of people changed and stayed changed, and for none more than 5% (p14). [Kiley & Vaisey 2020](https://krkiley.github.io/publication/measuring-change-and-stability-in-personal-culture-using-panel-data/measuring-change-and-stability-in-personal-culture-using-panel-data.pdf)
- **[C]** On one abortion item 257 of 2,259 people changed between waves 1 and 2; only 57% of them held the new answer at wave 3 (p13). At least three waves are needed to tell change from noise (p8). [Kiley & Vaisey 2020](https://krkiley.github.io/publication/measuring-change-and-stability-in-personal-culture-using-panel-data/measuring-change-and-stability-in-personal-culture-using-panel-data.pdf)
- **[C]** For people over 30, the average of earlier answers on ideology predicts better than the latest answer (p22). Highly public topics such as gay rights show the most real updating (p18, p21). [Kiley & Vaisey 2020](https://krkiley.github.io/publication/measuring-change-and-stability-in-personal-culture-using-panel-data/measuring-change-and-stability-in-personal-culture-using-panel-data.pdf)
- **[C]** 1,333 panel members, four yearly waves: on average 10.7 of 28 answers were identical every time (p23-24). "Agree" was the option most often repeated, which the authors read as low-effort answering (p25). Repeated questioning had no clear overall effect on consistency: 15 items rose (2 significantly) and 13 fell (3 significantly) (p22). [Pennay et al. 2024](https://polis.cass.anu.edu.au/files/docs/2025/6/CSRM-SRCPanel_Conditioning_Methods_Paper_April_final_version.pdf)
- **[C] Choice blindness:** of 160 people, 69% accepted at least one of two reversed answers to their own moral survey (p4), and 53% argued clearly for the opposite of what they had said at least once (p5). General strength of moral opinion did not predict noticing (p4-5). [Hall et al. 2012](https://doi.org/10.1371/journal.pone.0045457)
- **[C]** In two experiments (140 and 232 people) false feedback was accepted in about half of trials. A week later 41% and 47% of those answers were still on the other side, against 12% and 17% of unmanipulated ones. Giving reasons enlarged the shift (p5-9). Item-level confidence did predict correcting the record. [Strandberg et al. 2018](https://doi.org/10.1037/xge0000489)
- **[X] Question-behaviour effect, weaker than often said:** 43 trials gave a standardised effect of 0.06 (0.02 to 0.09) on health behaviour. The six preregistered trials gave −0.02 (−0.07 to 0.04), and there was evidence of publication bias (sections 3.1-3.4, Table 3). It covers health behaviour, not beliefs. The abstract gives n = 104,388 and the text 104,096. [Miles et al. 2020](https://doi.org/10.1016/j.jclinepi.2020.03.014)

### Inferences
- "Repeated exposure and consistent responses" mixes two different things. Exposure is an input that may cause agreement by itself. Consistency is an outcome. Promoting on both together rewards the system for repeating a message.
- Better rule: separate waves by weeks; ask in neutral and in reverse wording; do not show the previous answer first; never count answers given straight after seeing evidence; average over waves; require at least three.
- The choice-blindness results make agent errors dangerous. If the agent records a belief wrongly and shows it back, a person may adopt it. Showing the original words and date is a cheap defence, though I found no test of it.
- Merely asking repeatedly is a smaller risk than being shown content or a wrong record.

### Gaps
- **[U]** Later political choice-blindness studies are said to be mixed; the copies I tried did not download. A search found no retractions, but that is a search only.
- I did not read a primary source on mere exposure or on the best interval between waves.

## 6. Feedback loops: the person's own change or one the system caused?

### Takeaway
Short exposure to an opinionated assistant shifts stated opinions by a small to moderate amount, mostly unnoticed, and warnings did not fix it. Telling the two kinds of change apart needs a comparison condition; it cannot be read from the person's record alone.

### Cited Findings
- **[C]** 1,506 people wrote with an opinionated assistant. The opinion in their text shifted by d = 0.5 (p10) and their later survey opinion by about d = 0.2 (p11). Of those the model contradicted, 52% still called it balanced (p13). One topic, and earlier opinion was only recalled afterwards (p7). [Jakesch et al. 2023](https://arxiv.org/abs/2302.00560)
- **[C]** 2,582 people, two preregistered experiments: a shift of 0.44 points on a 5-point scale (d = 0.24) in the first; in the second 0.37 against 0.06 in controls (p5-6). Neither a warning (0.27) nor a debrief (0.35) reduced it significantly (p13). Of those who shifted, 73% called the suggestions balanced (p9). Only short-term effects were measured (p16). [Williams-Ceci et al.](https://par.nsf.gov/servlets/purl/10562887)
- **[C]** Eleven models affirmed users roughly 47 to 50% more than people did. After a live chat with an agreeable model people felt more in the right (+1.03 on 7 points) and were less willing to repair the conflict, yet rated that model higher and were 13% more likely to reuse it (p5-11). [Cheng et al.](https://arxiv.org/abs/2510.01395)
- **[X]** The preprint prints one coefficient (Study 3, willingness to repair) as positive with a negative interval (p9). The text makes clear it is negative. [Cheng et al.](https://arxiv.org/abs/2510.01395)
- **[C] Theory:** eight ways of defining what an AI should optimise when preferences change all either reward influencing the person or are too cautious (p1-2). Optimising for the person's initial preferences causes "reward lock-in", and retraining periodically may not cure it, because the influenced person restates the locked-in view (p5). [Carroll et al. 2024](https://arxiv.org/abs/2405.17713)
- **[C]** Influence is defined against how preferences would have evolved had the system done nothing (p5). An earlier paper estimates this with a random recommender, in simulation only (p1-7). [Carroll et al. 2024](https://arxiv.org/abs/2405.17713), [Carroll et al. 2022](https://arxiv.org/abs/2204.11966)
- **[C]** Asking models to vote in people's long-term interest pulled contested votes towards the model's own default (one from 57 to 72%, another from 63 to 83%; p5, p7). Voters were synthetic. [Delegates to Trustees](https://arxiv.org/abs/2510.12689)

### Inferences
- "Lock in" as proposed is close to the lock-in the theory paper warns about: the agent shows evidence, the person's answers move, the agent is tuned to the moved answers, and it then selects further evidence.
- Workable checks: hold back a random share of topics from all agent evidence and re-ask them on the same schedule; randomise order and timing of evidence; log what was shown before each answer; have the agent that chooses evidence not be scored on agreement or on belief change.
- For one person this gives a weak signal. It becomes informative when pooled over people. The system should say "this changed after you were shown X", not claim to know the cause.

### Gaps
- No long-term field study of a personal agent shifting its owner's beliefs was found, and no independent replication of the sycophancy result.

## 7. Consent and human control

### Takeaway
A confirmation button is weak protection. People follow defaults, decide in seconds and rarely revise. But when asked a concrete question they sometimes add information no log contains, so asking is worth doing sparingly and well.

### Cited Findings
- **[C]** Cookie notices shown to 82,890 visitors. Among those who decided on category choices, 0.16% accepted all when nothing was pre-ticked and 83.55% when everything was (Table 2 p10). Median time to decide was 4 to 8 seconds, and a link to the privacy policy had no significant effect (p10). [Utz et al. 2019](https://arxiv.org/abs/1909.02638)
- **[C]** In the closest existing system 8 of 91 users ever revised an opinion their agent held, and 82% of opinions were never revised, despite edit pages and weekly emails (p7). [HABERMOLT](https://arxiv.org/abs/2605.24413)
- **[C]** 88,787 real tasks with a coding agent: about 3.5% of inferred requests to edit a file were refused (p2). The vendor reports 97% approval (p1, as quoted there; I did not read the vendor source). [Who Is Watching Now](https://arxiv.org/abs/2612.36092)
- **[C] Evidence for asking:** where people refused and typed a redirecting reason, 88% of the reasons stated something they had not said before (p2). When approval was automated, refusals fell by 2.3 points from 4.0%, with no clear rise in other ways of stepping in (p2, p16-17). [Who Is Watching Now](https://arxiv.org/abs/2612.36092)
- Choice blindness (question 5) and failed warnings (question 6) also apply here.

### Inferences
- A person asked "shall I lock in this change?" is being asked to confirm the agent's account of them, which is what the choice-blindness studies show people do poorly.
- Better: few prompts, no pre-selected answer, the person states their view *before* seeing the agent's version, then sees the difference. Let the change expire unless confirmed again later. Undo must be as easy as accept.
- Explaining what an adapter will alter is not possible today in terms a person could check, so consent to tuning is less informed than consent to a visible memory entry.

### Gaps
- Cookie notices and coding agents are analogies. No study was found on consent to updates of a model of oneself.

## 8. Closest existing systems

### Takeaway
Several systems represent people's opinions, but none I read combines layered memory with personal fine-tuning. The successful ones use people's own words in the prompt, or a model trained across people.

### Cited Findings
- **[C] HABERMOLT**, the closest: 140 deliberations, 159 agents, 2,404 opinions (p5). Opinions agents wrote on their own were more alike (0.745) than those from an interview on the topic (0.649, only 33 cases) (Table 1 p6). Longer profiles were not more distinctive (p6). It cannot tell "my agent got this wrong" from "I have changed my mind", and the authors suggest asking (p7). They recommend structured, traceable memory (p8). [HABERMOLT](https://arxiv.org/abs/2605.24413)
- **[C] Digital representatives:** 2,290 UK participants, one model tuned across people to write critiques for people it had not seen. Replacing real critiques changed the outcome little, but a model did the judging (p8-9). The authors are "not advocating for their deployment as substitutes for human accountability" (p9). [Jarrett et al.](https://arxiv.org/abs/2502.09369)
- **[C] Habermas Machine**, through a later paper by its authors: people write their own opinions and critiques; a small tuned model predicts each person's ranking from their opinion text and beat a larger untuned one (p7). Groups ended less divided (p5). [Can AI Mediation Improve Democratic Deliberation?](https://arxiv.org/abs/2601.05904)
- **[U]** The original [Science 2024 paper](https://doi.org/10.1126/science.adq2852) was paywalled and not read.
- **[C] Generative social choice:** 100 people's own words on abortion were turned into five statements; in a fresh sample of 100, 84% felt "excellently" or "exceptionally" represented (p1, p4). No personal tuning. [Fish et al.](https://arxiv.org/abs/2309.01291)
- **[C] Augmented democracy:** 267 Brazilians, 8,719 paired choices. One adapter trained across people reached up to 76.68% on people it had not seen (p8), but "LLMs are not ready for deployment in full-fledged augmented democracy systems" (p17). [Gudiño et al.](https://arxiv.org/abs/2405.03452)
- **[X]** That paper's finding that tuning beats retrieval does not bear on personal memory: its retrieval condition used the candidate's programme, not the person's own record (p15). [Gudiño et al.](https://arxiv.org/abs/2405.03452)

### Inferences
- The recurring recipe is: ask on the topic, keep the person's own words, use a model shared across people, let the person check the result. The simplest version of the proposed design is that recipe plus a dated log.
- HABERMOLT's results suggest interviewing on the topic at hand matters more than a longer general profile. With 33 interviewed cases this is suggestive only.

### Gaps
- I found no published evaluation of an evidence recommender whose stated aim is accurate belief change over time.

## Sources

"Main" means main text read, appendices not or only partly.

| Source | Link | Status | How much read |
|---|---|---|---|
| Kiesel et al. 2023, ValueEval | https://aclanthology.org/2023.semeval-1.313.pdf | Peer-reviewed (SemEval workshop) | Main (p3-10) |
| Moral Foundations Reddit Corpus | https://arxiv.org/abs/2208.05545 | Preprint | Main (p1-10) |
| Skitka et al. 2021 | https://www.annualreviews.org/doi/10.1146/annurev-psych-063020-030612 | Peer-reviewed review | Partial (p2-15 of 20) |
| VISTA 2026 | https://arxiv.org/abs/2610.23702 | Preprint | Main (p1-9) plus Tables 4-6 (p17-18) of 19 |
| Park et al. | https://arxiv.org/abs/2411.10109 | Preprint; authors have a commercial interest | Main (p1-17), selected appendix pages |
| Digital Twins are Funhouse Mirrors | https://arxiv.org/abs/2509.19088 | Preprint | Main (p1-17, 23-27) |
| SOEP twins | https://arxiv.org/abs/2606.04592 | Preprint | Partial (p15-34) |
| Prior stances | https://arxiv.org/abs/2511.18616 | Preprint | Main (p1-17) |
| Psychometric comparability | https://arxiv.org/abs/2601.14264 | Preprint | Main (p1-12 of 428) |
| Ji & Li, statistical realism | https://arxiv.org/abs/2604.02458 | Preprint | Main (p1-6 of 28) |
| Salemi & Zamani 2025 | https://arxiv.org/abs/2409.09510 | Peer-reviewed (ICTIR 2025) | Main (p3-8) |
| OPPU | https://arxiv.org/abs/2402.04401 | arXiv version read; venue not verified | Main (p1-7) |
| LINEUP, "Does Every User Need a Private LoRA?" | https://arxiv.org/abs/2610.02353 | Preprint; industry authors | Main (p1-10 of 36) |
| Aplaud | https://arxiv.org/abs/2609.04738 | Preprint | Main (p1-9), p15-20 of 40 |
| SPRInG | https://arxiv.org/abs/2601.09974 | Preprint | Main (p1-10, 20) |
| Sequential LoRA | https://arxiv.org/abs/2606.27634 | Preprint | Full (p1-13) |
| MUSE | https://arxiv.org/abs/2407.06460 | Preprint as read | Main (p1-9) |
| Cooper et al., unlearning | https://arxiv.org/abs/2412.06966 | Extended version of a NeurIPS 2025 paper | Partial (p1-6 of 30) |
| LongMemEval | https://arxiv.org/abs/2410.10813 | Peer-reviewed (ICLR 2025) | Main (p1-11) |
| STALE | https://arxiv.org/abs/2605.06527 | Preprint | Main (p1-10) |
| MEME | https://arxiv.org/abs/2605.12477 | Peer-reviewed (NeurIPS 2026 datasets track) | Main (p1-11) |
| Supersede | https://arxiv.org/abs/2606.27472 | Preprint; single vendor author, weak | Main (p1-9) |
| BeliefShift | https://arxiv.org/abs/2603.23848 | Preprint, weak | Main (p1-12) |
| Kiley & Vaisey 2020 | https://krkiley.github.io/publication/measuring-change-and-stability-in-personal-culture-using-panel-data/measuring-change-and-stability-in-personal-culture-using-panel-data.pdf | Peer-reviewed (American Sociological Review), author copy | Partial (p1-22 of 30) |
| Pennay et al. 2024, panel conditioning | https://polis.cass.anu.edu.au/files/docs/2025/6/CSRM-SRCPanel_Conditioning_Methods_Paper_April_final_version.pdf (Methods Paper 2/2024) | Institutional paper, not journal reviewed; authors run the panel | Partial (p1-15, 22-26, 33-34) |
| Hall et al. 2012 | https://doi.org/10.1371/journal.pone.0045457 | Peer-reviewed (PLoS ONE) | Main (p1-5 of 8) |
| Strandberg et al. 2018 | https://doi.org/10.1037/xge0000489 | Peer-reviewed (JEP: General), author copy | Partial (p1-11 of 18) |
| Miles et al. 2020 | https://doi.org/10.1016/j.jclinepi.2020.03.014 | Peer-reviewed (J Clin Epidemiol), open access | Full text; supplement not read |
| Jakesch et al. 2023 | https://arxiv.org/abs/2302.00560 | Peer-reviewed (CHI 2023), arXiv copy | Main (p3-15) |
| Williams-Ceci et al. | https://par.nsf.gov/servlets/purl/10562887 | Author manuscript; journal version (Science Advances 2026) not read | Main (p1-21 of 32) |
| Cheng et al., sycophancy | https://arxiv.org/abs/2510.01395 | Preprint read; the later Science version (10.1126/science.aec8352) not read and may differ | Main (p1-12) |
| Carroll et al. 2024 | https://arxiv.org/abs/2405.17713 | Peer-reviewed (ICML 2024), theory | Partial (p1-6) |
| Carroll et al. 2022 | https://arxiv.org/abs/2204.11966 | Peer-reviewed (ICML 2022), simulation | Partial (p1-7) |
| Delegates to Trustees | https://arxiv.org/abs/2510.12689 | Preprint; synthetic voters | Main (p1-8) |
| Utz et al. 2019 | https://arxiv.org/abs/1909.02638 | Peer-reviewed (CCS 2019) | Main (p1-10) |
| Who Is Watching Now | https://arxiv.org/abs/2612.36092 | Preprint | Partial (p1-7, 16-18 of 27) |
| HABERMOLT | https://arxiv.org/abs/2605.24413 | Preprint | Main (p1-10) |
| Jarrett et al., digital representatives | https://arxiv.org/abs/2502.09369 | Footer says NeurIPS 2023; arXiv copy | Main (p1-10) |
| Can AI Mediation Improve Democratic Deliberation? | https://arxiv.org/abs/2601.05904 | Preprint; by the Habermas Machine authors | Partial (p1-8 of 22) |
| Fish et al., generative social choice | https://arxiv.org/abs/2309.01291 | Preprint as read | Partial (p1-9 of 54) |
| Gudiño et al., augmented democracy | https://arxiv.org/abs/2405.03452 | arXiv copy; journal version not verified | Main (p1-18) |
| Tessler et al. 2024, Habermas Machine | https://doi.org/10.1126/science.adq2852 | Peer-reviewed (Science) | Paywalled, not read |
