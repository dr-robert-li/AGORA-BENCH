# Dynamically aggregated cohorts: what Google tried and what follows (2026-12-30)

Question from the user: Phase 4 observers should see dynamically aggregated cohorts, as Google tried when replacing tracking cookies. Validated below.

## What the sources say
- **It was FLoC (Federated Learning of Cohorts).** The browser put people with similar 7-day browsing in one cohort, updated as behaviour changed; sites saw the cohort ID ([explainer](https://github.com/WICG/floc), read in full; [Google evaluation](https://github.com/google/ads-privacy/tree/master/proposals/FLoC), read in full, not peer-reviewed).
  Despite the name, federated learning was not used (Berke & Calacci 2.2; Mozilla section 1).
- **Trial 2021:** at least 2,000 people per cohort, 33,872 cohorts, about 2.3% blocked as sensitive (Berke & Calacci 2.3).
- **Replaced by Topics on 2022-01-25** ([Google](https://blog.google/products/chrome/get-know-new-topics-api-privacy-sandbox/)); **Topics retired 2025-10-17** "in light of their low levels of adoption" ([Google](https://privacysandbox.google.com/blog/update-on-plans-for-privacy-sandbox-technologies)).
- **The change over time identified people.** 305,312 four-week samples from a panel of over 90,000 US devices, cohorts of at least 2,000: more than 50% of cohort sequences unique after 3 weeks, 95% after 4 (4.2). More users at a fixed minimum size made it worse.
  Berke & Calacci, ACM CCS 2022, peer-reviewed ([author version](https://arxiv.org/abs/2201.13402), read up to section 6.1; rest of the discussion and appendix not read).
- **A minimum size is needed but not enough** ([Mozilla](https://mozilla.github.io/ppa-docs/floc_report.pdf) 5.1, read in full, not peer-reviewed): other clues shrink the group, and fake members can inflate a cohort.
- **Sensitive groups:** a large cohort can still reveal what its members share (Berke & Calacci 2.4.2). Blocking a cohort as sensitive itself signals something, and no agreed list of sensitive categories exists (Mozilla 5.2).
  Counter-evidence: no significant leak of race or income was found (Berke & Calacci 5.2.2).
- **Repeated releases can be protected** by differential privacy over each person's whole history, not per release (Bun et al. 2024, Proc. ACM Manag. Data, [author version](https://arxiv.org/abs/2306.07884), introduction and model read only). Built for yes/no answers from a fixed group of people.

## Inference for this project
1. FLoC handed each person's cohort label to observers. Phase 4 needs only figures ABOUT cohorts. Never releasing a label or membership removes the sequence attack.
2. Changing membership still leaks by subtraction: compare a cohort's figures before and after one person moves. Hence noise with a privacy budget over the whole series, minimum size, and no free-form slicing by observers.
3. Cohorts defined by belief are sensitive by construction, unlike browsing interests. Group harm (targeting a cohort) stays possible with perfect individual privacy.
4. Measurement: if cohorts re-form at each wave, a trend mixes people moving between cohorts with people changing their minds; grouping on the belief being tracked also adds regression to the mean. Fix membership at the start of each window and follow the same people; report movement between cohorts separately.

**User decision after this note (2026-12-30):** the bar is that nobody can be identified immediately and directly; observers slice freely and no class of observer is barred. This replaces the noise budget and "no free-form slicing" in point 2 above. Wording: `experiments/pilot/AMENDMENT_4_DRAFT.md`.
