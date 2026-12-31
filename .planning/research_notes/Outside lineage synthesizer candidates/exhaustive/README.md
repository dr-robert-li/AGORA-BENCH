# Exhaustive hub sweep for outside-lineage synthesizer candidates (2026-12-12)

`sweep2.py` lists every Hugging Face model whose published parameter count is 20B-76B (85,911 on 2026-12-12).
`classify.py` keeps text-like pipelines, drops quantised / merge / adapter repos, groups by exact parameter count
(the earliest upload with a given count is taken as the root; later repos with the same count are treated as
its derivatives), and drops roots from the seven citizen lineages by organisation, architecture class, name or a
foreign `base_model` tag. Result: 852 roots, split into `input_part1..4.csv` for triage. Limits: Hugging Face
only, and only repos that publish a parameter count.
