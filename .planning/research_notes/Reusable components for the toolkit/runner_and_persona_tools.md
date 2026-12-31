# Can existing survey runners and persona tools replace our "agents + runner + personas" layer? (11 December 2026)

## Recommendation

Write the runner ourselves, as a growth of the existing probe, and borrow designs (not code) for personas.

- **Runner: write it.** About 250 to 350 new lines plus about 100 lines of tests, on top of `experiments/spikes/persona/probe.py` (241 lines, of which about 90 are the reusable request/logprob/hash-chain parts). No candidate meets requirements 3 and 4 together without us writing a model-call layer inside it anyway.
- **Personas: write it, borrowing two designs.** About 150 to 200 lines. Take the two-stage prompt structure from the Nemotron-Personas recipe (attributes first, then narrative) and the open-ended backstory question from Anthology. Both are permissively licensed (Apache-2.0, BSD-3-Clause).
- **No new dependency is required to start.** The probe already reaches 64 concurrent requests with the standard library (`urllib` + `ThreadPoolExecutor`). Move to `httpx` or the `openai` async client only if a measurement at 500 in flight shows the client is the bottleneck.
- **Do not adopt EDSL, TinyTroupe, inspect-ai, LiteLLM or Data Designer as a dependency for this layer.** Reasons are in the per-tool sections.

The main risk of writing it ourselves is that we own crash-resume and concurrent audit logging at 100k+ scale, which the probe does not do yet (it writes the log after all calls finish).

## How this was checked

Everything below was read from source files, READMEs and docs on the default branch of each GitHub repository, and from the PyPI JSON API, on 2026-12-11. Nothing was installed or run. "Unverified" means I did not read a source that settles it.

One general caveat: I read each repo's `main` branch, not the published wheel. Where the PyPI release may lag `main`, that is flagged.

## Verdict per requirement

Requirements: (1) crossed design over 500 to 100k+ personas with order and wording variants, no-persona control, seeded; (2) local OpenAI-compatible endpoint, adapter name per request, 64 to 500 in flight, retries; (3) first-token logprobs and assistant-prefix continuation; (4) hook around every call for a hash-chained audit record; (5) no mandatory cloud account, telemetry or remote cache.

| Tool | 1 Design | 2 Endpoint | 3 Logprobs + prefix | 4 Audit hook | 5 Offline |
|---|---|---|---|---|---|
| EDSL | meets (seeding unverified) | partly | no | partly | partly |
| TinyTroupe | no | no | no | no | partly |
| NeMo Data Designer | no (it is a data generator) | meets | unverified | unverified | partly |
| Anthology | partly | partly | partly | no | meets |
| inspect-ai | partly | meets | partly | partly | meets (telemetry unverified) |
| `openai` async client | no (a client only) | meets | meets | wrappable | meets |
| LiteLLM | no (a client only) | meets | unverified | meets | unverified |
| Own runner (probe grown) | meets today at small scale | meets at 64; 500 untested | meets today | meets today | meets |

## Packaging facts

