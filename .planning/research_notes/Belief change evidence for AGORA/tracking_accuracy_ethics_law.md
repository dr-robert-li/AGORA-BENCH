# Tracking beliefs person by person through personal AI agents: accuracy, causal tracing, ethics and law

Status: complete, 30 December 2026. This is background for a design discussion, not legal advice. Points that need a lawyer are marked **[LAWYER]**.

**How to read the marks**
- **[C]** confirmed: I read the number or rule in the source itself, at the locator given.
- **[Corr]** corrected: the common version of the claim differs from what the source says.
- **[U]** unverifiable here: I had only a search summary, an abstract or a secondary report.
- "Inference" marks my own reasoning. Everything under a Cited Findings heading is what the source says.
- The source table at the end says how much of each source was read.

## Verdicts

| Claim | Verdict | One-line reason |
|---|---|---|
| 1. Continuous individual-level tracking is much more accurate than polls or focus groups | **Contradicted** for "what does the public think". **Partly supported** for "have these same people changed" | Self-selection does not shrink with size or frequency. A panel does separate real change from a change in who answers, but only with good baseline data and outside benchmarks |
| 2. Shifts can be causally traced to changes in the information ecosystem | **Contradicted** for tracing by observation. **Partly supported** if exposure is randomised and logged | The closest real precedent (surveys linked to people's own feeds) says its results cannot be called causal. Good experiments find small, topic-specific, often fading effects |
| 3. Observers can be given individual-level belief data acceptably | **Contradicted** as framed. **Partly supported** for group-level outputs under strict control | Belief data is specially protected, long belief records are close to impossible to anonymise, and EU research rules require non-identifying data where it would do the job. Explicit consent opens a narrow legal route, not a general one |
| 4. Observation would expose or neutralise disinformation rather than make targeting easier | **Untested** for "expose or neutralise". The "rather than" is **not supported** | No study found shows belief tracking detecting a campaign. The same data can train more persuasive systems. Fine-grained personal targeting adds little today, which limits the harm but does not remove it |

---

## 1. Accuracy: would this beat polls and focus groups?

### Takeaway
A huge self-selected user base can be worse than a poll of 1,000. Polls are themselves less accurate than they claim. The real advantage of following the same people is in measuring change, and that advantage depends on knowing who is missing.

### Cited Findings

**Evidence against the claim**
- [C] Three US vaccine surveys were compared with official counts. By mid-May 2021 the Facebook-based survey (about 250,000 responses a week) was 17 points too high, the Census Household Pulse (about 75,000) 14 points, and an Axios-Ipsos panel of about 1,000 was 4.2 points too high (p. 3). [Bradley et al. 2021](https://arxiv.org/abs/2106.05818)
- [C] The large survey's effective sample size fell below 10 in April 2021, a loss of over 99.99% (p. 8). The bias "also affects estimates of changes over time" (p. 14). Weighting on observed traits alone could not repair it (p. 12). [Bradley et al. 2021](https://arxiv.org/abs/2106.05818)
- [C] Error = (correlation between answering and the answer) × √((N−n)/n) × (spread of the answer) (eq. 2.3). With 2,315,570 respondents and a correlation of about −0.005, the information equals a random sample of about 400 (section 4.1). Half the population with a correlation of 0.05 is worth at most 400 (eq. 3.7, p. 699). The correlation cannot be estimated from the sample itself (p. 693). [Meng 2018](https://par.nsf.gov/servlets/purl/10207573)
- [C] Across 28 benchmarks and 29,937 US adults, opt-in online samples had an average error of 5.8 points against 2.6 for probability-based panels. For ages 18–29 it was 11.2 against 3.6, and for Hispanic adults 10.8 against 3.6. [Pew 2023](https://www.pewresearch.org/methods/2023/09/07/comparing-two-types-of-online-survey-samples/)

**Evidence for the claim**
- [C] An opt-in Xbox panel (345,858 people, 750,148 interviews, 93% men) showed that most of the famous October 2012 swing to Romney was a change in who answered, not in opinion (pp. 108–115).
  - Adjusting for demographics alone showed a six-point drop for Obama. Adding party, ideology and past vote cut it to 2–3 points (pp. 113–114).
  - Only 3% of people switched at all, and 0.5% went from Obama to Romney (p. 115).
  - Separate cross-sectional polls could not have shown this. [Gelman et al. 2016](https://5harad.com/papers/swingers.pdf)
- [C] The same data, adjusted, came within 0.6 points of the final national result, with a mean error of 2.5 points across the 51 state-level races. [Wang et al. 2015](https://www.stat.berkeley.edu/~aldous/157/Papers/non-rep.pdf)
- [C] The operators of the Facebook survey reply that Bradley et al. judge it on the wrong task. For most states, its time series had a rank correlation above 0.8 with official data (Figure 3). For ranking states on 27 March 2021 it was worth a random sample of nearly 4,000, not 20 (p. 9). This holds only if the bias stays roughly constant. [Reinhart & Tibshirani 2021](https://arxiv.org/abs/2109.00680)

**How accurate polls really are**
- [C] In 4,221 late polls of 608 US state-level elections (1998–2014), average error was 3.5 points, about twice what stated margins imply.
  - Stated 95% intervals covered the result 73% of the time for Senate, 74% for governor and 88% for president.
  - Shared bias averaged 2.1, 2.3 and 1.2 points, so averaging many polls does not remove it.
  - Bias showed no consistent trend over time even as response rates fell from 36% to 9%. [Shirani-Mehr et al. 2018](https://5harad.com/papers/polling-errors.pdf)
- [U] Jennings and Wlezien (2018) is usually cited for poll errors staying stable across 45 countries and 1942–2017. The open copy sat behind a bot check, so I did not read it. Do not cite it from these notes.

**What repeated questioning does to people**
- [C] In a randomised comparison (1,000 against 10,855 panelists), Pew found no evidence that frequent surveying changed news habits, party identification or voting. Voter registration rose slightly (4–7 points). [Pew 2021](https://www.pewresearch.org/methods/2021/06/09/measuring-the-risks-of-panel-conditioning-in-survey-research/)
- [C] In Australia's main probability panel, only 1,333 of 4,519 respondents completed all four annual waves, and completers differed from the rest (older, more degree-educated). Socially desirable answering rose from 3.28 to 3.39 (Figure 6). It went up for 42.5% of people and down for 22.5% (Figure 7). [Pennay et al. 2024](https://polis.cass.anu.edu.au/files/docs/2025/6/CSRM-SRCPanel_Conditioning_Methods_Paper_April_final_version.pdf)
- [C] Even good probability panels over-represent engaged people. All three in the Pew test overstated 2020 turnout by 8 or 9 points, while the opt-in samples were within 1–3 points. [Pew 2023](https://www.pewresearch.org/methods/2023/09/07/comparing-two-types-of-online-survey-samples/)

**Focus groups**
- [C] Focus groups explain the "why" and "how", improve survey questions and reach small groups. They give "no guess as to how widespread their views are". [Pew 2022](https://www.pewresearch.org/newsletter/quarterly-update/how-and-why-we-use-qualitative-research/)

### Inferences
- Comparing tracking with focus groups on accuracy is not a fair test, because focus groups do not estimate population figures. The fair comparison is with a probability panel.
- Worked example using Meng's formula: 1 million users drawn from 20 million adults, with a tiny correlation of 0.01 between being a user and holding a view, are worth about 530 random respondents.
- Users of a personal evidence-checking agent probably differ in trust in AI, interest in politics and openness to evidence. Those traits are tied to the beliefs being measured, which is the worst kind of selection. This is an expectation, not a measured result.
- Dropping out is also likely to depend on belief: people who dislike what the agent shows them will leave. The remaining group could then appear to converge on the evidence with nobody changing their mind.
- The Xbox adjustment worked because past vote had a known population total. Most beliefs have no such benchmark.

### Gaps
- No study found compares belief tracking by a personal AI agent with a probability panel.
- Whether people are more or less honest with an agent they use every day than with a survey was not researched here.
- Poll accuracy after 2014, including 2016–2024, rests on no source read in full here.

---

## 2. The measurement changes the measured

### Takeaway
A system that shows evidence and records belief is running an intervention. Its log shows how people respond to the agent, not what the public would think without it.

### Cited Findings
- [C] In experiments with 76,977 UK adults, a conversation with an AI moved opinion more than a static message: +2.94 points (41% more) with GPT-4o and +3.60 (52% more) with GPT-4.5. Between 36% and 42% of the effect was still there a month later. [Hackenburg et al. 2025](https://arxiv.org/abs/2507.13919)
- [C] Telling the model to use information was the strongest prompt tested: 10.60 points against 8.34 for a basic prompt. The amount of information explained 44% of the variation in effect. The most persuasive set-up reached 15.9 points, and 29.7% of its claims were inaccurate. [Hackenburg et al. 2025](https://arxiv.org/abs/2507.13919)
- [C] About 20% of the control group in the 2020 Facebook study reported voting differently from their earlier stated intention. [Allcott et al. 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11126999/)

### Inferences
**What can be concluded from the log alone:** that people who stayed gave different answers after using the agent. Not that the public shifted, not that the agent caused it, and not that outside media caused it.

**Designs that would fix it, strongest first**

| Design | What it buys | What it still cannot do |
|---|---|---|
| Permanent holdout: a random group is measured but never shown evidence | Separates the agent's effect from everything else | Holdout members may drop out at a different rate |
| Separate measurement: a different organisation asks the questions, on a different channel, with no link to the agent | Reduces answering to please the agent | Costs more, and linking records creates a privacy risk |
| Randomised timing of each evidence item | Gives a clean effect for each item | Spillover between people who talk to each other |
| Stepped wedge: everyone gets the agent, in random order of start date | Acceptable where denying access is a problem | Needs a model for time trends, and the control group runs out |
| Randomised measurement frequency | Measures the effect of being asked | Adds arms and needs more people |
| Probability-recruited reference panel, with devices supplied where needed | The only route to population claims | Expensive, and nonresponse remains |

- Minimum credible set: a holdout, separate measurement, a small probability reference panel, and analysis plans registered in advance.
- Individual change needs an error estimate for each item (ask twice, close together). Without it, noise will be read as a shift.

### Gaps
- No long-run (multi-year) randomised study of an evidence-showing agent was found. One month is the longest follow-up in the sources read here.

---

## 3. Can shifts be traced to the information environment?

### Takeaway
Only where exposure was assigned at random and logged. Even then the effects are small, tied to the topics covered, and cover weeks rather than years.

### Cited Findings

**The closest precedent to the proposal**
- [C] Eady et al. linked a three-wave survey of 1,496 US adults to the posts in their own Twitter timelines, April to November 2016, and looked at each person's change.
  - 1% of users accounted for 70% of exposure to Russian influence accounts, and 10% for 98%.
  - Strong Republicans saw about nine times as many of these posts as Democrats or independents.
  - No meaningful relationship was found with change in issue positions, polarisation or vote. The simulated vote change was −0.18 points (90% interval −1.15 to 0.78).
  - The authors stress that the relationships "cannot be confidently said to be causal". Exposure means posts that could have been seen, not posts that were.
  - They also warn that the campaign may have worked through second-order effects, such as distrust in elections. [Eady et al. 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC9829855/)

**The strongest experiments**

| Study | Design | Result |
|---|---|---|
| [Broockman & Kalla](https://osf.io/jrw26/download) [C] | 763 regular Fox viewers, 304 paid $15 an hour to watch CNN for four weeks in 2020, viewing checked by quizzes | Learned what CNN covered (about 0.2–0.3 SD). Trump rating −0.14 SD. Nothing on prejudice, democratic norms or uncovered topics. Largely gone two months later, with wide intervals |
| [Allcott et al. 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11126999/) [C] | 19,857 Facebook and 15,585 Instagram users, 27% paid to leave for six weeks | News knowledge down 0.098 SD (Facebook). Polarisation, perceived legitimacy and turnout about zero. Trump vote effect missed its pre-registered threshold |
| [Nyhan et al. 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10396953/) [C] | 23,377 Facebook users, like-minded content cut from 53.7% to 36.2% of the feed for three months | No measurable effect on eight attitude measures. Effects of 0.12 SD or more ruled out. None of 272 subgroup effects significant |

**Limits the authors or critics state**
- [C] Recruiting is hard. Broockman and Kalla wrote to 223,572 people to get 763 in the experiment. Allcott et al. cite an earlier study that reached 1.9 million people with ads to randomise 2,897.
- [C] Partisans greatly over-report partisan media use, so exposure must be metered rather than asked about (Broockman & Kalla, p. 10).
- [C] Six-week or three-month studies cannot see cumulative effects over years, or effects on people who were not in the study (Allcott et al.; Nyhan et al., discussion).
- [C] The environment can change without notice. During the 2020 Meta feed experiment, Facebook made 63 emergency ranking changes that the paper did not report. A separate dataset shows the share of views going to untrustworthy news fell by about 24% in that period. [Bagchi et al. 2024](https://arxiv.org/abs/2409.18393)
- [U] The original authors reportedly accept that this may limit how far the result generalises but not its validity. I saw this only in a search summary.

### Inferences
- Observational tracing fails for three separate reasons. People choose their own media. Many things change at once. And most exposure (talk, television, work) is not logged.
- A null result is as likely as a finding. A tracking system sold on "tracing" would often have to report that it cannot tell.
- What could be traced credibly is narrow: randomised exposure to specific items inside the agent, and sudden external events that hit some users and not others for reasons unrelated to their views.
- Media rollout studies (for example, staggered arrival of a TV channel) can reach longer time spans, but none was read here.

### Gaps
- No media rollout study was read. No multi-year causal study of individual belief was found.

---

## 4. Privacy and security

### Takeaway
A multi-year record of one person's beliefs is personal data almost by nature. Removing names does not change that.

### Cited Findings
- [C] In the Netflix data (480,189 people), eight ratings, two of which could be wrong, plus dates within 14 days picked out 99% of records uniquely. Two ratings with dates within three days were enough for 68% (p. 12). The authors say k-anonymity "completely fails" on this kind of data (p. 2). [Narayanan & Shmatikov](https://arxiv.org/abs/cs/0610105)
- [C] From one matched viewing history they inferred political orientation and guessed at religious views (p. 16). The real-world link was a proof of concept: two people matched out of a few dozen tried (p. 16). [Narayanan & Shmatikov](https://arxiv.org/abs/cs/0610105)
- [Corr] The widely quoted "99.98% of Americans" could be re-identified from 15 attributes. The paper's detailed result is for Massachusetts residents (Figure 3b), and the abstract states it for Americans. The study also finds that releasing only a sample gives no real deniability. [Rocher et al. 2019](https://doi.org/10.1038/s41467-019-10933-3)
- [C] Small adapters trained on private text leak who was in the training set. The best attack scored 0.775 (0.5 is chance, 1.0 is perfect) under cautious training, and approached 1.0 after ten passes over the data. High dropout lowered it by up to 0.154. [LoRA-Leak, preprint](https://arxiv.org/abs/2507.18302)
- [C] UK official statistics on births and deaths usually suppress or round counts below three, and advise a higher floor, such as five, for flexible online tables. They also warn that comparing overlapping tables can reveal individuals. [ONS policy](https://www.ons.gov.uk/methodology/methodologytopicsandstatisticalconcepts/disclosurecontrol/policyonprotectingconfidentialityintablesofbirthanddeathstatistics)

### Inferences
- A dated series of belief answers resembles the Netflix data: many items, sparse, and time-stamped. People also state many of their beliefs publicly, which gives an attacker the matching key.
- A per-person adapter should be treated as personal data about that person's beliefs, and deleted with the rest. **[LAWYER]**
- Minimum group sizes of three to five suit one-off tables. Repeated releases about the same people need a higher floor and a fixed privacy budget (differential privacy), because small differences between releases expose individuals.
- Order of preference: raw data stays on the person's device; only noisy group totals leave it; no individual record exists centrally to be stolen, sold or subpoenaed.
- Differential privacy protects by adding noise, which hurts most for small groups and small shifts. Those are what observers would most want to see.

### Gaps
- Differential privacy and federated learning sources were not read in full. De Montjoye's mobility and credit card studies were seen only as cited by Rocher et al.
- No attack study on adapters trained on one person's belief history was found.

---

## 5. Law

### Takeaway
No law read here bans the idea outright. In the EU, individual belief records need explicit consent or a specific research law, a prior impact assessment, and a reason why non-identifying data would not do. Political advertisers cannot profile on this data at all. Australia is looser today, with a large gap for political parties.

### Cited Findings

**EU: GDPR** ([official text](https://eur-lex.europa.eu/eli/reg/2016/679/oj)) [C]

| Provision | What it says | What it means here |
|---|---|---|
| Art. 9(1) | Bars processing data "revealing" political opinions or religious or philosophical beliefs, unless an exception applies | Covers the whole dataset, and beliefs that are inferred |
| Art. 9(2)(a) | Explicit consent for specified purposes; member states may rule consent out | The main route for a consumer agent |
| Art. 9(2)(d) | Non-profit political, religious or philosophical bodies, for members and regular contacts, no outside disclosure without consent | Does not cover giving data to observers |
| Art. 9(2)(j), 89(1) | Research or statistics based on law, with safeguards. If the purpose can be met without identifying people, it "shall" be | The strongest textual obstacle to claim 3 |
| Art. 7(3), 7(4) | Withdrawing must be as easy as consenting; tying a service to unnecessary consent counts against validity | Tracking cannot safely be the price of using the agent |
| Art. 17(1)(b), 17(3)(d) | Erasure on withdrawal, with a limited research exception | Reaches derived data. Trained adapters: **[LAWYER]** |
| Art. 22(1), 22(4) | Limits on solely automated decisions with legal or similar effects; stricter for special category data | Applies if the profile is used to decide anything about the person |
| Art. 35(3)(b) | Impact assessment required for large-scale special category data | Must be done before launch |
| Recital 26 | Pseudonymised data is still personal; the test includes singling out | Replacing names with codes is not enough |

- [U] A reform package (the "Digital Omnibus") is moving through the EU institutions. The Council's October 2026 position reportedly keeps the current definition of personal data. No Parliament position was found, and it is not law. Seen only in search summaries. **[LAWYER]**

**EU: AI Act** ([consolidated to 27 July 2026](https://eur-lex.europa.eu/eli/reg/2024/1689), as amended by Regulation (EU) 2026/1744 of 8 July 2026) [C]
- Art. 5(1)(a) bans AI that uses subliminal, purposefully manipulative or deceptive techniques with the aim or effect of materially distorting behaviour, by appreciably impairing informed decisions, where this causes or is likely to cause significant harm. Recital 29 says intent is not required and that harm may build up over time. In force since 2 February 2025.
- Art. 5(1)(b) covers exploiting vulnerabilities. Art. 5(1)(c) covers social scoring that leads to unjustified bad treatment.
- [Corr] Art. 5(1)(g) is often read as a ban on inferring political opinions. It covers only *biometric* categorisation, so it does not catch inferring beliefs from text or chat.
- Annex III point 8(b) lists as high-risk AI intended to influence an election or referendum result or voting behaviour. It excludes tools whose output people are not directly exposed to. Under Art. 6(3), a system listed in Annex III that profiles people is always high-risk.
- [Corr] The high-risk duties for Annex III systems now apply from **2 December 2027**, not August 2026 (Art. 113(c)).
- Recital 63: being classed as high-risk does not make a use lawful, and does not supply a legal basis for processing special category data.

**EU: political advertising, Regulation (EU) 2024/900** ([text](https://eur-lex.europa.eu/eli/reg/2024/900/oj)) [C]
- Art. 18(1) allows targeting of online political ads only if the data came from the person, they gave separate explicit consent for political advertising, **and** there is no profiling using special category data. Consent does not lift the last condition. In application since 10 October 2025 (Art. 30).

**Australia: Privacy Act 1988, version in force from 10 December 2026** ([text](https://www.legislation.gov.au/C2004A03712/latest/text)) [C]
- "Sensitive information" includes political opinions, membership of a political association, and religious and philosophical beliefs (s 6(1)).
- Collection needs consent and must be reasonably necessary, unless an exception applies (APP 3.3, 3.4). Consent may be **express or implied** (s 6(1)), which is weaker than the EU rule.
- Sensitive information may be reused without consent if the person would reasonably expect it and the new use is *directly* related to the first (APP 6.2(a)(i)).
- Since 10 December 2026, privacy policies must disclose automated decisions that significantly affect people (APP 1.7–1.9).
- Two large gaps:
  - Acts of MPs and councillors, and of contractors, subcontractors and volunteers for parties, are exempt when connected with elections, referendums or the political process (s 7C).
  - Many businesses with turnover of $3 million or less are outside the Act (s 6D). The exemption is lost if they disclose personal information for a benefit without consent (s 6D(4)(c), (7)).
- People can sue for serious invasions of privacy, including misuse of information, if the act was intentional or reckless (Sch 2, cl 7). [U] Start date of 10 June 2025 is from a law-firm summary.

**Australia: draft reform** ([exposure draft, 31 August 2026](https://consultations.ag.gov.au/rights-and-protections/privacy-reform/)) [C, draft only]
- All handling would have to be "fair and reasonable" (APP 3.1). Factors include whether less or non-personal information would do, genuine choice, and risk of harm (APP 3.2).
- Consent would have to be voluntary, informed, current, specific and unambiguous (s 6AAB). "Current" and "specific" are relaxed for ethics-approved human research.
- Sensitive information worked out from other data would count as collected once it is derived or used (s 6AAA(3)). That would cover inferred beliefs.
- Trading personal information would need consent (APP 4.2). A new research exception would need ethics approval and monitoring (s 94B).
- The draft text I searched contains no change to the political exemption in s 7C.
- [U] No sign was found that it had been introduced to Parliament by 30 December 2026. The Parliament site blocked my check. **[LAWYER]**

**United States, in brief** [C for the two provisions read]
- Virginia's privacy law lists religious beliefs as sensitive data, but not political opinions. [Va. Code § 59.1-575](https://law.lis.virginia.gov/vacode/title59.1/chapter53/section59.1-575/)
- Certificates of confidentiality make identifiable research data "immune from the legal process". They are required for federally funded research, and the government may grant them to others who apply. Consent by the participant lifts the protection. [42 U.S.C. § 241(d)](https://www.law.cornell.edu/uscode/text/42/241)

### Inferences
- Whether the agent is high-risk under the AI Act turns on its intended purpose. A general evidence tool may fall outside point 8(b). One offered to observers to shift voting views would probably fall inside. **[LAWYER]**
- Without a certificate or something like it, stored belief records can be demanded by courts, police or litigants. A consumer product would normally have no such shield. The reliable defence is not holding the records.
- The Australian political exemption means parties and their contractors could be the least regulated buyers of this data.

### Gaps
- California and other state laws were not read (the official site blocked access). UK law was not covered. No case law was checked. OAIC and EU regulator guidance was not read.

---

## 6. Harms, and who would misuse it

### Takeaway
Being watched changes what people read. On targeting, the evidence is less alarming than its reputation for personal tailoring, and more alarming for persuasive conversation in general.

### Cited Findings

**Chilling effects**
- [Corr] Penney's study of 48 terrorism-related Wikipedia articles after the 2013 surveillance revelations is usually quoted as a drop of about 30%. That figure includes one article (Hamas) with extreme spikes. Without it, the immediate drop is just under 20% (p. 32). For the 31 most sensitive articles it is over 25%, while a comparison group barely moved (p. 38). Limits: data end in August 2014, no true control group, no location data (pp. 49–50). [Penney 2016](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2769645)
- [U] Stoycheff (2016) reports that reminders of surveillance reduced willingness to voice minority views among some of 255 participants. Not read; no replication found.

**Targeting and persuasion**
- [Corr] Matz et al. (2017) is often cited as proof of political manipulation. It tested ads for beauty products, a crossword app and a game. Matched ads had 1.54 times the odds of a purchase in study 1, on 390 purchases from 3.1 million people reached. [Matz et al. 2017](https://pmc.ncbi.nlm.nih.gov/articles/PMC5715760/)
- [U] A published letter by Eckles and others says such studies "face threats to internal validity", and the authors replied. I could access only the titles.
- [C] Tailoring political messages to one trait beat the single best message on one issue set (5.96 against 3.48 points), using more than one trait added nothing, and a second study found no advantage. [Tappin et al. 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10288628/)
- [C] GPT-4 messages tailored to the reader did no better than untailored ones (4.83 against 6.20 points, P = .226). The authors think this may be a lower bound. [Hackenburg & Margetts 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11181035/)
- [C] In conversation, personalisation added 0.43 points and never more than 1. But training on past persuasion conversations let a small open model match GPT-4o. [Hackenburg et al. 2025](https://arxiv.org/abs/2507.13919)

**Cambridge Analytica, from the UK regulator's closing letter** [C]
- About 300,000 app users exposed data on up to 87 million people through their friends (para 20). Data on about 30 million US voters was matched to names and addresses and scored for partisanship, partly from political and religious likes (paras 18, 29–30).
- The methods were common ones (para 26). Real-world accuracy was "likely much lower" than claimed, and staff had doubts (para 27). Whether specific data was used in a specific campaign could not be determined (para 30).
- A signed deletion certificate existed alongside internal confusion over whether deletion had worked (paras 21–22). [ICO letter, 2 October 2020](https://cy.ico.org.uk/media2/migrated/2618383/20201002_ico-o-ed-l-rtl-0181_to-julian-knight-mp.pdf)

**Would it expose disinformation?**
- [C] Eady et al. could study the Russian campaign only because Twitter had identified the accounts and published the list. The survey data did not find the campaign. [Eady et al. 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC9829855/)

### Inferences
- The main targeting risk is not a slightly better tailored advert. It is a dataset of "what was said, and whether the belief moved", which is the training signal for a more persuasive system. A belief-tracking agent produces it as a by-product.
- Individual records also enable things that need no persuasion: finding dissenters, pressuring staff, choosing whom to discourage from voting, or blackmail.
- Belief shifts are a weak detector of campaigns. Exposure is concentrated in few people, effects are near zero, and ordinary news moves opinion too. Detecting campaigns from content and account behaviour looks more direct, though I did not research that here.
- If people learn they are observed, the most exposed groups are likely to go quiet or leave first. That would damage accuracy as well as rights.

### Gaps
- No study was found on coercion by employers or states using belief data from AI agents.

---

## 7. Research ethics and freedom of thought

### Takeaway
Secretly shifting or measuring beliefs has twice caused a public scandal. Consent, disclosure and an easy exit are the minimum. Human rights law protects people from being made to reveal their thoughts, and from punishment for thoughts that are only inferred.

### Cited Findings
- [C] Facebook changed the emotional content of 689,003 people's feeds for a week in 2012. It treated its data use policy as informed consent. The effects were tiny (d = 0.001 to 0.02). [Kramer et al. 2014](https://pmc.ncbi.nlm.nih.gov/articles/PMC4066473/) The journal published an [Editorial Expression of Concern](https://pmc.ncbi.nlm.nih.gov/articles/PMC4115552/); I confirmed it exists but could not open its text. The paper has not been retracted as far as the index shows.
- [Corr] The 2025 University of Zurich study on Reddit is sometimes described as ethics-approved.
  - The committee had reviewed it, and advised that participants "should be informed as much as possible" and platform rules followed. Its advice was not binding.
  - The AI accounts posed as, among others, a rape victim and a Black man opposed to Black Lives Matter.
  - About 1,700 comments were posted by 13 accounts, according to the moderators and researchers.
  - The lead researcher received a formal warning, the results were not to be published, and the university promised stricter review. [Retraction Watch](https://retractionwatch.com/2025/04/28/experiment-using-ai-generated-posts-on-reddit-draws-fire-for-ethics-concerns/) and a Washington Post report of 30 April 2025.
- [C] US rules for covered research require consent that states the purpose, duration, foreseeable risks and confidentiality limits, and that people may stop at any time without penalty. [45 CFR 46.116(a)–(b)](https://www.ecfr.gov/current/title-45/section-46.116)
- [C] ICCPR Article 18(1) protects freedom of thought. Article 18(2) bars coercion that would impair freedom to have or adopt a belief. [ICCPR](https://documents.un.org/api/symbol/access?s=A/RES/2200(XXI)&l=en&t=pdf)
- [C] The UN Special Rapporteur's 2021 report ([A/76/380](https://documents.un.org/api/symbol/access?s=A/76/380&l=en&t=pdf)) maps four possible parts of the right: not being forced to reveal thoughts, no punishment for them, no impermissible alteration, and an enabling environment (para 25).
  - Punishing *inferred* thoughts breaches the right whether or not the inference is correct (para 27).
  - Ordinary persuasion is not coercion (para 31). Whether influence becomes manipulation depends on consent, concealment, unequal power and harm (para 36).
  - The right is absolute but underdeveloped, with little case law (paras 4, 95). The report is persuasive, not binding.
  - It asks technology companies to assess their effect on freedom of thought, publish transparency reports and allow independent research (para 100).

### Inferences
- Tested against para 36, an evidence agent does well on concealment if it is open about its aim. It is weak on unequal power: one operator would choose what counts as "validated" evidence for everyone.
- That choice is the main paternalism problem. Showing sources, showing disagreement among experts, and letting people pick or challenge the evidence base would reduce it.
- Consent to "be shown evidence" is not consent to "have my belief change studied", and neither is consent to "be observed by third parties". These should be three separate choices.
- Consent given once cannot cover years of tracking. It should be renewed on a schedule.

### Gaps
- Australia's National Statement on human research ethics was not read, though the draft Bill relies on it.

---

## 8. Safeguards and existing models

### Cited Findings
- [C] **LISS panel (Netherlands):** data are free for non-commercial research. Users sign a statement not to release information about individuals, and may not pass copies on. [LISS archive rules](https://www.lissdata.nl/how-it-works-archive)
- [C] **Five Safes (UK):** safe data, projects, people, settings and outputs. Approved researchers work inside a secure setting, and outputs are checked before release. [UK Data Service](https://ukdataservice.ac.uk/help/secure-lab/what-is-the-five-safes-framework/)
- [C] **Pew's American Trends Panel:** recruits at random by address, surveys subsamples rather than everyone each time, and retires members of over-represented groups. [Pew 2023](https://www.pewresearch.org/methods/2023/09/07/comparing-two-types-of-online-survey-samples/)

### Inferences: what an acceptable version would look like
1. Beliefs stay on the person's device, under their control, with real deletion.
2. Observers receive only group figures, above a minimum group size, with noise added and a fixed release schedule.
3. No individual-level access for states, employers, campaigns or advertisers, written into the governing documents and not only the privacy policy.
4. An independent body, not the operator, approves questions, evidence standards and releases.
5. A random holdout, separate measurement and a probability reference panel.
6. No use of belief-change logs to train persuasion, stated publicly and audited.
7. Claims limited to "among participants" unless the reference panel supports more.

This would be a consented research panel with an evidence tool attached. It is defensible, but it is a much smaller claim than the original idea.

### Gaps
- Data trusts and Understanding Society's access rules were not read (the latter's site blocked access).

---

## Sources

| Source | Link | Type | Read |
|---|---|---|---|
| Bradley et al. 2021, *Nature* | https://arxiv.org/abs/2106.05818 | Peer-reviewed (arXiv v3 read) | Main text and methods; not supplement |
| Meng 2018, *Annals of Applied Statistics* | https://par.nsf.gov/servlets/purl/10207573 | Peer-reviewed | Full |
| Reinhart & Tibshirani 2021 | https://arxiv.org/abs/2109.00680 | Preprint | Full, except references |
| Gelman et al. 2016, *QJPS* | https://5harad.com/papers/swingers.pdf | Peer-reviewed | Full, with appendix |
| Wang et al. 2015, *Int. J. Forecasting* | https://www.stat.berkeley.edu/~aldous/157/Papers/non-rep.pdf | Peer-reviewed | Partial |
| Shirani-Mehr et al. 2018, *JASA* | https://5harad.com/papers/polling-errors.pdf | Peer-reviewed | Full (table digits lost in conversion) |
| Pew 2023, opt-in against probability samples | https://www.pewresearch.org/methods/2023/09/07/comparing-two-types-of-online-survey-samples/ | Research organisation report | Overview; not chapters or appendix |
| Pew 2021, panel conditioning | https://www.pewresearch.org/methods/2021/06/09/measuring-the-risks-of-panel-conditioning-in-survey-research/ | Research organisation report | Body; not appendices |
| Pew 2022, qualitative research | https://www.pewresearch.org/newsletter/quarterly-update/how-and-why-we-use-qualitative-research/ | Newsletter | Full |
| Pennay et al. 2024 | https://polis.cass.anu.edu.au/files/docs/2025/6/CSRM-SRCPanel_Conditioning_Methods_Paper_April_final_version.pdf | Methods paper by the panel's operators, not journal-reviewed | Main results; not all discussion or appendices |
| Hackenburg et al. 2025, "Levers" | https://arxiv.org/abs/2507.13919 | Preprint read; since published in *Science* (10.1126/science.aea3884, not read) | Main text and methods; not supplement |
| Allcott et al. 2024, *PNAS* | https://pmc.ncbi.nlm.nih.gov/articles/PMC11126999/ | Peer-reviewed; the index lists a correction dated March 2026, content not seen | Main text; not supplement |
| Nyhan et al. 2023, *Nature* | https://pmc.ncbi.nlm.nih.gov/articles/PMC10396953/ | Peer-reviewed; erratum November 2023 | Main text; methods and extended data in part |
| Broockman & Kalla, *Journal of Politics* | https://osf.io/jrw26/download | Peer-reviewed (accepted manuscript) | Nearly all of main text; not appendix |
| Eady et al. 2023, *Nature Communications* | https://pmc.ncbi.nlm.nih.gov/articles/PMC9829855/ | Peer-reviewed | Main text; methods in part; not supplement |
| Bagchi et al. 2024 | https://arxiv.org/abs/2409.18393 | Letter to *Science*, preprint copy | Full |
| Guess et al. 2023, *Science* | https://doi.org/10.1126/science.abp9364 | Peer-reviewed; two errata listed | Not read; known only through Bagchi et al. |
| Tappin et al. 2023, *PNAS* | https://pmc.ncbi.nlm.nih.gov/articles/PMC10288628/ | Peer-reviewed | Full main text |
| Hackenburg & Margetts 2024, *PNAS* | https://pmc.ncbi.nlm.nih.gov/articles/PMC11181035/ | Peer-reviewed | Full main text |
| Matz et al. 2017, *PNAS* | https://pmc.ncbi.nlm.nih.gov/articles/PMC5715760/ | Peer-reviewed; critiques published | Main text; not supplement |
| Eckles et al. 2018, letter on Matz | https://doi.org/10.1073/pnas.1805363115 | Peer-reviewed letter | Title only (blocked) |
| Narayanan & Shmatikov | https://arxiv.org/abs/cs/0610105 | Preprint of a conference paper | Body; not appendices |
| Rocher et al. 2019, *Nature Communications* | https://doi.org/10.1038/s41467-019-10933-3 | Peer-reviewed | Main text; not supplement |
| LoRA-Leak 2025 | https://arxiv.org/abs/2507.18302 | Preprint | Partial |
| Penney 2016, *Berkeley Technology Law Journal* | https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2769645 | Law journal (author's version) | Results, limits and tables; theory skimmed |
| Stoycheff 2016 | *Journalism & Mass Communication Quarterly* 93(2), 296–311 | Peer-reviewed | Search summary only |
| Jennings & Wlezien 2018 | *Nature Human Behaviour* | Peer-reviewed | Search summary only (blocked) |
| Kramer et al. 2014, *PNAS* | https://pmc.ncbi.nlm.nih.gov/articles/PMC4066473/ | Peer-reviewed; expression of concern | Full |
| Retraction Watch, 28 April 2025 | https://retractionwatch.com/2025/04/28/experiment-using-ai-generated-posts-on-reddit-draws-fire-for-ethics-concerns/ | News | Main points |
| Washington Post, 30 April 2025 | Copy on a public mailing list | News | Full |
| ICO letter, 2 October 2020 | https://cy.ico.org.uk/media2/migrated/2618383/20201002_ico-o-ed-l-rtl-0181_to-julian-knight-mp.pdf | Regulator | Annex 2 in full; letter in part |
| GDPR | https://eur-lex.europa.eu/eli/reg/2016/679/oj | Legal text | Arts 6, 7, 9, 17, 22, 35, 89 and recitals 26, 33, 56, 71 |
| AI Act, consolidated 27 July 2026 | https://eur-lex.europa.eu/eli/reg/2024/1689 | Legal text (consolidation has no legal effect itself) | Arts 5, 6, 113, Annex III point 8, recitals 28, 29, 62, 63 |
| Regulation (EU) 2024/900 | https://eur-lex.europa.eu/eli/reg/2024/900/oj | Legal text | Arts 18 and 30, definitions |
| Privacy Act 1988 (Cth) | https://www.legislation.gov.au/C2004A03712/latest/text | Legal text | Provisions cited |
| Exposure draft Privacy Bill 2026 | https://consultations.ag.gov.au/rights-and-protections/privacy-reform/user_uploads/exposure-draft-bill-2026.pdf | Draft law | Schedule 1; new APPs 3 and 4; s 94B |
| Virginia Code § 59.1-575 | https://law.lis.virginia.gov/vacode/title59.1/chapter53/section59.1-575/ | Legal text | Sensitive data definition |
| 42 U.S.C. § 241(d) | https://www.law.cornell.edu/uscode/text/42/241 | Legal text (unofficial copy) | Subsection (d) in full |
| 45 CFR 46.116 | https://www.ecfr.gov/current/title-45/section-46.116 | Legal text | Paragraphs (a), (b), most of (c) |
| ICCPR Article 18 | https://documents.un.org/api/symbol/access?s=A/RES/2200(XXI)&l=en&t=pdf | Legal text | Art. 18(1)–(2) |
| A/76/380, UN Special Rapporteur | https://documents.un.org/api/symbol/access?s=A/76/380&l=en&t=pdf | UN report, not binding | Full |
| ONS disclosure policy | https://www.ons.gov.uk/methodology/methodologytopicsandstatisticalconcepts/disclosurecontrol/policyonprotectingconfidentialityintablesofbirthanddeathstatistics | Official guidance | Partial |
| UK Data Service, Five Safes | https://ukdataservice.ac.uk/help/secure-lab/what-is-the-five-safes-framework/ | Guidance | Full |
| LISS archive rules | https://www.lissdata.nl/how-it-works-archive | Panel rules | Full |

**Retraction check:** the Europe PMC index was checked for ten of the main papers, and separately for Kramer et al. and Guess et al. No retraction was listed. Corrections and comments are noted in the table. Broockman & Kalla, Gelman et al., Shirani-Mehr et al. and Penney were not checked this way.
