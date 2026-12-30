# Biology, neuroscience, genetics, computational psychiatry and clinical science of belief stability

Completed 2026-12-30. Each number carries a locator (page, table, figure or section).

- **Confirmed** = I read it in the source itself. This is the default for every number below unless marked otherwise.
- **Corrected** = the source or a later notice changed the figure; the corrected one is given.
- **Secondary** = the source I read reports it from another paper I did not read.
- **Unverifiable** = I could not get the source.
- **INFERENCE** = my own reasoning or calculation, not a finding of any study.

## Verdicts on the four claims

| # | Claim | Verdict | Main reason | Strongest evidence against |
|---|---|---|---|---|
| 1 | Deep beliefs resist change for biological as well as social reasons | **Partly supported** | Strongly held political beliefs move less than others under the same challenge (n=40). Attitudes are about 40% heritable. Neither shows that biology causes the resistance. | Brain findings are small, correlational and inconsistent. Peers moved commitment on sacred values as much as on non-sacred ones. The best-known brain structure finding shrank to about a third in one region and failed in the other. |
| 2a | Deeper beliefs need more evidence | **Partly supported** | Direction fits the lab data and every standard model with a strong prior. | "Depth" is confounded with familiarity, prepared counterarguments and topic. In the bead task people typically underweight their prior. |
| 2b | The relation is exponential | **Untested**; **contradicted** as something standard models generally predict | No study I found measured evidence needed at several depths. Standard models give linear, logarithmic or hyperbolic forms. | One model class (coupled belief networks) does give an exponential, but in the size of a barrier, and nobody has tested it on deep beliefs. |
| 3 | Some beliefs never change, e.g. that one is human | **Contradicted** as a universal; near-zero change in most people is plausible but **untested** | Delusions of being an animal occur, and most cases with a recorded outcome improved. | The example also mixes several beliefs: "my body is human" and "I am, in identity, human" come apart in therian and otherkin accounts. |
| 4 | Repeated exposure gradually shifts deep beliefs by known learning or memory mechanisms | **Partly supported** for neutral claims; **untested** for deep beliefs | Repetition raises perceived truth of unfamiliar trivia on a logarithmic curve that flattens by about 9 exposures. | Human reconsolidation fails to replicate even for fear memory. In one correction study, old wrong answers were kept in memory and began to return after 3 weeks. Therapy shifts delusions modestly and the gain fades. |

## How strong is the neuroscience?

**Weak. It should not be used to set any number in a model.**

