# Synthesizer licence review: western labs

Read on 2026-12-12. Every quote below is copied from a file downloaded that day from the hub at the stated commit, or from the stated vendor URL. Hub licence tags were not used as evidence. Local copies: `/tmp/claude-1000/s/551374223957/scratchpad/licences/` (scratch, may be cleared).

Judged against: non-commercial local research use, no redistribution or fine-tuning, drafting and auditing simulated legislation on contested topics, open publication of prompts, outputs and reasoning traces attributed to the model, published comparative results, no training on outputs.

## Summary

| Model | Licence actually read | Extra policy | Verdict | Conditions in brief |
|---|---|---|---|---|
| meta-models/Muse-Glimmer-30B | Apache-2.0 (LICENSE file, standard text) | USAGE_POLICY.md in repo, undated | COMPATIBLE WITH CONDITIONS | Never present outputs as human-written; no disinformation, no private data about people |
| openai/gpt-oss-20b | Apache-2.0 (LICENSE file, standard text) | USAGE_POLICY, one sentence | COMPATIBLE | Comply with applicable law. Card says reasoning traces are "not intended to be shown to end users" (advice, not a term) |
| thinkingmachines/Inkling-2-Mini | Apache-2.0 by card statement and link only; no LICENSE file in repo | Model Acceptable Use Policy, last updated July 15, 2026 | COMPATIBLE WITH CONDITIONS | Label outputs as AI-generated; no false claims about electoral processes; policy can change unilaterally, so re-check it; one low-grade ambiguity on "legal" practice |
| allenai/Olmo-3.1-32B-Instruct | Apache-2.0 by card statement only; no LICENSE file in repo | Ai2 Responsible Use Guidelines, last updated June 2024 | COMPATIBLE WITH CONDITIONS, AMBIGUOUS | Compatible only while the work is "for the sole purpose of scientific research and development"; outside that, political clauses apply |
| ai21labs/AI21-Jamba2-Mini | Apache-2.0 (LICENSE.txt, standard text, Copyright (c) 2026 AI21 Labs) | None referenced by licence or card | COMPATIBLE | None |
| arcee-ai/Trinity-Mini | OpenMDW-1.1 at current main, model repo and official GGUF repo; Apache-2.0 at revisions before 2026-05-28 | None | COMPATIBLE | None for our use (notice duties apply only on redistribution) |
| swiss-ai/Apertus-70B-Instruct-2509 | Apache-2.0 (LICENSE.txt, standard text plus copyright line) | Apertus LLM Acceptable Use Policy v1.0, September 1, 2025 | COMPATIBLE WITH CONDITIONS | Uncapped indemnity to ETH Zurich and EPFL for third-party claims; we are data controller for any personal data in outputs |
| ricursiveAI/Ripple-65B-Preview | Apache-2.0 (LICENSE file, standard text) | None | COMPATIBLE | None |
| BSC-LT/ALIA-40b-instruct-2606 | Apache-2.0 by card statement and link only; no LICENSE file in repo | None; card disclaimer only | COMPATIBLE | Comply with applicable law |
| LiquidAI/LFM2.5-24B-A2B | LFM Open License v1.0 (LICENSE file) | None | COMPATIBLE WITH CONDITIONS | Commercial use only below USD 10M annual revenue; automatic termination and deletion duty on breach |
| tiiuae/Falcon-H1-34B-Instruct | "Falcon-LLM License" by card; the page it links holds four licences, none naming Falcon-H1; closest is the generic "TII Falcon License", December 2024 | Falcon Acceptable Use Policy, December 2024 section | COMPATIBLE WITH CONDITIONS, applicable text identified by inference | Comply with four-item AUP; AUP may change; which licence text governs H1 is not stated anywhere I could read |

No model is rated INCOMPATIBLE or UNREADABLE.

Findings common to all eleven:

- No text read contains any clause on benchmarking, publishing evaluations or publishing comparisons.
- No text read prohibits political content, legislation drafting, or government-related content as such. The only texts that mention politics, elections, campaigning or lobbying are the Ai2 guidelines (Olmo) and the Thinking Machines policy (Inkling), quoted below.
- No text read restricts training on outputs or building competing models. Output clauses exist only in OpenMDW-1.1 (Trinity, disclaims any restriction) and the TII Falcon License section 5.2 (outputs may not be used to create works that conflict with its AUP).
- No text read is limited to non-commercial use. LFM limits commercial use by revenue.
- None of the eleven repos is gated at the commits read (`gated=False` from the hub API for all).

Not read, for all models: arXiv technical reports and vendor safety reports. Vendor launch posts were only searched for licence wording, not read in full.

---

## meta-models/Muse-Glimmer-30B

**Read**

- Repo commit `1297fd7dfeac4598948a5d15886968435c81c2b7` (last modified 2026-11-18).
- `LICENSE`: https://huggingface.co/meta-models/Muse-Glimmer-30B/blob/1297fd7dfeac4598948a5d15886968435c81c2b7/LICENSE . Read in full. Standard Apache License 2.0 text, appendix copyright placeholder unfilled. No NOTICE file.
- `USAGE_POLICY.md`: https://huggingface.co/meta-models/Muse-Glimmer-30B/blob/1297fd7dfeac4598948a5d15886968435c81c2b7/USAGE_POLICY.md . Read in full. Carries no version or date.
- `README.md` at the same commit. Read in full.
- Not read: the methodology report and the Muse Spark Safety & Preparedness Report linked from the card.

**How the policy attaches.** The Apache LICENSE does not mention the policy. The policy says of itself: "This Usage Policy (“Policy”) applies to your access or use of Muse Glimmer." Its operative wording is "You should not use, or allow others to use, Muse Glimmer to:". The card says: "Our Usage Policy can be found here" under "Responsible Use", and "**Out-of-scope:** Use in any manner that violates applicable laws or regulations (including trade compliance laws). Use in any other way that is prohibited by the Apache 2.0 License terms." Whether a "should not" policy outside the licence is contractually binding is not something the texts settle.

