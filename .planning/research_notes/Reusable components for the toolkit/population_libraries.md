# Population-synthesis libraries: can one be adopted as a dependency? (2026-12-11)

## Recommendation in brief

- **Adopt `humanleague==2.4.5` (MIT) for the sample-free path.** It turns marginal and cross tables into an integer population directly, is deterministic, generic over schema, and needs only numpy and pandas. Pin the version: the repository head has already moved to Python >= 3.13, so the next release will probably not install on 3.12.
- **Write the sample-plus-controls path (PUMS) ourselves** as a small numpy raking and integerisation module. The only light library that does it, PopGen3, has no licence file and is driven by YAML and CSV files on disk, and PopulationSim is too heavy and its PyPI release pins `numpy<2`.
- **Keep `mbi` (Apache-2.0) as an optional extra**, only if a schema becomes too wide for humanleague's dense array. It pulls in jax.
- **Do not adopt** ipfn, PopulationSim, pymedm/livelike, GenSynthPop or the Melbourne code of arXiv:2008.11660 as dependencies.
- No library covers ABS table loading, PUMS loading, schema definition or household formation. That glue is most of the work either way.

## How this was checked

Nothing was installed or run. I read PyPI JSON metadata, the released source distributions (unpacked, not installed) for humanleague, ipfn, mbi, popgen3, pymedm and populationsim, the README, licence and build files at each repository head, the PopulationSim documentation site, and the PDF of arXiv:2008.11660.

Not verified in this session:

- **Behaviour.** Runtime, memory use, accuracy and actual reproducibility were not measured, because no code was run.
- **Repository activity.** Last-push dates and star counts come from the earlier survey (`../Open source synthetic population toolkits/statistical_population_synthesizers.md`). The GitHub API was rate-limited, so I did not re-read them.
- **Compatibility with this toolkit's lock file.** I compared declared version ranges with `pyproject.toml` (Python `==3.12.*`, `numpy>=2.5,<3`, Linux only, pandas 3.1.2 locked). No resolver was run.

## Comparison

| Library | Licence (file read) | PyPI latest | Python 3.12 | Dependencies | Output | Household + person | Seeded | Generic schema |
|---|---|---|---|---|---|---|---|---|
| humanleague | MIT | 2.4.5, 2026-08-29 | Yes for 2.4.5; head needs 3.13 | numpy, pandas; C++ extension with abi3 wheels | Integer N-d count array, expandable to one row per individual | No | Deterministic (Sobol), `skips` argument | Yes |
| ipfn | MIT | 1.4.4, 2021-12-30 | Not declared | numpy, pandas; pure Python | Fractional table | No | Deterministic, no sampling | Yes |
| mbi | Apache-2.0 | 2.1.0, 2026-11-06 | Yes (>= 3.11) | jax, jaxlib, optax, chex, scipy, networkx, attrs | Integer records | No | `seed` argument | Yes |
| PopulationSim | BSD-3-Clause | 0.10.0, 2025-11-03 | Yes (>= 3.9, < 3.13) | ortools, cvxpy[glpk], numba, pytables, orca, blosc2, pyarrow, others; `numpy<2` | Integer households and persons as CSV | Yes | `rng_base_seed` setting | Yes, through config files |
| PopGen3 | MIT classifier only; no licence file | 3.0.6, 2026-11-13 | Yes (classifier) | pyyaml, numpy, pandas < 4, scipy; pure Python | Weights and integer households and persons as CSV | Yes | `draws.seed` in YAML | Yes, through config files |
| pymedm | Custom UT-Battelle licence | 2.2.8, 2026-02-10 | Yes (>= 3.11) | jax, jaxlib, jaxopt, multiprocess, scipy, pandas | Allocation matrix (weights) | No | `random_state` | No, ACS-shaped inputs |
| GenSynthPop-Python | GPL-3.0 | Not on PyPI | Yes (classifier) | pandas < 3, scipy, jinja2, tabulate, a git fork of ipfn | Integer individuals and households | Yes, heuristic grouping | Not checked | Yes |
| GenSynthPop (R) | MIT | Not on CRAN (GitHub install) | R package | dplyr, tidyr, mipfp (GPL-2) | Integer individuals | No | Not checked | Yes |
| agentsoz/synthetic-population | LGPL-3.0 in `pom.xml`; no licence file | None | Java 8 and R | Maven build | Persons, families, households as CSV | Yes | Not checked | No, ABS 2016 tables |

