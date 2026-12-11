# Persona-fidelity probe, addendum 2: fidelity floor (post-hoc)

Written 2026-12-12. **Post-hoc.** SPEC.md defines the probe as a baseline, not a gate, and sets no threshold. This
floor was chosen by the user on 2026-12-11 after the results for 13 candidates had been seen. SPEC.md, items.json
and every result file are unchanged.

## Rule

- Human reference: Park et al. (2024) report 79.5% two-week test-retest agreement. If a person matches their own
  underlying preference with probability p on each occasion, two occasions agree with probability
  p^2 + (1 - p)^2. Setting that to 0.795 gives p = 0.884. The probe scores a model against the noise-free hidden
  preference, so 0.884 is the like-for-like reference. It assumes equal noise on every item and independent
  occasions; it is an anchor, not a measurement.
- Floor: 20 points below the reference, 0.684.
- A candidate is excluded only when the whole 95% bootstrap interval of `fidelity_accuracy` lies below the floor.
- The same floor applies to any candidate measured later (applied to gemma4_e4b on 2026-12-11: 0.771, interval
  0.746 to 0.797, not excluded).

## Effect on the 13 candidates measured before the rule

Excluded: olmo3_7b_think (0.621, 0.59 to 0.66) and lfm25_8b_a1b (0.588, 0.56 to 0.62). olmo3_7b_instruct (0.673,
upper bound 0.70) is not excluded by the rule; the user removed the Olmo family as a whole.

## Other selection choices made at the same time (not part of the floor)

One model per lineage. Dropped as duplicates: granite42_8b, glmz1_9b, llmjp41_8b_thinking (the reasoning variants
scored the same or lower than their instruct siblings), and gemma4_12b in favour of gemma4_e4b. llmjp4_8b_instruct
is kept and is read with the space-then-letter rule of addendum 1.