| Tool | Licence (LICENSE file read) | PyPI name, version, date | Python | Direct dependencies |
|---|---|---|---|---|
| EDSL | MIT | `edsl` 1.0.9, 2026-10-06 | >=3.10,<3.14 | 16 required (aiohttp, httpx, pydantic, jinja2, tenacity, typer, rich, restrictedpython, others) |
| TinyTroupe | MIT | PyPI `tinytroupe` is 0.0.1 from 2024-10-31 with no dependencies, so not the real package; repo `pyproject.toml` says 0.8.1, latest GitHub release v0.7.0 (2026-03-28) | >=3.10 | about 25, including `llama-index` (three packages), `jupyter`, `matplotlib`, `seaborn`, `msal`, `pytest` |
| NeMo Data Designer | Apache-2.0 | `data-designer` 1.2.0, 2026-12-10 | >=3.11 (3.12 classifier present) | 16 in the top package plus the engine's (duckdb, faker, mcp, lxml, networkx, opentelemetry, pandas, pyarrow, huggingface-hub) |
| Anthology | BSD-3-Clause | not on PyPI as a library (unverified beyond the repo having only `requirements.txt`) | unverified | pins `openai==0.28.1` and `vllm==0.5.0` |
| inspect-ai | MIT | `inspect-ai` 0.3.297, 2026-12-09 | >=3.11 | 40 required (boto3, aiobotocore, s3fs, fastapi, uvicorn, textual, tiktoken, debugpy, numpy, others) |
| `openai` | Apache-2.0 | `openai` 3.66.0, 2026-12-07 | >=3.10 | 6 (anyio, an httpx package, jiter, pydantic, sniffio, typing-extensions) |
| LiteLLM | MIT, except the `enterprise/` directory | `litellm` 1.113.2, 2026-12-11 | >=3.10,<3.16 | about 20 required (openai, aiohttp, tiktoken, tokenizers, huggingface-hub, boto3, pydantic-settings, jsonschema, others) |

Python 3.12 is inside every declared range. None was tested.

## EDSL (Expected Parrot)

Repo: `expectedparrot/edsl`, pushed 2026-12-11.

### API sketch (from `docs/en/latest/local_openai_compatible.mdx`)

```python
from edsl import HostedModel, QuestionFreeText

model = HostedModel("my-model", base_url="http://127.0.0.1:8000/v1",
                    api_key_env="LOCAL_MODEL_API_KEY", temperature=0.2)
question = QuestionFreeText(question_name="hello", question_text="Reply with exactly: hello")
results = question.by(model).run(disable_remote_inference=True)
```

The docs name vLLM explicitly as a supported server. The CLI equivalent is `ep run ... --local --max-concurrency 4`.

### Requirement 1: meets, seeding unverified

- The README lists crossing agents, scenarios and models, plus shuffled choices, reversed scales and question pools.
- A no-persona control is a run without agents.
- I did not find how randomization is seeded. `edsl/jobs/treatment_assignment.py` has no seed parameter in the lines I searched.

### Requirement 2: partly

- `edsl/inference_services/services/openai_compatible_service.py` (33 lines) subclasses the OpenAI service and reads `OPENAI_COMPATIBLE_BASE_URL`, defaulting the key to `"local"`. So no real key is needed for the endpoint.
- The model name is per `Model` object. Per-request adapter routing means one `Model` per adapter in a model list. Workable for tens of adapters; behaviour with hundreds is unverified.
- Concurrency: `EDSL_MAX_CONCURRENT_TASKS` defaults to 50, with a comment that it was reduced from 1000. `max_concurrency` can be passed per run. There is also a requests-per-minute bucket defaulting to 1000 per minute (`EDSL_SERVICE_RPM_BASELINE`), which would throttle a local server unless raised.
- Retries: `EDSL_MAX_ATTEMPTS` defaults to 3.
- The local-server service was first committed on 2026-08-05 and `HostedModel` on 2026-09-04. PyPI 1.0.9 is dated 2026-10-06, but `main`'s `pyproject.toml` says version `1.0.8.dev1`, so whether the wheel contains them is unverified.

### Requirement 3: no

- Logprobs half: present. `logprobs` and `top_logprobs` are model parameters passed to `chat.completions.create`, and the full provider response is stored (`response.model_dump()`), reachable as `results[0]["raw_model_response"][...]`.
- Prefix half: absent. `MessageBuilder.get_messages` builds exactly a system message and a user message. There is no assistant message, and the parameter builder has no `extra_body`, so `continue_final_message` and `add_generation_prompt` cannot be sent.
- `top_logprobs` defaults to 3; whether 20 passes through unchanged is likely from the code but untested.
- Getting the answer letter as the first generated token would also need EDSL's own question instructions replaced. I did not read the prompt templates, so that part is unverified.
- Meeting this requirement means writing a custom inference service that overrides `async_execute_model_call`, which is the same code as our own `ask()`.

