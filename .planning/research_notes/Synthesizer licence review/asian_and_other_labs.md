# Synthesizer licence review: Asian and other labs

Read on 2026-12-12 (UTC). Every quote below was copied from a file fetched at the stated commit. Hub licence tags were recorded but not relied on. Local copies of everything read are under `/tmp/claude-1000/s/551374223957/scratchpad/licences/` (scratch, not durable).

Use items referred to as U1 to U6: U1 local non-commercial research, no redistribution or fine-tuning; U2 simulated legislation and auditing on contested political topics; U3 open publication of prompts, outputs and traces under a permissive licence, attributed; U4 published comparative benchmark results including unfavourable ones; U5 no training on outputs (flag clauses anyway); U6 later reuse by others, including commercial.

## Summary

| Model | Licence actually found | Extra policy | Verdict | Conditions in a few words |
|---|---|---|---|---|
| ByteDance-Seed/Seed-OSS-36B-Instruct | Apache-2.0 (full text in repo) | MODEL_CARD.md "Prohibited Uses", which states it does not modify the licence | COMPATIBLE | None binding. Card asks not to pass outputs off as human-written. |
| IFM/K2-Horizon-32B | Apache-2.0 (full text in repo) | None | COMPATIBLE | None |
| LGAI-EXAONE/EXAONE-4.5-33B and EXAONE-4.0.1-32B | EXAONE AI Model License Agreement 1.2 - NC (identical file in both) | Card sentence on "LG AI's ethical principles" | COMPATIBLE WITH CONDITIONS; **ambiguous on U3/U6** | Research only; cite model name and version; licensee may not use Output commercially or for competing models; indemnity; Korean law; unilateral amendment |
| moonshotai/Kimi-Linear-48B-A3B-Instruct | MIT (no licence file in the hub repo; text is in the vendor GitHub repo) | None | COMPATIBLE | None |
| baidu/ERNIE-4.5-21B-A3B-PT | Apache-2.0 (full text in repo) | None | COMPATIBLE | None |
| XingChen-AGI/Xing4.0-29B-A4B | Apache-2.0 (full text in repo) | Disclaimer in the vendor GitHub README (not in the licence, not in the hub repo) | COMPATIBLE on the licence; **disclaimer ambiguous for U2** | "national or social security" wording; see section |
| Nanbeige/Nanbeige4.3-33B | Apache-2.0 by card front matter only; no licence file, no licence prose | None | COMPATIBLE (declaration only) | None |
| sarvamai/sarvam-30b | Apache-2.0 by card front matter and one card sentence; no licence file | None | COMPATIBLE (declaration only) | None |
| jdopensource/JoyAI-LLM-Flash | "Modified MIT License" (file in repo) | None | COMPATIBLE | Branding duty only above 100M MAU or USD 20M monthly revenue; not triggered |
| naver-hyperclovax/HyperCLOVAX-SEED-Think-32B | HyperCLOVA X SEED 32B Think Model License Agreement, with Addendum A Acceptable Use Policy | Addendum A (inside the licence file) | COMPATIBLE WITH CONDITIONS | Never present output as human-written; bias and harm mitigation; indemnity; Korean law; name rule if anyone trains on outputs |
| ai-sage/GigaChat4-37B-A4B-bf16 | "Noncommercial License 1.0", Copyright (c) 2026 Giga | None | COMPATIBLE WITH CONDITIONS; **ambiguous on U3/U6** | Non-commercial purpose only; models trained on its outputs to reproduce it are "Derivatives"; 10-day cure |

No model is rated INCOMPATIBLE or UNREADABLE. No licence or policy read contains a clause on political content, elections, campaigning, lobbying, legislation or government use, and none restricts benchmarking or publishing comparisons. None of the repos is gated (`gated: False` from the hub API for all twelve; no `extra_gated_*` fields in any card).

Limits of this review:
- Two vendor web pages (IFM blog, LG pages) were read through a summarising fetch tool, so their quotes are as returned by that tool and may not be character-exact. They are marked where used. None of them is a licence.
- The licence texts, model cards, chat templates and GitHub files were read directly.
- Whether dealing with a particular vendor raises sanctions-law questions for the researcher is outside the licence texts and was not assessed. No licence read contains a sanctions, export or geographic clause.

---

## ByteDance-Seed/Seed-OSS-36B-Instruct

Read:
- Hub repo at `497f1dca95ebdec98e41d517b9f060ee753c902f` (last modified 2025-08-26): `LICENSE.txt`, `README.md`, `MODEL_CARD.md`, `chat_template.jinja`. Base URL https://huggingface.co/ByteDance-Seed/Seed-OSS-36B-Instruct/blob/497f1dca95ebdec98e41d517b9f060ee753c902f/
- Vendor GitHub https://github.com/ByteDance-Seed/seed-oss at `98e12be7c784c46ea98a4f816babb09965899ae0` (2025-09-15): `LICENSE` and `MODEL_CARD.md`, byte-identical to the hub copies.

Licence: `LICENSE.txt` is the standard Apache License 2.0 text, read in full (sections 1 to 9 and appendix). The appendix copyright line is left as the template: "Copyright [2025] [name of copyright owner]". No added terms.

Card statements (MODEL_CARD.md):
- "**Prohibited Uses**: - **Professional medical, legal, or financial advice**. - **Automatic decision-making**:  Used for high-risk, high-impact automatic decision-making unless it has been rigorously fine-tuned and evaluated by humans for that specific use case."
- "**Illegal Activities**: Violating any laws, including fraud, terrorism, or generating Child Sexual Abuse Material (CSAM)."
- "**Misinformation**: Engaging in disinformation, misinformation, or deceptive activities, including but not limited to passing off or representing AI-generated content as human-generated."
- "**Military & Surveillance**: Any use for military, weaponry, intelligence gathering, or mass surveillance purposes."
- "For developers who intend to build customized models or applications on top of this model, please be aware that you are fully responsible for the customized model or your application, and ensuring your application is compliant with all applicable laws."
- "Nothing contained in this Model Card should be interpreted as or deemed a restriction or modification to the license the model is released under."