- **Samples are small.** Challenged beliefs: n=40. Sacred values: n=29 and n=31 usable scans. Confidence and confirmation bias: n=28, 23, 25.
- **Links to actual belief change are thinner still.** The insula and amygdala correlations in Kaplan 2016 are r=0.35 and r=0.364, p<.05, over four regions with no correction I could see. They were computed on change in *non-political* beliefs, because political beliefs barely varied ([Kaplan 2016](https://pmc.ncbi.nlm.nih.gov/articles/PMC5180221/), Results).
- **Direction is inconsistent.** Sacred values went with *more* left ventrolateral prefrontal activity in [Berns 2012](https://pmc.ncbi.nlm.nih.gov/articles/PMC3260841/) (Results) and *less* dorsolateral and inferior frontal activity in [Hamid 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6599782/) (Results). Tasks and populations differ, so this is a failure to converge, not a formal failed replication.
- **Reverse inference is common.** "Region X is active, so the person is feeling threat" does not follow, because each region does many things. INFERENCE: this applies to the threat, identity and rule-following readings in all three papers.
- **Structure fared badly on replication.** A preregistered study with n=928 found amygdala volume and conservatism at z=.068, p=.041, against an original r=.23 with n=90. The anterior cingulate link did not replicate (p=.685, BF .104). The two halves of the sample disagreed ([Petropoulos Petalas 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11519434/), Results).
- **Statistical thresholds were lenient.** Z>2.3 cluster-forming (Kaplan, Methods); p<.005, k≥53 (Berns, Results).
- **One reporting problem.** Berns Fig. 4 prints R²=.39 with p=.032 for n=31. INFERENCE: that p fits r=.39, not R²=.39, so the label is probably wrong.

## Functional forms: what follows from which model (claim 2)

### Takeaway
"Exponential" is not a general consequence of having a strong prior. The form depends on the model, and also on the units chosen for "depth" and "evidence". I found no model fitted to human data on deep beliefs over long times that estimates evidence needed as a function of depth.

### Which form follows from which model

The derivations are INFERENCE (my algebra), checked with a short simulation at `/tmp/claude-1000/s/234732339498/scratchpad/bio_tools/forms.py`. The last two columns say what has been fitted.

| Model | Evidence needed vs. depth | Fitted to human data? | On deep beliefs? |
|---|---|---|---|
| Bayesian, normal prior and evidence | **Linear** in prior precision. Weight on each new item falls about as 1/n (hyperbolic). | Yes, number tasks ([Nassar 2016](https://pmc.ncbi.nlm.nih.gov/articles/PMC4906358/)) | No |
| Bayesian, true/false claim | **Linear** in prior log-odds, so **logarithmic** in prior odds. At 60:40 evidence, going from a prior of .9 to 50:50 takes 5.4 net agreeing draws; from .999, 17; from .999999, 34. | Yes, bead tasks | No |
| Bayesian with auxiliary explanations | Linear in log-odds, but the slope goes to **infinity** as contrary evidence is fully explained away | No; theory only ([Gershman 2019](https://gershmanlab.com/pubs/HowToNeverBeWrong.pdf), Eq. 5, p.15) | No |
| Weighted ("leaky") Bayes | Old evidence is discounted **exponentially**, which *caps* certainty. This is the opposite of entrenchment. With the paper's example weights (.88, .51), endless agreeing 60:40 evidence stops at about 85% belief. | Yes ([Baker 2019](https://www.princeton.edu/~ndaw/bkdh19.pdf), Eq. 4, p.1802; [Ashinoff 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9831339/)) | No |
| Reinforcement learning, fixed rate | Exponential approach **over trials**. Trials to a criterion scale as 1/rate. Not exponential in depth unless rate is *assumed* to fall exponentially with depth. | Yes, in many reward tasks (general knowledge, not a source read here) | None found |
| Drift diffusion | Roughly **linear** in threshold when evidence is consistent; roughly **quadratic** when it is pure noise | Yes, dot motion ([Rollwage 2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC7250867/)) | No |
| Hierarchical Gaussian Filter | Higher levels *can* be set to move slowly. Learning rate depends on uncertainty and volatility, so it can also speed up. The exponential in it is how volatility is parameterised. | Yes, in learning tasks | None found |
| Coupled belief network (attractor) | Time to flip is roughly **exponential in barrier height** when there is no strong outside push. In my toy network, flip time rose from about 35 to 4,010 sweeps as size went from 10 to 50. | Partly ([Dalege 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9390990/)), but that study did not test barrier height or this form | GM food and vaccines only, about 30 days |

### Cited Findings
- **Resistance can be rational.** With a strong prior and handy auxiliary explanations, a Bayesian should barely move. The author calls whether people really do this "an unresolved empirical question" (p.18) and says a systematic study "has yet to be undertaken" (p.24) — [Gershman 2019](https://gershmanlab.com/pubs/HowToNeverBeWrong.pdf).
- **People often underweight priors.** In two online bead studies (n=151, n=116) people typically underweighted the prior. This "implies exponential discounting of older evidence samples" and gives a recency bias — [Ashinoff 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9831339/) (Discussion; Study 1 and 2 Results; read in part).
- **Belief networks predict how much change, not which way.** n=979, three waves over about 30 days. Dissonance in a person's belief network correlated with later absolute change at r=.24 within a wave and r=.13 about 10 days later (Results). Weighting beliefs by importance helped a little: .22 vs .16 and .27 vs .20 (Table 2) — [Dalege & van der Does 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9390990/).
- **The best long-run human data favour "mostly settled, sometimes jumps".** Across 183 US survey items measured three times over four years, about 40% (75 items) showed no lasting change. In most others under 1% of people changed lastingly, and none exceeded 5% (pp.489–490). Most movement returned to a personal baseline — [Kiley & Vaisey 2020](https://krkiley.github.io/publication/measuring-change-and-stability-in-personal-culture-using-panel-data/measuring-change-and-stability-in-personal-culture-using-panel-data.pdf). **Caveat:** a 9-page [correction](https://doi.org/10.1177/00031224221078847) (2022) is paywalled and unread, so treat these figures as provisional.
- **Confidence slows revision within seconds.** Confidence in a first decision biased later evidence uptake towards it (drift-rate interval .11–.26; start-point .08–.18, Fig. 2d) — [Rollwage 2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC7250867/). These are dot-motion judgements, not beliefs about the world.
- **Slow levels are a modelling choice.** The HGF authors say one *could* use a deep model "with high-level states that change very slowly", but chose fixed per-person parameters instead (Discussion) — [Mathys 2011](https://www.frontiersin.org/articles/10.3389/fnhum.2011.00039/pdf) (read in part).

### Inferences
- An exponential can be produced from ordinary Bayes just by relabelling: call log-odds "depth" and measure evidence as a multiplied likelihood ratio. A claim of exponential form means nothing until both units are fixed in advance.
- The Kiley and Vaisey pattern suggests rare lasting jumps plus noise around a baseline. A smooth slow drift for everybody would be a different model and should be compared against it.
- A fair test: measure depth beforehand on a stated scale, give graded doses of evidence, and compare linear, logarithmic, power, exponential, "immovable subgroup" and threshold models on held-out people.

### Gaps
- No dose-by-depth study was found for real beliefs.
- I did not read work on affective tipping points (Redlawsk 2010) or a 2022 dynamic Bayesian model of polls.

## Claim 3: do some beliefs never change? The "I am human" example

### Takeaway
As stated, the example is not sound. It fails as a universal, because some people do lose the belief in illness, and it treats several different beliefs as one. The defensible version is narrower: *in people without a relevant illness, belief in having a human body changes so rarely that a model can treat its rate as near zero.* That is plausible, but I found no study that measured it.

### Cited Findings
- **The belief can be lost, and regained.** A review found 43 published cases (1852–2020) of delusional transformation into a wolf or dog, mostly with schizophrenia, psychotic depression or bipolar disorder. The authors rate the evidence as low and report "no neuroscientific studies" of these syndromes — [Guessoum 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8542696/).
  - INFERENCE (my tally of Table 1): 17 remissions, 9 partial remissions, 2 deaths, the rest with no outcome given. Published cases are a selected set, so this is not a remission rate.
  - Secondary: one man reportedly believed he was a cat for 13 years without interruption (citing Keck).
- **Therian and otherkin people are not deluded about their bodies, on this evidence.** In 24 interviews (ages 17–71), "all participants emphasized that they understand these shifts as phantom" (p.16) and "they accept their bodies as human" (p.19). Participants describe an awakening to something always present and not chosen (p.13), and self-doubt is common (p.22). They criticise being framed as mentally ill (p.21) — [Baldwin & Ripley 2020](https://czasopisma.uni.lodz.pl/qualit/article/download/8147/8075/20895). The sample was self-selected and recruited on a spiritual basis, which the authors say is a minority in these communities (p.12).
- **Body illusions show plastic feeling, not changed belief.** In the rubber-hand illusion (n=353), hypnotisability predicted felt ownership (R²=.09) and expectancy also did (R²=.06). The preregistered expectancy manipulation failed and the preregistered difference score was inconclusive (BF .61) (Results) — [Lush 2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC7519080/).

### Inferences
- "I am human" bundles at least three beliefs: what species my body is, what I am in identity or spirit, and which social category I accept. They can differ within one healthy person.
- Never having observed a change is not the same as a zero rate. Zero observed in N people only bounds the rate at about 3/N (95%).
- Better anchor items would be ones with measured near-zero change in panel data.
- If therian or otherkin identity is mentioned in any write-up, it should not be listed beside delusions as though it were the same thing.

### Gaps
- **Hinge beliefs (philosophy):** no source read. The idea that some beliefs are held outside evidence altogether is not assessed here.
- **Dissociation, Cotard and misidentification delusions:** no dedicated source read. Guessoum mentions one case overlapping with Cotard.
- Clegg et al. 2019 on therian wellbeing was abstract only, so it is not used.

## (a) How heritable are political and religious attitudes, and what does that imply?

### Takeaway
Political attitudes are moderately heritable in twin studies. That says why people *differ* in a given population. It does not say how hard any person is to change.

### Cited Findings
- Over 12,000 twin pairs, 9 studies, 5 countries: about 40% of variance genetic, 18% shared environment, 42% unique environment and error (Results; Fig. 1). Left–right self-placement was close to zero in Hungary and Sweden — [Hatemi 2014](https://pmc.ncbi.nlm.nih.gov/articles/PMC4038932/).
- No genetic variant reached genome-wide significance, and candidate-gene findings "have not withstood long-term replication" (same source).
- Secondary (same source, citing Eaves 1997 and Hatemi 2009): identical and fraternal twins do not differ in similarity from ages 9 to 18. Fraternal similarity drops after leaving home.
- Within families, a polygenic score for education predicted political attitudes, b=.188 (SE .053), falling to .116 after education and income (Table 5). Power was 27–56% and the authors warn of inflated estimates — [Edwards 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11308703/).
- Criticisms: the assumption that identical and fraternal twins share equally similar environments is disputed, and couples resembling each other inflates the shared-environment share (both discussed in Hatemi 2014).

### Inferences
- Heritability is a ratio of variances. It can be high for a trait that shifts greatly across a whole population, and low for one that is fixed in everyone.
- Heritability must not be turned into a per-person resistance parameter.

### Gaps
- Religious heritability: Koenig 2005 and Kandler & Riemann 2013 were paywalled. **Unverifiable here.**
- No study read tests whether more heritable attitudes resist persuasion more.

## (b) What does brain imaging show about challenged beliefs, sacred values and biased updating?

### Takeaway
Behaviour is clearer than brain. Strong political beliefs moved about a quarter as much as other beliefs. Sacred values were stable for months, yet not immune to peers. The "optimistic updating" effect remains in dispute.

### Cited Findings
- **Challenged beliefs.** 40 strongly liberal Americans, mean age 24.3. After counterarguments, political beliefs dropped 0.31 and non-political beliefs 1.28 on a 7-point scale, t(39)=9.76. About 48 days later (n=34) the remaining drops were 0.20 and 0.75 (Results) — [Kaplan 2016](https://pmc.ncbi.nlm.nih.gov/articles/PMC5180221/). The two kinds of belief differed in familiarity and content, some challenges were exaggerated, and no conservatives took part.
- **Sacred values are stable.** 96.4% of sacred choices were unchanged at 6–14 months, more than non-sacred ones (t27=7.81, Results) — [Berns 2012](https://pmc.ncbi.nlm.nih.gov/articles/PMC3260841/). In 18 men followed for 6 months, sacredness agreement was φ=.901 — [Hamid 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6599782/).
- **But peers moved them.** Learning that peers were less willing to fight and die lowered willingness (ηp²=.217, p=.008), with **no interaction with sacredness** (p=.672) — Hamid 2019, Results. n=30, men, one militant cause, no control group. This moved willingness to act, not whether the value was held sacred.
- **Optimistic updating is unsettled.** Three preregistered studies (n=100 each) found the same asymmetry for *neutral* events (9.13, 6.24, 6.51 points, ms pp.9–10), suggesting the method creates it — [Burton 2022](https://doi.org/10.1016/j.cognition.2021.104939). A reply (n=100, not preregistered) found none, F(1,81.94)=0.11, p=.74 (p.6), but its alternative analyses pointed in different directions (p.7) — [Garrett & Sharot 2023](https://doi.org/10.1080/20445911.2023.2245112).

### Inferences
- Sacred values were defined by refusing money. Immunity to bribes is not immunity to arguments, evidence or friends.
- Do not build in an optimism asymmetry as established fact.

### Gaps
- Kappes 2020 (not open access) and Shah 2016 (paywalled) were not read.

## (c) Do memory mechanisms (consolidation, reconsolidation, spacing) apply to beliefs?

### Takeaway
Repetition has a real effect on believing neutral claims, with sharply diminishing returns. Reconsolidation is not a safe basis for any belief model. I found no test of spacing on beliefs.

### Cited Findings
- **Repetition follows a log curve.** One week after exposure, mean truth ratings on a 1–6 scale were 3.64 for 0 exposures, 4.26 for 1, 4.78 for 9, 4.72 for 18 and 4.87 for 27. There was no significant gain beyond 9 (Table 2). A log curve beat a line in both studies (n=51, 57), but no other curve was tried. Items were unfamiliar, true trivia, and about two-thirds of recruits were lost — [Hassan & Barber 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8116821/).
- **Reconsolidation did not replicate for fear memory.** Preregistered, n=91, from the laboratory behind the original finding: BF inclusion .10, p=.883 (Results). The control groups also failed to keep differential fear, which limits what can be concluded — [Sci Rep 2022](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8831535/).
- **Nor for factual misconceptions.** 59 people were corrected on their own wrong answers. Recalling the wrong answer first made no difference to updating (F(2,86)=0.33, p=.720, p.223). The old answers were mostly kept, not overwritten (p.231). After about 3 weeks correct answers had declined (F(1,43)=74.90, p<.001, p.223) and old errors partly returned (p.232). The author calls it exploratory (p.268) — [Hardwicke 2016, doctoral thesis](https://discovery.ucl.ac.uk/id/eprint/1519819/1/thesis_Hardwicke_2016.pdf), Experiment 11.

### Inferences
- A more faithful memory picture is *competition*: the new belief is added, the old one stays and can return. A single belief value that slides from old to new misses relapse.
- Extrapolating the trivia curve to deep beliefs is unsupported. Deep beliefs are familiar, contested and come with ready counterarguments.

### Gaps
- Spacing effect on belief: no direct test found. Reconsolidation of deep beliefs: none found.

## (d) Does ageing reduce belief change? Are there sensitive periods?

### Takeaway
Partly. Older adults learn less from small errors in lab tasks, and political outlook looks settled by about 30. It is not a general loss of ability to change.

### Cited Findings
- 57 younger (20–30) and 57 older (56–80) adults. Older adults underestimated their uncertainty more (2.69 vs 1.52, t=3.92, p<.001) and learned less from small errors, but responded at least as much to surprising ones (Results) — [Nassar 2016](https://pmc.ncbi.nlm.nih.gov/articles/PMC4906358/). This was a number-prediction task.
- Of 108 survey items showing lasting change, 22 depended on age, mostly with more change in the young. Eight showed *more* change in older people (p.491). Ideology looked settled by about 30, while party identification changed at all ages (p.496) — [Kiley & Vaisey 2020](https://krkiley.github.io/publication/measuring-change-and-stability-in-personal-culture-using-panel-data/measuring-change-and-stability-in-personal-culture-using-panel-data.pdf) (correction unread).

### Inferences
- "Settled by 30" is a survey pattern, not proof of a biological sensitive period. Stable jobs, homes and friends would give the same pattern.

### Gaps
- No study read links brain ageing to change in real-world beliefs.

## (e) Are stress, threat, belonging and pain brakes or accelerators?

### Takeaway
Both, depending on the message. A simple "threat blocks change" rule is not supported.

### Cited Findings
- Under threat people took in *more* bad news: group × valence F(1,27)=7.56, p=.01, ηp²=.22 (n=35). In 28 firefighters, higher anxiety went with less optimistic bias (r=−.51). Cortisol showed no relation (Results) — [Garrett 2018](https://pmc.ncbi.nlm.nih.gov/articles/PMC6125815/). It relies on the disputed updating task described in (b).
- Peers' views moved willingness to sacrifice for sacred and non-sacred values alike — [Hamid 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6599782/), Results.
- In the persecutory-delusion trial described in (g), feeling less vulnerable was a main statistical mediator of lower conviction ([Freeman 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8311296/), Results).

### Inferences
- Lasting safety and short-term alarm probably act differently. One "stress" dial would blur them.

### Gaps
- Social pain, rejection, oxytocin and physical pain: no primary source read.

## (f) Are evolutionary accounts of identity-protective thinking and conformity well tested?

### Takeaway
Conformity in public answers is robust. Identity-linked reasoning exists in some form, but its best-known extension failed in a large sample. The evolutionary origin is a hypothesis that none of these studies tests.

### Cited Findings
- **Conformity replicates.** 210 Swiss students (202 analysed): 33% errors under group pressure and 25% with payment for accuracy. Group answers shifted stated political opinions by 38 percentage points on average (Results, Figs 1–2) — [Franzen & Mader 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10686423/). The authors note the statements were moderate and may have been ones people had rarely thought about, and they leave open what happens with identity-related opinions (Discussion).
- **"Better reasoners are more biased" failed.** n=2,355 US probability sample, preregistered: interaction β=.002, p=.94. People were still 9.3 points more accurate when the right answer suited their identity (β=.093) — [Stagnaro 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10410746/), Results.

### Inferences
- The conformity study measured spoken answers in front of a group, with no private follow-up. A model should keep public statement and private belief separate.
- Agreement with prior belief explains part of what looks like identity protection (6 points in Stagnaro, β=.061), so the two should be measured separately.

### Gaps
- No direct test of evolutionary origin was found or read.

## (g) What does delusion research show, and does therapy shift beliefs held against all evidence?

### Takeaway
Beliefs held at very high conviction can move, often a lot over months. But much of that also happens with a supportive companion. The part specific to therapy is small to moderate and tends to fade.

### Cited Findings
- **Best single trial.** 130 people with persecutory delusions held at ≥60% conviction. Conviction fell 87.1→49.4 with the Feeling Safe programme and 86.4→59.6 with befriending. The difference was −10.69 points (95% CI −19.75 to −1.63), and −8.43 at 12 months (p=.074). Recovery was 50.8% vs 34.9% (p=.067, not significant) (Results) — [Freeman 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8311296/).
  - The reported d=−.86 uses a baseline spread narrowed by the entry rule. INFERENCE: on the endpoint spread it is about .34.
  - Mediators reported: feeling vulnerable 97.7%, seeing that one might be mistaken 94.1%, jumping to conclusions 0.6%.
- **Meta-analysis (corrected).** 19 trials. Against usual care d=.27 (.08–.47, k=13), and .14 after adjusting for missing studies. At about 47 weeks d=.16 (−.03 to .35), not significant. Against other therapies .16, not significant — [Mehl 2015](https://pmc.ncbi.nlm.nih.gov/articles/PMC4593948/) with the [2019 corrigendum](https://pmc.ncbi.nlm.nih.gov/articles/PMC6724716/).
- **Recent null.** 2026 trial, n=94, emotion-focused CBT against a waiting list: delusions d=−.451 (−1.258 to .355), p=.273 (Table 4), although worry, sleep and self-esteem improved. Dropout was 27.7% — [Mehl 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC12992698/).
- **No agreed computational cause.** In 24 patients, more severe delusions went with *heavier* weight on the prior (r=.46, p=.023, pp.1803–1806); the authors say this concerns beliefs within a trial, not long-held ones (p.1799) — [Baker 2019](https://www.princeton.edu/~ndaw/bkdh19.pdf). In a general sample, odd beliefs went with *lighter* weight on the prior (ρ=−.25, p=.007) — [Ashinoff 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9831339/).

### Inferences
- The shift tracked feeling less vulnerable and accepting one might be mistaken, not the reasoning-bias measure. Mediation is statistical, so it does not prove cause. That argues against "just add more counter-evidence".
- Delusions are a poor stand-in for ordinary deep beliefs: they are usually not shared, often arise in illness, and are often treated with medication too.

### Gaps
- Cochrane reviews of CBT for schizophrenia (2018) could not be downloaded.
- A published critique of Baker 2019 (Brain 2021) was blocked and is not used.

## What this means for a design that sorts beliefs by depth (all INFERENCE)

1. **Treat the shape as an open question.** Implement several forms, choose by held-out fit, and do not hard-code an exponential.
2. **Use a very small rate, not "never".** Record the upper bound that the data allow.
3. **Measure depth separately from resistance.** If depth is defined by slowness to change, the claim is circular and cannot fail.
4. **Allow a mixture:** settled people who wobble around a baseline, plus a few lasting jumps.
5. **Let old beliefs come back** after a correction.
6. **Keep public statement, private belief and willingness to act as separate quantities.**
7. **Do not use brain regions, heritability or age as resistance parameters.**
8. **Results that would refute the scheme:** depth measured beforehand does not predict later change; a linear or log form fits as well as an exponential; peers move deep and shallow items equally, as in Hamid 2019.

## Checks for retractions and failed replications

- Crossref was queried on 2026-12-30 for update notices on the 27 sources that have a DOI. Three had notices: Mehl 2015 (corrigendum, used), Kiley & Vaisey 2020 (correction, unread) and Ashinoff 2022 (a "new version" notice, contents not checked). None was a retraction. Crossref shows only notices that publishers deposit.
- The Hardwicke thesis has no DOI and was not checked.
- Failed or partial replications found: brain structure and conservatism; motivated numeracy; fear reconsolidation; optimistic updating (disputed).
- Supplements were not read for any source unless stated.

## Sources

| Source | Link | Status | How much was read |
|---|---|---|---|
| Kaplan, Gimbel & Harris 2016, Sci Rep | [PMC5180221](https://pmc.ncbi.nlm.nih.gov/articles/PMC5180221/) | Peer-reviewed | Full main text |
| Berns et al. 2012, Phil Trans R Soc B | [PMC3260841](https://pmc.ncbi.nlm.nih.gov/articles/PMC3260841/) | Peer-reviewed | Full main text |
| Hamid et al. 2019, R Soc Open Sci | [PMC6599782](https://pmc.ncbi.nlm.nih.gov/articles/PMC6599782/) | Peer-reviewed | Full main text |
| Petropoulos Petalas et al. 2024, iScience | [PMC11519434](https://pmc.ncbi.nlm.nih.gov/articles/PMC11519434/) | Peer-reviewed | Full main text |
| Rollwage et al. 2020, Nat Commun | [PMC7250867](https://pmc.ncbi.nlm.nih.gov/articles/PMC7250867/) | Peer-reviewed | Full main text |
| Dalege & van der Does 2022, Sci Adv | [PMC9390990](https://pmc.ncbi.nlm.nih.gov/articles/PMC9390990/) | Peer-reviewed | Full main text |
| Gershman 2019, Psychon Bull Rev | [PDF](https://gershmanlab.com/pubs/HowToNeverBeWrong.pdf) | Peer-reviewed (theory) | Full, with appendix |
| Baker et al. 2019, Brain | [PDF](https://www.princeton.edu/~ndaw/bkdh19.pdf) | Peer-reviewed | Full main text |
| Ashinoff et al. 2022, PLoS Comput Biol | [PMC9831339](https://pmc.ncbi.nlm.nih.gov/articles/PMC9831339/) | Peer-reviewed | **Partial**: abstract, introduction, parts of both studies, discussion |
| Mathys et al. 2011, Front Hum Neurosci | [PDF](https://www.frontiersin.org/articles/10.3389/fnhum.2011.00039/pdf) | Peer-reviewed (model) | **Partial**: abstract, update-equation section, part of discussion |
| Kiley & Vaisey 2020, Am Sociol Rev | [PDF](https://krkiley.github.io/publication/measuring-change-and-stability-in-personal-culture-using-panel-data/measuring-change-and-stability-in-personal-culture-using-panel-data.pdf) | Peer-reviewed; [correction](https://doi.org/10.1177/00031224221078847) | Main text pp.477–499; appendix not read; correction **paywalled** |
| Nassar et al. 2016, Nat Commun | [PMC4906358](https://pmc.ncbi.nlm.nih.gov/articles/PMC4906358/) | Peer-reviewed | Full main text |
| Hatemi et al. 2014, Behav Genet | [PMC4038932](https://pmc.ncbi.nlm.nih.gov/articles/PMC4038932/) | Peer-reviewed | Full main text and tables |
| Edwards et al. 2024, Intelligence | [PMC11308703](https://pmc.ncbi.nlm.nih.gov/articles/PMC11308703/) | Peer-reviewed (accepted ms) | Full main text and tables |
| Burton et al. 2022, Cognition | [doi](https://doi.org/10.1016/j.cognition.2021.104939) | Peer-reviewed (accepted ms, UCL Discovery) | Full main text |
| Garrett & Sharot 2023, J Cogn Psychol | [doi](https://doi.org/10.1080/20445911.2023.2245112) | Peer-reviewed | Full main text |
| Garrett et al. 2018, J Neurosci | [PMC6125815](https://pmc.ncbi.nlm.nih.gov/articles/PMC6125815/) | Peer-reviewed | Full main text |
| Hassan & Barber 2021, Cogn Res Princ Implic | [PMC8116821](https://pmc.ncbi.nlm.nih.gov/articles/PMC8116821/) | Peer-reviewed | Full |
| Reconsolidation boundary conditions, unsuccessful replication, 2022, Sci Rep | [PMC8831535](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8831535/) | Peer-reviewed | Nearly full; last paragraph cut off |
| Hardwicke 2016, UCL doctoral thesis | [PDF](https://discovery.ucl.ac.uk/id/eprint/1519819/1/thesis_Hardwicke_2016.pdf) | Examined thesis, **not journal-reviewed** | **Partial**: abstract, parts of ch. 5 and ch. 7 |
| Franzen & Mader 2023, PLoS ONE | [PMC10686423](https://pmc.ncbi.nlm.nih.gov/articles/PMC10686423/) | Peer-reviewed | Full main text |
| Stagnaro, Tappin & Rand 2023, PNAS | [PMC10410746](https://pmc.ncbi.nlm.nih.gov/articles/PMC10410746/) | Peer-reviewed | Full main text |
| Lush et al. 2020, Nat Commun | [PMC7519080](https://pmc.ncbi.nlm.nih.gov/articles/PMC7519080/) | Peer-reviewed | Full main text |
| Guessoum et al. 2021, Front Psychiatry | [PMC8542696](https://pmc.ncbi.nlm.nih.gov/articles/PMC8542696/) | Peer-reviewed | Full main text |
| Baldwin & Ripley 2020, Qual Sociol Rev | [PDF](https://czasopisma.uni.lodz.pl/qualit/article/download/8147/8075/20895) | Peer-reviewed | Full |
| Freeman et al. 2021, Lancet Psychiatry | [PMC8311296](https://pmc.ncbi.nlm.nih.gov/articles/PMC8311296/) | Peer-reviewed | Full main text |
| Mehl et al. 2015, Front Psychol | [PMC4593948](https://pmc.ncbi.nlm.nih.gov/articles/PMC4593948/) + [corrigendum](https://pmc.ncbi.nlm.nih.gov/articles/PMC6724716/) | Peer-reviewed | Both full |
| Mehl et al. 2026, Schizophrenia | [PMC12992698](https://pmc.ncbi.nlm.nih.gov/articles/PMC12992698/) | Peer-reviewed | Full main text |

**Not used as evidence**

| Source | Reason |
|---|---|
| Pretus 2019, SCAN ([PMC6688447](https://pmc.ncbi.nlm.nih.gov/articles/PMC6688447/)) | Abstract only; about willingness to fight, not belief change |
| Clegg, Collings & Roxburgh 2019 (therianthropy) | Abstract only; repository blocked |
| Shah 2016; Koenig 2005; Kandler & Riemann 2013 | Paywalled |
| Kappes 2020; Blom & Sharpless 2025 | Not open access |
| Hardwicke 2016, PNAS (PMC4868433); Cochrane CBT reviews 2018 | Download failed |
| Brain 2021 critique of Baker 2019 | Blocked |
| Hatemi 2009; Eaves 1997; Keck | Secondary only, via sources above |
| Grivell 2014; Laws 2016; Persson 2021; Redlawsk 2010; Lush & Dienes 2026 preprint | Found but not read |