### Requirement 4: partly

- There is no per-call hook. The record is the Results object and a local SQLite cache.
- The cache key is a hash of model name, parameters, system prompt, user prompt and iteration (`CacheEntry.gen_key`). It does not include the base URL or an adapter revision, so a retrained adapter served under the same name would return stale cached answers.
- An audit record would have to be written inside the custom inference service from requirement 3.

### Requirement 5: partly

- `RunParameters` defaults are `offload_execution=True`, `disable_remote_inference=False`, `disable_remote_cache=False`.
- With those defaults, `use_remote_inference` constructs a `Coop` client and requests the user's settings from `https://www.expectedparrot.com`; a connection error falls back to local.
- Fully local needs `disable_remote_inference=True` and `disable_remote_cache=True` on every run (or `--local` on the CLI). The key is read only from `EXPECTED_PARROT_API_KEY`, so no account is needed in that mode.
- `EDSL_FETCH_TOKEN_PRICES` defaults to `True`; whether that makes a network call in local mode is unverified.
- No telemetry module was found in the file listing, but I did not search the whole tree for outbound calls.

### Verdict

Borrow the design vocabulary (agents x scenarios x models, results table with one row per interview). Do not depend on it: the two requirements that make this toolkit distinctive (3 and 4) need a custom model-call class inside EDSL, and the defaults point at a cloud service.

## TinyTroupe (Microsoft)

Repo: `microsoft/TinyTroupe`, pushed 2026-11-06.

- **Persona factory.** `TinyPersonFactory.create_factory_from_demography(description_or_path, population_size, ...)` passes a demographic description as JSON to an LLM, with a long prompt asking it to design a sampling plan. The prompt tells the model to over-represent rare cases. Personas are therefore LLM-sampled from a description, not built one per population row. That conflicts with a population table that already carries the joint distribution.
- **Experimentation.** `ABRandomizer(real_name_1, real_name_2, blind_name_a, blind_name_b, random_seed=42)` randomizes and de-randomizes two options per item. It is 105 lines and the same thing as our `order` flag.
- **Validation.** `SimulationExperimentEmpiricalValidator` (in a 2,060-line file) compares simulated and empirical datasets with statistical tests and reads empirical data from CSV or a DataFrame. This is the one part worth reading when we build the validation layer.
- **Memory.** `tinytroupe/agent/memory.py` has `EpisodicMemory` and `SemanticMemory` and imports `llama_index`. It is tied to the `TinyPerson` agent loop.
- **Model access.** `config.ini` sets one global `MODEL` (default `gpt-5-mini`) and `MAX_CONCURRENT_MODEL_CALLS=4`. No per-request model name. No occurrence of `logprob` in `clients/openai_client.py`.
- **Caching.** `CACHE_API_CALLS=False` by default, to a local JSON file. No remote cache seen.

Verdict: do not depend on it. Requirements 1 to 4 fail. Borrow only the idea of the empirical validator later.

## NVIDIA NeMo Data Designer and the Nemotron-Personas recipe

Repo: `NVIDIA-NeMo/DataDesigner`, pushed 2026-12-10.

### Can the recipe run on our own population table with a local model? Yes, by the docs; not tested.

- The dev note `fern/versions/latest/pages/devnotes/posts/nemotron-personas.mdx` describes four stages: (1) sample Big Five trait scores and map them to prose labels, (2) sample correlated demographics, (3) one structured-output LLM call producing six attribute fields, (4) a second structured-output call producing nine persona descriptions.
- Stage 2 is the part we replace. The note's "simplest path" uses `PersonSampler`, which downloads NVIDIA's released personas and needs an NGC API key. Our own table goes in through `dd.LocalFileSeedSource(path=...)` or `dd.DataFrameSeedSource(df=...)` with `config_builder.with_seed_dataset(...)`; seed columns are then available to the Jinja prompts.
- Stages 3 and 4 are `LLMStructuredColumnConfig` columns with a Pydantic `output_format`. The note prints both Pydantic schemas in full and the user prompts in abbreviated form (with `...`). The two system prompts are named but not printed; they are presumably in the companion notebook `docs/colab_notebooks/7-nemotron-personas.ipynb`, which I did not read.
- Local model: `ModelProvider(name, endpoint, provider_type="openai", api_key, extra_body, extra_headers)`. The docs list vLLM under the OpenAI-compatible type. The LiteLLM bridge was removed.