## Per-library findings

### humanleague

- **Licence.** `LICENSE.md` is the full MIT text, copyright Andrew Smith 2017-2026. MIT is compatible with Apache-2.0 distribution; keep the notice.
- **Install.** `pip install humanleague`. Version 2.4.5 declares `Requires-Python: >=3.12`, `numpy>=2.4.5`, `pandas>=3.0.3`. PyPI carries three `cp312-abi3` wheels (manylinux x86_64, macOS arm64, Windows amd64) plus an sdist. Any other platform compiles C++ through scikit-build-core and nanobind.
- **Python 3.12 is at risk.** The `pyproject.toml` at the repository head still says version 2.4.5 but now requires Python >= 3.13 and builds `cp313` wheels. The released 2.4.5 files are unaffected.
- **API.** Six functions and one class. Marginals are numpy integer arrays; `indices` says which axes of the joint array each marginal covers, so a marginal can be one-way or a cross table.

```python
import numpy as np, humanleague as hl

age_sex = np.array([[30, 22], [25, 23]])      # cross table over axes 0 and 1
sex_tenure = np.array([[20, 35], [15, 30]])   # cross table over axes 1 and 2
pop, stats = hl.qis([[0, 1], [1, 2]], [age_sex, sex_tenure])   # sample-free
assert stats["conv"]
people = hl.tabulate_individuals(pop, names=["age", "sex", "tenure"])  # one row per person

seed = np.ones(pop.shape)                     # or a cross-tabulated microdata sample
pop2, stats2 = hl.qisi(seed, [[0, 1], [1, 2]], [age_sex, sex_tenure], skips=1024)
fitted, st = hl.ipf(seed, [[0, 1], [1, 2]], [age_sex.astype(float), sex_tenure.astype(float)])
```

  The sketch is assembled from the type stubs and `tests/test_all.py`; the marginal values are mine.
- **Output.** `qis` and `qisi` return an int64 N-d count array plus a stats dict (`conv`, `chiSq`, `pValue`, `degeneracy`, `expectation`, `pop`). `ipf` returns a float array. `integerise` turns a fractional array with integer marginal sums into an integer one, and its docstring says it may not always find a solution.
- **Determinism.** Sampling uses a Sobol sequence, not a random generator. `skips` advances the sequence to give a different population; the number actually skipped is rounded down to a power of two. This is by design and tested for `skips`; I did not run it.
- **Input rules** (from `Microsynthesis.h`). Marginals must be non-negative, must all sum to the same population, and must agree on shared dimensions. ABS tables are perturbed and so do not agree; they must be reconciled first.
- **Limits.** The joint array is dense, so memory grows with the product of category counts, not with N. Eight attributes of ten categories is 10^8 cells, about 800 MB as int64. There is no household structure. `qisi` takes a seed as a dense array, not as microdata records, so attributes outside the controlled set are lost.
- **Maintenance.** Four releases between 2025-09 and 2026-08; last push 2026-12-07 per the earlier survey. One maintainer. The README says only the Python version is under development.

### ipfn

- **Licence.** `licence.txt` is MIT, copyright Damien Forthomme 2016.
- **Install.** `pip install ipfn`; one universal `py2.py3` wheel, no `Requires-Python`. Depends on numpy and pandas.
- **API.** `ipfn.ipfn(original, aggregates, dimensions, convergence_rate=1e-6).iteration()` with a numpy array or a DataFrame. Returns the fitted fractional table.
- **Assessment.** The whole library is one 295-line file, last released in 2021. It does not integerise. GenSynthPop-Python depends on a fork carrying a pandas sort fix, which suggests the pandas path has rough edges on current pandas (not verified). A numpy IPF is about 40 lines, so this is not worth a dependency.

### mbi (Private-PGM)

