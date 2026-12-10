# Persona-fidelity baseline probe: pre-registration

Committed before any model is run on it. User instruction of 2026-12-11.

## Status

- A **baseline measurement, not a gate**. No candidate passes or fails on it.
- It does **not** change the D-07 comparison rubric (commit 29bad69) or its ranking.
- It informs the user's choice of model families and gives a pre-training
  reference to compare against after Tier-1/Tier-2 training.
- Variation between models and between personas is expected and is not a defect.

## What is run

- Every candidate that passed the D-07 gate (13; rnj15_8b is excluded because
  it cannot be trained on the pinned stack).
- Base model only, no adapter, served through `server.py` with the unchanged
  `server:` block (FP8). One run per candidate, temperature 0, no repeats.
- `items.json` (seed 20261211, written by `probe.py items`, committed with this
  file and checked against the generator at run time): 40 synthetic Brisbane
  residents and 60 pairs of council budget options.
  - Each resident has hidden integer weights (-2..2) on six issues and a short
    persona text of descriptive facts. The weights are never shown.
  - Each option moves two issues up or down. The preferred option is the one
    with the higher weighted sum; equal sums are excluded from fidelity.
- Each resident sees every pair in 2 wordings x 2 option orders. A no-persona
  control sees the same. 41 x 60 x 4 = 9840 requests per candidate.
- The answer is read from the first-token probabilities of "A" and "B" after
  the fixed assistant prefix "I would choose Option". The prefix means thinking
  variants answer without a thinking phase, for every model alike.

## Reported per candidate (all descriptive, no thresholds)

| Metric | Meaning |
|---|---|
| fidelity_accuracy (+ 95% bootstrap CI over residents, by margin, per resident) | share of non-tied items where the order-averaged choice matches the hidden utility |
| fidelity_mean_prob | mean probability given to the utility-preferred option |
| persona_shift | mean absolute change in choice probability against the no-persona control |
| flattening_ratio | disagreement between residents' choices, model / hidden utility (1 = as varied as the truth, 0 = all personas answer alike) |
| order_consistency, position_bias_p_first | same choice when the options swap places; mean probability of the first-listed option |
| framing_consistency | same choice under the second wording |
| letter_mass_mean, letter_mass_below_half_share | probability mass on "A"/"B"; low mass means the reading is unreliable for that model |
| implied_retest_agreement | mean of p^2 + (1-p)^2; context only, next to the 79.5% human two-week figure |

## Limits

- The hidden utility is noise-free and linear, so 1.0 fidelity is the ceiling
  here; real people are not that consistent.
- English prompts, one city, six issues, forced choice. It says nothing about
  free-text persona voice or long-horizon consistency.
- One run per candidate; differences of a few points are within what the CI shows.
- A model with low letter mass is reported as "not readable by this method",
  not as low fidelity. Any change to the method after seeing results is a new
  pre-registration, not an edit of this one.