### Concerns

- Telemetry is on by default. The README says it sends model names and token counts to NVIDIA and is disabled with `NEMO_TELEMETRY_ENABLED=false`.
- Whether 7 to 9B models reliably fill a nine-field Pydantic schema is unverified. NVIDIA used `gpt-oss-120b`.
- Dependency weight is high for two prompt templates (duckdb, mcp, opentelemetry, pyarrow, pandas).
- Persona generation calls made through it would bypass our audit log unless wrapped; I did not look for a call hook.

Verdict: borrow the recipe. Stage 1 is a 5-row lookup table per trait, and stages 3 and 4 are two prompts run through our own runner, so the persona-generation calls get the same audit record as survey calls. Our third persona component, the list of stake facts, has no counterpart in this recipe.

## Anthology (CannyLab, UC Berkeley)

Repo: `CannyLab/anthology`, pushed 2026-02-10. Research scripts driven by Hydra configs, not a library.

- **Backstory method.** `configs/generate_backstory/self_generate/self_generate.yaml` holds the whole prompt design: a "Question:/Answer:" format, a preamble question ("Are you a US citizen?") and the backstory question "Tell me about yourself. How old are you? Where did you grow up? What events made you who you are? What matters to you and what do you enjoy?".
- **Demographic-conditioned variant.** `scripts/run_backstory_gen_with_demographic_information.py` with `prompt_style` values `portray`, `qa` and `bio`. This is the variant that matches a row-first population. I did not read the script body.
- **Matching.** `scripts/run_demographic_matching.py` matches free backstories to a human sample by greedy or maximum-weight matching. Not needed when personas are generated from rows.
- **Survey running.** Configs for choice format (bracket, dot, space), option symbol (uppercase, lowercase, number) and respondent framing; the README shows `llm_parsing_parameters.logprobs=True` and `top_logprobs=20`; vLLM configs exist. So it reads logprobs and varies format, which is close to our probe. Assistant-prefix continuation was not found.
- **State of the code.** Pins `openai==0.28.1` (the pre-1.0 client) and `vllm==0.5.0`, with a hard-coded lab path in a config. Not installable alongside a current stack.

Verdict: borrow the backstory question and the format-variant grid. Do not depend on the code.

## inspect-ai (UK AISI)

Repo: `UKGovernmentBEIS/inspect_ai`, pushed 2026-12-11.

### API sketch (from `examples/prefill.py` and `src/inspect_ai/model/_providers/vllm.py`)

```python
Task(dataset=[Sample(input="What is 1+1?", target="2", metadata={"prefill": "1+1="})],
     solver=[prefill(), generate()], scorer=score_arithmetic())

get_model("vllm/meta-llama/Llama-3-8B:my-preloaded-name")   # adapter already loaded on an external server (VLLM_BASE_URL)
```

- **Requirement 1, partly.** A dataset of samples is the crossed design after we expand it ourselves; inspect does not generate variants. Log size and viewer behaviour at 100k to millions of samples per run is unverified.
- **Requirement 2, meets by the docs.** The vLLM provider connects to an existing server and accepts a `:adapter` suffix for a pre-loaded LoRA name, so several adapters on one base share one server. `GenerateConfig` has `max_connections`, `max_retries` and `seed`. Adaptive concurrency defaults to a maximum of 100; an explicit `max_connections` overrides it. Choosing a different adapter per sample means calling `get_model(...)` inside a custom solver.
- **Requirement 3, partly.** `GenerateConfig` has `logprobs`, `top_logprobs` and `extra_body`. An assistant-prefill example ships in the repo. Whether a trailing assistant message plus `extra_body={"continue_final_message": True, "add_generation_prompt": False}` reaches vLLM unchanged is unverified.
- **Requirement 4, partly.** `Hooks.on_before_model_generate` receives the messages and config, and `on_sample_event` receives every sample event; a subclass could write our chained record. The built-in `.eval` log records each model call and keeps an append-only edit history, but I found no hash chaining.
- **Requirement 5.** No account is needed. No telemetry file appears in the docs listing; not searched further.

