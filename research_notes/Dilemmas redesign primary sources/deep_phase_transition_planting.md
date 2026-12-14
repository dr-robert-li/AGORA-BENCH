# Phase transitions, constrainedness, backbones and planting: second pass on primary sources

Date: 2026-12-14. Second pass over the phase-transition, backbone and planting parts of
`research_notes/Dilemmas search core redesign/hard_instance_generation.md` (the "first pass").

Reading rules used here. Every statement under "Cited Findings" was taken from the text of the paper itself
(PDF downloaded, converted to text or read as page images), with a locator. Where only part of a paper was
read the table says which part. Where a paper could not be obtained the table says so, and any use of its
result goes through a named later paper and is marked "restated by". Everything under "Inferences" is my own
reasoning and is not a literature result. Arithmetic marked "my arithmetic" is mine.

The item under study: choose the cheapest subset of n priced measures so that each of m figures reaches its
threshold (min c.x subject to A x >= b, x binary, A >= 0 sparse), with a unique optimum, planned
n = 24/36/48, m = 4/6/8, optimum of 5-6 / 8-10 / 11-14 measures.

## Sources and how much of each was read

"Full" = whole body text read. "Partial" = the named sections were read, the rest was not. Figures in scanned
or text-extracted papers were mostly not legible; numbers quoted come from the text and captions.

### Phase transitions and constrainedness

