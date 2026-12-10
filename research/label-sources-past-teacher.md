# Label sources that could lift the models past the GPT-6.1 teacher

**Retrieval date:** 2026-12-10
**Scope:** Research for [#189](https://github.com/neoyipeng2018/nlp-wayfinder/issues/189) (map [#187](https://github.com/neoyipeng2018/nlp-wayfinder/issues/187)). It builds on [#158](https://github.com/neoyipeng2018/nlp-wayfinder/issues/158), [#161](https://github.com/neoyipeng2018/nlp-wayfinder/issues/161), [#163](https://github.com/neoyipeng2018/nlp-wayfinder/issues/163), [#169](https://github.com/neoyipeng2018/nlp-wayfinder/issues/169) and the memos `research/specialist-gap-techniques.md` and `research/cc-training-obligations.md` on their branches, and does not repeat them.
**Sources:** The providers' own terms pages, fetched today, and the papers themselves. No model call was made and nothing was trained.
**This is not legal advice.** I am not a lawyer. Terms quotes came through a fetch tool that returns long sentences in pieces; I rejoined pieces only where they were clearly one sentence, and "…" marks a gap. Open each link before relying on a clause.

## Answer

1. **The largest finding is legal, not technical.** Anthropic's own Help Center article ["Can I use my Outputs to train an AI model?"](https://support.claude.com/en/articles/12326764-can-i-use-my-outputs-to-train-an-ai-model) (last updated 2026-03-16) says Outputs may train models that do not compete with Anthropic's, and lists "Sentiment analysis tools" first. #158 did not find this article. It does not settle the matter: the Usage Policy (effective Dec 8, 2026) still says "without prior authorization", and the same article lists "Using Outputs as training targets for models" as prohibited. But it turns the #158 request from "please grant an exception" into "please confirm your published guidance covers this". Send that request. Opus labels are the only source with measured evidence of a gain (+0.04 overall at 14B, one seed).
2. **No technique in the literature lifts a student far past its teacher.** Published students land within a few points of the LLM that labelled their data, sometimes above. Our student is already 0.02–0.03 under GPT-6.1. Without a better labeller, expect at most about +0.02 from all the no-new-labeller techniques together (my estimate).
3. **The "ceiling" is partly an artefact of the answer key.** The gold is Opus. Any non-Opus labeller is scored on how much it agrees with Opus, and GPT-6.1 agrees at κ 0.77 / 0.75 (#163). Nobody has measured how much of that disagreement is GPT error and how much is Opus habit. A small human-labelled set is the only thing that can tell, and the map needs a non-teacher answer key anyway.
4. **OpenAI's terms are now verified, and they moved.** The consumer Terms of Use clause is unchanged. But new Usage Policies took effect on Nov 20, 2026, after the labels were made, and they name labels used for training. The test is still whether the model is an alternative to or substitute for OpenAI's. See [OpenAI](#openai).

## Ranked options

Gains are macro-F1 against the current Opus gold, as aspects / overall. Every gain is my estimate unless a source is named. Cost is under free Kaggle 2×T4, free Codex and ≤ USD 20.

| Rank | Option | Expected gain | Cost | Legal risk |
|---:|---|---|---|---|
| 1 | **Opus labels, after Anthropic confirms in writing.** Use the existing Opus labels (overall on 5,340 passages, aspects on 1,970), or mix: Opus for overall, GPT-6.1 for aspects. | Measured in #169's twin, one seed: overall **+0.04** at 4B and 14B, aspects −0.03 at 14B and −0.01 at 4B. With one seed, neither sign is established. | USD 0. The labels exist. One email. | **Low to medium, unresolved.** The Help Center article permits it; the Usage Policy text read alone does not. Low once a written reply is in hand. |
| 2 | **Human anchor set**, 300–500 passages labelled by the user. | As training signal: 0 to +0.02. Its real value is measurement: it says whether the Opus ceiling is real and gives the non-teacher key #187 requires. | USD 0. About 6–10 hours of the user's time (estimate). | None. |
| 3 | **A second strong labeller plus GPT-6.1, agreement-weighted.** Gemini via the paid API, or GPT-6.1 re-run two more times; train on soft labels and down-weight or drop disagreements. | 0 to +0.02. Unknown for Gemini: nobody has scored it against this gold. | GPT re-runs: USD 0 and about 2–3 hours of Codex per pass. Gemini: probably under USD 20, price not checked. | Low. Same "compete" test as today for both. |
| 4 | **Open-weight labeller panel on Kaggle** (Qwen3-32B, gpt-oss-20b, Gemma 4; all Apache-2.0), merged with GPT-6.1 by Dawid–Skene. | 0 to +0.01. These are weaker than GPT-6.1, so they mostly flag doubtful rows. | USD 0. Roughly 10–20 Kaggle GPU hours (estimate, not measured). | **Lowest.** No terms on outputs at all. |
| 5 | **Find and fix label errors without a new labeller**: out-of-fold student predictions flag rows where the student confidently disagrees with GPT; relabel those at high reasoning effort or by hand. | 0 to +0.01. | USD 0. About 5 extra training runs on Kaggle for the folds. | None beyond today's. |
| 6 | **Noise-robust losses, soft labels from one labeller.** | About 0. | USD 0. | None. |

Outside the ticket's question but relevant: #169's data curve had not flattened at full size. More GPT-labelled passages may close the 0.02–0.03 gap between student and teacher. It cannot go past the teacher.

**Suggested order:** send the Anthropic email today (rank 1); label the human set meanwhile (rank 2), because every other option needs it to be measured fairly; decide the rest once the reply and the human set are in.

**One trap in rank 1.** #187 says the test's answer key must not be the models' own teacher. If Opus becomes the teacher, Opus can no longer be the key, and "gain against Opus gold" becomes agreement with the teacher. Rank 1 therefore depends on rank 2 for an honest score.

## What the provider terms say today

### Anthropic

**Usage Policy**, [anthropic.com/legal/aup](https://www.anthropic.com/legal/aup), effective **Dec 8, 2026** (#158 saw the Nov 12 version). Under "Do Not Abuse Our Platform":

> "Use outputs to train an AI model (e.g., "model scraping" or "model distillation") without prior authorization from Anthropic"

The page describes no general way to ask for that authorization. It names application programmes only for life sciences and cyber work, and gives usersafety@anthropic.com for reporting harmful outputs.

**Consumer Terms**, [anthropic.com/legal/consumer-terms](https://www.anthropic.com/legal/consumer-terms), effective **Oct 8, 2025**, unchanged since #158. §3 item 2 bars use "To develop any products or services that compete with our Services … to develop or train any artificial intelligence or machine learning algorithms or models". §4: "Subject to your compliance with our Terms, we assign to you all of our right, title, and interest—if any—in Outputs."

**Commercial Terms**, [anthropic.com/legal/commercial-terms](https://www.anthropic.com/legal/commercial-terms), effective **Jun 17, 2025**, D.4: "Customer may not and must not attempt to (a) access the Services to build a competing product or service, including to train competing AI models or resell the Services except as expressly approved by Anthropic". The page does not say how approval is given. These terms do not govern the existing labels (#158).

**Help Center article**, ["Can I use my Outputs to train an AI model?"](https://support.claude.com/en/articles/12326764-can-i-use-my-outputs-to-train-an-ai-model), page metadata `dateModified` 2026-03-16. I read the full text. The parts that matter:

> "We prohibit customers from using our services to train or develop AI models without our written permission."

> "You can use Claude's Outputs to train models that don't compete with Anthropic's own models. This includes creating specialized classifiers and tools such as: Sentiment analysis tools; Content categorization systems; Summarization tools; Information extraction tools; Semantic search tools; Anomaly detection tools"

> "Our Terms do not allow the use of Outputs to train models that are competitive with Anthropic's own. … Uses that are prohibited include: General purpose chatbots; Models designed for open-ended text generation; Using Outputs as training targets for models; Reverse engineering training methods"

How I read it, with the doubts:

- **For us:** a three-class financial sentiment classifier is the article's first example of a permitted use. FinSentQwen emits class probabilities and no text.
- **Against us:**
  - The Usage Policy is the binding document and has no non-competing carve-out in its text. A help article explains policy; it may not amend it.
  - The article itself opens with "without our written permission" and lists "Using Outputs as training targets for models" as prohibited. Labels are training targets in the plain sense. The article does not reconcile that bullet with its own permitted list.
  - The article does not mention publishing the trained weights.
  - The article predates the current Usage Policy by nine months.
- **Is authorization obtainable, and how?** I found no published process, form or address for it. The Commercial Terms say "expressly approved" and stop. The practical route is a written question through Claude support, citing the article. A written reply is what turns this from an interpretation into a clearance.

**Suggested message** (replaces the #158 draft; shorter, and it asks for confirmation, not an exception):

> Subject: Confirming that a sentiment classifier trained on Claude Outputs is permitted
>
> Your Help Center article "Can I use my Outputs to train an AI model?" says Outputs may be used to train models that don't compete with Anthropic's, and lists sentiment analysis tools. The Usage Policy says training on outputs needs prior authorization. I'd like to confirm my case is covered, or request authorization if it is not.
>
> In October 2026 I used Claude Opus in Claude Code (personal account, [email]) to label about 13,000 rows of open-licence news text as positive / negative / no signal for a named company. I want to fine-tune Qwen3 (4B and 14B) as a classifier on those labels and publish the adapters on Hugging Face under Apache-2.0, crediting Claude as the labeller. The model outputs three class probabilities. It generates no text.
>
> Is this permitted? If authorization is needed, please treat this as the request.

### OpenAI

All three pages fetched today without the 403 that stopped #158.

**Terms of Use** (consumer; governs the Codex labels made on a personal ChatGPT account), [openai.com/policies/terms-of-use](https://openai.com/policies/terms-of-use/), effective **January 1, 2026**. Under "What you cannot do":

> "Use Output to develop models that compete with OpenAI."
> "Automatically or programmatically extract data or Output (defined below)."

Ownership: "you (a) retain your ownership rights in Input and (b) own the Output. We hereby assign to you all our right, title, and interest, if any, in and to Output."

This matches what the user confirmed in a browser on 2026-10-23 (#163). The "extract" bullet was not discussed in #158. Batch labelling through Codex CLI is use of an OpenAI product as built, so I don't read it as extraction, but that is my reading.

**Services Agreement** (API and business plans; does **not** govern the existing labels), [openai.com/policies/services-agreement](https://openai.com/policies/services-agreement/), effective **January 1, 2026**. §3.3(e): Customer will not "except for a Permitted Exception, use Output to develop artificial intelligence models that compete with OpenAI's products and services". §17:

> "Permitted Exception" means Customer using Output to: (a) develop artificial intelligence models primarily intended to categorize, classify, or organize data (e.g., embeddings or classifiers) if these models are not distributed or made commercially available to third parties; and (b) fine tune or customize models provided as part of OpenAI's fine-tuning or other Services

So on the API side the safe harbour for classifiers ends when the classifier is **distributed**. A published classifier is then judged on the bare "compete" test. If labelling ever moves to the paid API, this is the clause that applies.

**Usage Policies**, [openai.com/policies/usage-policies](https://openai.com/policies/usage-policies/), effective **November 20, 2026**. This is after the labels were made (Oct 23) and after #158. New text:

> "You must not use OpenAI models or their outputs to generate, prepare, select, or supply training material or signals for models that are intended as alternatives to or substitutes for OpenAI models or services."

The page lists what counts, including "Providing feedback used in training, including labels, scores, rankings, preferences, rewards, or corrections" and "Selecting, filtering, or validating training data". It adds: "They also apply when outputs from product use or evaluation are later used or supplied for those training purposes." And: "These restrictions do not prohibit uses expressly permitted by your applicable Agreement with OpenAI, including any Permitted Exception under the Services Agreement."

How I read it:

- Labels are now named outright. The test is still competition: "alternatives to or substitutes for OpenAI models or services". A news-sentiment classifier is not a substitute for a general model in any ordinary sense.
- **One real exposure.** The model cards score FinSentQwen beside GPT-6.1 and quote a much lower price per 1k passages. That framing invites the reading "a substitute for OpenAI on this task". I can't say how OpenAI would read it. Describing GPT-6.1 on the card as the labeller, not as the product being replaced, would lower the exposure.
- Any future GPT relabel (ranks 3 and 5) falls under this text from the start.

### Google (Gemini API)

**Gemini API Additional Terms of Service**, [aistudio.google.com/docs/terms](https://aistudio.google.com/docs/terms) (ai.google.dev/gemini-api/terms redirects there), effective **March 23, 2026**:

> "You may not use the Services to develop models that compete with the Services"
> "You also may not attempt to reverse engineer, extract or replicate any component of the Services … including the underlying data or models (e.g., parameter weights)."

On generated content: "Google won't claim ownership over that content." Free tier: "human reviewers may read, annotate, and process your API input and output", which is harmless for open-licence news. Paid: "Google doesn't use your prompts … or responses to improve our products".

Same shape as OpenAI's consumer clause: a "compete" test, no authorization step. The fetch gave me fragments of the restrictions section, so I have not seen whether it carries a classifier carve-out or other qualifiers. Read the section before using Gemini labels.

### Open-weight labellers

A model you run yourself is governed by its licence, not by an API's terms. These three put no condition on outputs and fit, quantised, in 2×T4 (32 GB):

| Model | Licence | Source |
|---|---|---|
| Qwen3-32B (32.8B) | Apache-2.0. The card places no limit on outputs. | [Model card](https://huggingface.co/Qwen/Qwen3-32B) |
| gpt-oss-20b (21B, "run within 16GB of memory") | Apache-2.0. No separate usage policy named on the card. | [Model card](https://huggingface.co/openai/gpt-oss-20b) |
| Gemma 4 | Apache-2.0, per the page Google labels "Gemma 4 license". The older Gemma Terms (last modified April 1, 2026) say "For Gemma 4 terms, see the Gemma 4 license" and do not list Gemma 4. | [Gemma 4 licence](https://gemma.ai/resources/apache-2/), [Gemma Terms](https://gemma.ai/resources/terms/) |

Notes:

- **Older Gemma (1–3) is different.** The Gemma Terms define "Model Derivatives" to include "any other machine learning model" made from Gemma; the fetch cut the definition off, and from memory it reaches models distilled from Gemma's outputs. Use Gemma 4 only, or read that definition first. The site also lists a "Prohibited use" page for Gemma that I did not read.
- **Hosted open-weight routes carry the host's terms.** Earlier memos found Mistral's and Cloudflare's terms pass for text-label training, and Cerebras, NVIDIA and Zhipu's do not ([fixed free-route terms](https://github.com/neoyipeng2018/nlp-wayfinder/blob/research/fixed-free-route-terms/research/fixed-free-route-terms.md), [additional vendors](https://github.com/neoyipeng2018/nlp-wayfinder/blob/research/additional-free-labeling-vendors/research/additional-free-labeling-vendors.md)). Those checks are from September 2026 and were not redone.
- **Quality is the catch.** None of these has been scored on this gold. Models of this size are unlikely to beat GPT-6.1 as single labellers. Their use is as extra votes.

## What the literature reports for a student against a noisy LLM teacher

| Finding | Source | Numbers |
|---|---|---|
| Students land at their teacher, a little under on median. | [Pangakis & Wolken, 2024](https://arxiv.org/abs/2406.17633), 14 classification tasks, 1,000 GPT-4 labels each | Median F1: GPT-4 few-shot 0.592; BERT on GPT-4 labels 0.586; BERT on human labels 0.624. Gap to the teacher 0.006, to human-label training 0.039. The student beat the teacher on single tasks (0.64 vs 0.57; 0.79 vs 0.74). |
| A student can beat the teacher by a few points, because random teacher errors do not form a pattern it can learn. | [Zhao, 2023](https://arxiv.org/abs/2312.10185), parsing, T5-base student of Code-Davinci-002 | Plain distillation: +0.9 to +3.3 F1 over the teacher. Relabelling the least consistent half of teacher labels with a peer student: a further +1.4 to +3.4. |
| Same, with noise-aware reweighting and active selection. | [Zhang et al., 2023, LLMaAA](https://arxiv.org/abs/2310.19596), NER and relation extraction, BERT student of ChatGPT, 500 LLM labels | Student over teacher: +1.5, +3.3, +7.0 F1 (mean +3.9). |
| Aspect sentiment student close to, not past, its teacher. | [Hellwig et al., 2026](https://arxiv.org/abs/2603.01778) | 49.85 vs 51.10 F1 (Rest16 ASQP). |
| A small trusted set helps a lot when noise is heavy and the trusted share is large. | [Hendrycks et al., 2018, GLC](https://arxiv.org/abs/1802.05300), SST / IMDB / Twitter with 5–25% trusted labels and synthetic noise | Area under the error curve fell from 37.4 to 23.3 (SST), 34.5 to 22.0 (IMDB), 41.9 to 18.4 (Twitter) against forward correction. |
| Noise-robust training rarely helps a pretrained LM. | [Zhu et al., 2022](https://arxiv.org/abs/2204.09371) | Noise-handling methods "do not always improve its performance, and may even deteriorate it". |
| Finding label errors with out-of-fold predictions works. | [Northcutt et al., 2021, confident learning](https://arxiv.org/abs/1911.00068) | Vision results only (CIFAR, ImageNet). No LLM-label result. |
| Repeated or multi-model inference steadies labels. | [Niimi, 2025](https://arxiv.org/abs/2504.18884), sentiment | Averaging several runs of medium models cut RMSE by 18.6% against one run of a large model. |
| Cross-LLM disagreement marks the hard items, the ones humans split on too. | [Nakamura et al., 2026](https://arxiv.org/abs/2609.22133), preprint | No training result. It argues for sending disagreements to human review. |

What this means here:

- **Student over teacher.** The reported gains come from small students far from saturation, with teachers whose errors are partly random. Our student is 0.02–0.03 **under** its teacher after two epochs on all the data. The published range, about −0.01 to +0.04, says "catch the teacher and maybe pass it by a point or two" is plausible and "close a 0.11 gap" is not.
- **Random versus systematic noise.** A student averages out random errors by itself. Re-runs, self-consistency and confidence filtering remove only that same random part. What remains is where GPT-6.1 reads the rules differently from Opus, and only a different labeller or a rules change moves that. Opus re-run against itself scores 0.96 / 0.94, so even frontier re-run noise is a few points; GPT-6.1's has not been measured.
- **The human anchor.** GLC's large gains are at 5–25% trusted data and severe synthetic noise. Ours would be about 6–10% of passages against mild noise (GPT and Opus agree on 94% of aspect rows and 84% of overall rows, #163). Expect a small training gain. Its worth is as an arbiter and a test key.
- **Soft labels and robust losses** were already ranked near zero in `specialist-gap-techniques.md`. Nothing found today changes that.

## How each option would run

1. **Opus labels (rank 1).** Nothing to compute until the reply comes. #169's twin used the masked cells, so it has not tested the full mix. The clean experiment is one extra training cell: Opus overall + GPT aspects against the shipped all-GPT recipe, three seeds at 4B (about 1.2 Kaggle hours per seed). Aspects from Opus exist for only 1,970 passages, so an all-Opus model would need a relabel of the other 3,370.
2. **Human anchor (rank 2).** Draw passages weighted toward GPT–Opus disagreements, label blind with the same rules file, five columns each. Report GPT vs human and Opus vs human. If Opus is not clearly closer to the human than GPT is, the "ceiling" is mostly Opus agreeing with itself and rank 1 loses most of its value.
3. **Agreement weighting (rank 3).** Two more GPT-6.1 passes at about 214 batches each (#163 throughput), or one Gemini pass. Fit Dawid–Skene with the human set as known labels, as in `weak-supervision-label-model-selection.md`, and train on the posterior.
4. **Open-weight panel (rank 4).** One Kaggle kernel per model with 4-bit weights. Throughput is not measured; test on 100 passages first.
5. **Error hunting (rank 5).** Five-fold out-of-fold predictions from the 4B recipe; relabel the rows where the student is confident and disagrees.

## Not verified

- **Whether Anthropic will confirm.** No authorization process is published. The reading of the Help Center article is mine.
- **Gemini's full restrictions section**, any Gemini price, and Gemini's quality on this task.
- **The Gemma "Prohibited use" page**, and the full "Model Derivatives" definition in the older Gemma Terms.
- **Hosted-route terms** from the September memos were not re-fetched.
- **Kaggle throughput** for a 32B labeller, and every hour figure marked "estimate".
- **Every expected gain** except the #169 twin numbers, which are one seed each.
- **Whether Codex use on a personal ChatGPT plan is governed only by the consumer Terms of Use.** The Services Agreement's scope sentence does not name Codex; #161 assumed the consumer terms apply.
- **Paper figures** were read from arXiv HTML through a summarising fetch tool, not from the PDFs. The GLC differences are computed from its Table 2 as the tool reported it.