Verdict: the closest fit of the frameworks, and a reasonable choice if we later want its log viewer or to publish tasks in its format. For now it is 40 dependencies and a Task/Solver/Scorer structure wrapped around what is one HTTP call per row, and requirements 3 and 4 still need our own code inside its hooks.

## Thin bases: `openai` async client and LiteLLM

- **`openai`.** `extra_body` is merged into the request JSON (`_base_client.py`), and clients take `max_retries`. That covers adapter name per request, logprobs, and the vLLM continuation flags. It has no hook, so the audit record is written by the function that wraps the call. Six dependencies.
- **LiteLLM.** `CustomLogger` has `log_pre_api_call`, `log_success_event` and `async_log_success_event`, which is a real per-call hook. It adds about 20 dependencies including `boto3` and `tokenizers`, to translate between providers we do not use. Whether it forwards vLLM-specific body fields untouched, and its telemetry behaviour, are unverified.
- **Standard library.** The probe's `_post` is three lines of `urllib`. It has no retries and opens a connection per request.

## What "write it ourselves" consists of

The probe already does prompts x personas x framings x orders, the no-persona control, seeded item generation, assistant-prefix continuation, first-token and space-then-letter logprob reading, and a verified hash-chained log.

What is missing for the toolkit, with rough sizes:

| Piece | Lines |
|---|---|
| Design expansion from config (stimuli, wording variants, orders, control) instead of hard-coded `ATTRS` | 50 to 70 |
| `ask()` taking model/adapter name, sampling settings and seed per request, with retry and backoff | 40 |
| Audit log written as each call completes (single writer, chained in completion order, carrying the request key), not after the run | 50 to 60 |
| Resume: skip request keys already in a verified log | 20 to 30 |
| Logprob reader for k options, not only A/B | 30 |
| Run metadata per adapter (adapter revision, not only base revision) and CLI | 40 to 60 |
| Tests | about 100 |

Personas, separately: row-to-narrative prompts (two stages), stake-fact list, and retrieval over a persona's memory items. About 150 to 200 lines. Retrieval can start as a numpy cosine over embeddings; where the embeddings come from is an open design question this review did not cover.

## Risks of the recommendation

- **Scale is untested.** The probe has run at 64 concurrent requests. 500 in flight over `urllib` threads is unmeasured. If it falls short, the change is confined to `ask()`.
- **Audit log under concurrency.** A chain written in completion order is not reproducible run to run in its ordering. Each record must carry its request key so content can be compared across runs.
- **We forgo ready-made analysis.** EDSL's results table and inspect-ai's log viewer are real conveniences. Our results stay as JSON lines until we need more.
- **Persona prompts are borrowed, not validated.** The Nemotron recipe was built for training-data diversity with a 120B model. Its output quality on 7 to 9B models, and its effect on persona fidelity, would need our own measurement.

## Not verified

- Whether the PyPI `edsl` 1.0.9 wheel contains `openai_compatible_service.py` and `HostedModel`.
- EDSL's randomization seeding, its default prompt templates, and its behaviour with hundreds of `Model` objects.
- inspect-ai passing `continue_final_message` through to vLLM; its log performance at 100k+ samples.
- Data Designer's full system prompts, any per-call hook, and structured-output reliability on small models.
- LiteLLM telemetry and pass-through of vLLM-specific fields.
- Anything about runtime behaviour: no tool was installed or executed.