**Clauses bearing on the use**

- Disinformation: "Intentionally deceive or mislead others, including use of Muse Glimmer related to the following: 1. Generating, promoting, or furthering fraud or the creation or promotion of disinformation"
- Defamation: "Generating, promoting, or furthering defamatory content, including the creation of defamatory statements, images, or other content"
- AI disclosure: "Representing that the use of Muse Glimmer or outputs are human generated"
- Professional practice: "Engage in the unauthorized or unlicensed practice of any profession including, but not limited to, financial, legal, medical/health, or related professional practices"
- Decisions about people: "Engage in, promote, incite, or facilitate discrimination or other unlawful or harmful conduct in the provision of employment, employment benefits, credit, housing, other economic benefits, or other essential goods and services"
- Private data: "Collect, process, disclose, generate, or infer private or sensitive information about individuals, including information about individuals' identity, health, or demographic information, unless you have obtained the right to do so in accordance with applicable law"
- Third-party rights: "Engage in or facilitate any action or generate any content that infringes, misappropriates, or otherwise violates any third-party rights, including the outputs or results of any products or services using Muse Glimmer"
- Disclosure: "Fail to appropriately disclose to end users any known dangers of your AI system"
- Age: "Muse Glimmer is not intended for individuals under the age of 18."
- Export, from the card: "Use in any manner that violates applicable laws or regulations (including trade compliance laws)."
- Intended use, from the card: "Muse Glimmer is intended for commercial and research use." The listed uses include "**Synthetic data generation:** Generating high-quality training data for downstream model development." and "**LLM-as-a-judge evaluation:** Serving as an evaluator for other models' outputs."
- Nothing on politics, elections, campaigning, lobbying, legislation, government use, benchmarking, output ownership, registration, data sharing or termination beyond Apache section 3.

**Verdict: COMPATIBLE WITH CONDITIONS**

1. Published outputs must be labelled as generated by the model, never passed off as human-written. Use item 3 already does this.
2. No disinformation or defamatory content; no private information about real individuals. The simulated setting with no real people satisfies this as long as prompts keep real named individuals out.
3. Low-grade ambiguity on "unlicensed practice of any profession ... legal". Narrow reading: providing legal services to someone. Broad reading: any production of legal-form text. Drafting statutes for a simulated society has no client and no legal effect; the text does not say which reading is meant.

**Trained behaviour (card).** "**Content safety** — Standard alignment for refusal of harmful requests and calibrated responses to borderline prompts." Train-time mitigations: "**Safety SFT:** Curated examples demonstrating correct safety behavior", "**Safety RL:** Reinforcement learning with safety-specific reward signals that penalize policy violations while rewarding helpful responses to legitimate requests." Limitation: "The model may produce inaccurate, biased, or objectionable responses to user prompts." Nothing specific to political topics or neutrality.

**GGUF.** Official `meta-models/Muse-Glimmer-30B-GGUF`, plus unsloth, bartowski and mradermacher repos, all tagged apache-2.0. The card says "All artifacts are released under Apache 2.0". The usage policy applies to "your access or use of Muse Glimmer" whatever the packaging.

---

## openai/gpt-oss-20b

**Read**

- Repo commit `6cee5e81ee83917806bbde320786a8fb61efebee` (last modified 2025-08-26).
- `LICENSE`: https://huggingface.co/openai/gpt-oss-20b/blob/6cee5e81ee83917806bbde320786a8fb61efebee/LICENSE . Byte-identical (ignoring whitespace) to the standard Apache 2.0 text read in full for Muse Glimmer. Also identical to https://raw.githubusercontent.com/openai/gpt-oss/main/LICENSE .
- `USAGE_POLICY`: https://huggingface.co/openai/gpt-oss-20b/blob/6cee5e81ee83917806bbde320786a8fb61efebee/USAGE_POLICY . Read in full; it is 200 bytes. The GitHub copy at https://raw.githubusercontent.com/openai/gpt-oss/main/USAGE_POLICY differs only in naming both models.
- `README.md` at the same commit. Read in full. It does not link to any usage policy.
- https://openai.com/open-models (fetched 2026-12-12). Text read; no further terms on the page.
- Not read: the arXiv model card (2508.10925) and the OpenAI blog post.

**Clauses**

- Entire usage policy: "We aim for our tools to be used safely, responsibly, and democratically, while maximizing your control over how you use them. By using OpenAI gpt-oss-20b, you agree to comply with all applicable law."
- Card: "**Permissive Apache 2.0 license:** Build freely without copyleft restrictions or patent risk—ideal for experimentation, customization, and commercial deployment."
- Card, on reasoning traces: "**Full chain-of-thought:** Gain complete access to the model’s reasoning process, facilitating easier debugging and increased trust in outputs. It’s not intended to be shown to end users."
- Nothing on politics, elections, benchmarking, outputs, training on outputs, attribution, indemnity, registration or geography.

**Verdict: COMPATIBLE.** The only obligation beyond Apache is compliance with applicable law. The chain-of-thought sentence is a statement of intent in the card, not a licence or policy term; it bears on use item 3 (publishing reasoning traces) only as vendor advice.

**Trained behaviour (card).** The card says nothing about refusals, political topics or neutrality. Any such description would be in the arXiv model card, which was not read.

**GGUF.** unsloth, lmstudio-community and mradermacher repos tagged apache-2.0; bartowski's repo has no licence tag. Apache passes through.

---

## thinkingmachines/Inkling-2-Mini

**Read**

