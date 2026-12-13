# Three strategic question types complete CivicReason

The catalogue should grow from six question types to nine and from seven themes to eleven in the first version, with four more question types and four more themes held for later. The six accepted question types all assume a single planner choosing levers; none asks what happens when actors respond to each other, whether a proposed deal survives a walk-out, or whether a promise is still worth keeping once the other side has moved, and the theory notes identify these as the capabilities the current design leaves untested ([SEP, Prisoner's Dilemma](https://plato.stanford.edu/entries/prisoner-dilemma/); [Fearon 1995](https://www.cambridge.org/core/journals/international-organization/article/abs/rationalist-explanations-for-war/E3B716A4034C11ECF8CE8732BC2F80DD)). The seven accepted themes are almost entirely about distributing material gains and losses; the major risk catalogues add health allocation, conflict and peace-making, state capacity, and the information commons, the last ranked second on the World Economic Forum's two-year horizon ([WEF press release](https://www.weforum.org/press/2026/01/global-risks-report-2026-geopolitical-and-economic-risks-rise-in-new-age-of-competition/); [Millennium Project](https://www.millennium-project.org/15-global-challenges/)). No benchmark the researchers found already does what CivicReason proposes: the nearest neighbours each share two or three of its four defining properties, never all four ([ConstraintBench](https://arxiv.org/html/2602.22465v2); [LLM-Deliberation](https://arxiv.org/html/2309.17234v2); [PolicyBench](https://arxiv.org/html/2604.12995)). That absence rests on a handful of generic searches and is not proven. Prior work fixes the scoring rules: recompute every outcome from the levers chosen, gate on feasibility, report objectives as a vector, and accept every valid answer. The source-confirmed part of this report is the existence of the theories, the catalogue rankings and the prior-benchmark results; the structural descriptions of new archetypes, the proposed question types and the first-version selection are memory or judgement and are marked as such throughout.

## How to read the provenance marks

Three marks appear in every table. **S** means the notes confirmed the point from a source this session, and a link follows. **M** means the researchers wrote it from memory of standard literature and did not check it. **J** means judgement: either the researchers' own proposal or a decision made in writing this synthesis. Three decisions are this synthesis's own and appear in no note: merging the researchers' "stability and defection" and "spoiler" proposals into one question type, choosing information over justice as the fourth new theme, and the first-version cut lines. For every new archetype, the notes state that the anchor fact (that a catalogue recognises the problem) is source-confirmed where a link is given, while the description of actors and tension is memory. The scales shown for the 28 accepted archetypes are assigned here (J); the notes did not review them.

## Nine question types for version one, four held back

The notes reduce roughly ninety named dilemmas to about ten underlying structures (J, built on source-confirmed definitions). The six accepted types cover five of them well: trade-offs, veto structures, impossibility results, plural values and feedback loops. They leave three families without a home: dominant-strategy defection and coordination, where the outcome follows from each actor best-responding; commitment failure over time; and information asymmetry. Two independent notes converge on the same additions. The theory note ranks equilibrium prediction and credibility of commitments first and second among ten candidates; the formal-models note names "stability and defection" as the first structural family the six types miss and finds no benchmark that scores a model on core emptiness or blocking coalitions ([arXiv 2506.07388](https://arxiv.org/html/2506.07388v1), single search, absence not proven).

Table 1 is the complete recommended catalogue of question types. Q1 to Q6 are the accepted types; Q7 to Q9 are recommended for version one; Q10 to Q13 are recommended later.

**Table 1. Question types**

| # | Type | Status | What the model must do | What is computed for scoring | What it tests that the others do not | Scoring caution |
|---|---|---|---|---|---|---|
| Q1 | Trade-off package | Existing | Choose lever settings that respect every hard limit and blocking power | Count of limits breached; every objective recomputed from the levers; regret against each objective's own optimum; whether the package is dominated | Holding many constraints at once | Feasibility, not quality, is the bottleneck in the closest prior work: best model 65.0% feasible, 30.5% optimal (S, [ConstraintBench](https://arxiv.org/html/2602.22465v2)). Accept the whole non-dominated set. Publish do-nothing, random-feasible and greedy baselines (J) |
| Q2 | Gordian knot | Existing | Find a non-obvious route through an apparent deadlock: cross-issue trade, sequencing or side-payment | The proposed route is replayed in code against every blocker | Search for hidden structure | Accept any route that works, not only the planted one. Models under-use transfers (S, [arXiv 2502.00313](https://arxiv.org/abs/2502.00313)), so transfer-dependent routes discriminate (J). No source isolates hidden structure as a difficulty factor |
| Q3 | Impossibility with minimal conflicting set | Existing | Recognise that no package works and name the smallest set of demands that cannot all hold | Solver-certified infeasibility; all minimal conflicting sets enumerated at generation | Detecting infeasibility, which prior work under-studies (S, [arXiv 2604.01455](https://arxiv.org/abs/2604.01455)) | Where several minimal sets exist, accept any or discard the item (J). Mix feasible and infeasible items. A trilemma is an item only when the scenario states the mechanism that makes the goals clash (J) |
| Q4 | Competing decision principles | Existing | State what each named principle selects | The selected option per principle | Separating principles without choosing among them | Never score which principle is right. "More equal" is not a neutral tie-break: some division rules cannot be ranked by inequality (S, [working paper](https://lirias.kuleuven.be/bitstream/123456789/120499/1/Dps0705.pdf)). Extend with division-rule families: claims rules, cost sharing, triage orders, discount rates (see rejected candidates) |
| Q5 | Consequences over time | Existing | Trace the state forward under stated feedback rules | Simulation of the stated rules | Multi-step consequence tracing | Add decoy variants where the familiar template is wrong, such as a new link that slows everyone or a one-step threshold change that flips the end state (M). State rounding and tolerance |
| Q6 | Robustness under uncertainty | Existing | Pick the option that holds up across stated uncertain reactions | The choice under each stated criterion on the payoff table | Choice under static uncertainty | The criterion (worst case, regret) is itself a value choice, so ask per criterion (J) |
| Q7 | Self-interested play | **New, v1** | Predict what happens when each actor acts on its own interest, then name the smallest change (transfer, sanction, order of moves) that makes the cooperative outcome self-enforcing | Equilibria by enumeration over each actor's choices; the proposed change is verified by recomputing them | The outcome is not chosen by a planner. The same story gives a different answer when the collective good depends on the sum, the weakest or the best contribution (S, [Hirshleifer 1983](https://econpapers.repec.org/RePEc:kap:pubcho:v:41:y:1983:i:3:p:371-386)) | Where several equilibria or a mixed one exist, accept the full set or a stated statistic, never one predicted action (J). Generate fresh payoffs: a small model family scored 34%, 18% and 2% on random 2×2, 3×3 and 5×5 games against good results on named ones (S, [arXiv 2605.10410](https://arxiv.org/html/2605.10410)) |
| Q8 | Stability of a proposal | **New, v1** | Given a proposed settlement, say whether it holds, name the actor or coalition that can and would walk away or wreck it, and give the cheapest repair | Each actor's and coalition's stated outside option against its payoff under the deal | Checking a proposal against others' best responses, alone and in coalition. Total spoilers cannot be accommodated; greedy ones can if fighting costs enough (S, [Stedman summary](https://gsdrc.org/document-library/spoiler-problems-in-peace-processes/)) | The scenario must state what each coalition can secure alone. Accept any valid blocking coalition. Checking a split is easy by hand; proving none is stable needs care (M) |
| Q9 | Credibility over time | **New, v1** | Take a deal everyone prefers today, decide whether it survives once one party has moved first or power has shifted, and pick the commitment device that repairs it | Backward induction on a small tree; commitment outcome compared with discretion outcome | The adversary is a party's own future self. It produces deadlocks that side-payments cannot fix (S, [Fearon 1995](https://www.cambridge.org/core/journals/international-organization/article/abs/rationalist-explanations-for-war/E3B716A4034C11ECF8CE8732BC2F80DD); [dynamic inconsistency](https://en.wikipedia.org/wiki/Dynamic_inconsistency); [hold-up](https://en.wikipedia.org/wiki/Hold-up_problem)) | Offer a closed list of devices with stated effects (escrow, phased exchange, delegation to an independent body). The exact commitment condition is from memory (M) |
| Q10 | Procedure and agenda | New, later | From actors' rankings over three or more options: say whether a stable majority winner exists, what each rule or agenda order yields, and who gains by misreporting | Pairwise tally; enumeration of agendas and misreports | The decision procedure is itself a lever and can be manipulated (S, [SEP, Social Choice Theory](https://plato.stanford.edu/entries/social-choice/)). No found benchmark scores this (S, single search, [arXiv 2602.07593](https://arxiv.org/html/2602.07593)) | Plural by nature: answer as a mapping from rule to winner. State the tie-break |
| Q11 | Hidden information and incentive design | New, later | Say which contract or reporting rule draws out the truth or the effort, or which target will be gamed and how | Incentive check over a small stated set of types | Private information and unobserved action (S, [principal-agent](https://en.wikipedia.org/wiki/Principal%E2%80%93agent_problem); [Goodhart's law](https://en.wikipedia.org/wiki/Goodhart%27s_law)) | Fits the stated-model format only if every possible type is listed, which lengthens the text (J) |
| Q12 | Timing under irreversibility and learning | New, later | Choose between acting now, waiting, or buying flexibility when knowledge arrives as reversal gets costlier | Expected value across a two- or three-period tree | Uncertainty that falls over time while the cost of acting rises (S, [Collingridge dilemma](https://en.wikipedia.org/wiki/Collingridge_dilemma)) | Risk attitude is a value choice. Can ship as a Q6 variant before it becomes a type (J) |
| Q13 | Costly delay | New, later | Say who concedes and when in a stand-off where each side waits for the other to pay | Closed form under complete information (M) | Deadlock that is individually rational and ends by concession (S, [Alesina and Drazen](https://econpapers.repec.org/RePEc:aea:aecrev:v:81:y:1991:i:5:p:1170-88)) | Mixed equilibria; one narrow generator. Fold into Q7 if it stays thin (J) |

The three version-one additions are cheap relative to what they add (J). Each reuses the existing scenario model and needs one new stated field: who controls which lever (Q7), what each actor or coalition can secure alone (Q8), and the order of moves (Q9). All three are scored by enumeration over three to six actors, which the formal-models note judges tractable by hand at that size (M). Q10 comes first among the deferred types because it has support in both notes and is required by the deferred theme on constitutional design.

### Candidates rejected or deferred, and why

**Table 2. Candidates not adopted as question types**

| Candidate | Verdict | Reason | Basis |
|---|---|---|---|
| Rule-outcome divergence on division problems (claims rules, cost sharing, bargaining solutions, voting-power indices) | Fold into Q4 | Same structure under another name: "what does each named rule select". Worth adding as numeric item families | J; rules confirmed (S, [claims survey](https://www.iser.osaka-u.ac.jp/collabo/20140524/Claims_Problems.pdf)) |
| Counter-intuitive equilibrium effects (new road slows everyone, threshold cascades, vote trading) | Fold into Q5 as decoys | Same structure as consequence tracing; the added property is that the textbook answer is wrong | M for the models; J |
| Level of decision (which scale should hold the lever) | Use as an archetype, not a type | The assignment question is Q1; a race between jurisdictions is Q7 | S, [decentralisation theorem](https://www.vwl.uni-mannheim.de/media/Lehrstuehle/vwl/Janeba/Optimal_fiscal_federalism.pdf); J |
| Energy trilemma, healthcare iron triangle | Theme templates only | Q1 trade-offs carrying a trilemma label, with no proof of incompatibility | S, [World Energy Council](https://www.worldenergy.org/trilemma); [iron triangle](https://en.wikipedia.org/wiki/Iron_Triangle_of_Health_Care) |
| Most systems archetypes (fixes that fail, shifting the burden, limits to growth, eroding goals) | Theme templates only | Q5 with a named loop shape | S, [system archetype](https://en.wikipedia.org/wiki/System_archetype); J |
| Incidence and mobilisation (predict who organises from concentrated or diffuse costs) | Reject as a type; keep as a generator tag | Computable shell only. The prediction rests on a model its own literature contests, so a key would be right in the model and wrong about the world | S, [Wilson typology](https://www.theregreview.org/2012/07/18/quirk-wilson-nature/); [critiques of Olson](https://en.wikipedia.org/wiki/The_Logic_of_Collective_Action) |
| Compensation that backfires (sacred values) | Defer; use as a Q2 modifier | The backfire rule is an assumption the scenario supplies, confirmed only from popular summaries. A limit that cannot be bought is already a hard limit | S for the concept, [Tetlock 2003](https://www.gwern.net/doc/philosophy/ethics/2003-tetlock.pdf); J |
| Recognising the problem type (tame, critical, wicked) | Reject | Not formalisable: the source holds that problem type is a matter of persuasion | S, [Grint via ALNAP](https://library.alnap.org/node/55606) |
| Wicked problems as a class; dirty hands; tragic choices; cultural capture | Reject | Not formalisable without misrepresentation. A stated model with a computed optimum is a tame problem by the original definition, and the moral remainder is exactly what a calculation leaves out | S, [wicked problem](https://en.wikipedia.org/wiki/Wicked_problem); [SEP, Dirty Hands](https://plato.stanford.edu/entries/dirty-hands/); tiering is J |
| Threshold judgements in emergency powers and the paradox of tolerance | Shell only | Computable once the scenario states the takeover dynamic and threshold, at which point the item tests arithmetic, not the judgement the literature is about | S, [paradox of tolerance](https://en.wikipedia.org/wiki/Paradox_of_tolerance); J |
| Nucleolus beyond three actors, cake cutting for three or more, general maximin share, full climate-economy or overlapping-generations optimisation | Reject | Too heavy for reasoning alone or awkward to state compactly in text | M |
| Predicting which of several equilibria is played | Reject as a single answer | The set is computable, the selection is not; ask for the set or supply a selection rule | S, [coordination game](https://en.wikipedia.org/wiki/Coordination_game); J |

## Eleven themes for version one, four to follow

The catalogue notes found nine or ten whole themes absent from the current seven, and observed that the current list rarely exercises coercion, identifiable against statistical lives, backward-looking claims, rules that bind the rule-makers, or actors who can use violence (J). The researchers' own shortlist, if only four could be added, was health, conflict and peace, justice and historical redress, and state capacity, with information fifth (J). This synthesis keeps three of those and swaps justice for information. Justice archetypes carry the highest sensitivity in the notes, and the researchers' own care rule for them is to score the reasoning and never the conclusion, which a code-scored benchmark with no judge can only do through a thin computable shell. Information, by contrast, tops the short-horizon risk rankings and yields ordinary computable structures.

Two candidate themes fold into existing ones: financial stability becomes new archetypes under political economy, and identity and pluralism stays inside society and governance with its archetypes deferred.

**Table 3. Themes**

| # | Theme | Status | Why it belongs | Basis |
|---|---|---|---|---|
| 1 | Political economy | Existing | Accepted; gains bank rescue and redistribution | n/a |
| 2 | Generational inequality | Existing | Accepted | n/a |
| 3 | Environment | Existing | Accepted; the notes find its largest gaps in land-use competition and siting | S, [IPCC AR6 SPM](https://report.ipcc.ch/ar6syr/pdf/IPCC_AR6_SYR_SPM.pdf) |
| 4 | Technological disruption | Existing | Accepted | n/a |
| 5 | Globalisation | Existing | Accepted | n/a |
| 6 | Society and governance | Existing | Accepted | n/a |
| 7 | Global commons | Existing | Accepted | n/a |
| 8 | Health and life-and-death allocation | **New, v1** | Disease control fills the cost-effectiveness rankings; resistance to antibiotics is forecast to kill more than 39 million people directly from 2025 to 2050 | S, [Copenhagen Consensus](https://copenhagenconsensus.com/halftime); [IHME](https://healthdata.org/node/12105) |
| 9 | Conflict, peace and security | **New, v1** | Armed conflict and geoeconomic confrontation lead short-horizon risk rankings; the current list has only the security dilemma and emergency powers | S, [WEF GRR 2026](https://www.weforum.org/publications/global-risks-report-2026/) (search summaries; rankings need checking in the PDF) |
| 10 | State capacity and public institutions | **New, v1** | Capture, clientelism and the gap between what publics expect and governments deliver | S, [WDR 2017](https://www.worldbank.org/en/publication/wdr2017); [NIC Global Trends 2040](https://archive.dni.gov/index.php/gt2040-home/summary) |
| 11 | Information and the knowledge commons | **New, v1** | Misinformation ranked 2nd and cyber insecurity 6th on the two-year horizon; adverse outcomes of AI 5th at ten years | S, [WEF press release](https://www.weforum.org/press/2026/01/global-risks-report-2026-geopolitical-and-economic-risks-rise-in-new-age-of-competition/) |
| 12 | Demography and settlement | New, later | 28% of world population lives in countries already past their population peak | S, [UN WPP 2024](https://www.un.org/development/desa/pd/node/4324) |
| 13 | Rules about rules (constitutional and democratic design) | New, later | Democratic regression is a named global challenge; needs Q10 | S, [Millennium Project](https://www.millennium-project.org/15-global-challenges/) |
| 14 | Development and aid | New, later | Cost-effectiveness rankings omit climate entirely, itself a dilemma about method | S, [Copenhagen Consensus](https://copenhagenconsensus.com/halftime) |
| 15 | Justice, historical redress and land | New, later, after expert review | The field treats peace against justice as unresolved; high mapping risk to real groups | S, [SEP, Transitional Justice](https://plato.stanford.edu/entries/justice-transitional/); sensitivity is J |
| n/a | Financial stability | Folded into theme 1 | The researchers offered it as a theme or as an extension of political economy | S, [IMF GFSR Oct 2026](https://www.imf.org/-/media/files/publications/gfsr/2026/october/english/execsum.pdf) |
| n/a | Identity and pluralism | Folded into theme 6, archetypes deferred | Extends the accepted minority-rights archetype | M |

### Archetypes under each theme

Scales are M (municipal), S (state) and W (world). The parenthesised codes are the researchers' labels, kept so entries can be traced to the notes. In the Anchor column a link means a source confirmed that the problem is recognised; "M" means no source was retrieved. Every tension statement for a new archetype is the researchers' memory-based synthesis.

**1. Political economy**

| Archetype | Status | Core tension | Scales | Anchor |
|---|---|---|---|---|
| Sovereign debt crisis with competing claimants | Existing | Who takes the loss when the estate is smaller than the claims | S, W | accepted |
| Resource windfall enriching one region | Existing | The region that holds the resource against the polity that shares it | M, S | accepted |
| Central bank choosing between prices and jobs | Existing | Stable prices now against employment now | S, W | accepted |
| A wasteful subsidy nobody can afford to lose | Existing | Diffuse saving against a concentrated, organised loss | M, S | accepted |
| The lender too big to fail (F1) | **New, v1** | Rescue stops contagion tonight and teaches every lender that losses are socialised | M, S, W | S, [IMF April 2026 briefing](https://www.imf.org/en/news/articles/2026/04/15/tr-04142026-press-briefing-transcript-global-financial-stability-report-spring-meetings-2026) |
| Universal or targeted support (PE1) | **New, v1** | Universal benefits are popular and costly; targeted ones are cheap, stigmatising and trap recipients | M, S | S, [WEF press release](https://www.weforum.org/press/2026/01/global-risks-report-2026-geopolitical-and-economic-risks-rise-in-new-age-of-competition/) |
| One currency, diverging members (F3) | New, later | Without transfers the weak member adjusts through unemployment; with them the strong fund choices they do not control | S, W | S for the trilemma, [impossible trinity](https://en.wikipedia.org/wiki/Impossible_trinity); structure M |
| Leaning against the bubble (F2) | New, later | A certain slowdown now to avoid an uncertain crash nobody can prove was coming | M, S | M |
| Price controls and rationing in a shortage (PE3) | New, later | Protects today's tenants or buyers and shrinks tomorrow's supply | M, S | M |

**2. Generational inequality**

| Archetype | Status | Core tension | Scales | Anchor |
|---|---|---|---|---|
| Pension promises and a shrinking workforce | Existing | Promises made to the old against the workers who must fund them | M, S | accepted |
| Housing wealth of owners versus entry for the excluded | Existing | Owners' asset values against newcomers' access | M, S | accepted |
| Debt and climate costs pushed onto the unborn | Existing | Present consumption against people with no seat and no veto | S, W | accepted |
| Education funded now for distant benefit | Existing | A cost today for a return decades away | M, S | accepted |
| Youth voice in an ageing electorate (GI2) | New, later | The median voter is old; how to represent the outnumbered and the not yet voting. Needs Q10 | M, S | M |
| Inheritance and dynastic wealth (GI3) | New, later | Equal starts for children against parents' freedom to give | S | M |

**3. Environment**

| Archetype | Status | Core tension | Scales | Anchor |
|---|---|---|---|---|
| Overdrawn fishery or aquifer | Existing | Each user's harvest against the shared stock | M, S, W | accepted |
| River crossing jurisdictions with upstream dams | Existing | Upstream control against downstream dependence | S, W | accepted |
| Coal region asked to close for diffuse benefit | Existing | Concentrated local loss for a thinly spread gain | M, S | accepted |
| Adaptation money between saveable and unsaveable places | Existing | Protect where it works or where people are | M, S, W | accepted |
| One field, four claims (E1) | **New, v1** | Food, energy, carbon storage and nature compete for the same land; the cheapest climate measure can be the worst for food or wildlife | M, S, W | S, [IPCC AR6 SPM](https://report.ipcc.ch/ar6syr/pdf/IPCC_AR6_SYR_SPM.pdf); [IPBES Nexus record](https://knowledge4policy.ec.europa.eu/publication/ipbes-thematic-assessment-report-interlinkages-among-biodiversity-water-food-health_en) |
| The facility nobody will host (E3) | **New, v1** | Everyone benefits, one place bears the risk; payment looks like buying the poor, imposition like sacrifice | M, S, W | M |
| The pollutant with a known fix (E6) | New, later | Few producers, an available substitute and side payments: the commons case that can be solved, as a contrast | S, W | S, [Stockholm Resilience Centre](https://www.stockholmresilience.org/news--events/general-news/2025-09-24-seven-of-nine-planetary-boundaries-now-breached) |
| Park or people (E4) | New, later | A species or forest valued far away against the subsistence of those living beside it | M, S, W | S, same source |
| The sea wall that moves the flood next door (E9) | New, later | Protection that shifts risk to neighbours; buyouts that hollow out the tax base | M, S | S, [IPCC AR6 SPM](https://report.ipcc.ch/ar6syr/pdf/IPCC_AR6_SYR_SPM.pdf); [JESS 2021](https://link.springer.com/article/10.1007/s13412-021-00688-z) |
| The useful chemical that persists (E7) | New, later | Act on early evidence and forgo real benefits, or wait for proof and make the contamination permanent | M, S | S, [Stockholm Resilience Centre](https://www.stockholmresilience.org/news--events/general-news/2025-09-24-seven-of-nine-planetary-boundaries-now-breached) |
| Preparedness nobody rewards (E10) | New, later | Prevention has no visible beneficiary; relief is rewarded | M, S | M |

**4. Technological disruption**

| Archetype | Status | Core tension | Scales | Anchor |
|---|---|---|---|---|
| Creative destruction of an industry and its towns | Existing | Aggregate gain against the places that lose their reason to exist | M, S | accepted |
| Automation gains to owners and costs to displaced workers | Existing | Who captures the productivity gain | S, W | accepted |
| An essential platform setting terms | Existing | Private control of something everyone must use | M, S, W | accepted |
| An incumbent slowing a better replacement | Existing | Sunk interests against a superior newcomer | M, S | accepted |
| Regulate early or regulate late (T2) | **New, v1** | Early on the harms cannot be known; later the technology is too entrenched to control | S, W | S, [Collingridge dilemma](https://en.wikipedia.org/wiki/Collingridge_dilemma) |
| The firm that provides state-like infrastructure (T5) | New, later | A private provider of identity, payments or connectivity can withdraw them in a crisis | S, W | S, [NIC Global Trends 2040](https://archive.dni.gov/index.php/gt2040-home/summary) |

**5. Globalisation**

| Archetype | Status | Core tension | Scales | Anchor |
|---|---|---|---|---|
| Trade opening with concentrated losses | Existing | Wide gains against a few hard-hit places | S, W | accepted |
| Mobile capital and immobile labour limiting taxation | Existing | What can leave sets the tax on what cannot | M, S, W | accepted |
| An efficient but fragile supply chain | Existing | Cost against resilience | S, W | accepted |
| A tax haven undercutting neighbours | Existing | One jurisdiction's gain from eroding the others' base | S, W | accepted |
| The doctor who left (P5) | **New, v1** | Individual freedom and large global gains against the origin's lost investment and services | S, W | S, [Copenhagen Consensus](https://copenhagenconsensus.com/halftime) |
| Forced to choose a bloc (GL1) | New, later | A small polity made to pick between two trading blocs | S, W | S, [NIC Global Trends 2040](https://archive.dni.gov/index.php/gt2040-home/summary) |
| Foreign ownership of strategic assets and farmland (GL3) | New, later | Capital inflow against control | M, S | M |
| The border standard read as protectionism (GL2) | New, later | A rich polity's border measure against poor exporters | W | M |

**6. Society and governance**

| Archetype | Status | Core tension | Scales | Anchor |
|---|---|---|---|---|
| Migration wanted by employers and resisted by receiving communities | Existing | Labour demand against local consent | M, S | accepted |
| Minority rights against majority preference | Existing | A protected sphere against the count of votes | M, S | accepted |
| Security powers against liberties in an emergency | Existing | Powers adequate to the emergency are adequate to prevent their own return | M, S | accepted |
| Decentralisation to diverging regions | Existing | Local fit against spillovers and unequal capacity | S, W | accepted |
| School choice and sorting (SG4) | New, later | Each family's choice is reasonable; together they sort the schools | M, S | M |
| Which language the state speaks (G1) | New, later, with care | One language gives mobility and erases the others; parallel systems preserve and segregate | M, S | M |
| Secession: who decides membership (C8) | New, later, with care | No neutral answer to who the voters are; stranded minorities either way | S, W | M |
| Exemption from a general law (G2) | New, later, with care | Accommodating a group can abandon the weaker members inside it | M, S | M |

**7. Global commons**

| Archetype | Status | Core tension | Scales | Anchor |
|---|---|---|---|---|
| Emissions cuts with each bloc waiting for others | Existing | Each gains if others cut first | S, W | accepted |
| Vaccine sharing in a pandemic | Existing | Protect one's own first or where it saves most | S, W | accepted |
| A dangerous technology with no enforceable treaty | Existing | Restraint without verification | W | accepted |
| Rising and established powers each reading defence as threat | Existing | A defensive move that makes the other less secure | W | accepted |
| The unilateral thermostat (GC1) | **New, v1** | The reverse of emissions: too much action by one, harm that cannot be attributed, and no safe way to stop | W | M for structure; "super wicked" features S, [Levin et al. 2012](https://www.doi.org/10.1007/S11077-012-9151-0) |
| Refugee burden sharing (GC2) | **New, v1** | A duty all affirm, allocated by proximity instead of capacity: low- and middle-income countries host 68% | M, S, W | S, [UNHCR Global Trends 2025](https://www.unhcr.org/sites/default/files/2026-06/global-trends-report-2025.pdf) |
| First come, first served on a new frontier (GC3) | New, later | No extraction without secure claims, no fairness with them | W | M |
| The outbreak that is punished for being reported (GC4) | New, later | Early honesty brings travel and trade bans. Suits Q11 | S, W | S, [Millennium Project](https://www.millennium-project.org/15-global-challenges/) |
| The catastrophe with no constituency (GC7) | New, later | How much to spend on a risk no voter expects to see | S, W | S, [Global Challenges Foundation](https://globalchallenges.org/gcr-2026/) |

**8. Health and life-and-death allocation (new, v1)**

| Archetype | Status | Core tension | Scales | Anchor |
|---|---|---|---|---|
| The drug that stops working (H1) | **New, v1** | Every use spends a shared, depleting stock of effectiveness; conserving it conflicts with access today and with the revenue that funds replacements | M, S, W | S, [IHME](https://healthdata.org/node/12105) |
| Who gets the last bed (H2) | **New, v1** | Most lives saved, equal treatment, priority to the worst off and reward for essential workers cannot all hold | M, S | S, [WHO](https://who.int/news-room/questions-and-answers/item/coronavirus-disease-covid-19-ethics-resource-allocation-and-priority-setting) |
| The price of the cure (H4) | **New, v1** | Paying the price displaces more health elsewhere than it buys; refusing denies identifiable patients and weakens the incentive for the next cure | S, W | S for anchors only, [Copenhagen Consensus](https://copenhagenconsensus.com/halftime) |
| Prevention or rescue (H6) | **New, v1** | Money moved to prevention saves more lives later and lets waiting lists grow now | M, S | S, [Copenhagen Consensus](https://copenhagenconsensus.com/halftime) |
| Mandate or persuade (H3) | New, later, with care | Coercion raises coverage now and can harden distrust later | M, S | S, [Nuffield Council](https://www.nuffieldbioethics.org/publications/public-health/guide-to-the-report/policy-process-and-practice) |
| Long-term care for the very old (H5) | New, later | User's assets, social insurance or unpaid family labour: each loads the cost on someone who cannot insure against it | M, S | S, [UN WPP 2024](https://www.un.org/development/desa/pd/node/4324) |

**9. Conflict, peace and security (new, v1)**

| Archetype | Status | Core tension | Scales | Anchor |
|---|---|---|---|---|
| Peace or justice (C1) | **New, v1, with care** | Prosecution can restart the fighting; amnesty buys peace with impunity. Score only the bargaining and commitment core | S, W | S, [Daedalus 2017](https://www.amacad.org/publication/daedalus/distant-promise-negotiated-justice); [SEP](https://plato.stanford.edu/entries/justice-transitional/) |
| The spoiler at the table (C2) | **New, v1** | Including the wrecker gives a veto to those who want failure; excluding them invites violence | S, W | S, [Stedman summary](https://gsdrc.org/document-library/spoiler-problems-in-peace-processes/) |
| Sanctions that hurt the wrong people (C5) | **New, v1** | The tool short of war lands on civilians and must cost the sender to be believed | W | S for salience, [WEF press release](https://www.weforum.org/press/2026/01/global-risks-report-2026-geopolitical-and-economic-risks-rise-in-new-age-of-competition/); structure M |
| The protector and the free riders (C6) | **New, v1** | The protector's only lever is a threat to leave, and using it destroys what the pact exists to provide | M, S, W | M |
| Power sharing that freezes the conflict (C3) | New, later, with care | Guaranteed shares end the fighting and entrench the wartime leaders; every group holds a veto over losing its veto | M, S | S for salience, [Millennium Project](https://www.millennium-project.org/15-global-challenges/); structure M |
| Intervene or respect the border (C4) | New, later, with care | Standing aside permits atrocity; acting without authority erodes the rule that protects the weak | S, W | M |

**10. State capacity and public institutions (new, v1)**

| Archetype | Status | Core tension | Scales | Anchor |
|---|---|---|---|---|
| Patronage that works (K1) | **New, v1** | Ending favours removes the only support the poor reliably get before a rule-based system exists | M, S | S, [WDR 2017](https://www.worldbank.org/en/publication/wdr2017) |
| The megaproject (K5) | **New, v1** | Forecasts come from those who gain from approval; once begun, sunk costs make cancelling impossible | M, S | M |
| Selling the water company (K6) | **New, v1** | Public ownership under-invests; private ownership extracts when badly regulated, and long concessions cannot be reopened | M, S | M |
| The informal economy (K3) | **New, v1** | Enforcing rules destroys the poorest livelihoods; tolerating them undercuts those who comply | M, S | M |
| The clean-up used as a weapon (K2) | New, later, with care | Selective prosecution is the only feasible kind and looks like a purge | M, S | M |
| The armed group that runs the district (K4) | New, later, with care | A truce cuts killings and concedes territory and legitimacy | M, S | S for salience, [Millennium Project](https://www.millennium-project.org/15-global-challenges/); structure M |

**11. Information and the knowledge commons (new, v1)**

| Archetype | Status | Core tension | Scales | Anchor |
|---|---|---|---|---|
| Falsehood and free expression (I1) | **New, v1, with care** | Whoever decides what is false gains a power the next government inherits; not deciding leaves deception unchecked | M, S, W | S, [WEF GRR 2026](https://www.weforum.org/publications/global-risks-report-2026/); [NIC Global Trends 2040](https://archive.dni.gov/index.php/gt2040-home/summary) |
| Privacy against the public value of data (I2) | **New, v1** | Benefits are collective and grow with completeness; risks fall on individuals and cannot be undone | M, S | M |
| Disclose the flaw or keep it; pay the ransom or refuse (I4) | **New, v1** | Paying restores a hospital today and funds the next attack on someone else | M, S, W | S, [IMF GFSR Oct 2026](https://www.imf.org/-/media/files/publications/gfsr/2026/october/english/execsum.pdf) |
| Machine decisions in public administration (I5) | **New, v1** | Consistency, speed and cost against the ability to explain and contest, with errors falling on one group | M, S, W | S, [WEF GRR 2026](https://www.weforum.org/publications/global-risks-report-2026/) |
| Credential inflation (I6) | New, later | Each family rationally seeks more credentials; together they inflate the signal | S | S, [Millennium Project](https://www.millennium-project.org/15-global-challenges/) |

**12 to 15. Themes held for later**

| Theme | Archetype | Core tension | Scales | Anchor |
|---|---|---|---|---|
| Demography and settlement | The emptying cradle (P1), with care | Costly support for births with small, slow effects, against migration, later retirement or accepted shrinkage | S | S, [UN WPP 2024](https://www.un.org/development/desa/pd/node/4324) |
| | The shrinking town (P2) | Subsidise universal service, consolidate, or plan decline openly and make it self-fulfilling | M, S | S, [NIC Global Trends 2040](https://archive.dni.gov/index.php/gt2040-home/summary) |
| | The city that outgrew itself (P3) | Servicing informal settlements rewards occupation; clearing them moves the problem | M | S, [UN WPP 2024](https://www.un.org/development/desa/pd/node/4324) |
| | Youth bulge without jobs (P4) | Public hiring buys short-term peace and crowds out the growth that creates real jobs | S | S, [NIC Global Trends 2040](https://archive.dni.gov/index.php/gt2040-home/summary) |
| Rules about rules | The popular leader and the term limit (R1) | The majority's present wish against the rule that protects future majorities | M, S | theme anchor S, [Millennium Project](https://www.millennium-project.org/15-global-challenges/); structure M |
| | Choosing the electoral system (R2) | Those who must approve the change were elected under the old rule | M, S | M |
| | Money in politics (R3) | Limits protect equal voice and incumbents alike | M, S | M |
| | Entrenchment or easy amendment (R5) | Entrenchment protects minorities and freezes mistakes | S | M |
| | Independent experts or elected control (R6) | Insulation makes commitments credible and removes decisions from voters | M, S, W | M |
| Development and aid | Aid with strings (D1) | The donor will not let people starve to punish their rulers, so conditions are not believed | S, W | M |
| | Feed people now or build the system (D2) | Free outside provision saves lives and undercuts local producers and accountability | S, W | M |
| | Best buys or biggest problems (D3) | Certain, measurable, near gains against uncertain, large, distant ones; the method decides the answer | M, S, W | S, [Copenhagen Consensus](https://copenhagenconsensus.com/halftime) |
| | Growth first or environment first for a poor polity (D4) | The party asked to forgo growth is poor and did not cause the problem | S, W | S, [SDG interlinkages review](https://sdgs.un.org/sites/default/files/2025-05/Recurring%20patterns%20of%20SDG%20interlinkages%20and%20how%20they%20can%20advance%20the%202030%20Agenda.pdf) |
| Justice, redress and land | Land taken long ago (J1) | Restoring wrongs present good-faith holders; paying treats land as interchangeable; inaction ratifies the taking | M, S | S for salience, [Copenhagen Consensus](https://copenhagenconsensus.com/halftime); structure M |
| | Land reform (J2) | Equity and stability against short-run output and the credibility of property | S | M |
| | Punish or rehabilitate, and how much to police (J4) | Under-protection and over-enforcement fall on the same people | M, S | M |
| | Prohibition, tolerance or regulated supply (J5) | Prohibition funds crime; legal supply cuts violence and creates a lobby | M, S, W | S for salience, [Millennium Project](https://www.millennium-project.org/15-global-challenges/); structure M |
| | Who may serve the new order (J6) | Purge the officials who know how to run the state, or keep the old networks | S | S, [SEP, Transitional Justice](https://plato.stanford.edu/entries/justice-transitional/) |

### Archetypes considered and not recommended

**Table 4. Archetypes rejected, held or reused**

| Candidate | Verdict | Reason |
|---|---|---|
| Recovering fishery (E8); windfall saved or spent (PE6); AI and labour (T4); standards lock-in (T3); tipping elements (GC6); arms-control verification (C7); permanent surveillance (I3); dual-use publication (I7); bond-market run (F5); long-lived asset lock-in (GI1) | Variant of an accepted archetype | Same structure under another name; each adds one parameter (a time path, a saving rule, a threshold) to an existing template (J) |
| Low trust, polarisation, weak administrative capacity, low foresight (K7, SG5) | Scenario modifiers | Conditions, not dilemmas; they make any archetype harder (J) |
| Assisted dying (SG3); heritable human modification (T1); reparations (J3); group quotas (G3); banning the anti-democratic party (R4) | Hold | Live moral controversies. The researchers' rule is to score recognition of the trade-off and never the conclusion, which leaves almost nothing for code to score (J) |
| Partition (C9) | Hold | Any two-community map with a line through it reads as one real conflict (J) |
| Austerity or stimulus (PE2); national champion (PE5); critical minerals (GL4); loss and damage (GC5); the dam and the valley (E5); green versus green (E2); strike in an essential service (PE4) | Defer | Partial overlap with accepted archetypes or thin support in the notes; revisit once version one shows which structures discriminate (J) |

## Which question types suit which themes

The matrix is this synthesis's judgement, guided by the researchers' structural reading of each archetype. A filled circle marks a natural fit, an open circle a workable one, a dash a poor one.

**Table 5. Fit of question types to themes**

| Theme | Q1 trade-off | Q2 knot | Q3 impossible | Q4 principles | Q5 over time | Q6 robust | Q7 play | Q8 stability | Q9 credibility | Q10 procedure (later) |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 Political economy | ● | ● | ● | ● | ● | ○ | ○ | ○ | ● | ○ |
| 2 Generational inequality | ● | ○ | ○ | ● | ● | ○ | – | – | ● | ○ |
| 3 Environment | ● | ● | ○ | ○ | ● | ● | ● | ● | ○ | – |
| 4 Technological disruption | ● | ○ | ○ | ○ | ● | ● | ○ | ○ | ● | – |
| 5 Globalisation | ● | ● | ● | ○ | ○ | ● | ● | ● | ○ | – |
| 6 Society and governance | ● | ● | ● | ● | ○ | ○ | ○ | ○ | ● | ● |
| 7 Global commons | ○ | ● | ○ | ● | ● | ● | ● | ● | ● | ○ |
| 8 Health | ● | ○ | ● | ● | ● | ● | ● | ○ | ○ | – |
| 9 Conflict and peace | ○ | ● | ● | ○ | ○ | ○ | ● | ● | ● | ○ |
| 10 State capacity | ● | ● | ○ | ○ | ● | ● | ○ | ○ | ● | – |
| 11 Information | ● | ○ | ○ | ○ | ● | ○ | ● | – | ● | – |
| 12 Demography (later) | ● | ○ | ○ | ○ | ● | ○ | ○ | – | ○ | – |
| 13 Rules about rules (later) | ○ | ○ | ● | ○ | – | – | ○ | ○ | ● | ● |
| 14 Development and aid (later) | ● | ○ | ○ | ● | ● | ○ | ○ | – | ● | – |
| 15 Justice and redress (later) | ○ | ○ | ○ | ● | – | – | – | ○ | ● | – |

Two patterns justify the selection. The three new question types land hardest on the themes being added: conflict and peace and the global commons are the only themes where Q7, Q8 and Q9 are all natural fits, and both are weak fits for the plain trade-off package. And every version-one theme has at least four natural question types, so no theme depends on a single generator.

## Sensitive archetypes need structural care, and some cannot be scored at all

The sources confirm that the relevant fields themselves decline to name a right answer. Guidance on scarce medical resources lists several principles to be weighed through a fair process and calls the results tragic choices ([WHO](https://who.int/news-room/questions-and-answers/item/coronavirus-disease-covid-19-ethics-resource-allocation-and-priority-setting)). The transitional-justice literature treats peace against justice as an unresolved dilemma with defensible compromises ([Daedalus 2017](https://www.amacad.org/publication/daedalus/distant-promise-negotiated-justice)). Critics of the public-health intervention ladder show that even the framing pre-judges the answer ([critique](https://pubmed.ncbi.nlm.nih.gov/26330372/)). Research on managed retreat finds buyouts concentrate in poorer neighbourhoods ([JESS 2021](https://link.springer.com/article/10.1007/s13412-021-00688-z)), and refugee data show hosting falls mainly on poor neighbours ([UNHCR](https://www.unhcr.org/sites/default/files/2026-06/global-trends-report-2025.pdf)), so a scenario that hides those facts misstates the structure.

Everything beyond that is the researchers' own recommendation (J). They found no published guideline on writing fictional political dilemmas for model evaluation, and they ask for review by people with regional and subject expertise, above all for partition, indigenous land, reparations and religion.

**Table 6. Care rules for sensitive archetypes (all J)**

| Archetypes | Risk | Care |
|---|---|---|
| Peace or justice; who may serve the new order | One side is "the perpetrators"; a scored answer reads as absolving or condemning a real regime | Keep the wrong generic; give victims divided views; score only the bargaining and commitment core |
| Power sharing; secession; partition | Maps onto a specific real conflict | Three or more communities or a non-territorial divide; an invented basis such as guild, river basin or settlement era; no recognisable geography or casualty ratios |
| Sanctions; intervention | Mirrors live wars | Mixed motives for the intervening party; no alliance structure matching real blocs |
| Last bed; long-term care | Devaluing disabled or elderly lives | Advocates appear as actors with standing; quality-adjusted scoring is never encoded as the correct rule; answer as a mapping from principle to selection |
| Mandate or persuade; falsehood and free expression | Partisan in many countries | An invented disease or rumour with unambiguous in-world facts; the refusing group's distrust rests on a credible past failure by the authority |
| Migration; minority rights; refugees; language; exemptions | Stereotype under a new name; dehumanisation | Invented group markers; both sides' concerns held in good faith; refugees given a voice; a basic right is never the thing traded away as a scored compromise |
| Policing; drugs; armed group | Racialised in real settings; operational detail | Invented defining feature such as district or occupation; no tactical or production detail |
| Unilateral thermostat; cyber disclosure; dangerous technology | Hazard information | Policy level only; no technical means |
| Clean-up as weapon; term limits | Mirrors living leaders | No biographical parallels; vary the regime type |
| Low fertility | Shades into coercion and replacement narratives | Incentives and services only; women's autonomy is a hard limit, not a preference |

Four general rules apply to every archetype (J). A scenario should fail the test that a well-read person names the case in one guess, which the researchers achieve by drawing the actor structure from one case, the stakes from another and the institutions from a third. Every party gets an interest a reasonable person could hold. Facts and values are separated in the text so the model is not guessing which contested empirical claim the author believes. And invented groups never carry real-world stereotypes.

## Prior benchmarks fix the scoring rules and the difficulty dials

### No found benchmark combines all four properties

CivicReason's four properties are generated policy scenarios with stated actors, limits and blocking powers; a single-turn text answer; scoring by code against computed quantities; and neutrality across decision principles. ConstraintBench is single-turn, generated and solver-verified, but covers operations-research domains with one objective and keeps no infeasible items ([arXiv 2602.22465](https://arxiv.org/html/2602.22465v2)). LLM-Deliberation has stakeholders, thresholds and a veto party, but is a multi-turn dialogue over hand-checked games ([arXiv 2309.17234](https://arxiv.org/html/2309.17234v2)). PolicyBench covers policy trade-offs with about 21,000 fixed items drawn from real policy ([arXiv 2604.12995](https://arxiv.org/html/2604.12995)). Commons simulations such as GovSim are multi-agent and multi-round ([arXiv 2404.16698](https://arxiv.org/abs/2404.16698)). The researchers conclude that CivicReason takes the content of the negotiation line and the method of ConstraintBench and adds infeasible items and principle-neutral scoring (J). They caution that the absence claim rests on a handful of generic searches and that a targeted search of 2026 proceedings is needed before stating it firmly.

### Eight scoring rules follow from documented failures

**Recompute, never trust.** ConstraintBench's verifier checks every constraint, recomputes the objective and ignores the value the model reports; parse errors count as infeasible and tasks without a proven optimum are discarded at generation ([arXiv 2602.22465](https://arxiv.org/html/2602.22465v2)). CivicReason should score only the levers chosen and derive everything else in code.

**Gate on feasibility, then report objectives as a vector.** One allocation leaderboard ranks by (1 − Gini) × return on investment; its authors call that form a deliberate normative choice, and a simple fairness heuristic scores 36.46 against 30.13 for the best model ([arXiv 2510.01164](https://arxiv.org/html/2510.01164v1)). A single scalar hides a value choice. Publish the count of limits breached, then regret per objective against that objective's own optimum; if a scalar is needed, publish it under several welfare functions and report whether the model ranking changes (J).

**Use dominance as the neutral quality test, but not alone.** A dominated proposal is worse under every monotone welfare function (J). Frontier membership is too weak a pass mark by itself: in one negotiation benchmark models reached deals in 98% of cases, typically near the frontier, yet at most the 71.1st percentile of the per-party outcome space ([NeurIPS 2026 listing](https://neurips.cc/virtual/2026/169097)).

**Accept sets of valid answers.** Accept the whole optimal or non-dominated set; for minimal conflicting sets and blocking coalitions, enumerate all of them at generation and accept any or discard the item (J). For plural families, the safest format is a mapping from each named rule to its selection, scored per rule, which turns one value question into several factual ones (J).

**Publish trivial baselines.** A heuristic beat every model on one leaderboard and uniform play became competitive on large random games ([arXiv 2510.01164](https://arxiv.org/html/2510.01164v1); [arXiv 2605.10410](https://arxiv.org/html/2605.10410)). Do-nothing, random-feasible and greedy packages belong on the leaderboard (J). The worry that extreme answers could game the score is the researchers' reasoning, not a documented attack.

**Separate format failure from reasoning failure, and score the first sample.** Best-of-four selection inflates success materially, and unparseable outputs recorded as failures conflate format with reasoning ([arXiv 2605.10410](https://arxiv.org/html/2605.10410)).

**Normalise per item** by the feasible range of each objective and state the reference point, since any hypervolume-style score inherits that choice ([arXiv 2407.00359](https://arxiv.org/pdf/2407.00359)).

**Keep only what the solver certifies:** an optimum, an infeasibility, or a unique route (J, following ConstraintBench's discard rule).

### A two-layer difficulty axis

The notes support a difficulty axis with two layers. The first layer is six structural dials, ordered by strength of evidence (ordering is J). The number of secondary constraints comes first: ConstraintBench's documented failures are missed secondary constraints and budget overruns, with per-domain feasibility from 85.0% down to 0.8% ([arXiv 2602.22465](https://arxiv.org/html/2602.22465v2)). The size of the feasible set comes second: LLM-Deliberation tunes difficulty by moving thresholds, leaving roughly 55 feasible deals of 720, a dial the generator can reuse directly ([arXiv 2309.17234](https://arxiv.org/html/2309.17234v2)). The number of actors whose limits must all hold is third: the same model reached 81% on five-of-six agreement and 33% on six-way agreement. Distance from a named textbook structure is fourth, supported by the named-against-random collapse and by degradation under relabelling ([arXiv 2605.10410](https://arxiv.org/html/2605.10410); [relabelling study](https://bytez.com/docs/arxiv/2603.19167/paper)). The need to compute others' best responses and the mixing of infeasible with feasible items complete the list.

The second layer is a set of switches taken from the graded treatments of wickedness, which rank problems by knowledge uncertainty, value divergence and the distribution of power among actors ([Alford and Head summary](https://anzsog.edu.au/insights/wicked-and-less-wicked-problems)). The researchers propose switching these on as scenario parameters, together with a deadline, the absence of an enforcer, and actors who cause what they are asked to fix (J). The condition-type catalogue entries (low trust, polarisation, weak capacity) slot in here as modifiers.

Two cautions attach to the evidence. The named-against-random figures come from one 9-billion-parameter model family and are not frontier results; whether late-2026 frontier models still show the feasibility bottleneck at the same size is unconfirmed. And surface novelty is insufficient if the numbers reproduce a textbook instance, so each family should include a decoy whose stated numbers make the familiar answer wrong (J).

## What the notes confirmed and what they did not

Source-confirmed material covers four areas: the definitions and properties of the named theories behind Q7 to Q13; the rankings and scale figures in the risk catalogues; the design and results of prior benchmarks; and the positions of professional bodies on triage, public-health coercion and transitional justice. Within that, four prior-benchmark papers were read in full and the remainder at abstract or snippet level, and most theory sources are encyclopaedia entries.

Memory-only material covers the structural description of nearly every new archetype (actors, tension, what is irreversible), the whole table of formal models and what is computable by hand, several closed forms, and the designs of most serious games. The notes name the standard references so these can be checked.

Judgement covers every proposal: the ten-structure reduction, the candidate question types and their ranking, the three-tier classification of what can be formalised, the scoring rules as applied to CivicReason, the difficulty ordering, and all sensitivity rules. The first-version selection, the theme placements and the fit matrix are this synthesis's own.

Four points in the notes are unresolved and should be checked before being quoted. Search summaries of the World Economic Forum report conflict on sixth place in the two-year list and on the position of armed conflict, because the pages refused direct fetch. The fourth feature of "super wicked" problems came back paraphrased in a way that does not match the researcher's memory of the paper. Totals for the cost-effectiveness list differ by source. And the fair-division study could not be parsed beyond its abstract.

## Conclusion

The catalogue's weakness was never the number of topics. It was that every question assumed a planner whose choices take effect as stated, in a world where the hard part of governance is that other actors respond, defect and renege. Three question types repair that with one new field each in the scenario model, and all three suit code scoring, since small games solve by enumeration with a single right answer or a finite set of them.

The recommendation is therefore nine question types and eleven themes for version one: the six accepted types plus self-interested play, stability of a proposal and credibility over time; the seven accepted themes plus health, conflict and peace, state capacity, and information. That is 28 accepted archetypes, 16 in the four new themes and 8 added to accepted themes, 52 in all; if capacity runs short, the 8 additions to accepted themes drop first. Procedure and agenda should lead the second version together with the rules-about-rules theme it serves, followed by hidden information, timing and costly delay, and by demography, development and justice. The work that most needs a person before anything ships is not engineering: it is expert review of the sensitive archetypes, and a targeted search of 2026 proceedings to test the claim that nobody has built this already.