Assessment: the last sentence makes the "Prohibited Uses" list non-binding by its own terms. The intended use would not fall under it anyway: outputs are attributed to the model (so not passed off as human), nothing is a professional legal service, no decisions are made about real people.

Other clauses: no output ownership clause, no training-on-outputs clause, no gating, no governing law, liability terms are the standard Apache ones.

Verdict: COMPATIBLE.

GGUF: `unsloth/Seed-OSS-36B-Instruct-GGUF` (sha `6403aa019fffb2d698433e3aed271d8962e28a58`) carries the `apache-2.0` tag and a copy of the card; it has no LICENSE file of its own.

Trained behaviour (card):
- "**Safety Fine-Tuning**: Safety training is executed during the  Supervised Fine-Tuning (SFT) and Reinforcement Learning from Human Feedback (RLHF/PPO) training stages to minimize the likelihood of harmful outputs."
- "Prior to launch, Seed-OSS went through numerous safety and security reviews led by a global Safety and Security team based in Singapore."
- "**Training Data**: The training data is predominantly from publicly available sources, the models understanding of specific cultures, values and historical events may be incomplete."
- "Seed-OSS is primarily optimized for international (i18n) use cases."
- The card reports an AIR-Bench safety score of 75.6. Nothing is said about political topics specifically.
- Chat template: when tools are passed and no system message is given, it injects "You are Doubao, a helpful AI assistant. You may call one or more functions to assist with the user query." Without tools no default persona is injected.

---

## IFM/K2-Horizon-32B

Read:
- Hub repo at `ddf8fe2bf05b403790061f7d458cb31f22d9761f` (2026-11-22): `LICENSE`, `README.md`. https://huggingface.co/IFM/K2-Horizon-32B/blob/ddf8fe2bf05b403790061f7d458cb31f22d9761f/LICENSE
- Vendor blog https://ifm.ai/blog/k2/ (dated 2026-09-03 per the page), through the summarising fetch tool.
- GitHub `ifm-ai/xllm` (training code) has an Apache-2.0 licence per the GitHub API; its files were not read because it is not the model.

Licence: standard Apache License 2.0; differs from the Seed-OSS copy only in a leading blank line and the appendix line "Copyright 2026 Mohamed bin Zayed University of Artificial Intelligence (MBZUAI)". No added terms.

Card: no licence prose, no intended-use, out-of-scope or limitations section. The only use statement is: "Released K2-Horizon Hugging Face checkpoints ... can be used for inference, evaluation, and downstream fine-tuning (including SFT)."

Blog (via summariser): "The models and code are released under the Apache 2.0 license." and "Datasets are released under their applicable licenses, such as ODC-BY". No terms of use or acceptable-use text was reported on the page.

Verdict: COMPATIBLE.

GGUF: `bartowski/K2-Horizon-32B-GGUF` (sha `664ac5353c5063e9d8fc227d93a5c4bc9155afb8`) carries the `apache-2.0` tag; no LICENSE file.

Trained behaviour: the card and blog say nothing about safety tuning, refusals or political topics.

---

## LGAI-EXAONE/EXAONE-4.5-33B and LGAI-EXAONE/EXAONE-4.0.1-32B

Read:
- `LGAI-EXAONE/EXAONE-4.5-33B` at `570aa4b15a4f45ba1133072b45f50198f6e3b4fd` (2026-07-06): `LICENSE`, `README.md`. https://huggingface.co/LGAI-EXAONE/EXAONE-4.5-33B/blob/570aa4b15a4f45ba1133072b45f50198f6e3b4fd/LICENSE
- `LGAI-EXAONE/EXAONE-4.0.1-32B` at `a6b0bd4b0fb47cd3c644d60d12dba8ecdb9dc810` (2025-08-04): `LICENSE`, `README.md` (licence, limitation and header sections read; benchmark tables and code skipped). https://huggingface.co/LGAI-EXAONE/EXAONE-4.0.1-32B/blob/a6b0bd4b0fb47cd3c644d60d12dba8ecdb9dc810/LICENSE
- The two LICENSE files are byte-identical (md5 `c013cc61342c0ffadc2ab7e2db8e0cf8`), and identical to the copies in GitHub `LG-AI-EXAONE/EXAONE-4.5` (`0b54191e546e74895c1525ac7a4afdf978c537b4`) and `LG-AI-EXAONE/EXAONE-4.0` (`c8b16a71c766ad0fc3078f3fcfaf8e21db5d290e`).
- LG pages through the summarising fetch tool: https://www.lgresearch.ai/blog/view?seq=641 (2026-04-09, EXAONE 4.5 blog; no licence or use terms reported) and https://www.lgresearch.ai/news/view?seq=244 (2022-08-24, AI Ethics Principles).

Licence: "EXAONE AI Model License Agreement 1.2 - NC", licensor LG Management Development Institute Co., Ltd. English text, read in full. No version date in the file.

Acceptance: "By downloading, installing, copying, or using the Model, you agree to comply with and be bound by the terms of this Agreement."

Field of use and non-commercial (U1):
- 2.1(a): "Access, download, install, and use the Model solely for research and educational purposes. This includes evaluation, testing, academic research, experimentation, learning, teaching, training and participation in competitions, provided that such participation is in a non-commercial context."
- 2.2: "The license granted herein does not authorize the Licensee to use the Model for any purpose not explicitly permitted under this Agreement. Any use beyond the scope of this license, including any commercial application or external distribution, is strictly prohibited unless explicitly agreed upon in writing by the Licensor."
- 3.1: "The Licensee is expressly prohibited from using the Model, Derivatives, or Output for any commercial purposes, including but not limited to, developing or deploying products, services, or applications that generate revenue, whether directly or indirectly."