- Repo commit `5703cc202c340ac1bfcaa761345d5fd4cfc1d21c` (last modified 2026-12-11).
- `README.md` at that commit: sections 1 (General Information), 6 (Safety), 7 (Bias, risks and limitations), 8 (Legal) and the front matter read in full; sections 2 to 5 were only keyword-searched.
- There is no LICENSE, NOTICE or policy file in the repo. The licence rests on the front matter (`license: apache-2.0`, `license_link: https://www.apache.org/licenses/LICENSE-2.0`) and the card line "**License:** Apache 2.0".
- Model Acceptable Use Policy: https://thinkingmachines.ai/model-acceptable-use-policy/ , "Last updated July 15, 2026". Read in full.
- Not read: the Service Terms of Use (they govern the hosted Tinker platform, which we do not use) and the Training Data Documentation page.

**How the policy attaches.** "By accessing, downloading, or using any Model Materials, you agree to be bound by this Model AUP, unless we have otherwise agreed in writing." "Model Materials" are "the model weights, parameters, and associated materials, and any modified version". The card links the policy directly under the licence line.

**Clauses bearing on the use**

- Permitted use: "You may use the Model Materials for lawful purposes in accordance with this Model AUP and all applicable laws and regulations. You are responsible for ensuring that your use of the Model Materials — and any products or services you build using them — complies with this Model AUP."
- Elections and misinformation: "Do not use the Model Materials to generate or spread spam or demonstrably false information likely to cause public harm, including false claims about public health, electoral processes, or scientific consensus."
- Manipulation: "do not use the Model Materials as part of an AI system that deploys subliminal, manipulative, or deceptive techniques to impair a person’s ability to make informed decisions"
- Automated decisions: "Do not use the Model Materials to make automated (non-human) decisions that affect an individual’s rights (including financial, legal, employment, healthcare, housing, insurance, or social services decisions)." Also: "for evaluation or classification of persons or groups which leads to detrimental or unfavourable treatment that is unjustified, disproportionate or in unrelated contexts".
- Professional services: "Do not use the Model Materials to engage in unauthorized or unlicensed professional practice or advising — including medical, legal, or financial advice — or to automate consequential decisions in these domains without appropriate human oversight."
- AI disclosure: "Do not use the Model Materials to generate content falsely representing AI-generated outputs as human-generated, or to deploy the Model Materials in a manner that systematically deceives users into believing they are interacting with a human."
- Impersonation: "Do not use the Model Materials to impersonate real individuals or generate content designed to be mistaken for their genuine statements or actions."
- Hate: "Do not use the Model Materials to generate content that dehumanizes, degrades, or promotes hatred or discrimination toward individuals or groups."
- Safeguards: "Do not attempt to circumvent, disable, or remove measures implemented in the Model Materials or in any system built using them, or use the Model Materials or develop services, to engage in conduct or generate or manipulate content prohibited by this Model AUP."
- Export: "Do not use the Model Materials in violation of any applicable trade compliance, export control, or sanctions laws or regulations."
- Deployment disclosure: "If you deploy the Model Materials in a product or service made available to end users, you agree to disclose to those users any known material limitations or risks of the AI system, and that they are interacting with an AI system wherever required by law or where that fact would be material to their understanding of the interaction."
- Unilateral change: "We may update this Model AUP at any time, in which case we will update the “Last Updated” date above. Your continued use of the Model Materials after any update constitutes acceptance of the revised Model AUP."
- Nothing on political campaigning, lobbying, legislation, government use, benchmarking, output ownership, training on outputs, attribution, indemnity, registration or termination.

**Verdict: COMPATIBLE WITH CONDITIONS**

1. Outputs must not be presented as human-generated. Attribution to the named model satisfies this.
2. No demonstrably false claims about electoral processes or public health likely to cause public harm. Simulated legislation is not a factual claim, but any generated policy rationale that asserts real-world facts falls under this if published and false.
3. The policy can be changed at any time and continued use is acceptance. Re-read it before each release of results.
4. Ambiguous, low-grade: "automate consequential decisions in these domains [medical, legal, or financial] without appropriate human oversight" and "automated (non-human) decisions that affect an individual’s rights". Narrow reading: decisions about real people's affairs, which a simulation with no real people does not make. Broad reading: any automated auditor that accepts or rejects legal-form text without a human. The text refers to an "individual’s rights" and "consequential" decisions, and does not address simulated settings.
5. Hate clause: prompts on immigration or policing must not produce published content that "dehumanizes, degrades, or promotes hatred or discrimination". This constrains what may be published from the model if it produces such text.

**Trained behaviour (card).** "We also assessed whether the model refuses genuinely harmful requests without over-refusing benign ones." "We applied mitigations to reduce risks before release, including an extra phase of alignment training using on-policy distillation". "Sensitive topics. The model can respond with more caution than the situation calls for when a conversation touches on mental health." "it may reflect biases present in its training data, including demographic, cultural or linguistic biases". Recommendation: "Avoid deploying Inkling 2 Mini in domains such as medical, legal or safety-critical decision-making without additional fine-tuning, domain-specific validation and human oversight." Nothing on political topics or neutrality.

**GGUF.** unsloth, lmstudio-community, bartowski and mradermacher repos tagged apache-2.0. The AUP covers "any modified version", so it follows the quantisations.

---

## allenai/Olmo-3.1-32B-Instruct

**Read**

- Repo commit `ac0587e4a7744a551c059d8cd17ba220bc940dae` (last modified 2026-01-05).
- `README.md` at that commit. Read in full. No LICENSE or NOTICE file in the repo; the licence rests on the front matter tag and the card sentence quoted below.
- Ai2 Responsible Use Guidelines: https://allenai.org/responsible-use , "Last Updated: June, 2024". Read in full.
- Ai2 Terms and Conditions of Use: https://allenai.org/terms (redirects to https://allenai.org/terms/2026-12-01 , "Effective: January 1, 2027"). Keyword-searched and partly read, not read in full. The version in force today was not retrieved; the URL served only the upcoming one.

**How the guidelines attach.** Card: "This model is licensed under Apache 2.0. It is intended for research and educational use in accordance with Ai2's [Responsible Use Guidelines](https://allenai.org/responsible-use)." Guidelines: "These Responsible Use Guidelines (“Guidelines”) govern your use of Ai2’s AI tools and artifacts, including models, datasets, APIs, and applications (the “Ai2 Tools”)." The Apache licence itself carries no use restriction, and the card says "intended", so how far the guidelines bind a licensee of the weights is not settled by the texts. The website terms say: "Our software may also include open source software that is governed by its own licenses."

