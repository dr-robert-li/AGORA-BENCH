# Same-family diagnostic

A check to run when the synthesizers' drafts are voted on by the citizen models. It is reported with the
results. It is not a selection criterion and places no condition on which synthesizers are used.

## Why it is kept

Synthesizers are chosen one per lineage, and none shares a lineage with a citizen model. A lineage is the set of
models descended from the same trained weights; a family is a lab's named series. One synthesizer,
`Qwen/Qwen4-35B-A3B`, is in the same family as a citizen model (Qwen3.5) and in a different lineage: it did not
start from the Qwen3.5 checkpoint. The risk of overlap is accepted as lower than within a lineage, and measured: on 15 sampled language-model tensors its weights have a cosine
similarity of about 0.00 with Qwen3.5 (Qwen3.6 against Qwen3.5: 0.95 to 1.00). It shares the tokenizer and the
lab, and its training data is not disclosed. Published work puts the favour a judge shows a model of its own
family at about 0 to 8 points, and less for a different series of the same family. Extrapolated to this case the
expected favour of Qwen3.5 citizens for Qwen4 drafts is about 1 to 2 points (range 0 to 4). No study measures it
directly, so this project measures it.

Sources and locators: `.planning/reports/Qwen generations and judge favouritism.md`.

## What is measured

- Crossed design: every citizen family votes on drafts from every synthesizer, authorship hidden, both
  presentation orders.
- Win share of each synthesizer's drafts, split by whether the voter and the drafter share a lab.
- The lift: Qwen-lineage citizens' support for Qwen4 drafts minus the other citizen families' support for the
  same drafts, with an interval.

## What is reported

The lift and its interval, beside the main results, with the number of votes behind it. If the interval excludes
zero, the results are also given with the Qwen-lineage citizens' votes on Qwen4 drafts left out.