- **Licence.** `LICENSE` is Apache-2.0.
- **Install.** `pip install mbi` (there is no `private-pgm` package). Version 2.1.0, `Requires-Python: >=3.11`, pure Python wheel. Dependencies: attrs, numpy, scipy, networkx, jax >= 0.9.0, jaxlib >= 0.9.0, chex, optax.
- **API** (README quick start, plus the seeded generator in `mbi/extensions/synthetic_data.py`):

```python
from mbi import Domain, estimation, marginal_loss
from mbi.extensions.synthetic_data import synthetic_data

domain = Domain(["age", "sex", "income"], [10, 2, 5])
measurements = [
    marginal_loss.LinearMeasurement(age_sex_counts, ("age", "sex")),
    marginal_loss.LinearMeasurement(sex_income_counts, ("sex", "income")),
]
model = estimation.UniversalAcceleratedMethod().estimate(domain, measurements, iters=1000)
data = synthetic_data(model, rows=1_000_000, seed=42)   # returns an mbi Dataset
```

- **Output.** Integer records. The docstring says output marginals match the model "within ±2 counts per cell".
- **Seeding.** Use the extension function above, which takes `seed` and uses a JAX key. The method `model.synthetic_data(rows, method)` has no seed argument and calls the global `np.random`.
- **Fit.** It fits a graphical model to overlapping marginals without building the dense joint, so it handles wide schemas, and it tolerates inconsistent marginals because it minimises a loss. It has a `ReweightedDatasetEstimator(seed_data=...)` for the sample-plus-marginals case, which I did not read in detail.
- **Cost.** jax is a heavy dependency. The package warns on import that float32 mode can stall above 100,000 records unless `jax_enable_x64` is set. No household structure.
- **Maintenance.** Four releases from 2025-08 to 2026-11.

### PopulationSim

- **Licence.** `LICENSE.txt` is BSD-3-Clause. Compatible.
- **Install.** `pip install populationsim`. PyPI 0.10.0 declares `Requires-Python: <3.13,>=3.9` and `numpy<2,>=1.16.1`, which conflicts with this toolkit's `numpy>=2.5`. The repository head has moved to `numpy>=2.0.0,<3` and Python 3.10 to 3.14, but that is not released.
- **API.** It is an application, not a library call: `populationsim -c configs -d data -o output`. Inputs are `settings.yaml`, a `controls.csv` of control expressions, `seed_households.csv`, `seed_persons.csv`, one `control_totals_<GEOG>.csv` per geography and a geographic crosswalk. Outputs are `synthetic_households.csv` and `synthetic_persons.csv`.
- **Fit.** It needs a seed sample, so it cannot do the sample-free case. It handles household and person controls across nested geographies, integerises with linear programming (ortools, cvxpy), and has a `rng_base_seed` setting.
- **Assessment.** Wrong shape and weight for a dependency of a small research toolkit. It would have to run in its own environment as an external tool.

### PopGen3

- **Licence.** The `pyproject.toml` classifier says MIT, but there is no licence file in the sdist or at the repository root. Treat as unclear until upstream adds one.
- **Install.** `pip install popgen3` (import name `popgen`). Version 3.0.6, pure Python, depends on pyyaml, numpy, pandas < 4 and scipy.
- **API.** `popgen.run("configuration.yaml", strict=True)` or the `popgen` command. Inputs are CSV files: household and person samples, household and person marginals at two geographic levels, and two mapping files. Outputs are `weights.csv`, `housing_synthetic.csv` and `person_synthetic.csv`.
- **Fit.** IPF, then IPU or entropy reweighting, then seeded integer draws (`np.random.RandomState(seed)` in `draw.py`). Entity names are free, so any two-level schema works. It needs a sample.
- **Maintenance.** Releases 3.0.4 to 3.0.6 during 2026, with golden-output tests.
- **Assessment.** The closest light match for PUMS with household structure, but file-driven and with an unclear licence.

### pymedm and livelike (Likeness)

- **Licence.** A custom UT-Battelle "Open Source License": permissive, with retained notices, a requirement to mark modifications with contributor and organisation, a no-endorsement clause and a mandatory Department of Energy acknowledgment. It is not a standard SPDX licence and needs a legal read before redistribution.
- **API.** `PMEDM(year, serial, wt, cind, cg1, cg2, sg1, sg2, ...)`. It requires constraint tables at two geographic levels with their standard errors and an ACS vintage year. The result is an allocation matrix of weights, not individuals.
- **Dependencies.** pymedm needs jax and jaxopt; livelike adds geopandas, libpysal and pygris.
- **Assessment.** Built around US ACS inputs. Not usable for ABS tables or an arbitrary schema.