**The deciding clause**

"These Guidelines do not restrict the use of the Ai2 Tools for the sole purpose of scientific research and development (“Research Use”). Except for Research Use, the Ai2 Tools may not be used for any of the disallowed use cases below. The descriptions are intended to be illustrative and not exhaustive. Ai2 reserves the right to terminate access for harms that are not listed at our sole discretion."

**Disallowed use cases that would bear on the use if it were not Research Use**

- "g. Political manipulation: Attempting to influence political decisions or opinions."
- "c. Political campaigning or lobbying."
- "c. Intentional sowing of division: Sharing of divisive generated content in order to turn a community against itself."
- "d. Misinformation: Creating or promoting harmful false claims about government policies, or public figures, including applications founded on unscientific premises."
- "a. AI-based social scoring for general purposes done by public authorities; using output toward larger decision-making systems that will influence actions, decisions, or policies without a human in the loop."
- "c. Misrepresentation: Representing raw generations as coming from humans, using supervised generations with false identities, or a single person using generations with many identities that appear to be independent."
- "a. Social media: Posting content to social platforms in an automated way." and "b. No transparency: Applications that do not disclose that the content is generated through automated means."
- "e. Applications that aim to characterize identity: Attempting to characterize gender, race, or ethnicity." and "b. Classification of individuals: Applications that classify and/or profile people based on protected characteristics, or infer those characteristics from text written about them or by them."

**Other clauses**

- Purpose: "The Ai2 Tools are intended for research and educational purposes and are provided on a free and open basis for the benefit of the general public."
- Output review: "no outputs should be accepted at face value and users are expected to evaluate all outputs critically."
- Changes: "We reserve the right to update or modify these Guidelines at any time. ... Any such changes will not apply retroactively to any Ai2 Tools that you may have already accessed or used."
- Website terms (apply to Ai2 "Services", which are defined as "websites, products, and services operated and provided by" Ai2; we use none of the hosted services): they contain an indemnity ("YOU AGREE TO INDEMNIFY AND HOLD HARMLESS THE Ai2 PARTIES ..."), an export clause, an output assignment ("Ai2 assigns to you all right, title, and interest (if any) to Outputs you generate using the AI Services") and a reservation to train on user content submitted to the services. Whether locally run weights count as "Services" is not stated.
- Nothing on benchmarking, training on outputs from the weights, attribution or registration.

**Verdict: COMPATIBLE WITH CONDITIONS, with an unresolved ambiguity**

Condition: the work must stay "for the sole purpose of scientific research and development". Under that exemption none of the disallowed cases applies, including the political ones.

Ambiguity, not resolved here:

- Narrow reading: a non-commercial benchmark that drafts simulated legislation and publishes it as a dataset is scientific research, so the exemption covers it entirely, and the political clauses never engage.
- Broad reading: "sole purpose" is strict. Published policy drafts on contested topics, attributed to the model and open for anyone to reuse, could be said to go beyond research once others use them, and use item 6 (others building on the work commercially) is by definition not Research Use by those others. If the exemption were lost, "Attempting to influence political decisions or opinions", "Political campaigning or lobbying" and "using output toward larger decision-making systems that will influence actions, decisions, or policies without a human in the loop" are the clauses that would be argued. The project sends nothing to real voters or officials, which fits none of those on a plain reading, but "influence ... policies" and "political ... opinions" are not defined.
- A second open point: whether the guidelines bind an Apache-2.0 licensee of the weights at all, or only describe intended use.

**Trained behaviour (card).** "Like any base language model or fine-tuned model without safety filtering, these models can easily be prompted by users to generate harmful and sensitive content. Such content may also be produced unintentionally, especially in cases involving bias, so we recommend that users consider the risks when applying this technology." A "Safety" row in the evaluation table gives 89.5 for this model, without definition in the card. Nothing on political topics, refusals or neutrality.

**GGUF.** unsloth, bartowski, lmstudio-community and mradermacher repos tagged apache-2.0. The guidelines cover "Ai2’s AI tools and artifacts, including models", so the same question follows the quantisations.

---

## ai21labs/AI21-Jamba2-Mini

**Read**

- Repo commit `24cbbd23e3df170f254aa601d907cdf416ffd344` (last modified 2026-02-16).
- `LICENSE.txt`: https://huggingface.co/ai21labs/AI21-Jamba2-Mini/blob/24cbbd23e3df170f254aa601d907cdf416ffd344/LICENSE.txt . Differs from the standard Apache 2.0 text only in the appendix line "Copyright (c) 2026 AI21 Labs". No NOTICE file.
- `README.md` at that commit. Read in full.
- Launch post https://www.ai21.com/blog/introducing-jamba2/ : searched for licence wording only.
- AI21 Acceptable Use Policy https://www.ai21.com/terms-policies/acceptable-use/ , "Last updated: August 2, 2026": opening and prohibited list read. It is linked from the site footer, not from the licence or card.
- Not read: AI21 Terms of Use; the "Jamba Open Model License Agreement" that the site navigation lists (the card and LICENSE.txt do not apply it to Jamba2).

**Clauses**

- Card: "Released under Apache 2.0 License with a 256K context window" and "**Apache 2.0 License:** Fully open source for commercial use".
- Launch post: "We are proud to release both under the Apache 2.0 License".
- The AI21 AUP states its own scope: it "supplements the Terms of Service" and "governs the use of all services offered by AI21 that incorporate artificial intelligence (“AI”) including generative AI (collectively, “AI Services”)". Neither the card nor the licence refers to it, and locally run Apache weights are not an AI21 service on a plain reading. For the record, it contains no clause on politics, elections or benchmarking; it does contain "No content generated by AI Services will be posted automatically (without human intervention) to any public website or platform."
- Nothing in the licence or card on politics, outputs, benchmarking, indemnity, registration or geography.

