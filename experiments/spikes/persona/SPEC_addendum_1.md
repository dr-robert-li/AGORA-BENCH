# Addendum 1: space-then-letter reading for the llm-jp models

Committed before it is run. User instruction of 2026-12-11. SPEC.md is unchanged.

## Why

Under SPEC.md, llmjp4_8b_instruct has letter mass 0.027 and
llmjp41_8b_thinking 0.741. The one recorded request shows why: after the prefix
the instruct model gives 94.7% to a narrow no-break space (U+202F) and would
write the letter as the second token. Those two results were already seen when
this addendum was written; the other models' results played no part in it.

## What changes

- Only for llmjp4_8b_instruct and llmjp41_8b_thinking. Same items, prompts,
  prefix, server settings and scoring as SPEC.md.
- Two tokens are generated greedily. If the first is whitespace only,
  P(letter) = P1(letter) + P1(that whitespace token) x P2(letter after it).
  Otherwise the reading is the SPEC.md first-token reading.
- Top tokens at both positions are saved for every 492nd request (20 samples).

## Reporting

- Results go to `results/<cand>__space_then_letter.json` and into the tables as
  extra rows marked "(space-then-letter reading)". The SPEC.md rows stay.
- Still a baseline measurement, not a gate. The modified rows are comparable
  with the other models only with this difference stated next to them.
