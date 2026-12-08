# Phase 1: De-risking Spikes and Setup - Discussion Log

> **Audit trail only.** Do not use as input to planning, research, or execution agents.
> Decisions are captured in CONTEXT.md — this log preserves the alternatives considered.

**Date:** 2026-12-09
**Phase:** 1-De-risking Spikes and Setup
**Areas discussed:** Pilot go/no-go rule, Compute and model choice, Adapter composition, Toy router pass criteria

---

## Pilot go/no-go rule

| Question | Options | Selected |
|----------|---------|----------|
| DCR_social result that counts as GO | 20% relative drop (recommended); Drop with CI excluding zero; Both | 20% relative drop |
| How EUR_evidence and FECR constrain GO | Tolerance band of 5 points (recommended); Strict no-worse; Report only | Report only |
| What happens on NO-GO | One revision, fresh slice (recommended); Iterate on the same slice; Stop and escalate | One revision, fresh slice |
| Generator for the Suite A slice | Different family now (recommended); Same generator, disjoint topics; You decide | Different family now |

**Notes:** The user chose "Report only" for the guard metrics against the recommendation; EUR and FECR are reviewed by the user but do not gate.

---

## Compute and model choice

| Question | Options | Selected |
|----------|---------|----------|
| Where the serving spike runs | Rented cloud H100/A100 (recommended); GB10 now, cloud later; GB10 only | GB10 now, cloud later |
| Where the pilot runs | All on the GB10 (recommended); Generate local, train on cloud; All on cloud | All on the GB10 |
| Default base and pilot family (first ask) | Family A Llama 8B-class (recommended); Family B Qwen; Family C Gemma/Mistral/Phi | Free text: investigate a better default than Qwen or Llama (deprecated); is Gemma the most appropriate? |
| Default base after research | Qwen3.5 9B (recommended); Gemma 4 12B; Gemma 4 E4B; Spike decides | Spike decides |
| Three citizen families (first ask) | Qwen, Gemma, Mistral (recommended); Keep Llama 3.1 8B; Qwen, Gemma, Phi | Qwen, Gemma, Mistral, then interrupted |
| Spike candidates (multi-select, after wider research) | Qwen3.5 9B (recommended); Ministral 3 8B (recommended); Gemma 4 12B; Nemotron Nano 9B v2 | All four |
| Three citizen families (re-ask) | Top three from the spike (recommended); Qwen, Gemma, Mistral now; Qwen, Mistral, Nemotron now | Top three from the spike |

**Notes:** Two rounds of web research at the user's request. Round 1: Gemma 4 is Apache 2.0 but has no 7B-9B model (E4B is 4.5B effective, 12B is above the band) and its vLLM LoRA support is unconfirmed; Qwen3.5 9B is Apache 2.0, in band and well supported; Llama has had no small open release since 2024. Round 2 (DeepSeek, GLM, Kimi, newer Qwen, Amazon Ergo, MiniMax, Nemotron): only Nemotron Nano 9B v2 and GLM-4.6V-Flash are in band; the rest ship only very large models. The user interrupted after the first families answer to request round 2, and both questions were re-asked. Sources were mostly secondary blogs.

---

## Adapter composition

| Question | Options | Selected |
|----------|---------|----------|
| How composition is served | Pre-merge offline (recommended); Runtime stacking; Spike measures both | Spike measures both |
| What counts as demonstrated | Numerical equivalence (recommended); Loads and generates; Equivalence plus behaviour | Numerical equivalence |
| What makes 500 adapters practical | Within 2x of baseline (recommended); Fits and completes; Numbers only, you rule | Free text: practical if within 2x of baseline; if not, present numbers for the user to rule on |
| Dummy adapter shape | Real shapes, random weights (recommended); Small generic adapters; You decide | Real shapes, random weights |

---

## Toy router pass criteria

| Question | Options | Selected |
|----------|---------|----------|
| Admission rates (first ask) | 80% vs 20% (recommended); Majority vs minority; Outcome-based | Free text: 80/20 too strict; is there research on a legislative threshold? 60% appears to be the human norm |
| Admission rates (after research) | 64% vs 36% (recommended); 60% vs 40%; 67% vs 33% | 64% vs 36% |
| Seeds | Every one of 10 seeds (recommended); Mean over 10 seeds; One fixed seed | Every one of 10 seeds |
| Tuning before pulling a channel forward | D5 starting values only (recommended); Tune within stated ranges; Stop and ask | D5 starting values only |
| Graph realism | Scripted stand-ins, real interface (recommended); Simplified causal models; You decide | Scripted stand-ins, real interface |

**Notes:** Research found thresholds only for passing decisions (60% three-fifths norm, Caplin-Nalebuff 64%, two-thirds), none for admission rates; the all-affected principle gives no number. 64% was adopted as an analogy.

---

## Claude's Discretion

- Logit tolerance and prompt-set size for the equivalence check.
- Quarter(s) at which toy admission is measured.
- Pilot synthesizer models (two different families).
- Licence log format, lockfile tool, seed registry layout.

## Deferred Ideas

None.