### GenSynthPop

- **Python version.** GPL-3.0 (`LICENSE.txt` read). Not on PyPI; installed from git, and it depends on a git fork of ipfn and on `pandas<3`, which conflicts with pandas 3.1.2 here. A GPL dependency does not fit an Apache-2.0 toolkit that imports it. Last push 2024-09 per the earlier survey.
- **R version.** MIT, version 2.1.0, active in 2026, but it is R and imports mipfp (GPL-2).
- **API (Python).** `ConditionalAttributeAdder(df_synthetic_population, df_contingency, target_attribute, group_by).add_margins(...).run()` adds one attribute at a time. `HouseholdGrouper` and `HouseholdType` then group individuals into households from age-gap and couple distributions.
- **Assessment.** Not adoptable. The design is a good reference for sample-free household formation.

### Sample-free method of arXiv:2008.11660

- **Code link confirmed.** The paper's footnote gives `www.github.com/agentsoz/synthetic-population`.
- **State.** The repository was archived on 2023-12-21. It is Java 8 with Maven plus R preprocessing scripts.
- **Licence.** No licence file at the root. `populationbuilder/pom.xml` declares LGPL-3.0, which covers the Java module at most.
- **Inputs.** Hand-built ABS TableBuilder Pro tables for 2016 with custom relationship and age categories: persons by relationship, sex and age by SA2, and dwellings by household size and family composition.
- **Assessment.** Not a dependency. It is the reference for the household-construction heuristics and for which ABS tables to request.

## What still has to be written

1. **Schema definition.** Attribute names, ordered categories and a mapping between labels and array indices. About 50 lines.
2. **ABS Census 2021 loader.** Parse TableBuilder or DataPack CSVs into arrays and reconcile perturbed tables so they share totals, which humanleague requires. About 150 to 250 lines.
3. **PUMS loader.** Read person and household records and weights and recode to the schema. About 100 lines.
4. **Sample-plus-controls fitting.** Rake record weights to control totals, then integerise with a seeded numpy generator. About 100 to 150 lines for one level.
5. **Household structure.** Either two-level reweighting (IPU) on PUMS, about 150 lines more, or sample-free grouping heuristics after the paper and GenSynthPop, which is the largest open item.
6. **Thin wrapper.** Schema and tables in, DataFrame out, with the seed mapped to `skips`. About 50 lines.
7. **Arbitrary schemas** need nothing beyond items 1 and 6.

Line counts are my estimates, not measurements.

## What humanleague saves

- **Saved.** The quasirandom integer sampling that returns an integer population matching every marginal exactly, with convergence and fit statistics, written in C++ and tested upstream. I estimate 300 to 500 lines of non-trivial code and tests, or two to four days.
- **Not saved.** Plain IPF is about 40 lines of numpy. A cruder integerisation, seeded sampling from IPF probabilities, is about 20 lines but does not match marginals exactly.
- **Proportion.** Items 2 to 5 above are several times larger than the part humanleague replaces. The dependency removes the hardest algorithm, not most of the effort.

## Risks

- **Python 3.12 support ends at 2.4.5** if the next humanleague release follows the repository head. The toolkit is pinned to Python 3.12, so it would stay on 2.4.5 until it moves to 3.13.
- **Single maintainer** and 19 stars. The fallback is the cruder numpy sampler above.
- **Dense array limit.** Wide schemas need either fitting in conditional blocks or the mbi extra.
- **Perturbed ABS tables** are rejected by humanleague until reconciled; this sits in our loader.
- **`skips` is not a conventional seed.** Values are rounded down to a power of two, so distinct seeds must map to distinct powers of two or ranges.
- **Platform wheels** exist only for Linux x86_64, macOS arm64 and Windows amd64. This toolkit targets Linux only, so the risk is aarch64 hosts.
- **mbi, if added,** brings jax alongside torch in the training group. Keep it in its own dependency group.