| Source | Link | Read |
|---|---|---|
| Cheeseman, Kanefsky, Taylor 1991, "Where the really hard problems are", IJCAI-91 | [pdf](https://www.ijcai.org/Proceedings/91-1/Papers/052.pdf) | Full (OCR text; figures not legible) |
| Gent, MacIntyre, Prosser, Walsh 1996, "The constrainedness of search", AAAI-96 | [pdf](https://cdn.aaai.org/AAAI/1996/AAAI96-037.pdf) | Full |
| Gent, Walsh 1996, "Phase transitions and annealed theories: number partitioning as a case study", ECAI-96 | [pdf](https://cgi.cse.unsw.edu.au/~tw/ecai96-crc.pdf) | Full (scan, read as page images) |
| Gent, Walsh 1998, "Analysis of heuristics for number partitioning", Computational Intelligence 14(3) | [pdf](https://cgi.cse.unsw.edu.au/~tw/gwci98.pdf) | Partial: Sec 5-11 in full; other sections by keyword only |
| Mertens 1998, "Phase transition in the number partitioning problem", PRL 81:4281 | [arXiv](https://arxiv.org/abs/cond-mat/9807077) | Full |
| Mertens 2000, "Random costs in combinatorial optimization", PRL 84:1347 | [arXiv](https://arxiv.org/abs/cond-mat/9907088) | Main text; derivation skimmed |
| Borgs, Chayes, Pittel 2001, "Phase transition and finite-size scaling for the integer partitioning problem", RSA 19:247 | [pdf](https://microsoft.com/en-us/research/uploads/prod/2016/11/Phase-Transition-and-Finite-size-Scaling-for-the-Integer-Partitioning-Problem.pdf) | Partial: abstract, Sec 1-2 (all theorem statements), start of Sec 3. Proofs not read |
| Gent, Walsh 1996, "The TSP phase transition", AIJ 88:349 | [pdf](https://cgi.cse.unsw.edu.au/~tw/gwaij96.pdf) | Full |
| Zhang, Korf 1996, "A study of complexity transitions on the asymmetric TSP", AIJ 81:223 | ScienceDirect only | Not retrievable (publisher page blocked automated access; no open copy found). Restated by Zhang 2004 |
| Zhang, Korf 1992, "An average-case analysis of branch-and-bound with applications", AAAI-92 | [pdf](https://cdn.aaai.org/AAAI/1992/AAAI92-084.pdf) | Partial: abstract and the complexity-transition section (Lemma 1, theorems, Fig 2). Proofs are omitted in the paper itself |
| Zhang 2004, "Phase transitions and backbones of the asymmetric TSP", JAIR 21:471 | [arXiv](https://arxiv.org/abs/1107.0055) | Sec 1-8 read |
| Yadav, Murawski, Sardina, Bossaerts 2018, "Phase transition in the knapsack problem" | [arXiv](https://arxiv.org/abs/1806.10244) | Full. Preprint labelled work in progress; not peer reviewed in this form |
| Sasamoto, Toyoizumi, Nishimori 2001, "Statistical mechanics of an NP-complete problem: subset sum", J. Phys. A 34:9555 | [arXiv](https://arxiv.org/abs/cond-mat/0106125) | Partial: abstract, Sec 1, Sec 4, start of Sec 5 |
| Weigt, Hartmann 2000, "The number of guards needed by a museum: a phase transition in vertex covering of random graphs", PRL 84:6118 | [arXiv](https://arxiv.org/abs/cond-mat/0001137) | Full (a letter; the replica calculation is not in it) |
| Takabe, Hukushima 2014, "Typical behavior of the linear programming method for combinatorial optimization problems" | [arXiv](https://arxiv.org/abs/1309.6925) | Abstract and keyword passages only |
| Dewenter, Hartmann 2012, "Phase transition for cutting-plane approach to vertex-cover problem", PRE 86:041128 | [arXiv](https://arxiv.org/abs/1201.1814) | Abstract and keyword passages only |
| Mezard, Tarzia 2007, "Statistical mechanics of the hyper vertex cover problem" | [arXiv](https://arxiv.org/abs/0707.0189) | Abstract and first page only |
| "Understanding the empirical hardness of random optimisation problems" (published as McCreesh, Pettersson, Prosser, CP 2019) | [pdf](https://www.dcs.gla.ac.uk/~pat/cpM/weekByWeek/week6/phaseTransitions/papers/ijcai2019.pdf) | Full. The copy read is an anonymised submission draft hosted on a Glasgow course page; the author names are not on it and are my attribution from the title |

### Branch and bound, bounds and near-optimal solutions

| Source | Link | Read |
|---|---|---|
| Dey, Dubey, Molinaro 2021, "Branch-and-bound solves random binary IPs in polytime" | [arXiv](https://arxiv.org/abs/2007.15192) | Partial: Sec 1, Sec 2 (Lemma 2, Theorem 2), Sec 3 statement (Theorem 3), Sec 7 (Corollary 3). Proofs in Sec 4-6 not read |
| Borst, Dadush, Huiberts, Tiwari 2021, "On the integrality gap of binary integer programs with Gaussian data" | [arXiv](https://arxiv.org/abs/2012.08346) | Abstract only |
| Pisinger 2005, "Where are the hard knapsack problems?", Computers & OR 32:2271 | [pdf](https://www.dcs.gla.ac.uk/~pat/cpM/jchoco/knapsack/papers/hardInstances.pdf) | Partial: Sec 1, Sec 3 (instance classes), Sec 3.1-3.2. Tables and the new classes of Sec 3.3 skimmed |
| Jooken, Leyman, De Causmaecker 2022, "A new class of hard problem instances for the 0-1 knapsack problem", EJOR 301:841 | [author copy](https://lirias.kuleuven.be/retrieve/686280) | Partial: abstract, Sec 1, Sec 4 (generator), Sec 5.1 opening, remarks after Theorem 2, Sec 6.3.3. Proofs and result tables not read |
| Jooken, Leyman, De Causmaecker 2023, "Features for the 0-1 knapsack problem based on inclusionwise maximal solutions" | [arXiv](https://arxiv.org/abs/2211.09665) | Introduction and related work only |

### Backbones and backdoors

| Source | Link | Read |
|---|---|---|
| Slaney, Walsh 2001, "Backbones in optimization and approximation", IJCAI-01 | [pdf](https://cgi.cse.unsw.edu.au/~tw/swijcai2001.pdf) | Full (re-read to check the first pass) |
| Kilby, Slaney, Thiebaux, Walsh 2005, "Backbones and backdoors in satisfiability", AAAI-05 | [pdf](https://cdn.aaai.org/AAAI/2005/AAAI05-217.pdf) | Full |
| Kilby, Slaney, Walsh 2005, "The backbone of the travelling salesperson", IJCAI-05 | [pdf](https://cgi.cse.unsw.edu.au/~tw/kswijcai2005.pdf) | Keyword passages only |
| Zhang 2001, "Phase transitions and backbones of 3-SAT and maximum 3-SAT", CP 2001; Zhang 2004 AIJ on Max-SAT | Springer / ScienceDirect | Not retrievable (paywall; the open technical-report copies were blocked). Restated in one sentence by Zhang, Rangan, Looks 2003 |
| Zhang, Rangan, Looks 2003, "Backbone guided local search for maximum satisfiability", IJCAI-03 | [pdf](https://www.ijcai.org/proceedings/2003/0168.pdf) | Abstract, introduction, keyword passages |

### Unique solutions

| Source | Link | Read |
|---|---|---|
| Valiant, Vazirani 1986, "NP is as easy as detecting unique solutions", TCS 47:85 | [pdf](https://www.cs.princeton.edu/courses/archive/fall05/cos528/handouts/NP_is_as.pdf) | Partial: pp 85-88 (abstract, Theorem 1.1, Corollary 1.2, Lemma 2.1, proof idea), as page images |
| Mulmuley, Vazirani, Vazirani 1987, "Matching is as easy as matrix inversion" (isolating lemma) | [pdf](https://people.eecs.berkeley.edu/~vazirani/pubs/matching.pdf) | Sec 3 (the lemma and its proof) only |
| Achlioptas, Gomes, Kautz, Selman 2000, "Generating satisfiable problem instances", AAAI-00 | [pdf](https://cdn.aaai.org/AAAI/2000/AAAI00-039.pdf) | Full |
| Znidaric 2005, "Single-solution random 3-SAT instances" | [arXiv](https://arxiv.org/abs/cs/0504101) | Sec 1-4 read. arXiv preprint |
| Ansotegui, Bejar, Fernandez, Gomes, Mateu 2006, "The impact of balancing on problem hardness in a highly structured domain", AAAI-06 | [pdf](https://cdn.aaai.org/AAAI/2006/AAAI06-002.pdf) | Full (body) |
| McGuire, Tugemann, Civario 2012, "There is no 16-clue Sudoku" | [arXiv](https://arxiv.org/abs/1201.0749) | Abstract only |
| Kautz, Ruan, Achlioptas, Gomes, Selman, Stickel 2001, "Balance and filtering in structured satisfiable problems", IJCAI-01 | - | Not retrieved (file not located). Its balance idea is used only as restated by Ansotegui et al. 2006 |

### Planting

| Source | Link | Read |
|---|---|---|
| Barthel, Hartmann, Leone, Ricci-Tersenghi, Weigt, Zecchina 2002, "Hiding solutions in random satisfiability problems", PRL 88:188701 | [arXiv](https://arxiv.org/abs/cond-mat/0111153) | Full |
| Jia, Moore, Strain 2005, "Generating hard satisfiable formulas by hiding solutions deceptively", AAAI-05 | [arXiv](https://arxiv.org/abs/cs/0503044) | Full (arXiv v1, the AAAI version; the 2007 JAIR version was not read) |
| Krzakala, Zdeborova 2009, "Hiding quiet solutions in random constraint satisfaction problems", PRL 102:238701 | [arXiv](https://arxiv.org/abs/0901.2130) | Full |
| Zdeborova, Krzakala 2011, "Quiet planting in the locked constraint satisfaction problems", SIAM J. Discrete Math. 25:750 | [arXiv](https://arxiv.org/abs/0902.4185) | Partial: abstract, Sec 1 (contributions i-v), Definitions 4.2-4.3 |
| Feldman, Perkins, Vempala 2018, "On the complexity of random satisfiability problems with planted solutions" | [arXiv](https://arxiv.org/abs/1311.4821) | Partial: abstract, Sec 1 up to 1.1, Sec 1.1.2, Sec 3.4.1. Proofs not read |
| Hen, Job, Albash, Ronnow, Troyer, Lidar 2015, "Probing for quantum speedup in spin glass problems with planted solutions", PRA 92:042325 | [arXiv](https://arxiv.org/abs/1502.01663) | Partial: abstract, Sec II (construction), clause-density section, appendix on degeneracy and hardness |
| Hamze, Jacob, Ochoa, Perera, Wang, Katzgraber 2018, "From near to eternity: spin-glass planting, tiling puzzles, and constraint satisfaction problems", PRE 97:043303 | [arXiv](https://arxiv.org/abs/1711.04083) | Partial: abstract, Sec I, parts of Sec II, Sec V. Two-column extraction was garbled in places |
| Perera et al. 2021, "Chook: a comprehensive suite for generating binary optimization problems with planted solutions" | [arXiv](https://arxiv.org/abs/2005.14344) | Sec II (planting schemes) only |
| Brockington, Culberson 1996, "Camouflaging independent sets in quasi-random graphs"; Sanchis 1992/1995, test-case construction for vertex cover | - | Not retrievable (bibliographic records only). Mentioned only through the remark in the CP 2019 paper above |
| Pilcher, Rardin 1992, "Partial polyhedral description and generation of discrete optimization problems with known optima", Naval Research Logistics 39:839 | - | Not retrievable (paywall; abstract record only). Not used |

Downloaded but not read, and not used for any statement below: Zhang and Pemberton 1994 (AAAI-94), Zhang
2003 (IJCAI-03 ATSP paper, superseded by the JAIR version), Williams, Gomes, Selman 2003 (backdoors),
Mertens "The easiest hard problem", Borgs, Chayes, Mertens, Pittel (constrained partitioning), Hartmann and
Weigt (typical solution time for vertex cover), Weigt and Hartmann (long vertex-cover paper).
Not obtained at all: Beier and Voecking (random knapsack), Lagarias and Odlyzko (subset-sum density),
Chu and Beasley 1998 (multidimensional knapsack tightness ratio), Korutcheva, Opper, Lopez (statistical
mechanics of knapsack), Chandrasekaran and Vempala (integer feasibility of random polytopes).

## Corrections to the first pass

Scope: every claim in the first pass's phase-transition, backbone and planting material (its Sections 2 and
5) that was marked "search summary", "from memory" or "not read". Claims of those kinds in its Sections 1, 3
and 6 (Chvatal, Chu and Beasley, Steiner triples, market split, greedy bounds, Horowitz and Sahni) were not
re-examined here and stay as they were.

| # | First-pass claim | Verdict | Right statement and locator |
|---|---|---|---|
| 1 | Gent et al. define kappa; kappa < 1 under-constrained, kappa > 1 over-constrained, kappa near 1 has the transition and the hardest instances (search summary) | CONFIRMED, with a qualification | Eq 1: kappa = 1 - log2<Sol>/N with N = log2 of the state-space size; "we conjecture that a transition will occur when kappa ~ 1"; but "kappa is typically between about 0.75 and 1 at the phase transition". Measured: 0.84 (3-colouring), 0.82 (3-SAT), 0.96 (number partitioning), 0.75 (ATSP decision). The paper also says kappa "defines the constrainedness of an ensemble of problems, not of an individual problem". For ATSP at n = 6-48 only the 90th percentile of cost shows the peak; "lower percentiles such as median cost were always trivial". [AAAI-96](https://cdn.aaai.org/AAAI/1996/AAAI96-037.pdf) |
| 2 | Number partitioning: kappa = log2(l)/n, boundary near 0.96 (search summary of lecture slides) | CONFIRMED for n <= 30, CORRECTED for the limit | kappa = log2(l)/n and kappa_c = 0.96 +- 0.02 with n from 6 to 30, 1000 problems per point: [Gent and Walsh 1998, Sec 6-7](https://cgi.cse.unsw.edu.au/~tw/gwci98.pdf); [ECAI-96, Sec 4](https://cgi.cse.unsw.edu.au/~tw/ecai96-crc.pdf). The asymptotic threshold is exactly 1: [Borgs, Chayes, Pittel, Theorem A](https://microsoft.com/en-us/research/uploads/prod/2016/11/Phase-Transition-and-Finite-size-Scaling-for-the-Integer-Partitioning-Problem.pdf). 0.96 is a finite-size value: kappa_c(N) = 1 - ln((pi/6) N) / (2 N ln 2), and "the asymptotic estimate 0.96 given by Gent and Walsh is probably due to the rather small values N <= 30": [Mertens 1998, Eq 14](https://arxiv.org/abs/cond-mat/9807077) |
| 3 | "easy if large number of perfect partitions", otherwise search cost grows about 2^(0.85 n) (same slides, garbled) | CORRECTED | The papers say: "In the soluble phase problems are, on average, easy. Problem hardness increases as we approach the phase boundary. The cost of finding the optimal partition difference remains uniformly hard in the insoluble phase away from the phase boundary." The exponent is for the worst case over l at each n: "worst average search costs grow as approximately 2^(0.85n) for the CKK algorithm and approximately 2^(0.90n) for the greedy backtracking algorithm". [Gent and Walsh 1998, Sec 8, Fig 7](https://cgi.cse.unsw.edu.au/~tw/gwci98.pdf). So it is an easy-then-hard pattern in l at fixed n, with no return to easy unless stronger pruning is added ([ECAI-96, Sec 5](https://cgi.cse.unsw.edu.au/~tw/ecai96-crc.pdf)) |
| 4 | All Slaney and Walsh 2001 numbers (TSP r = -0.0615 and +0.138; partitioning r = 0.356 below 80% backbone; proof dearer than search at complete backbone) | CONFIRMED | Sec 4 and Sec 5 of [Slaney and Walsh 2001](https://cgi.cse.unsw.edu.au/~tw/swijcai2001.pdf). Sizes: 20 cities, 24 numbers. Also there: "we observed no problems with backbones between 80% and 100% complete" |
| 5 | "Cheeseman, Kanefsky, Taylor 1991 was not read directly" | Now read in full | What it says about optimisation is in the answer to question 2. It gives no solubility transition for TSP: "Because TSP is a minimization problem, there is no probability-of-solution phase transition" (Sec 6). [IJCAI-91](https://www.ijcai.org/Proceedings/91-1/Papers/052.pdf) |
| 6 | "No source was found on phase transitions for random set multicover or covering ILPs at small n" | PARTLY FILLED | Vertex cover (unweighted covering with two non-zeros per row): threshold formula and easy-hard-easy pattern in [Weigt and Hartmann 2000](https://arxiv.org/abs/cond-mat/0001137). Knapsack decision at n = 20-50: [Yadav et al. 2018](https://arxiv.org/abs/1806.10244) (preprint). Nothing found for weighted covering 0-1 programs with general non-negative coefficients; see Gaps under question 1 |
| 7 | Krzakala and Zdeborova: a hidden solution "that does not have influence on most of the characteristics of the ensemble"; colouring as the canonical case (search summary) | CONFIRMED | Introduction of [PRL 2009](https://arxiv.org/abs/0901.2130), same wording. Construction: "One assigns a random color with equal probability to each of the N vertices, and then constructs the graph by randomly throwing links between vertices of different colors" |
| 8 | "It is often anticipated that the planted solution is easier to find than a random one, as has been indeed proven for high density of constraints" (search summary) | CONFIRMED (one word differs) | Text: "It is moreover often anticipated that the planted solution is easier to find than a random one, as has been indeed proven for high density of constraints". [PRL 2009](https://arxiv.org/abs/0901.2130), first paragraph |
| 9 | Locked CSPs: planted ensemble expected easier "because a bias towards the planted assignment is created in the graph"; easy-hard-easy in density; outside the hard region belief propagation finds solutions (search summary) | CONFIRMED | Sec 1 and contribution (iv) of [Zdeborova and Krzakala 2011](https://arxiv.org/abs/0902.4185). Omitted by the first pass and relevant: "In a part of that hard region instances have with high probability a single satisfying assignment" (abstract) |
| 10 | The first-pass takeaway that quiet planting "exists only in special ensembles" | CONFIRMED, made precise | The condition is that the uniform belief-propagation fixed point is correct in the random ensemble, equivalently that "the quenched entropy equals the annealed one" ([Zdeborova and Krzakala 2011, condition 4.2](https://arxiv.org/abs/0902.4185)); "The random satisfiability problem, however, is a canonical example where the fixed point of the BP equation is not uniform and where our results do not apply" ([PRL 2009](https://arxiv.org/abs/0901.2130)) |
| 11 | Number partitioning has many perfect solutions below the boundary and a unique optimum above it (cited to Slaney-Walsh and Gent-Walsh) | CONFIRMED, better sources | "If lambda_n -> infinity, then with probability tending to 1, the optimum partition is unique up to the symmetry sigma -> -sigma": [Borgs, Chayes, Pittel, Theorem C(iii)](https://microsoft.com/en-us/research/uploads/prod/2016/11/Phase-Transition-and-Finite-size-Scaling-for-the-Integer-Partitioning-Problem.pdf). "For kappa > kappa_c, no perfect partitions exist, and the optimization problem has a hard to find, unique solution": [Mertens 1998, Fig 2 caption](https://arxiv.org/abs/cond-mat/9807077) |
| 12 | Pisinger 2005: random subset-sum-like instances "with small coefficients" have "numerous solutions", which makes them easy for branch and bound | CORRECTED in detail | The sentence is in Sec 3.2, the section on large coefficients, and is not conditional on small coefficients: "The randomly generated subset sum instances have numerous solution to the decision problem and hence a branch-and-bound algorithm may terminate the search as soon as an optimal solution has been found." [Pisinger 2005](https://www.dcs.gla.ac.uk/~pat/cpM/jchoco/knapsack/papers/hardInstances.pdf) |
| 13 | Gap: "no source was found on how often random small covering ILPs with integer costs have a unique optimum as a function of cost range" | PARTLY FILLED | The isolating lemma gives a lower bound for any family of candidate sets when costs are independent and uniform; see question 3. [Mulmuley, Vazirani, Vazirani 1987, Lemma 1](https://people.eecs.berkeley.edu/~vazirani/pubs/matching.pdf) |
| 14 | Gap: "no source was found on planting a unique optimum in small covering or knapsack-type optimisation instances"; "planted clique was not searched" | STILL OPEN | Planted-optimum generators exist for Ising/QUBO (Hen et al., Hamze et al., Chook) and were read; the generators for vertex cover, independent set and general integer programs (Sanchis; Brockington and Culberson; Pilcher and Rardin) could not be retrieved |
| 15 | Steiner-triple LP values, Beasley set-cover class parameters (both "from memory, unverified" in first-pass Sec 2 Gaps) | UNVERIFIABLE in this pass | Not searched; outside the topic of this note |

## 1. Is there a known order parameter for covering 0-1 programs or multidimensional knapsack at which exact-solver cost peaks, and how would kappa be computed for this item class?

### Takeaway
No order parameter was found for weighted covering 0-1 programs or multidimensional knapsack as such. What
exists is (a) a general definition, kappa = 1 - log2(expected number of solutions) / (number of bits),
with the hard region where the expected number of solutions is near 1; (b) worked cases close to the item:
knapsack decision (ratio of normalised capacity to normalised profit near 1), subset sum and number
partitioning (bits per number divided by n, threshold near 1), vertex cover (cover fraction against a
closed-form threshold); (c) for optimisation, a second kind of parameter that is not constrainedness but
cost precision: the number of distinct cost values relative to the number of candidates. For the item, the
decision problem at the optimum is at kappa near 1 by construction, so kappa of the decision problem does
not separate easy from hard items; the precision parameter and the quality of the linear-programming bound
do.

### Cited Findings
- Definition. kappa = 1 - log2<Sol>/N, where <Sol> is the expected number of solutions over the ensemble and N = log2 of the size of the state space; "this defines the constrainedness of an ensemble of problems, not of an individual problem"; "There is no difference between the prediction of a phase transition at kappa ~ 1 or at <Sol> ~ 1" — [Gent et al. 1996, Eq 1](https://cdn.aaai.org/AAAI/1996/AAAI96-037.pdf)
- The authors warn that "The constrainedness of a problem depends on the ensemble from which it is drawn ... naive measurements of kappa may mislead us" — [Gent et al. 1996](https://cdn.aaai.org/AAAI/1996/AAAI96-037.pdf)
- Number partitioning. With n numbers uniform in (0, l], <Sol> = 2^n / l, so kappa = log2(l)/n; measured kappa_c = 0.96 +- 0.02, scaling exponent nu = 1 +- 0.3, for n = 6 to 30 — [Gent and Walsh 1998, Sec 6-7](https://cgi.cse.unsw.edu.au/~tw/gwci98.pdf)
- For partitions allowed a difference of at most d, <Sol> = 2^n/(l/d) and kappa = log2(l/d)/n; "A phase transition again occurs around the value kappa ~ 1" — [Gent and Walsh 1998, Sec 9](https://cgi.cse.unsw.edu.au/~tw/gwci98.pdf)
- Finite-size position of the transition: kappa_c(N) = 1 - ln((pi/6) N) / (2 N ln 2) — [Mertens 1998, Eq 14](https://arxiv.org/abs/cond-mat/9807077). Rigorous form: threshold at kappa = m/n = 1, window kappa_n = 1 - log2(n)/(2n) + lambda_n/n of width of order 1/n — [Borgs, Chayes, Pittel 2001, Theorem A and Eq 1.1](https://microsoft.com/en-us/research/uploads/prod/2016/11/Phase-Transition-and-Finite-size-Scaling-for-the-Integer-Partitioning-Problem.pdf)
- Subset sum. With a_j uniform in {1..L} and target E, kappa = log2(L)/N; "the value of kappa_c can be determined by the condition W(E) = 1 ... because W(E) is the expectation value of the number of configurations"; "For kappa < kappa_c, exponentially many solutions are expected to exist and one of them can be found fairly easily" — [Sasamoto et al. 2001, Sec 4](https://arxiv.org/abs/cond-mat/0106125)
- Knapsack decision (is there a subset with weight at most a capacity and value at least a target), n in {20, 30, 40, 50}, weights and values independent and uniform on [0, 10^7]: the transition is in the pair (normalised capacity c, normalised profit p); "The hardest instances occur between normalised capacity of 0.4 and 0.52 and normalised profit of 0.52 and 0.68" at n = 50; the authors relate it to kappa: "kappa ~ 1 when c/p ~ 1" — [Yadav et al. 2018, Sec 4 and 6](https://arxiv.org/abs/1806.10244) (preprint)
- Vertex cover on random graphs with average degree c, question "is there a cover of size xN": threshold x_c(c) = 1 - (2W(c) + W(c)^2)/(2c), W the Lambert function, valid up to c = e; median branch-and-bound nodes "show a pronounced peak near the threshold value. Inside the coverable phase, x > x_c(c), the computational cost is growing only linearly with N, and in many cases the greedy heuristic is already able to cover all edges ... Below the threshold ... the computational effort is clearly exponential in N, but becomes smaller and smaller if we go away from the threshold" — [Weigt and Hartmann 2000, Eq 4 and Fig 2](https://arxiv.org/abs/cond-mat/0001137)
- For minimum vertex cover the linear-programming relaxation is typically exact below average degree e: "the LP optimal solution is typically equal to that of the IP below the critical average degree c* = e" — [Takabe and Hukushima 2014, abstract](https://arxiv.org/abs/1309.6925); an LP plus cutting-plane method "also exhibits an 'easy-hard' transition around c = e" — [Dewenter and Hartmann 2012, abstract](https://arxiv.org/abs/1201.1814)
- TSP decision (tour of length at most l), n = 6 to 30 cities: control parameter l/sqrt(nA), critical value 0.78 +- 0.01; "Median search cost for n = 18, 24, and 30 peaks" at the 50% point, but "For 6 and 12 city problems, median search cost is never large" — [Gent and Walsh 1996, Sec 3-4](https://cgi.cse.unsw.edu.au/~tw/gwaij96.pdf)
- Precision as the control parameter in optimisation (ATSP): effective number of digits beta = b/log10(n) = log_n(R) for distances uniform in {0..R-1}; the tour cost, the backbone fraction (critical beta about 1), the number of optimal tours ("from exponential to a constant", critical value 1.39 +- 0.008) and the exactness of the assignment-problem bound (critical value 1.17) all change sharply in beta, and branch-and-bound cost "increases with the effective number of digits" — [Zhang 2004, Sec 3, 4, 6.2](https://arxiv.org/abs/1107.0055)
- Restated by Zhang 2004 for the unobtainable Zhang and Korf 1996: "The main result is that the average complexity of the algorithm is controlled by the number of distinct distances of a random asymmetric TSP" — [Zhang 2004, Sec 1](https://arxiv.org/abs/1107.0055)
- The earliest optimisation result uses a different parameter again: for TSP with log-normal costs the parameter is the standard deviation of the cost matrix, at 16, 32 and 48 cities; "where the costs are mostly equal, there are many tours of the same minimum cost, and so finding one of them is not difficult" — [Cheeseman et al. 1991, Sec 6](https://www.ijcai.org/Proceedings/91-1/Papers/052.pdf)
- Random packing 0-1 programs with independent uniform costs and coefficients and a fixed number m of constraints are provably easy for LP-based branch and bound: polynomially many nodes with high probability; every LP in the tree "has an optimal solution with at most m fractional coordinates" — [Dey, Dubey, Molinaro 2021, Theorem 1 and Lemma 2](https://arxiv.org/abs/2007.15192)

### Inferences
- How to compute kappa for the item class. Take the decision form "is there a set with A x >= b and cost at most B". N = n bits. <Sol(B)> is the mean, over instances from the generator at fixed parameters, of the number of feasible sets with cost at most B; kappa(B) = 1 - log2<Sol(B)>/n. At n <= 48 the count can be obtained exactly by the same enumeration that proves uniqueness, so no annealed approximation is needed. This follows the definition of Gent et al.; applying it to this ensemble is mine.
- That kappa is not a useful difficulty dial here. By definition the optimum cost is where the count goes from 0 to 1, so every item sits at kappa near 1 at B = optimum, whatever its parameters. This is the same point Gent and Walsh make for TSP (question 2).
- A per-item analogue that does vary: kappa_delta = 1 - log2(N_delta)/n, N_delta = number of feasible sets with cost at most (1 + delta) times the optimum. It is the "imperfect partition" kappa of Gent and Walsh (their Sec 9) applied to one instance, which the authors themselves say kappa is not defined for, so treat it as a descriptive statistic only. My arithmetic for the planned targets: N = 20 at n = 36 gives 0.880; N = 100 at n = 48 gives 0.862; a unique optimum at delta = 0 gives 1.
- The precision parameter for the item. Number partitioning, subset sum and ATSP all say the same thing: what matters is the number of distinguishable cost levels against the number of competing candidates. For the item the local form is lambda = expected number of feasible sets per cost unit just above the optimum = N_delta / (delta x optimum cost). lambda above 1 corresponds to the "many optima, easy" side; lambda below 1 to the "unique optimum, hard" side. Numbers are worked in question 3.
- The finite-size shift is not negligible at the planned sizes. My arithmetic from Mertens Eq 14: kappa_c = 0.924 at N = 24, 0.941 at N = 36, 0.952 at N = 48. Transitions at these sizes are also wide (window of order 1/n in kappa, so several bits of cost precision at n = 24-48), and in two of the cited studies the median instance at n <= 12 or below the 90th percentile shows no peak at all. Expect large instance-to-instance variation at fixed parameters; difficulty has to be measured per item, not read from the parameters.
- The result of Dey, Dubey and Molinaro is stated for packing with right-hand sides below half the column sums. A covering program becomes a packing program by complementing the variables, so its general statements (Lemma 2, Theorem 3) carry over; its Theorem 1 parameter range does not obviously cover the item. With m = 4-8 and independent random costs the item would be in the regime that theorem describes as easy; the planned tight correlation of cost with effect is what takes it out (see question 2).

### Gaps
- No source found that defines or measures an order parameter for weighted covering 0-1 programs, set multicover, or multidimensional knapsack (for example a hardness peak in the Chu-Beasley tightness ratio). Chu and Beasley 1998 was not obtained.
- Mezard and Tarzia (hitting set on random regular hypergraphs) was read only as far as the abstract; it concerns minimal density and replica-symmetry phases in the large-size limit, not solver cost at small n.
- Subset-sum density in the lattice sense (Lagarias and Odlyzko) and integer feasibility thresholds for random polytopes were not obtained.
- Yadav et al. is a preprint; its numerical ranges are for uncorrelated weights and values, which is not the item's regime.

## 2. For optimisation, what determines the cost of proving optimality?

### Takeaway
Three things, and the sources agree on them. First, an optimisation run costs about as much as the hardest
of the decision problems it contains, which are the ones at the optimum and just below it. Second, the cost
of the proof is governed by the number of candidates that the bound cannot exclude: a published theorem
bounds the best-first branch-and-bound tree by a multiple of the number of 0-1 points whose reduced-cost
loss is within the integrality gap. Third, finding and proving respond in opposite directions to the number
of optimal solutions, and backbone size alone is a poor predictor at small n: its correlation with cost is
weak for TSP at 20 cities and has the opposite sign for satisfiable 3-SAT at 20 variables.

### Cited Findings
- "To solve an optimization problem you effectively solve the related decision problem at the optimal tour length ... thus solving the decision problem immediately either side of the optimal tour length. Especially at large n, such decision problems are likely to be close to the phase boundary. They are thus usually very difficult." — [Gent and Walsh 1996, Sec 5](https://cgi.cse.unsw.edu.au/~tw/gwaij96.pdf)
- Measured on maximum clique in random graphs with 150 vertices, 100,000 samples per density step: the total optimisation cost "is usually only slightly above whichever decision line is the hardest at a particular density — even at the hardest density of 0.905, the mean gap between the hardest decision problem and the overall cost of solving is only a factor of 2.2" — [CP 2019 paper, Sec 2, Fig 3](https://www.dcs.gla.ac.uk/~pat/cpM/weekByWeek/week6/phaseTransitions/papers/ijcai2019.pdf)
- Finding against proving: "These two lines are perfectly out of phase with each other: densities where finding a solution is relatively easy are the hardest for proving optimality, and vice-versa." — [same, Sec 2, Fig 3](https://www.dcs.gla.ac.uk/~pat/cpM/weekByWeek/week6/phaseTransitions/papers/ijcai2019.pdf)
- Effect of the optimum's value: "if the maximum clique size is unexpectedly large, the instance will be relatively easy, whilst if it is unexpectedly small, it will be unusually hard"; for minimisation (colouring) the direction reverses accordingly — [same, Sec 2 and 3, Fig 4 and 11](https://www.dcs.gla.ac.uk/~pat/cpM/weekByWeek/week6/phaseTransitions/papers/ijcai2019.pdf)
- Effect of the number of optimal solutions, at a fixed optimum value: where the optimum is rare, "the total number of optimal solutions (witnesses) in any given instance is very low, often being one or only a few — and nearly all of our search effort is spent finding the optimal, with optimality proofs being easy. As the density rises, the typical number of optimal solutions per instance also rises, and the time to find but not prove optimality makes up smaller and smaller portions of the overall runtime" — [same, Sec 2, Fig 5](https://www.dcs.gla.ac.uk/~pat/cpM/weekByWeek/week6/phaseTransitions/papers/ijcai2019.pdf)
- Tree size against near-optimal points. With (x*, lambda*) a saddle point of the Lagrangian of the LP relaxation, Delta_rc(x) the loss of x relative to x* measured in reduced costs, and G = {x in {0,1}^n : Delta_rc(x) <= IPGap}: "Consider the branch-and-bound algorithm with best-bound node selection rule for solving IP. Then its final tree has at most 2|G|n + 1 nodes." The paper says this and its Lemma 7 hold "for every 0/1 IP", and that an instance is well behaved when "the integrality gap must be small and there cannot be too many columns (c_j, A_j) concentrated around a hyperplane" — [Dey, Dubey, Molinaro 2021, Theorem 3 and Sec 7](https://arxiv.org/abs/2007.15192). Note G counts all 0-1 points, feasible or not, and the result is an upper bound only.
- A later paper builds on this with "a novel meta-theorem, which relates the size of branch-and-bound trees and the integrality gap" — [Borst et al. 2021, abstract](https://arxiv.org/abs/2012.08346)
- Knapsack practice matches: uncorrelated instances "are generally easy to solve, as there is a large variation between the profits and weights, making it easy to fathom numerous variables by upper bound tests or by dominance relations"; strongly correlated instances "are hard to solve for two reasons: (a) ... there is a large gap between the continuous and integer solution of the problem. (b) Sorting the items according to decreasing efficiencies correspond to a sorting according to the weights. Thus for any small interval of the ordered items (i.e. a 'core') there is a limited variation in the weights, making it difficult to satisfy the capacity constraint with equality" — [Pisinger 2005, Sec 3](https://www.dcs.gla.ac.uk/~pat/cpM/jchoco/knapsack/papers/hardInstances.pdf)
- Coefficient size: "uncorrelated and weakly correlated instances are almost unaffected by an increase of the data range. However, for nearly all other instance types the problems become harder as the data range is increased"; larger coefficients weaken bounds because the gap "cannot be closed by simply rounding down the upper bound to the nearest smaller integer" — [Pisinger 2005, Sec 3.1-3.2](https://www.dcs.gla.ac.uk/~pat/cpM/jchoco/knapsack/papers/hardInstances.pdf)
- A hard knapsack class built on this principle: instances "constructed such that there are many feasible solutions for which the objective function value is relatively close to the optimal objective function value. This makes it hard for algorithms to prune such solutions from the search space based on calculating lower and upper bounds"; in the worked example every inclusion-maximal solution is within about 1.6% of the optimum. The same paper warns that parameters that force part of the optimum backfire: "problem instances for which this structure is revealed tend to be easier" — [Jooken et al. 2022, Sec 5.1 and remarks after Theorem 2](https://lirias.kuleuven.be/retrieve/686280). Its instances have hundreds of items.
- Ties. In the random-tree model of branch and bound with branching factor B and probability p0 that an edge adds zero cost: "When Bp0 < 1, both best-first BnB and depth-first BnB take exponential average time. On the other hand, when Bp0 > 1, best-first BnB and depth-first BnB run in linear and polynomial average time, respectively" — [Zhang and Korf 1992](https://cdn.aaai.org/AAAI/1992/AAAI92-084.pdf)
- Backbone and proof cost, TSP with 20 cities: backbone size against log nodes to find and prove, Pearson r = -0.0615; against nodes to find, r = +0.138; "If we have a small backbone, then there are many optimal and near-optimal tours. An algorithm like branch and bound will therefore have to explore many parts of the search space before we are sure that none of the tours is any smaller." — [Slaney and Walsh 2001, Sec 4](https://cgi.cse.unsw.edu.au/~tw/swijcai2001.pdf)
- Number partitioning with 24 numbers: below 80% backbone r = 0.356 and "proofs of optimality are typically easy"; with a complete backbone "The cost of proving optimality is now typically greater than the cost of finding the optimal solution" — [Slaney and Walsh 2001, Sec 5](https://cgi.cse.unsw.edu.au/~tw/swijcai2001.pdf)
- ATSP: "As the fraction of backbone variables increases and approaches one, the number of optimal solutions decreases and becomes one as well, which typically makes the problem of finding an optimal solution more difficult" — [Zhang 2004, Sec 4](https://arxiv.org/abs/1107.0055)
- Backbone size at small n can point the other way. Satisfiable random 3-SAT, hardness = log search nodes: correlation with backbone size is r = -0.88 at 20 variables, -0.46 at 50 variables, and +0.16 to +0.48 at 100 to 225 variables. "Surprisingly, problem hardness is negatively correlated with backbone size in the smallest problems." The size of the smallest strong backdoor correlates at r = 0.71 (20 variables) and 0.37 (50) — [Kilby et al. 2005, Table 3](https://cdn.aaai.org/AAAI/2005/AAAI05-217.pdf)
- Restated by Zhang, Rangan, Looks 2003 for the unobtainable Zhang 2001: "The hardness of a SAT or Max-SAT is determined by the backbone size of the problem. In addition, the backbones of random SAT and Max-SAT also have small to large phase transitions" — [IJCAI-03 introduction](https://www.ijcai.org/proceedings/2003/0168.pdf). This is a one-line restatement without numbers; the measured Max-SAT results were not seen.
- Near-optimal solutions share only part of the backbone: "tours within 5% of optimal have approximately 40% of the backbone of optimal tours" (100 random Euclidean problems) — [Kilby, Slaney, Walsh 2005](https://cgi.cse.unsw.edu.au/~tw/kswijcai2005.pdf) (keyword passage only)

### Inferences
- For the item, backbone size is fixed at 100% by the uniqueness requirement, so it cannot rank items. What can: (1) N_delta, the number of feasible sets within delta of the optimum; (2) the size of the set G of Dey et al., or more cheaply the integrality gap in cost units and the number of measures whose reduced cost is within the gap; (3) the number of measures that are forced by simple reasoning (any measure in every feasible near-optimal set, or excluded by dominance), which should be subtracted to get an effective size, following Slaney and Walsh's remark that "it is essential to eliminate trivial aspects of a problem, like symmetries and decisions which are trivially forced, before considering its hardness".
- The planned "cost tightly correlated with effect" is the condition the theory and the knapsack literature both single out: columns close to a hyperplane in (cost, effects) space make all reduced costs small, so G is large and the LP bound is weak. Uncorrelated costs at m = 4-8 would give items that a bound-based search disposes of quickly.
- Tight correlation and three-digit precision work together. With low precision, tight correlation produces ties (the Bp0 > 1 regime, easy and non-unique). With high precision and no correlation, bounds prune (easy). Hard and unique needs both.
- A solver proves; a language model graded on the answer mostly has to find, and has to avoid stopping at a near-optimal set. The finding cost is the side that goes up when optimal solutions are few and down when they are many, so for an answer-graded item the uniqueness requirement and the near-optimal count both push in the hard direction. Whether a language model's difficulty follows solver node counts is not established by any source read here.

### Gaps
- No measured relationship was found between the number of near-optimal solutions and solver cost for covering programs at n = 20-60. The Dey et al. theorem is an upper bound; the clique, TSP and partitioning measurements are for other problems.
- Zhang's Max-SAT backbone measurements (2001, 2004) were not obtained.
- The correlation coefficients in the CP 2019 paper's figures could not be read from the extracted text; only the prose statements are used.

## 3. Does requiring a unique optimum push instances toward or away from the hard region?

### Takeaway
It depends on how uniqueness comes about. When uniqueness comes from cost precision, so that a crowd of
near-equal candidates is separated only by fine cost differences, uniqueness and hardness arrive together:
that is the number-partitioning and ATSP picture, proved for partitioning. When uniqueness comes from
over-constraint, so that few candidates remain or the optimum stands well clear of the rest, the instance is
on the easy side: that is the picture from quasigroup completion, Sudoku, high-density planted problems and
the clique measurements. The worst case offers no relief (unique-solution SAT is as hard as SAT under
randomised reductions), and the one study that filtered random instances down to a single solution found
the hardest ones where the single solution coexists with exponentially many near-solutions. So "unique
optimum plus many near-optimal sets" is the right target; "unique optimum" on its own is not.

### Cited Findings
- Number partitioning, proved: below the threshold the number of perfect partitions is exponential; inside the window the number of optima is bounded (Poisson-like); above it "with probability tending to 1, the optimum partition is unique up to the symmetry" — [Borgs, Chayes, Pittel 2001, Theorem C](https://microsoft.com/en-us/research/uploads/prod/2016/11/Phase-Transition-and-Finite-size-Scaling-for-the-Integer-Partitioning-Problem.pdf)
- "For kappa < kappa_c, a search algorithm is likely to find one of the numerous perfect partitions in short time, while the unique minimum partition for kappa > kappa_c requires exponential time to be found." — [Mertens 1998](https://arxiv.org/abs/cond-mat/9807077)
- Above the threshold the smallest discrepancies, rescaled, converge to the partial sums of independent exponential variables, that is a Poisson process: the gap from the optimum to the runner-up is of the same order as the spacing of all the low levels — [Borgs, Chayes, Pittel 2001, Theorem D(iii)](https://microsoft.com/en-us/research/uploads/prod/2016/11/Phase-Transition-and-Finite-size-Scaling-for-the-Integer-Partitioning-Problem.pdf)
- In that regime the costs of different partitions behave as independent random numbers, so the problem "is essentially equivalent to the random cost problem", "finding the minimum in an exponentially long list of random numbers" — [Mertens 2000, abstract](https://arxiv.org/abs/cond-mat/9907088)
- The entropy of the remaining partitions is S = N (kappa_c - kappa) ln 2, that is about 2^(N(kappa_c - kappa)) perfect partitions below the threshold — [Mertens 1998, Eq 13](https://arxiv.org/abs/cond-mat/9807077)
- ATSP: the number of optimal tours falls "from exponential to a constant" as precision rises, and cost rises with it — [Zhang 2004, Sec 4 and 6.2](https://arxiv.org/abs/1107.0055)
- Worst case: "the problems of distinguishing between instances of SAT having zero or one solution, or of finding solutions to instances of SAT having a unique solution, are as hard as SAT, under randomized reductions" — [Valiant and Vazirani 1986, abstract; Theorem 1.1, Corollary 1.2](https://www.cs.princeton.edu/courses/archive/fall05/cos528/handouts/NP_is_as.pdf). This says nothing about typical instances.
- Random 3-SAT filtered to exactly one solution, n up to 40: "for an ensemble of single-solution random 3-SAT the difficulty monotonically increases with decreasing m/n ... there is no peak in the difficulty"; local search time grows about as 2^(0.18 n) against about n^2.0 for unfiltered instances at the threshold; the stated cause is "only one solution and at the same time exponentially many assignments violating only one (or a few) clause"; cost of the filter: "to generate 1000 random 3-SAT instances with n=40, r=1 and m/n=3 we had to solve approximately 10^10 randomly generated problems" — [Znidaric 2005, Sec 2 and 4](https://arxiv.org/abs/cs/0504101)
- The same structure is named as a known hard case in the planted Ising literature: "a non-degenerate ground state along with an exponentially (in problem size) degenerate first excited state leads to very hard SAT-type optimization problems" — [Hen et al. 2015, appendix](https://arxiv.org/abs/1502.01663)
- Uniqueness from over-constraint is easy. Quasigroup completion: the backbone goes from near 100% to near 0% as holes are added and the hardness peak is at that transition; "When the backbone fraction nears 1, however, the problems are so over-constrained that incorrect choices near the root are quickly detected and corrected" — [Achlioptas et al. 2000](https://cdn.aaai.org/AAAI/2000/AAAI00-039.pdf)
- Sudoku: instances "can be easily solved by current state-of-the art CSP or SAT solvers, even when only using polytime inference methods, without search"; generalised Sudoku with holes is easy-hard-easy in the number of holes — [Ansotegui et al. 2006](https://cdn.aaai.org/AAAI/2006/AAAI06-002.pdf). The minimum number of clues for a unique Sudoku solution is 17 — [McGuire et al. 2012, abstract](https://arxiv.org/abs/1201.0749); that paper says nothing about hardness.
- Planted Ising instances: degeneracy "decays rapidly" with loop density until "the ground state found is unique", yet hardness peaks at a lower density; at fixed density "we see no correlation between degeneracy and hardness" (Pearson -0.046 over 100 instances) — [Hen et al. 2015, appendix, Fig 15-16](https://arxiv.org/abs/1502.01663)
- Planted locked problems: hard region at intermediate density, and "In a part of that hard region instances have with high probability a single satisfying assignment"; at high density belief propagation "converges directly to the planted solution" — [Zdeborova and Krzakala 2011, abstract and contribution (iv)](https://arxiv.org/abs/0902.4185)
- Clique: "finding the unique optimal solution in a lower density graph is somewhat easier than finding any one of several optimal solutions in a medium density graph" — [CP 2019 paper, Sec 2](https://www.dcs.gla.ac.uk/~pat/cpM/weekByWeek/week6/phaseTransitions/papers/ijcai2019.pdf)
- How often a random-cost instance has a unique optimum. Isolating lemma: for any family F of subsets of an n-element set, if element weights are "chosen uniformly and independently from [1, 2n]", then Pr[there is a unique minimum weight set in F] >= 1/2. The proof fixes all weights but one and shows each element is "singular" with probability at most 1/(2n) — [Mulmuley, Vazirani, Vazirani 1987, Lemma 1](https://people.eecs.berkeley.edu/~vazirani/pubs/matching.pdf)
- A theoretical device for forcing uniqueness in TSP is to append low-order bits to the distances so that one optimal tour becomes the unique optimum — [Kilby, Slaney, Walsh 2005](https://cgi.cse.unsw.edu.au/~tw/kswijcai2005.pdf) (keyword passage only)

### Inferences
- The two routes to uniqueness can be told apart on an item by the runner-up gap and the near-optimal count. A gap of one or a few cost units with many sets within 2% is the precision route (hard side). A gap of several percent, or fewer than a handful of feasible sets near the optimum, is the over-constraint route (easy side). The first pass's rule "margin of one grid unit or a few; a wide margin removes the decoys" is consistent with every source above.
- Isolating lemma generalised (from its proof, not stated in the paper): with each cost uniform over R equally likely values, independently, the optimum over any fixed family of feasible sets is unique with probability at least 1 - n/R. The proof only needs each cost to have an independent uniform component, so it also covers "cost = function of effect + independent uniform noise over R values". My arithmetic: n = 24, 36, 48 with R = 100 gives at least 0.76, 0.64, 0.52; with R = 500 at least 0.95, 0.93, 0.90; with R = 1000 at least 0.976, 0.964, 0.952. This is a worst-case lower bound over all families; it partly fills the first-pass gap on uniqueness against cost range. It says nothing if the noise is confined to a few values or is shared between measures.
- Compatibility of "unique optimum" with "at least N sets within 2%". If the feasible-set costs just above the optimum are spread like a Poisson process with lambda sets per cost unit (as proved for partitioning; assumed here), the lowest occupied cost value holds exactly one set with probability lambda e^(-lambda) / (1 - e^(-lambda)). N sets within 2% of an optimum of cost C means lambda = N/(0.02 C). My arithmetic: with three-digit costs, a 9-measure optimum near C = 4500 and N = 20 give lambda = 0.22 and uniqueness probability about 0.89; a 12-measure optimum near C = 6000 and N = 100 give lambda = 0.83 and about 0.64. With two-digit costs (C near 450-600), N = 20 gives lambda about 2 and probability about 0.31, and N = 100 gives lambda about 8-11 and probability below 0.003. So the top-level target of 100 sets within 2% with a unique optimum is essentially unreachable with two-digit costs and reachable with three-digit costs at a rejection rate of roughly one in three. A rule of thumb from the same formula: keep 2% of the optimum cost at or above 2N cost units.
- Caveat on that calculation: in partitioning, near-optimal configurations are unrelated to each other (Mertens 2000); in a covering item they are mostly one-swap neighbours of each other, so their costs are correlated and ties arise specifically when two interchangeable measures have equal cost. The Poisson estimate should be checked against the generator's measured tie rate.
- In number partitioning the relative gap between optimum and runner-up is of order one (the optimum is near zero), so "many sets within 2% of the optimum" has no counterpart there. The correspondence with the item is through absolute spacing in cost units, not through percentages.
- The planned thresholds "met by the optimum with 0-2 slack" push toward equality-like constraints. That is the mechanism Pisinger gives for strongly correlated knapsack (hard to hit the capacity exactly), so it supports hardness; but if slack is so tight that few sets are feasible at all, the item moves to the over-constrained easy side. The near-optimal count guards against that.

### Gaps
- No source measures, for covering or knapsack-type optimisation, how hardness changes when instances are filtered to a unique optimum. Znidaric is a satisfaction problem and a preprint; the partitioning theorems are asymptotic.
- The Poisson model for low-lying costs is proved for number partitioning only; whether it holds for the item's ensemble is unknown.
- Kautz et al. 2001 on balance and filtering was not obtained.

## 4. Which planting methods leave the instance as hard as random, which leave a signature, and what tests detect a signature?

### Takeaway
Planting by rejection (draw a solution, keep only constraints it satisfies) is the loud method: it biases a
first-order statistic toward the planted solution and a majority vote or local search finds it. The quiet
methods all work by choosing the constraint distribution so that the low-order statistics carry no
information about the planted solution; the cleanest statement is that planted and random ensembles are
indistinguishable exactly when the expected number of solutions is also the typical number. Those results
are for large random satisfaction problems. For optimisation with a planted optimum the known generators
(Ising/QUBO) guarantee the optimum by making it optimal for every local piece, which is a signature in
itself and gives hardness only in a tuned middle range. No quiet planting method for covering or
knapsack-type optimisation was found. The detection tests transfer directly: check every cheap statistic a
solver could compute for agreement with the answer above chance.

### Cited Findings
- Naive planted 3-SAT: "the generator is highly biased towards formulas with many assignments, clustered around T. When fed to local search methods such as Walksat, these formulas are much easier than formulas of comparable size obtained by filtering satisfiable instances from a 3SAT generator"; and generally "it is difficult to 'hide' a combinatorial object in a larger combinatorial structure" — [Achlioptas et al. 2000, introduction](https://cdn.aaai.org/AAAI/2000/AAAI00-039.pdf)
- The signature, quantified: "simply rejecting clauses that conflict with A causes an unbalanced distribution of literals; in particular, on average a literal will agree with its value in the hidden assignment 4/7 of the time. Thus, especially when there are many clauses, a simple majority heuristic or local search will quickly find A." — [Jia, Moore, Strain 2005](https://arxiv.org/abs/cs/0503044)
- Same effect as a local field: "Local search algorithms may exploit the average local field H_i = 3 alpha/56 pointing into the direction of the forced solution" — [Barthel et al. 2002](https://arxiv.org/abs/cond-mat/0111153)
- Fix by balancing the first-order statistic: choose clause-type probabilities with p0 + p1 - p2 = 0 so the average local field is zero; then instances are hard for 0.077 < p0 < 0.25 at density above 4.25; at p0 = 1/4 the instance is a disguised linear system, hard for local search but solvable by Gaussian elimination — [Barthel et al. 2002, Eq 1 and table](https://arxiv.org/abs/cond-mat/0111153)
- q-hidden formulas: weight a clause with t true literals by q^t; at q* = 0.618 for 3-SAT "literals are equally likely to agree or disagree with A"; such formulas "are about as hard as 0-hidden ones, and peak in complexity near the satisfiability threshold", while "naive 1-hidden formulas are far easier"; below q* the formula is "deceptive" and points away from the hidden assignment. Experiments at n = 200 (complete solver, local search) and n = 10^4 (survey propagation) — [Jia, Moore, Strain 2005](https://arxiv.org/abs/cs/0503044)
- A hierarchy of quietness: the "distribution complexity" r is the smallest order at which the clause distribution correlates with the planted assignment ("the size of the smallest non-empty subset of k indices for which the discrete Fourier coefficient of Q is nonzero"); known efficient algorithms need about n^(r/2) clauses and statistical-query algorithms provably cannot do better; balanced plantings are r >= 2; r = k is the linear-system case, "solvable by Gaussian elimination" — [Feldman, Perkins, Vempala 2018, Sec 1 and 3.4.1](https://arxiv.org/abs/1311.4821)
- Quiet planting defined: "The planting is called quiet if the corresponding planted and random ensembles are asymptotically equivalent"; "one is not able to tell if that graph was drawn from the random or from the planted ensemble"; "quiet planting is possible whenever the quenched entropy equals the annealed one" — [Zdeborova and Krzakala 2011, Definition 4.3 and Sec 1](https://arxiv.org/abs/0902.4185)
- For colouring, below the condensation degree "the purely random and planted ensembles of random graphs are asymptotically equivalent"; "If one does not discover the planted cluster, the planted and the purely random graphs are indistinguishable"; above the degree (q-1)^2 belief propagation finds the planted solution; "the planted 3-coloring is algorithmically easy for all degrees"; random satisfiability is excluded from the class. Experiments at N = 10^5 — [Krzakala and Zdeborova 2009](https://arxiv.org/abs/0901.2130)
- Planted optimisation, frustrated loops: draw a planted configuration, build random loops whose couplings it satisfies, then flip one coupling per loop so that "the planted solution remains a global minimum of the loop"; "the planted solution is a simultaneous ground state of all the frustrated local Hamiltonians"; "our planted solution need not be unique"; hardness is easy-hard-easy in loop density with the peak near 0.17-0.25 — [Hen et al. 2015, Sec II and clause-density section](https://arxiv.org/abs/1502.01663)
- Tile planting: sub-problems on edge-disjoint cells "share the same minimizing configuration"; difficulty is tuned by the mix of sub-problem types, "a dominant correlate of problem hardness is the average size of the ground-state sets"; an earlier patch-planting method gave problems "less difficult than random problems, simply because frustrated loops typically do not extend beyond the subgraph building blocks" — [Hamze et al. 2018, Sec II and V](https://arxiv.org/abs/1711.04083)
- The same paper's objection to tuning hardness by searching over instances with a solver in the loop: "one could not, merely by reference to the resultant Hamiltonian, predict whether the problem is easy or hard" — [Hamze et al. 2018, Sec II](https://arxiv.org/abs/1711.04083)
- The generator suite built from these methods lists tile planting, Wishart planting ("pronounced easy-hard-easy complexity transition" in the ratio of planted equations to variables), deceptive cluster loops (a scale parameter "conceals the logical structure"), and equation planting — [Perera et al. 2021, Sec II](https://arxiv.org/abs/2005.14344)
- What hidden optima do to exact solvers: priming a clique solver with local search gives very large speed-ups, but "all come from crafted families that are designed to have unusually large hidden optimal solutions [Brockington and Culberson, 1993; Sanchis, 1992; Sanchis, 1995], rather than from application instances" — [CP 2019 paper, Sec 2](https://www.dcs.gla.ac.uk/~pat/cpM/weekByWeek/week6/phaseTransitions/papers/ijcai2019.pdf)
- Guaranteeing a solution by construction did not change the hardness pattern in the earliest study: for Hamiltonian circuit and for reduced colouring graphs "Similar results were obtained for graphs that were guaranteed to contain a HC by construction" — [Cheeseman et al. 1991, Sec 3-5](https://www.ijcai.org/Proceedings/91-1/Papers/052.pdf). The same paper reports that reduction operators "reduced all our carefully hand-constructed 'hard' graphs to trivial cases".
- Unbalanced placement of the given cells makes structured instances easier; balanced holes (equal numbers per row, column and region) make them harder — [Ansotegui et al. 2006, Table 1](https://cdn.aaai.org/AAAI/2006/AAAI06-002.pdf)

### Inferences
- The detection tests for the item, each the analogue of a test in the sources. Run them on a few thousand generated items and compare with the rate expected if the optimum were a random feasible near-optimal set.
  1. First-order statistic (analogue of the 4/7 literal bias): rank of each optimum member by cost per unit of effect, by cost alone, by total effect, and by the number of figures it touches. Report how many optimum members the top-k by each rank recovers.
  2. LP relaxation (analogue of the local field): fraction of optimum members with LP value 1, fraction of non-members with LP value 0, and how often rounding the LP solution up gives the optimum. By Lemma 2 of Dey et al. the LP has at most m fractional values, so with m = 4-8 it fixes most variables; what matters is how many of them are fixed correctly.
  3. Greedy and one-swap local search from greedy: how often they return the optimum.
  4. Slack profile: slack of the optimum on each figure against the slack profile of the other near-optimal sets. An optimum that always has zero slack everywhere is a signature of threshold planting.
  5. Second-order statistic (the r = 2 level of Feldman et al.): for pairs of measures, whether co-membership in the optimum is predicted by sharing a figure or by cost similarity.
  6. Reference-set overlap, if thresholds are set from a reference set: the overlap between the solver's optimum and the reference set against the overlap of the reference set with the other near-optimal sets.
  7. Arithmetic give-aways from tie-breaking: last digit or parity of costs of members against non-members.
- The generate-and-solve procedure (the answer is whatever the exact solver finds) is filtering, not planting, in the terms of Achlioptas et al. and Znidaric, and filtering is the reference standard the planting papers compare against. It is affordable at n <= 48, which is the reason the planting literature (aimed at sizes where verification is impossible) does not apply directly.
- The planted-optimisation constructions (optimal for every local piece) do not transfer usefully: in a covering item the analogue would be an answer that is locally optimal for every figure, which test 1 and test 4 would detect.
- The quietness condition (expected count equals typical count) has a rough analogue that can be checked: the accepted items should look like typical draws of the unfiltered generator in every statistic except uniqueness. If the acceptance rate is very low, the accepted items are atypical by construction and the comparison in the tests above should be made against accepted items only.

### Gaps
- No source found on quiet planting for covering, set cover, knapsack or general 0-1 programs. The generators of Sanchis (vertex cover), Brockington and Culberson (independent set) and Pilcher and Rardin (integer programs with known optima) could not be retrieved, so nothing is claimed about them beyond the one remark quoted above.
- All quietness results are asymptotic in n with experiments at 10^2 to 10^5 variables; none addresses n = 20-60.
- No published test battery for planted-optimum signatures in integer programs was found; the list above is assembled by analogy.

## 5. Is the first-pass advice sound, and what should be added?

### Takeaway
The advice (do not build the instance around a planted set; set thresholds from a random reference set;
take the exact solver's optimum as the answer; reject ties) is supported. It is the filtering approach the
literature treats as unbiased, and the reasons planting is used elsewhere (no way to verify at scale) do not
apply at n <= 48. Three additions are warranted by the sources: reject on bound quality and on the
near-optimal count, not on uniqueness alone; treat the reference set as a possible signature and measure
it; and size the cost precision to the near-optimal count wanted.

### Cited Findings
- Filtering is the comparison standard and planting by rejection is biased toward easy instances — [Achlioptas et al. 2000, introduction](https://cdn.aaai.org/AAAI/2000/AAAI00-039.pdf)
- A generator that guarantees a solution through a hidden reference object but lets the instance have other solutions (quasigroup with holes: a random complete Latin square with cells erased) gives hard instances at the right parameter and easy ones elsewhere, so the guarantee alone neither helps nor harms — [Achlioptas et al. 2000, Fig 1](https://cdn.aaai.org/AAAI/2000/AAAI00-039.pdf)
- Instances where part of the optimum is provably forced are easier — [Jooken et al. 2022, remarks after Theorem 2](https://lirias.kuleuven.be/retrieve/686280)
- Tree size is bounded through the integrality gap and the number of 0-1 points within it — [Dey, Dubey, Molinaro 2021, Theorem 3](https://arxiv.org/abs/2007.15192)
- Where the LP relaxation is exact the problem is in its easy phase (vertex cover below average degree e) — [Takabe and Hukushima 2014, abstract](https://arxiv.org/abs/1309.6925)
- Rare outliers exist at fixed parameters: in 5-colouring of 60-vertex graphs "between one in ten thousand and one in a hundred thousand instances that we generate are tens of millions of times harder than typical"; in 3-way partitioning a peak at n = 18 was "almost entirely due to one hard problem" — [CP 2019 paper, Sec 3](https://www.dcs.gla.ac.uk/~pat/cpM/weekByWeek/week6/phaseTransitions/papers/ijcai2019.pdf); [Gent and Walsh ECAI-96, Sec 7](https://cgi.cse.unsw.edu.au/~tw/ecai96-crc.pdf)
- Relative difficulty of instances can depend on the search strategy (Max-SAT at 40 variables, branch and bound against core-guided) — [CP 2019 paper, Sec 4](https://www.dcs.gla.ac.uk/~pat/cpM/weekByWeek/week6/phaseTransitions/papers/ijcai2019.pdf)
- People were slowest near the knapsack transition: "average time taken is maximal around the vicinity of the phase transition" — [Yadav et al. 2018, Sec 5](https://arxiv.org/abs/1806.10244) (preprint; 22 volunteers, time per search step in an optimisation task used as the proxy)

### Inferences
Additions to the first-pass procedure, in order of expected value.
1. Reject when the LP relaxation settles the item. Compute the LP optimum (m <= 8 constraints, so a small simplex or the Lagrangian dual in plain Python is enough). Reject if the LP solution is integral, if rounding it up is the optimum, or if the integrality gap is below one cost unit. Record the gap and the number of measures with reduced cost within the gap as difficulty proxies.
2. Reject when greedy by cost-effectiveness, followed by removal of redundant measures and one-swap improvement, returns the optimum. This is the cheapest form of the first-order signature test.
3. Keep the near-optimal count as an acceptance condition and add the runner-up gap: exactly one set at the optimum cost, runner-up within a few cost units, at least the target number within 2%. Reject a gap of more than about 1% as the over-constrained kind of uniqueness.
4. Count forced measures. A measure that belongs to every feasible set within, say, 5% of the optimum, or that no near-optimal set contains, is effectively decided. Report the effective size n minus forced and reject items where it falls below a floor for the level. This implements the "eliminate trivially forced decisions" advice and the Jooken et al. warning.
5. Measure the reference-set signature instead of assuming it away. Log, per accepted item, whether the optimum equals the reference set and the size of their overlap. There is no literature value for an acceptable rate. A defensible rule: if optimum = reference set in more than a set share of accepted items (for example one in five), or if a rule that knows the generator ("the set that meets all thresholds with slack 0-2") identifies the answer, change the generator rather than filter, for example by drawing slack from a wider range or deriving thresholds from the mean of two reference sets. The risk is specific: thresholds computed from one set with near-zero slack make that set the tightest-fitting set in the instance, and tight fit correlates with low cost when cost tracks effect.
6. Do not discard items where the optimum is the reference set outright; that would bias the accepted pool in the other direction (the answer would then never be the tight-fitting set). Cap the share instead.
7. Size cost precision from the near-optimal target using the estimate in question 3: 2% of the optimum cost should be at least about 2N cost units. Three-digit costs meet this for N = 20 and marginally for N = 100; two-digit costs do not.
8. Break ties by redrawing whole costs, never by adding a fine perturbation to selected measures. The isolating-lemma bound requires every cost to carry independent noise over a wide range; perturbing only some measures marks them.
9. Validate difficulty levels empirically on large samples per level, and report medians and upper percentiles separately, since at these sizes the transition is broad, medians can be flat while tails are not, and rare outliers occur.
10. Use more than one difficulty proxy (bound-based node count and a local-search measure), because instance rankings changed with the search strategy in the one study that compared.

On the hardness target. "Unique optimum plus many near-optimal sets" is the combination the sources identify
as hard for finding the optimum (Znidaric; Hen et al.'s remark on a unique ground state with a heavily
degenerate first excited level; Mertens's unique optimum among densely spaced levels) and for bound-based
proof (Dey et al.; Jooken et al.). It should be completed with a third condition, a weak LP bound, since
many near-optimal sets with a tight bound are still easy to prove against, and a fourth, few forced
measures.

### Gaps
- No source gives an acceptable rate for "reference set equals optimum", and none studies threshold-planting in covering programs; the rule in point 5 is a judgment.
- No source ties solver-based difficulty proxies to language-model accuracy on such items. The human result in Yadav et al. is the nearest evidence and it is a preprint.

## 6. Status of first-pass claims marked "search summary", "from memory" or "not read"

### Takeaway
All such claims in the first pass's phase-transition, backbone and planting material were checked against
the papers. Six are confirmed as stated, two are confirmed with a qualification, two are corrected in
detail, one paper previously unread is now read, two gaps are partly filled, one gap stays open, and one
group could not be checked here. The corrections change emphasis, not
direction: the partitioning boundary is 1 in the limit and about 0.92-0.95 at the planned sizes rather than
a fixed 0.96; the 2^(0.85 n) figure is the peak of the mean cost and cost stays high above the boundary
rather than falling; kappa's hard region is 0.75-1 and kappa is an ensemble quantity.

### Cited Findings
See the table in "Corrections to the first pass" above; each row carries its locator and link.

### Inferences
- None of the corrections invalidates a first-pass recommendation. The first-pass inference that cost resolution must grow with the candidate space is now backed by the partitioning theorems and the isolating lemma and is quantified in question 3.
- The first-pass sentence that a complete backbone puts the item "in the regime where finding the optimum is positively correlated with hardness" should be read with the small-n caveat from Kilby et al.: at 20 variables the sign of the backbone correlation was reversed for satisfiable 3-SAT. Since backbone size does not vary across unique-optimum items, nothing in the design depends on it.

### Gaps
- First-pass search-summary claims outside Sections 2 and 5 (knapsack and multidimensional knapsack generators, Steiner triple and market-split instances, greedy guarantees, two-halves enumeration) were not re-examined in this pass.
- Row 15 of the table (Steiner-triple LP values, OR-Library set-cover parameters) remains unverified.