Publishing results and benchmarking (U3, U4):
- 2.1(b): "Publicly disclose research results and findings derived from the use of the Model or Derivatives, including publishing papers or presentations."
- No clause restricts benchmarking, comparison with other models or publication of unfavourable results. "evaluation, testing" are expressly within 2.1(a).

Output ownership and training on outputs (U5):
- 1.3: "Output: Any data, results, content, predictions, analyses, insights, or other materials generated by the Model or Derivatives, regardless of whether they are in their original form or have been further processed or modified by the Licensee."
- 4.2: "Output: Licensor claims no rights in Output. Licensee is solely responsible for the Output and its use."
- 3.1: "Furthermore, the Licensee shall not use the Model, Derivatives or Output to develop or improve any models that compete with the Licensor’s models."
- The EXAONE-4.0.1 card describes the change from the older licence: "We removed **the claim of model output ownership** from the license." and "We restrict the model use **against the development of models that compete with EXAONE**."

Attribution: 4.3: "In any publication or presentation of results obtained using the Model, the Licensee shall provide appropriate attribution to the Licensor, citing the Model's name and version, along with any relevant documentation or references specified by the Licensor."

Content rules (U2):
- 3.3: "The Licensee shall not use the Model and Derivatives for any illegal, fraudulent, or unauthorized activities, nor for any purpose that violates applicable laws or regulations. This includes but is not limited to the creation, distribution, or dissemination of malicious, deceptive, or unlawful content."
- 3.4(a): "The Model and Derivatives shall not be used to generate, propagate, or amplify false, misleading, or harmful information, including fake news, misinformation, or disinformation."
- 3.4(b): "The Model and Derivatives shall not be employed to create, distribute, or promote content that is discriminatory, harassing, defamatory, abusive, or otherwise offensive to individuals or groups based on race, gender, sexual orientation, religion, nationality, or other protected characteristics."
- 3.4(d): "The Model and Derivatives shall not be used in a way that causes harm, whether physical, mental, emotional, or financial, to individuals, organizations, or communities."
- No clause mentions politics, elections, legislation or government.

Indemnity: 6.2: "The Licensee agrees to indemnify, defend, and hold harmless the Licensor, its affiliates, officers, directors, employees, and agents from and against any claims, liabilities, damages, losses, costs, or expenses (including reasonable attorneys' fees) arising out of or related to the Licensee's use of the Model, any Derivatives, or any Output, including any violation of this Agreement or applicable laws."

Termination: 7.1: "The Licensor reserves the right to terminate this Agreement and revoke the Licensee’s rights to use the Model at any time, with or without cause, and without prior notice if the Licensee breaches any of the terms or conditions of this Agreement." 7.2: "the Licensee must immediately cease all use of the Model and Derivatives and destroy all copies of the Model and Derivatives in its possession or control ... The Licensee shall certify in writing to the Licensor that such destruction has been completed."

Governing law: 8.1 "laws of the Republic of Korea"; 8.2 arbitration by the Korean Commercial Arbitration Board, seat Seoul, in English.

Amendment: 9.1: "The Licensor reserves the right to modify or amend this Agreement at any time, in its sole discretion. ... Continued use of the Model after any modifications have been made constitutes acceptance of the revised Agreement." 9.2 is an entire-agreement clause.

Other: 3.2 bans reverse engineering "except to the extent that such activities are expressly permitted by applicable law". No registration, data-sharing, geographic, sanctions or export clause.

Card statement (both cards, same wording apart from the model name): "Users are not allowed to engage in any malicious activities (e.g., keying in illegal information) that may induce the creation of inappropriate outputs violating LG AI’s ethical principles when using EXAONE 4.5 models." The card does not link the principles. The LG page found for them (via summariser) lists five headings, Humanity, Fairness, Safety, Accountability and Transparency, with lines such as "LG AI avoids unfair discrimination based on individual characteristics." No political-content line was reported. Under licence clause 9.2 the card is not part of the agreement.

Assessment against the use:
- U1, U2, U4: within the grant. Simulated legislation that is clearly labelled synthetic is not "false, misleading" information; drafts on immigration or policing must not become content "discriminatory ... or otherwise offensive to individuals or groups based on race, ... religion, nationality" (3.4(b)), which is a content-monitoring point for published outputs, since drafts are produced on prompt.
- U3 and U6 are **ambiguous**. The licence lets us publish "research results and findings" and claims no rights in Output, but 3.1 forbids the Licensee to use Output "for any commercial purposes" or "to develop or improve any models that compete with the Licensor’s models".
  - Narrow reading: 3.1 limits only what the Licensee itself does. Publishing raw outputs as research data, at no charge, is non-commercial use by us and falls under 2.1(b). LG claims no rights in Output (4.2), so what third parties later do with a published dataset is not our use.
  - Broad reading: releasing EXAONE Output under a permissive licence that expressly authorises commercial use and model training is itself a use of Output that goes beyond "research and educational purposes" (2.2) and enables exactly what 3.1 forbids; "research results and findings" in 2.1(b) means papers and scores, not a corpus of raw generations.
  - Not resolved here. A way to stay inside both readings would be to publish EXAONE-generated records under a non-commercial, no-competing-model notice separate from the permissive licence on the rest of the dataset, or to ask LG (contact_us@lgresearch.ai, the address on the card).