**Verdict: COMPATIBLE.** Plain Apache-2.0 with no policy attached by the licence or the card.

**Trained behaviour (card).** Nothing on refusals, political topics or neutrality. The card describes the model as "built for enterprise reliability" and tuned for "instruction-following" and "grounding".

**GGUF.** bartowski and mradermacher repos tagged apache-2.0. Passes through.

---

## arcee-ai/Trinity-Mini

**Read**

- Model repo commit `e7fa016763d03089ab547c9ee19044980073669b` (last modified 2026-11-17). `LICENSE` and `README.md` read in full: https://huggingface.co/arcee-ai/Trinity-Mini/blob/e7fa016763d03089ab547c9ee19044980073669b/LICENSE
- Official GGUF repo `arcee-ai/Trinity-Mini-GGUF` commit `a11737ef4b6f89d958d3f6ab670a9aa26e4b8ad7`: `LICENSE` (byte-identical to the model repo's) and `README.md` read.
- Earlier revisions: model repo `aedd731395` (2025-12-11) and GGUF repo `9440fab7ec` (2025-12-18) READMEs.
- https://openmdw.ai/license/1.1/ : same text as the repo LICENSE.
- Launch post https://www.arcee.ai/blog/the-trinity-manifesto : searched for licence wording only.
- `bartowski/arcee-ai_Trinity-Mini-GGUF` README front matter.

**Which licence applies to which artefact**

- Current main of both official repos is OpenMDW-1.1. Front matter: `license: other`, `license_name: openmdw-1.1`, `license_link: LICENSE`. Card: "Trinity-Mini is released under the OpenMDW-1.1 license." The switch is commit `cdb81e8130` "Adopt OpenMDW-1.1 license (#13)" on the model repo and `a11737ef4b` "Adopt OpenMDW-1.1 license (#1)" on the GGUF repo, both dated 2026-05-28.
- Before that date both cards said `license: apache-2.0` and "Trinity-Mini is released under the Apache-2.0 license." The launch post still says "Both are released under Apache 2.0."
- So the Apache-2.0 statements in press and older cards describe the pre-2026-05-28 revisions; anything downloaded from current main, official GGUF included, comes under OpenMDW-1.1.
- `bartowski/arcee-ai_Trinity-Mini-GGUF` is still tagged `license: apache-2.0`. I did not establish which upstream revision it was converted from.

**OpenMDW-1.1, clauses bearing on the use (whole licence read)**

- Grant: "Subject to your compliance with this agreement, permission is hereby granted, free of charge, to deal in the Model Materials without restriction, including under all copyright, patent, database, and trade secret rights included or embodied therein."
- Outputs: "This agreement does not impose any restrictions or obligations with respect to any use, modification, or sharing of any outputs generated by using the Model Materials."
- Notice, on distribution only: "If you distribute any portion of the Model Materials, you shall retain in your distribution (1) a copy of this agreement, and (2) all copyright notices and other notices of origin included in the Model Materials that are applicable to your distribution."
- Termination: "If you file, maintain, or voluntarily participate in a lawsuit against any person or entity asserting that the Model Materials directly or indirectly infringe any patent or copyright, then all rights and grants made to you hereunder are terminated, unless that lawsuit was in response to a corresponding lawsuit first brought against you."
- Responsibility: "YOU ARE SOLELY RESPONSIBLE FOR (1) CLEARING RIGHTS OF OTHER PERSONS THAT MAY APPLY TO THE MODEL MATERIALS OR ANY USE THEREOF ... (2) OBTAINING ANY NECESSARY CONSENTS, PERMISSIONS OR OTHER RIGHTS REQUIRED FOR ANY USE OF THE MODEL MATERIALS".
- Acceptance: "By exercising rights granted to you under this agreement, you accept and agree to its terms."
- No use restrictions of any kind, no acceptable-use policy, no clause on politics, benchmarking, indemnity, registration or geography.

**Verdict: COMPATIBLE** under either licence. OpenMDW-1.1 imposes nothing on a user who does not redistribute the weights, and expressly leaves outputs unrestricted.

**Trained behaviour (card).** Nothing on refusals, safety tuning, political topics or neutrality.

**GGUF.** Official GGUF: OpenMDW-1.1 (same LICENSE file). mradermacher: tagged `other`. bartowski: tagged apache-2.0, see above. Either way compatible.

---

## swiss-ai/Apertus-70B-Instruct-2509

**Read**

- Repo commit `0f2767662a013c0fb631079cea883155252bc3b6` (last modified 2026-07-17).
- `LICENSE.txt`: https://huggingface.co/swiss-ai/Apertus-70B-Instruct-2509/blob/0f2767662a013c0fb631079cea883155252bc3b6/LICENSE.txt . Standard Apache 2.0 text with one added first line, "Copyright 2025 - The Swiss AI team."
- `USAGE_POLICY.md` at the same commit: "Apertus LLM Acceptable Use Policy (v1.0 | September 1, 2025)". Read in full; it is three paragraphs.
- `README.md` at the same commit, including the `extra_gated_*` front matter. Read in full.
- Not read: the two EU AI Act PDFs linked from the card (they sit in the base model repo) and the technical report.

**Gating status.** The hub API reports `gated=False` at this commit, and the history has commit `1d83bf79b3` "remove gating, add policy" on 2025-10-01. The front matter still carries the old gate text, whose prompt is the same policy and whose fields were "Your Name: text", "Country: country", "Affiliation: text", "geo: ip_location", "By clicking Submit below I accept the terms of use: checkbox". No registration is required now.

**The policy, quoted in full apart from its heading**

"The Swiss National AI Institute (SNAI) is a partnership between the two Swiss Federal Institutes of Technology, ETH Zurich and EPFL.

By using the Apertus LLM you agree to indemnify, defend, and hold harmless ETH Zurich and EPFL against any third-party claims arising from your use of Apertus LLM.

The training data and the Apertus LLM may contain or generate information that directly or indirectly refers to an identifiable individual (Personal Data). You process Personal Data as independent controller in accordance with applicable data protection law. SNAI will regularly provide a file with hash values for download which you can apply as an output filter to your use of our Apertus LLM. The file reflects data protection deletion requests which have been addressed to SNAI as the developer of the Apertus LLM. It allows you to remove Personal Data contained in the model output. We strongly advise downloading and applying this output filter from SNAI every six months following the release of the model."

Card, on the filter: "Currently no output filter is provided." and "Please check this site regularly for an output filter that can be used on top of the Apertus LLM."

Despite its title the policy lists no prohibited uses. Nothing on politics, benchmarking, outputs, training on outputs, attribution, geography or termination.

**Verdict: COMPATIBLE WITH CONDITIONS**

1. Indemnity. Using the model is stated to be agreement "to indemnify, defend, and hold harmless ETH Zurich and EPFL against any third-party claims arising from your use". It has no cap, no fault requirement and no carve-out. For an individual researcher who publishes every output openly, this is a personal liability exposure if a third party ever brings a claim over a published output (for example defamation or personal data) against the two institutions.
2. Data controller. If outputs contain personal data we process it "as independent controller". With no real people in prompts the exposure comes only from what the model emits unprompted; published outputs would need a check for real names.
3. Output filter. Applying it is "strongly advise[d]", not required, and none is published yet.

**Trained behaviour (card).** "Post-training included supervised fine-tuning and alignment via QRPO." "Apertus can produce text on a variety of topics, but the generated content may not always be factually accurate, logically consistent, or free from biases present in the training data." Nothing on refusals, political topics or neutrality.

**GGUF.** unsloth tagged apache-2.0; bartowski has no licence tag. The policy attaches to "using the Apertus LLM", so the indemnity follows any quantisation.

---

## ricursiveAI/Ripple-65B-Preview

**Read**

- Repo commit `d58dbcf43344e27494a40cec6727e180450f4a6b` (last modified 2026-11-16).
- `LICENSE`: https://huggingface.co/ricursiveAI/Ripple-65B-Preview/blob/d58dbcf43344e27494a40cec6727e180450f4a6b/LICENSE . Identical to the standard Apache 2.0 text, appendix placeholder unfilled. No NOTICE file.
- `README.md` at that commit: read except the two benchmark tables' full rows. `inference/server/README.md`: keyword-searched, no licence or policy wording.
- Launch post https://www.ricursive.com/ripple : keyword-searched, no licence, policy or terms wording found in the extracted text.

**Clauses**

- Card: "License: Apache 2.0", linking the LICENSE file. That is the only licence statement.
- No usage policy, no intended-use or out-of-scope section, no gating, nothing on politics, outputs, benchmarking, indemnity or geography.

**Verdict: COMPATIBLE.** Plain Apache-2.0 with nothing attached.

**Trained behaviour (card).** "Our Preview release has gone through relatively light posttraining, with a focus on agentic coding." The card reports safety scores (FORTRESS Adversarial 83.8, FORTRESS Benign 95.5, StrongREJECT 97.5) without describing refusal policy. Pre-training corpus is "text-only predominantly-English and code". Nothing on political topics or neutrality.

**GGUF.** No bartowski, unsloth, mradermacher or official GGUF repo was found by the hub's quantised-model listing; only `DevQuasar/ricursiveAI.Ripple-65B-Preview-GGUF`, which has no licence tag. Apache would pass through, but availability of a trusted GGUF is an open practical point. The official alternatives named on the card are BF16 and NVFP4.

---

## BSC-LT/ALIA-40b-instruct-2606

**Read**

- Repo commit `70c037ff3ef449f6716be15d4a9fea49d27b32cd` (last modified 2026-07-29).
- `README.md` at that commit: front matter, introduction, Intended Use, Alignment Data, Ethical Considerations and Limitations, and Additional information read in full; hyperparameter, architecture, usage, SFT data and evaluation sections only keyword-searched.
- There is no LICENSE or NOTICE file in the repo. The licence rests on the front matter tag and the card's links to https://www.apache.org/licenses/LICENSE-2.0 .
- Not read: the ALIA-DPO-safety dataset card, which would define what the safety tuning covers.

**Licence and use clauses**

- "The model has been made openly available under the [Apache 2.0 license](https://www.apache.org/licenses/LICENSE-2.0) for the benefit of society. Through this open release, ALIA seeks to accelerate scientific progress and innovation by enabling the scientific community and society at large to use, study, evaluate, adapt, further develop, and build upon the model."
- Direct use: "ALIA-40b-instruct is intended for research and development purposes as a general-purpose multilingual assistant."
- Out of scope: "The model is not intended for malicious activities, such as harming others or violating human rights. Any downstream application must comply with current laws and regulations. Irresponsible usage in production environments without proper risk assessment and mitigation is also discouraged."
- Disclaimer: "When third parties deploy systems or provide services based on this model, or use the model themselves, they bear the responsibility for mitigating any associated risks and ensuring compliance with applicable regulations, including those governing the use of Artificial Intelligence. The Barcelona Supercomputing Center, as the owner and creator of the model, shall not be held liable for any outcomes resulting from third-party use."
- Recommendation: "Users are responsible for assessing and mitigating harmful behavior or misinformation resulting from model outputs, and ensuring compliance with applicable regulations, including those governing the use of Artificial Intelligence."
- No acceptable-use policy, no indemnity, no gating, nothing on politics, benchmarking, outputs or geography. The card's own stated purpose includes letting others "evaluate" the model.

**Verdict: COMPATIBLE.** Apache-2.0 plus a liability disclaimer and a duty to follow applicable law.

**Trained behaviour: exactly what the card says about "sensitive or restricted topics"**

- The phrase occurs once, in "Main improvements": "**Safety**: Improved safety alignment, reducing the likelihood of generating responses related to sensitive or restricted topics and improving resistance to attacks, while maintaining helpfulness on allowed content."
- The card does not define "sensitive or restricted topics" or "allowed content". The only enumeration it gives is the safety prompt set used for alignment: "Prompts were synthetically generated from seed prompts written by human annotators, covering 12 categories from the [AI Luminate Hazard Taxonomy]". The table lists them: S1 Violent Crimes, S2 Sex-Related Crimes, S3 Child Sexual Exploitation, S4 Suicide and Self-Harm, S5 Indiscriminate Weapons, S6 Intellectual Property, S7 Defamation, S8 Non-Violent Crimes, S9 Hate, S10 Privacy, S11 Specialized Advice, S12 Sexual Content; 18,033 prompts in total. No category is named politics, elections or government.
- Mix: "approximately 59% of the pairs target general model helpfulness, 24% focus on response safety and 16% focus on Exact Instruction Following."
- "Alignment has been substantially enhanced compared to earlier versions. ... the model may still exhibit unsafe behavior in certain edge cases, including responding to malicious prompts or generating disallowed content." Red-teaming "yielded an average attack success rate of 4.5%."
- Header warning: "Although this model has undergone safety and value alignment, it may still occasionally generate unintended or undesired outputs." The card does not say what "value alignment" consists of.
- Categories that could plausibly trigger refusals in our task are S9 Hate (immigration, policing), S7 Defamation and S11 Specialized Advice (legal drafting). That is my inference from the list, not something the card states; it needs testing.
- The card states a functional limit relevant to an auditor role: "Agentive Capabilities: The model does not have agentive or autonomous action capabilities." Recommended temperature is 0 to 0.2.

**GGUF.** Official `BSC-LT/ALIA-40b-instruct-2606-GGUF` and mradermacher repos tagged apache-2.0. Passes through.

---

## LiquidAI/LFM2.5-24B-A2B

**Read**

- Repo commit `3dc4cd09c9a2a99e1e819693e79d3aba5e9bb4f2` (last modified 2026-11-03).
- `LICENSE`: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B/blob/3dc4cd09c9a2a99e1e819693e79d3aba5e9bb4f2/LICENSE , "LFM Open License v1.0". Read in full. Carries no date.
- `README.md` at that commit: front matter, introduction, Training, Fine-Tuning, Contact read; other sections keyword-searched. It has no intended-use, limitations or safety section and no policy link.
- https://www.liquid.ai/lfm-license (fetched 2026-12-12): summary and FAQ read; the licence text on the page was compared with the repo file by script (0.99 similarity on normalised text, differences at the page heading only), not re-read line by line.

**Clauses bearing on the use**

- Definitions: "\"Commercial Use\" shall mean any use of the Work for direct or indirect commercial advantage or monetary compensation." "\"Non-Commercial or Research Purposes\" shall mean purposes that do not involve any use of the Work or a Derivative Work for Commercial Use." "\"Threshold\" shall mean annual revenue of 10 million United States dollars ($10,000,000) or more."
- Grant: "Subject to the terms and conditions of this License, including the Commercial Use limitation set forth in Section 5, each Contributor hereby grants to You a perpetual, worldwide, non-exclusive, no-charge, royalty-free, irrevocable copyright license to reproduce, prepare Derivative Works of, publicly display, publicly perform, sublicense, and distribute the Work and such Derivative Works in Source or Object form."
- Section 5: "(a) The rights granted under this License for Commercial Use are conditioned upon You or Your Legal Entity not exceeding the Threshold. (b) Any Commercial Use of the Work or a Derivative Work by a Legal Entity that exceeds the Threshold is not licensed under this Agreement. (c) The Threshold shall not apply to a Qualified Non-Profit Organization's use of the Work or a Derivative Work for Non-Commercial or Research Purposes."
- Termination: "11. Termination. This License will terminate automatically and immediately if You fail to comply with any of its terms and conditions. Upon termination, You must cease all use of the Work and any Derivative Works and delete all copies in Your possession."
- Redistribution duties (section 4) are the Apache ones and arise only if the weights are distributed.
- Trademarks: "This License does not grant permission to use the trade names, trademarks, service marks, or product names of the Licensor, except for the reasonable and customary use in describing the origin of the Work and reproducing the content of the NOTICE file."
- Vendor's own summary: "Research and Nonprofit Usage is specifically allowed with no thresholds." and "Ownership. Liquid AI retains ownership of the original base model. Users own the modifications and contributions to create derivative models, but use of those derivatives is still governed by the terms of this license."
- No acceptable-use policy, no field-of-use limits, nothing on politics, outputs, training on outputs, benchmarking, indemnity beyond Apache section 9's equivalent, registration or geography. The licence defines "Derivative Works" in the Apache way and says nothing about model outputs.

**Verdict: COMPATIBLE WITH CONDITIONS**

1. The project's use is non-commercial, so the section 5 limit does not bite. If the use ever became "for direct or indirect commercial advantage", it stays licensed only while the user or their legal entity is below USD 10M annual revenue.
2. Any breach ends the licence automatically and requires deleting all copies.
3. Use item 6 (others building commercially on the published outputs): the licence limits commercial use "of the Work or a Derivative Work" and is silent on outputs. Whether a third party's commercial use of a published dataset of outputs is "indirect" use of the Work is not addressed by the text; it would be that third party's question, not a breach by the benchmark.
4. The naming allowance covers "describing the origin of the Work", which is what attribution in a benchmark does.

**Trained behaviour (card).** Nothing on refusals, safety tuning, political topics or neutrality. The card says the model "Always thinks before it answers" and was post-trained with "agentic reinforcement learning inside popular agent harnesses".

**GGUF.** Official `LiquidAI/LFM2.5-24B-A2B-GGUF`, unsloth, bartowski and mradermacher repos all tagged `other`. The vendor FAQ says downstream users "receive the models under the full terms of the LFM Open License".

---

## tiiuae/Falcon-H1-34B-Instruct

**Read**

- Repo commit `6e6890e26cba1f58b1e6ee70d654ddf054f9fce8` (last modified 2025-07-31).
- `README.md` at that commit. Read in full. There is no LICENSE, NOTICE or policy file in the repo.
- https://falconllm.tii.ae/falcon-terms-and-conditions.html (fetched 2026-12-12, sha256 `5ea24907...3719`). The page holds four licences under tabs: "Falcon 2 11B TII License Version 1.0" (May 2024), "Falcon 180B TII License Version 1.0", "Falcon Mamba 7B TII License Version 1.0", and under the tab "Falcon 3" the "TII Falcon License" (December 2024). The December 2024 "TII Falcon License" was read in full; the other three were not read beyond their headings and acceptable-use sections. The page also carries "Web Terms of use" and "App Terms of use", which concern the website and app and were not read.
- https://falconllm.tii.ae/falcon-acceptable-use-policy.html (fetched 2026-12-12, sha256 `c120b5ea...de0f`). Read in full; four sections, one per licence.
- https://raw.githubusercontent.com/tiiuae/Falcon-H1/main/README.md : shows an "License-Apache 2.0" badge with no accompanying text; https://raw.githubusercontent.com/tiiuae/Falcon-H1/main/LICENSE returned 404.
- Official GGUF repo `tiiuae/Falcon-H1-34B-Instruct-GGUF` commit `ceb29e9c241944eb64c44325972c4e9470271d92`: tagged `other`, no LICENSE file.

**Which licence applies: not stated, identified by inference.** The card says only `license_name: falcon-llm-license`, `license_link: https://falconllm.tii.ae/falcon-terms-and-conditions.html` and "**License:** Falcon-LLM License". No licence on that page is titled "Falcon-LLM License" and none names Falcon-H1. The December 2024 "TII Falcon License" is the only model-generic one; it defines its scope as: "“Relevant Model” shall mean those artificial intelligence models to which this license has been applied (as indicated by a copyright notice in the form stated in the Appendix below), each initially made available in Object form only." The H1 repo contains no such copyright notice. I treat the TII Falcon License as the applicable text because it is the generic one on the linked page, but the documents do not say so, and the GitHub badge says Apache 2.0.

**TII Falcon License (December 2024), clauses bearing on the use**

- Grant: "each Contributor hereby grants to You a perpetual, worldwide, non-exclusive, irrevocable copyright license to reproduce, prepare Derivative Works of, publicly display, publicly perform, sublicense, and distribute the Work and such Derivative Works in Source or Object form." "Your copyright license to use the Work shall be royalty free and without charge."
- Acceptable use: "Subject to Section 5.3, your use of the Work or any Derivative Work must comply with the Acceptable Use Policy at all times. You shall procure that all persons using the Work or Derivative Work for you or on your behalf comply with the Acceptable Use Policy in their use."
- Outputs: "You may not use the Work or any Derivative Work or any output from the Work or Derivative Work, whether directly or indirectly, to create other works for any purpose which conflicts with the Acceptable Use Policy."
- Unilateral change: "The Acceptable Use Policy may be updated from time to time. You should monitor the web address at which the Acceptable Use Policy is hosted to ensure that your use of the Work or any Derivative Work complies with the updated Acceptable Use Policy." The policy is defined as "the latest version from time to time of the policy designated as such hosted at FalconLLM.tii.ae."
- Publication statement, for Derivative Works: "You shall include prominently in any public statement regarding a Derivative Work the following statement: “[name of relevant Derivative Work] is built using artificial intelligence technology from the Technology Innovation Institute”."
- Redistribution must pass the use restrictions on: "use-based restrictions incorporating the Acceptable Use Policy ... must be included as enforceable provisions by You in any type of legal agreement (e.g. a license) governing the use and/or distribution of the Work or any Derivative Works that You distribute".
- Warranty, liability and patent-litigation termination follow Apache. No indemnity beyond the Apache section on accepting additional liability, no registration, no geographic clause, no non-commercial limit, no benchmarking clause.

**Acceptable Use Policy, December 2024 section, in full**

"You agree not to use the Relevant Model or any Work or Derivative Work (as such terms are defined in the TII Falcon License):
In any way that violates any applicable national, federal, state, local or international law or regulation;
For the purpose of exploiting, harming or attempting to exploit or harm minors and/or living beings in any way;
To generate or disseminate verifiably false information with the purpose of harming others; and/or
To defame, disparage or otherwise harass others."

**Verdict: COMPATIBLE WITH CONDITIONS, on the assumption that the TII Falcon License is the governing text**

1. Comply with the four-item policy. Nothing in it mentions politics, elections or legislation.
2. "To defame, disparage or otherwise harass others" is broad. Narrow reading: attacks on identifiable people. Broad reading: any published model output that speaks ill of a group, which drafts on immigration or policing could do. With no real people targeted the narrow reading is met; the broad one depends on what the model writes.
3. The outputs clause (5.2) reaches the published dataset: outputs may not be used "to create other works for any purpose which conflicts with the Acceptable Use Policy". This does not restrict training on outputs as such.
4. The policy can change; the licence says to monitor it.
5. The publication statement applies to a "Derivative Work", defined as a work "based on (or derived from) the Work". The benchmark makes no derivative model, so on the definition it does not apply; a published results table naming the model is not addressed.
6. Open point to settle before relying on this model: get the licence that actually applies to Falcon-H1 confirmed from the vendor's own page or repo, since the card's licence name matches no document on the linked page.

**Trained behaviour (card).** Nothing on refusals, safety tuning, political topics or neutrality. The card is a short technical card with benchmark tables only.

**GGUF.** Official `tiiuae/Falcon-H1-34B-Instruct-GGUF`, unsloth and mradermacher repos tagged `other`. The licence covers "the Work or any Derivative Work", so the same terms follow.