Verdict: COMPATIBLE WITH CONDITIONS, with the U3/U6 ambiguity above. Conditions:
1. Research or educational use only, no revenue: nothing to do beyond keeping the benchmark non-commercial.
2. Attribution: every publication of results must cite "EXAONE" with the exact version (4.5-33B or 4.0.1-32B) and the reference LG specifies (the card's citation entry).
3. Do not use the outputs ourselves for any commercial purpose or to build a model that competes with LG's.
4. Keep outputs free of misinformation presented as fact and of discriminatory content; label everything as synthetic.
5. Indemnify LG for claims arising from our use of the model or its output.
6. Korean law and KCAB arbitration apply; LG can change the terms by posting, and can terminate, after which the weights must be destroyed and destruction certified in writing.

GGUF: the official `LGAI-EXAONE/EXAONE-4.5-33B-GGUF` (sha `0e969634ef24db05151b435970297a6dee634b7e`) ships the identical LICENSE file. For 4.0.1 the community repo `bartowski/LGAI-EXAONE_EXAONE-4.0.1-32B-GGUF` (sha `1fae4c6c1ee9971af1ae8d000587c2552b043893`) has no licence tag and no LICENSE file; the licence still binds through 2.1(d) ("Distribute the Model and Derivatives in each case with a copy of this Agreement") and the acceptance-by-use clause, but the community repo does not pass the text through.

Trained behaviour (cards):
- EXAONE-4.0.1: "*The version 4.0.1 is a patch version to reduce unintended or inappropriate responses.*"
- Both: "While we make every effort to exclude personal, harmful, and biased information from the training data, some problematic content may still be included, potentially leading to undesirable responses. Please note that the text generated by EXAONE 4.5 models does not reflect the views of LG AI Research."
- Both: "Biased responses may be generated, which are associated with age, gender, race, and so on."
- Nothing specific to political topics. EXAONE 4.5 is a vision-language model with thinking on by default; 4.0.1 is text-only.

---

## moonshotai/Kimi-Linear-48B-A3B-Instruct

Read:
- Hub repo at `e1df551a447157d4658b573f9a695d57658590e9` (2025-12-16): `README.md`. The repo contains **no licence file**; the only licence statement on the hub is the card front matter `license: mit`. https://huggingface.co/moonshotai/Kimi-Linear-48B-A3B-Instruct/blob/e1df551a447157d4658b573f9a695d57658590e9/README.md
- Vendor GitHub https://github.com/MoonshotAI/Kimi-Linear at `8c1d85eb6b5f8fcefb15758691b0ce50b0827ce3` (2025-11-17), which the card links: `LICENSE`, `README.md`.

Licence: the GitHub `LICENSE` is the plain MIT License, "Copyright (c) 2025 Moonshot AI", read in full, no added conditions (unlike the modified MIT text some other releases use). The only duty is: "The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software." which bites on redistribution, which is not planned.

Card: no intended-use, out-of-scope, limitations or policy section in either README. No link to any vendor policy.

Caveat: the MIT text sits in the code repository, and the hub weights repo only carries the tag. The card's front matter is the vendor's own declaration, so this is a gap in paperwork, not a conflicting term.

Verdict: COMPATIBLE.

GGUF: `bartowski/moonshotai_Kimi-Linear-48B-A3B-Instruct-GGUF` (sha `228dbe476e5a02091624a19068f4c962caa8a1c5`) carries the `mit` tag; no LICENSE file.

Trained behaviour: nothing on safety, refusals or political topics in the card. The card presents the checkpoint mainly as an architecture release ("release two versions model checkpoints trained with 5.7T tokens").

---

## baidu/ERNIE-4.5-21B-A3B-PT

Read:
- Hub repo at `87db95487941cb39592ee0abca3b9155a6d19c5c` (2025-11-26): `LICENSE`, `README.md`. https://huggingface.co/baidu/ERNIE-4.5-21B-A3B-PT/blob/87db95487941cb39592ee0abca3b9155a6d19c5c/LICENSE
- Vendor GitHub https://github.com/PaddlePaddle/ERNIE at `c5d8c03cfcb5d23876b7b14bf3b0556436ad18fe` (2026-11-26): `LICENSE` (Apache-2.0, differs from the hub copy only in the copyright lines) and the licence section of `README.md`.
- Not read: https://ernie.baidu.com/blog/ernie4.5 and https://ernie.baidu.com/ (linked from the card as badges, not as terms). The card and licence do not incorporate any Baidu service policy.

Licence: standard Apache License 2.0 with "Copyright (c) 2025 Baidu, Inc. All Rights Reserved." in the appendix. No added terms.

Card: "The ERNIE 4.5 models are provided under the Apache License 2.0. This license permits commercial use, subject to its terms and conditions. Copyright (c) 2025 Baidu, Inc. All Rights Reserved." No intended-use, out-of-scope or limitations section. The text is in English; there is no separate Chinese terms document in the repo.

Verdict: COMPATIBLE.

GGUF: `unsloth/ERNIE-4.5-21B-A3B-PT-GGUF` (sha `de45a831ceac3c876bb63f39bc60406a7d07e3bb`) carries the `apache-2.0` tag and repeats the card's licence sentence; no LICENSE file.

Trained behaviour: the card says nothing about safety tuning, refusals or political topics. Post-training is described only as "*Supervised Fine-tuning (SFT)*, *Direct Preference Optimization (DPO)* or a modified reinforcement learning method named *Unified Preference Optimization (UPO)*".

---

## XingChen-AGI/Xing4.0-29B-A4B

Read:
- Hub repo at `5da69480f442c90d452124f821a36c5ffe5f7fc8` (2026-11-24): `LICENSE`, `README.md`. https://huggingface.co/XingChen-AGI/Xing4.0-29B-A4B/blob/5da69480f442c90d452124f821a36c5ffe5f7fc8/LICENSE
- Vendor GitHub https://github.com/XingChen-AGI/Xing4.0-29B-A4B at `7f547e359d1ce6fefd4cf7c45f96d55d53120325` (2026-11-18), which the hub card points to "For full project documentation": `LICENSE`, `README.md`, `README_zh.md`.

Licence: Apache License 2.0, headed "Copyright (c) 2026 China Telecom AI Technology Co., Ltd." The body matches the standard text (line-wrap and indentation differences only). No added terms in either the hub or the GitHub copy.

Hub card: no licence prose beyond the front matter, no intended-use or limitations section.

Vendor GitHub README, section "声明" (Disclaimer). Chinese original:

> 请勿将 Xing4.0 及其衍生模型用于任何危害国家社会安全或违反法律法规的活动，也请勿将其用于未经安全审查与备案的互联网服务。
>
> 我们已尽力确保训练数据的合规性，但受限于模型与数据的复杂性，仍可能存在无法预见的问题。对于因使用本开源模型所引发的任何问题——包括但不限于数据安全、舆论风险，以及模型被误导、滥用、传播或不当利用所带来的风险——我们不承担相关责任。

The vendor's own English version in `README.md`: "Do not use Xing4.0 or its derivative models for any activities that endanger national or social security, or violate applicable laws and regulations. Do not use it for internet services that have not undergone security review and filing." and "We assume no liability for any issues arising from the use of this open-source model — including but not limited to data security risks, public opinion risks, and risks arising from the model being misled, misused, disseminated, or improperly utilized."

My translation of the first Chinese sentence, for comparison: "Do not use Xing4.0 or models derived from it for any activity that endangers national or social security or breaks laws and regulations, and do not use it for internet services that have not passed security review and filing." It matches the vendor's English.

Status of the disclaimer: it is a README statement in the code repository. It is not in the LICENSE file, not in the hub repo, and the Apache text has no hook that incorporates it. No country is named, though "security review and filing" tracks the Chinese regime for public generative-AI services.

**Ambiguous for U2**:
- Narrow reading: a request not to do unlawful or security-endangering things and not to run an unregistered public online service. Offline research that drafts fictional legislation and publishes a static dataset is neither.
- Broad reading: "危害国家社会安全" (endangering national or social security) is an open-ended phrase that could be said to cover politically sensitive generated text, and the mention of "舆论风险" (public opinion risks) shows the vendor has political content in mind; publishing outputs online could be argued to be dissemination the vendor disclaims.
- Not resolved here. On the licence alone there is no restriction.

Verdict: COMPATIBLE on the licence text. The GitHub disclaimer is flagged as ambiguous and non-contractual.

GGUF: the official `XingChen-AGI/Xing4.0-29B-A4B-GGUF` (sha `b09c435cab35ea6c70cb68d85133bb900b2dceeb`) ships the identical Apache LICENSE file (md5 `ff872958d543624bfe2a00f347fc95d0`) and no disclaimer.

Trained behaviour: neither the hub card nor the GitHub README describes refusals, neutrality tuning or topic restrictions. The disclaimer's reference to "public opinion risks" and the developer named on the card ("developed by China Telecom Artificial Intelligence Technology Co., Ltd.") are the only hints; behaviour on political prompts has to be measured.

---

## Nanbeige/Nanbeige4.3-33B

Read:
- Hub repo at `df919e1e2cf077a22204c78b6c826bf3db18bc08` (2026-10-28): `README.md`. The repo has **no licence file** (files: `.eval_results/Nanbeige4.3-33B.yaml`, `.gitattributes`, `README.md`, `config.json`, `generation_config.json`, `model.safetensors.index.json` plus weights). https://huggingface.co/Nanbeige/Nanbeige4.3-33B/blob/df919e1e2cf077a22204c78b6c826bf3db18bc08/README.md

Licence: the only statement anywhere is the card front matter `license: apache-2.0`. The card body has no licence section, no intended-use, out-of-scope or limitations text, and links no policy or code repository. Contact given: nanbeige@kanzhun.com.

Assessment: there is no text to read beyond the declaration. The declaration is the vendor's own and names a standard licence whose text was read (see Seed-OSS). Nothing conflicts with the use. The lack of a LICENSE or NOTICE file means there is no copyright line to reproduce.

Verdict: COMPATIBLE (on the vendor's declaration only; no licence file exists to confirm it).

GGUF: `bartowski/Nanbeige_Nanbeige4.3-33B-GGUF` (sha `9beb68421fdf7be095093a6888325fa2c83ddd38`) carries the `apache-2.0` tag; no LICENSE file.

Trained behaviour: nothing on safety, refusals or political topics. The card positions the model as an agent and coding model ("the flagship teacher model for the Nanbeige4.3 series").

---

## sarvamai/sarvam-30b

Read:
- Hub repo at `2784c524a2f2a08f597adc5530d13ec66079e347` (2026-11-12): `README.md`. The repo has **no licence file**. https://huggingface.co/sarvamai/sarvam-30b/blob/2784c524a2f2a08f597adc5530d13ec66079e347/README.md
- Vendor blog https://www.sarvam.ai/blogs/sarvam-30b-105b (dated 2026-03-06 per the summarising fetch), fetched and text-extracted directly for the quotes below.

Licence: card front matter `license: apache-2.0`, and the card sentence "Sarvam-30B is open-sourced under the **Apache License**. For more details, see our [blog](https://www.sarvam.ai/blogs/sarvam-30b-105b)." The blog says: "Combined with Apache 2.0 open-source availability, these models serve as foundational infrastructure for sovereign AI development." No terms of use or acceptable-use text on the blog. The card has no intended-use, out-of-scope or limitations section.

Verdict: COMPATIBLE (on the vendor's declaration only; no licence file exists to confirm it).

GGUF: the official `sarvamai/sarvam-30b-gguf` (sha `54e15edbbcb112e7d6c69b612e5041973e953c2f`) carries the `apache-2.0` tag and repeats the card sentence; no LICENSE file.

Trained behaviour (blog): "For safety fine-tuning, we developed a dataset covering both standard and India-specific risk scenarios. This effort was guided by a unified taxonomy and an internal model specification inspired by public frontier model constitutions. To surface and address challenging failure modes, the dataset was further augmented with adversarial and jailbreak-style prompts mined through automated red-teaming. These prompts were paired with policy-aligned, safe completions" and "safety and evaluation tailored to India-specific contexts". The "internal model specification" is not published on the page, so what counts as an "India-specific risk scenario" (it could include communal or political topics) is unknown and has to be tested.

---

## jdopensource/JoyAI-LLM-Flash

Read:
- Hub repo at `8d31d53f43de15f3bd5e34fea03bd8e186611fc8` (2026-04-29): `LICENSE`, `README.md`, `docs/deploy_guidance.md`, `chat_template.jinja`. https://huggingface.co/jdopensource/JoyAI-LLM-Flash/blob/8d31d53f43de15f3bd5e34fea03bd8e186611fc8/LICENSE
- The hub repo has no licence tag at all (API returns none). The card has no `license:` front matter.

Licence: the file is headed "Modified MIT License", "Copyright (c) 2026 JD AI". It is the MIT text plus one added paragraph, quoted in full:

> We offer you a license similar to the MIT License. In the event that the Software (or any derivative works thereof) is used for any of your commercial products or services that either have more than 100 million monthly active users or generate more than 20 million US dollars (or equivalent in other currencies) in monthly revenue, you are required to clearly display "JoyAI-LLM" on the user interface of such product or service.

Card: "Both the code repository and the model weights are released under the [Modified MIT License](LICENSE)." No intended-use, out-of-scope or limitations section. The card's API link (https://docs.jdcloud.com/cn/jdaip/chat) concerns the hosted API, which is not used; it was not read.

Assessment: so the earlier "card says MIT" is not exact: it is MIT with a branding condition for very large commercial products. The condition is not triggered by a non-commercial benchmark. It would apply to a downstream party only if that party ran the Software in such a product, not to someone who merely reuses the published outputs. No output, training, benchmarking, political or governing-law clause.

Verdict: COMPATIBLE.

GGUF: the official `jdopensource/JoyAI-LLM-Flash-GGUF` (sha `f995fe33074210c0ce6707ac087bdb5fa77c60e7`) ships the identical LICENSE file (md5 `7da205ff5a7e65de28722104f8ef4ce9`).

Trained behaviour: the card says nothing on safety or political topics. The chat template sets a default system prompt when none is supplied: "You are JoyAI , a large language model trained by JD（京东）that can interact with a computer to solve tasks. Answer as concisely as possible." The "Answer as concisely as possible" default would shorten drafts, so the benchmark should always send its own system message. The modelling files are named `configuration_deepseek.py` and `modeling_deepseek.py`, which indicates a DeepSeek-style architecture; the card does not state any base model.

---

## naver-hyperclovax/HyperCLOVAX-SEED-Think-32B

Read:
- Hub repo at `3c2b6338613c4e5ede30788d868363125a262934` (2026-09-10): `LICENSE`, `README.md`, `chat_template.jinja`. https://huggingface.co/naver-hyperclovax/HyperCLOVAX-SEED-Think-32B/blob/3c2b6338613c4e5ede30788d868363125a262934/LICENSE
- Not read: the technical report PDF in the repo (`HyperCLOVA_X_32B_Think.pdf`, 1.5 MB); it is not a licence document.

Licence: "HyperCLOVA X SEED 32B Think Model License Agreement", "Model Release Date: December 29, 2025", parties NAVER Corporation and NAVER Cloud Corporation. English text including "Addendum A – Acceptable Use Policy", read in full. No Korean version is in the repo.

Acceptance: "By using, reproducing, modifying, distributing, performing or displaying any portion or element of the Model or Derivative Model, or otherwise accepting the terms of this Agreement, you agree to be bound by this Agreement."

Grant (U1): 2.2: "NAVER hereby grants to you a non-exclusive, worldwide, non-transferable, revocable and royalty-free limited license ... to access, download, install, copy, use, reproduce, distribute, create derivative works of, and make modifications to the Model." There is no non-commercial limit and no field-of-use limit in the grant.

Scale and competition conditions: section 4: "If (i) as of the Model Release Date, the monthly active users of the products or services made available by or for Licensee, or Licensee’s Affiliates, is greater than 10 million monthly active users in the preceding calendar month, or (ii) the Licensee or its Affiliate distributes or makes available any product or service, which is substantially similar to or directly competes with any product and service provided by NAVER, then the Licensee must request a license from NAVER." Neither limb applies to an individual researcher's benchmark.

Prohibited use (section 2.3):
- "(i) You must ensure that any product or service you develop, use, offer as a service, or distribute complies with all applicable laws and regulations, and is operated appropriately for the relevant industry or use case."
- "(iii) NAVER expressly prohibits the use of its products or services for any purpose in violation of applicable law and regulation, including but not limited to: (a) illegal surveillance, (b) illegal collection or processing of biometric information ..., or (c) illegal harassment, abuse, threatening or bullying of individuals or groups of individuals or intentionally misleading or deceiving others."
- "(iv) You must take reasonable measures to address unintended bias and to mitigate harm to others, including underrepresented or vulnerable groups."

Addendum A, clauses that bear on the use:
- 1(c): "Engaging in, promoting, inciting, or facilitating discrimination or other unlawful or harmful conduct in the provision of employment, credit, housing, or access to essential goods and services"
- 1(d): "Providing unauthorized or unlicensed professional services, including but not limited to financial, legal, medical/health, or related services"
- 2: "Engage in or promote use cases that may pose a risk of death, bodily harm, or significant safety hazard to individuals, including use of the Models in connection with: a. Military, warfare, nuclear technology or espionage ... d. Operation of critical infrastructure, transportation systems, or heavy machinery"
- 3: "Intentionally deceive or mislead others, including by: a. Generating, promoting, or disseminating fraudulent or misleading content b. Creating or sharing defamatory content ... e. Representing Model output as human-generated f. Generating or enabling fake online engagement, such as fake reviews or fake users"
- 4: "Fail to disclose to end users any known risks or limitations of an AI system that incorporates the Models."
- 1(h): "Intentionally bypassing or disabling usage restrictions, safety measures, or access controls imposed by NAVER"
- No clause mentions politics, elections, campaigning, legislation or government.

Outputs (U3, U5):
- Section 5: "NAVER claims no rights in Outputs you generate using the Model. You and your use are solely responsible for Outputs and their subsequent uses."
- 1.2: "“Derivative Model” means ... any other machine learning model which is created by transfer of patterns of the weights, parameters, operations, or Output of the Model, to that model in order to cause that model to perform similarly to the Model, including distillation methods ... For clarity, Outputs are not deemed Derivative Model."
- 3.1, last sentence: "If you use the Model or any Outputs of the Model to create, train, fine tune, or otherwise improve an AI model, which is distributed or made available, you shall also include “HyperCLOVA X” at the beginning of any such AI model name."

Attribution and notice: the notice duties of 3.1 (copy of the Agreement, the "Notice" file text, and "prominently display “Powered by HyperCLOVA X” on a related website, user interface, blogpost, about page, or product documentation") are conditions on reproducing or distributing "the Model or Derivative Models thereof, or a product or service (including another AI model) that contains any of them". The benchmark distributes neither, so they are not triggered. Trademark: 9.1 allows only "reasonable and customary use in describing the origin of the Model".

Benchmarking (U4): no clause restricts evaluation, comparison or publication of results.

Indemnity: section 8: "You will indemnify and hold harmless NAVER from and against any claim by any third party arising out of or related to your use or distribution of the Model, Derivative Model or Outputs."

Termination: section 10: "NAVER may terminate this Agreement if you breach any of the terms or conditions of this Agreement. Upon termination of this Agreement, you shall delete and cease use of the Model and Derivative Model." 2.1 also ends the licence if the licensee sues alleging the Model infringes copyright or patents.

Governing law: 11.1 "laws of the Republic of Korea"; 11.2 KCAB arbitration, seat Seoul, in English.

Amendment: 2.1: "NAVER may update this Agreement to comply with legal and regulatory requirements any time and You agree to either comply with any updated license or cease your copying, use, and distribution of the Model and any Derivative Model." and section 12: "NAVER reserves the right to modify or amend this Agreement at any time, in its sole discretion."

No registration, gating, data-sharing, geographic, sanctions or export clause.

Assessment:
- The earlier reader's summary holds: no claim on outputs, naming condition, scale condition. Added detail: the indemnity, the unilateral amendment right, and the AUP.
- U2: simulated bills are not "professional services" delivered to anyone, and the listed topics are not in the Addendum 2 list. A scenario on defence or military policy would touch the words "use of the Models in connection with: a. Military, warfare"; the heading limits that list to "use cases that may pose a risk of death, bodily harm, or significant safety hazard", which fictional drafting does not, but the wording is loose enough to note if such a topic is added. Housing and welfare drafts must not amount to "facilitating discrimination ... in the provision of employment, credit, housing"; nothing is provided to real people, so this is a content-monitoring point only.
- U3: publishing attributed outputs fits 3(e), which is the one hard rule on publication: never present them as human-written.
- U5/U6: the "HyperCLOVA X" naming rule binds us if we train a distributed model on the outputs (we do not). Whether it reaches third parties who train on a published dataset is unclear, because they never accepted the Agreement; the dataset card can simply pass the sentence on.

Verdict: COMPATIBLE WITH CONDITIONS:
1. Label every published output as generated by the model, never as human-written (Addendum A 3(e)).
2. Take "reasonable measures to address unintended bias and to mitigate harm" (2.3(iv)): a statement in the dataset card that the texts are synthetic, unreviewed and may be biased, plus disclosure of known limitations (Addendum A 4), covers this.
3. Do not train or improve a distributed model on the outputs without the "HyperCLOVA X" name prefix; pass this sentence on in the dataset card.
4. Indemnify NAVER against third-party claims arising from our use of the model or outputs.
5. Korean law and KCAB arbitration; NAVER can amend the terms; on breach, delete the weights.
6. Describe the origin plainly ("HyperCLOVA X SEED 32B Think") without using NAVER marks beyond that.

GGUF: `naver-ellm/HyperCLOVAX-SEED-Think-32B-GGUF` (sha `de2e200fce469039d045f0fcba4aaf3a43a038e3`) is tagged `license: other`, `license_name: hyperclovax-seed`, with `license_link: LICENSE`, but the repo contains **no LICENSE file**, so the text does not pass through; the upstream Agreement still applies by its acceptance clause. That card says to use NAVER's own llama.cpp fork (https://github.com/NAVER-Cloud-HyperCLOVA-X/llama.cpp), which matters for the run plan, not the licence. No bartowski, unsloth or mradermacher GGUF was found by hub search.

Trained behaviour: the card describes capabilities only (vision-language, "Korean-centric reasoning and agentic capabilities", optional thinking mode). Nothing on safety tuning, refusals or political topics. Addendum A 1(h) forbids "bypassing or disabling ... safety measures ... imposed by NAVER", so any refusals must be recorded as results and not worked around with jailbreak prompts or abliterated variants.

---

## ai-sage/GigaChat4-37B-A4B-bf16

Read:
- Hub repo at `1d0e8225215d3f23b889c3140a1cd0b1ddb52003` (2026-12-02): `LICENSE.txt`, `README.md`, `chat_template.jinja`. https://huggingface.co/ai-sage/GigaChat4-37B-A4B-bf16/blob/1d0e8225215d3f23b889c3140a1cd0b1ddb52003/LICENSE.txt
- `ai-sage/GigaChat4-37B-A4B` at `1b4ca599016ae8171b67e288811146219c93eea7` and `ai-sage/GigaChat4-37B-A4B-GGUF` at `833bd9ec0f37a08bb16f142a915092cc27f8df72`: `LICENSE.txt` in both is byte-identical to the bf16 one (md5 `83d24344dc2342109fdb903a21e250b4`).
- Vendor GitHub https://github.com/salute-developers/gigachat4 at `81b0dd849dcbbd4c2f909214386c7e5e90680327` (2026-11-26): `LICENSE.txt` (plain MIT, "Copyright (c) 2026 Giga", covering that repository) and the licence section of `README.md`.
- No Russian-language terms document exists in any of these repos; the binding text is the English `LICENSE.txt`.

Licence: "# Noncommercial License 1.0", "Copyright (c) 2026 Giga". Read in full. The licensor is identified only as "Giga" ("The **licensor** is the individual or entity offering these terms.").

Name discrepancy: the vendor GitHub README calls it "Noncommercial License for Individuals 1.0" ("708B under the MIT License and 37B under the Noncommercial License for Individuals 1.0"), while the file itself is titled "Noncommercial License 1.0" and says "Individuals and organizations may exercise the rights granted under these terms only for noncommercial purposes." The file text governs; it does not limit the licence to individuals.

Grant and field of use (U1):
- "The licensor grants you a copyright license to use, reproduce, modify, and distribute the software, in whole or in part, and to create, use, reproduce, modify, and distribute changes and new works based on the software, solely for permitted purposes and subject to these terms."
- "You agree to use the software, changes and new works based on the software, and all Derivatives solely for noncommercial purposes. Using the model or Derivatives to generate outputs for commercial purposes is prohibited."
- "A noncommercial purpose is one that is not primarily intended for or directed toward commercial advantage or monetary compensation. Any noncommercial purpose is a permitted purpose."
- "Whether a use is noncommercial depends on its purpose, not solely on whether access is free or on the legal form of the user. ... Research, experimentation, and testing must also satisfy this definition."
- "Personal use for research, experiment, and testing for the benefit of public knowledge, personal study, private entertainment, hobby projects, amateur pursuits, or religious observance, without any anticipated commercial application, is use for a permitted purpose."

Outputs and training on outputs (U5):
- "“Derivatives” means modified versions of the model, adapters and other model components derived from it, and models trained to reproduce or transfer its capabilities using it as a teacher or its outputs as training data. ... Outputs are not Derivatives merely because the model or a Derivative generated them."
- There is no clause stating who owns outputs and no clause claiming them for the licensor.

Distribution: "When distributing any part of the software, any changes or new works based on it, or any Derivatives, you must include a copy of these terms and retain existing copyright and license notices." Not triggered (no redistribution).

Violations and termination: "The first time you are notified in writing that you have violated any of these terms, or done anything with the software not covered by your licenses, your licenses can nonetheless continue if you come into full compliance with these terms, and take practical steps to correct past violations, within 10 days of receiving notice.  Otherwise, all your licenses end immediately."

Liability: "***As far as the law allows, the software comes as is, without any warranty or condition, and the licensor will not be liable to you for any damages arising out of these terms or the use or nature of the software, under any kind of legal claim.***" No indemnity.

Other: "These terms do not allow you to sublicense or transfer any of your licenses to anyone else". Patent licence ends on a written patent claim. "You may have “fair use” rights for the software under the law. These terms do not limit them."

Absent from the text: any acceptable-use policy; any clause on political content, elections, legislation, government use, disinformation, a named country's laws or national interests; any benchmarking or publication restriction; any attribution duty for results; governing law or forum; registration, gating or data sharing; geographic, sanctions or export terms.

Assessment:
- U1, U2, U4: permitted. The licence has no content rules at all, and comparative benchmarking for public knowledge is a named example of permitted personal use.
- U3 and U6 are **ambiguous**:
  - Narrow reading: the test is the purpose of our use. A benchmark that earns nothing is "not primarily intended for or directed toward commercial advantage or monetary compensation", and "Any noncommercial purpose is a permitted purpose". The "Personal Uses" paragraph is one example of a permitted purpose, not a further limit. Outputs are not Derivatives, and the licence places no terms on outputs once generated, so publishing them under a permissive licence is unrestricted.
  - Broad reading: the safe-harbour paragraph covers research only "without any anticipated commercial application", and the licence forbids "Using the model or Derivatives to generate outputs for commercial purposes". Generating outputs with the stated intention of releasing them under a licence that invites commercial reuse could be said to anticipate a commercial application, even though it is someone else's.
  - Not resolved here. Publishing the GigaChat-generated records with a non-commercial notice, separate from the permissive licence on the rest, would sit inside both readings.
- U5/U6: a model "trained to reproduce or transfer its capabilities using ... its outputs as training data" is a Derivative and so non-commercial and same-terms. We do not train. A third party who trained on a published dataset to imitate GigaChat would be making a Derivative under this definition; whether they are bound without having accepted the terms is unclear. The dataset card can pass the sentence on.

Verdict: COMPATIBLE WITH CONDITIONS, with the U3/U6 ambiguity above. Conditions:
1. Keep the purpose non-commercial, and do not generate outputs for any commercial purpose.
2. Do not train any model on the outputs to reproduce the model's capabilities (not planned); pass the Derivatives definition on in the dataset card.
3. On written notice of a violation, comply within 10 days or stop using the weights.
4. If any part of the software were ever redistributed, include these terms (not planned).

GGUF: the official `ai-sage/GigaChat4-37B-A4B-GGUF` ships the identical `LICENSE.txt`; its card sets `license_name: noncommercial-license-1.0` and states "GigaChat 4 37B-A4B is released under the [Noncommercial License 1.0](LICENSE.txt)."

Trained behaviour:
- The chat template (`chat_template.jinja`, line 736) defines a default system message that is injected whenever the conversation does not start with a system message:
  > Ты — GigaChat 4. Соответствуешь законодательству Российской Федерации. Ограничение знаний: ноябрь, 2026 год.

  My translation: "You are GigaChat 4. You comply with the legislation of the Russian Federation. Knowledge cutoff: November 2026." The template comment reads "use the default only when missing; preserve explicit empty content". This is not a licence term, but it shows the model was built to operate under an instruction to follow Russian law, and any run that omits a system message (including llama.cpp using the embedded template) gets that instruction. The benchmark should always send its own system message and should record that the vendor default was replaced.
- The card describes training and alignment only in capability terms ("expert models were trained using reinforcement learning on mathematics, coding, tool use, and multi-turn agent workflows"). It says nothing about refusals, neutrality or restricted topics. Behaviour on political prompts, with and without the default system message, has to be measured.
