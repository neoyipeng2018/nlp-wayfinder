# Look-ahead leakage when an LLM labels old news

Research for issue #196 (parent map #193). Date of research: 2026-12-10.

**Question.** An LLM teacher labels news from 2010-2025 and knows what occurred later. How large is the leakage for labels that are true in the text (stated driver of a move; direction and stage of a theme)? Which controls does the literature recommend? How long is a clean test window for the teachers available in December 2026?

Each claim has a source. Text marked **(inference)** is a conclusion of this note, not a statement from a source.

## Short answer

1. **Leakage is real and measured for forecasts.** Models recall data before their cutoff almost exactly, and they can find the date of a headline. This recall goes to zero after the cutoff.
2. **For labels read from the text, measured leakage is small, but no study measured our label types.** The nearest evidence is sentiment labels on company news: labels from raw text and from fully masked text agree more than 90% of the time. No source measures "stated driver" or "theme stage" labels on macro news. This is a gap.
3. **Only one control is accepted without dispute: test on text dated after the teacher's training cutoff.** Prompt instructions do not work. Masking gives mixed results and removes information. Point-in-time models are clean but small.
4. **The clean window is short.** For the current frontier teachers (cutoff June 2026) it is approximately 5 months. For the oldest capable teachers that are still served, it is approximately 15 to 30 months, and most of these models are retired in the first months of 2027.
5. **Recommended for the map (inference):** fix the post-cutoff window as the primary test. Use the 2010-2025 history as a secondary result with a leakage warning. Add two placebo checks (section 5).

## 1. How large is the measured leakage

### 1.1 Recall of facts and dates (forecast tasks)

Lopez-Lira, Tang and Zhu, "The Memorization Problem" ([arXiv 2504.14765v2](https://arxiv.org/html/2504.14765v2)), tested GPT-4o (`gpt-4o-2024-08-06`, cutoff October 2023 as given in the paper):

| Test | Before cutoff | After cutoff |
|---|---|---|
| S&P 500 daily level, no context: error (MAPE) | 0.61% | 16.87% |
| S&P 500 direction accuracy | 80.58% | 45.70% |
| 10-year Treasury rate: error (MAE) | 0.06 | 0.48 |
| Date of a WSJ front-page headline: correct year | 98.45% | 28.81% |
| Date of a WSJ headline: correct month and year | 90.38% | 20.71% |
| Date of a WSJ headline: mean error in days | 9.52 | 414.54 |

The headline-date result is the important one for this project. A teacher that reads a passage with no date can usually find the month. Then it can know what occurred next.

Gao, Jiang and Yan, "Detecting Lookahead Bias in LLM Forecasts" ([arXiv 2512.23847v2](https://arxiv.org/html/2512.23847v2)), tested Llama-3.3-70B (December 2023 cutoff as given in the paper). They measure "Lookahead Propensity" (LAP): the probability that the model recalls the outcome from the firm and date only.

- Stock news 2012-2023: mean LAP 0.414. In 2024 (after cutoff): approximately 7 x 10^-6, maximum below 10^-4.
- LAP is highest in salient periods. The yearly mean is approximately 0.88 in 2020.
- A rise of one standard deviation in LAP adds approximately 32% to the measured predictive effect of the LLM signal (interaction t = 3.64). After the cutoff the interaction is not significant (t = 1.06).

Sarkar and Vafa, "Lookahead Bias in Pretrained Language Models" ([ICML 2025 listing](https://icml.cc/virtual/2025/48685); NBER conference version dated 2024), find look-ahead bias in two tasks: risk factors predicted from earnings calls, and election winners predicted from candidate biographies. The numbers in this paper were not read (the PDF did not load), so this note gives no figures from it.

### 1.2 Evidence that the effect is small in news-label tasks

- **Entity Neutering** (Engelberg, Manela, Mullins, Vulicevic, SSRN 2025). An LLM agent masks and rewrites each article until a second LLM cannot name the company. On more than 500,000 news articles, sentiment from raw text and from neutered text agrees more than 90% of the time, with similar return prediction. The authors read the difference as an upper bound on look-ahead bias. *Source quality: abstract only, from a seminar listing found by search. The paper and its author list were not read directly.*
- **He, Lv, Manela and Wu, "Chronologically Consistent Large Language Models"** ([arXiv 2502.21206v3](https://arxiv.org/html/2502.21206v3)). Models trained only on text available at each date give a news long-short Sharpe ratio of 4.92 (ChronoGPT) and 4.80 (ChronoBERT). Llama 3.1, which has seen the future, gives 4.90. The differences are not significant (p = 0.547 and 0.315). Sample: January 2008 to July 2023. The authors conclude that look-ahead bias is "modest" in this task, and that it is "model and application-specific".
- **Glasserman and Lin** ([arXiv 2309.17322](https://arxiv.org/html/2309.17322v1)). GPT-3.5 sentiment on headlines with company names removed did better in-sample (30.97 against 25.08 basis points per day, p = 0.066), not worse. They conclude that a "distraction effect" (general knowledge of the company disturbs the reading of the text) is larger than look-ahead bias.
- **Wu, Yang, Ying and Zhou, "Anonymization and Information Loss"** ([arXiv 2511.15364](https://arxiv.org/html/2511.15364v1)). They find no evidence that look-ahead bias inflates sentiment signals before the cutoff, and they find that masking loses information (section 3.3).

### 1.3 Does this apply to text-true labels?

- The econometric framework of Ludwig, Mullainathan and Rambachan ([arXiv 2412.07031](https://arxiv.org/abs/2412.07031)) separates two uses. **Prediction** needs "no training leakage" between the training data of the LLM and the sample. **Estimation** (the LLM measures a concept in text for later analysis) needs a small validation sample with trusted labels. Our reader is an estimation use, but its scores go into a backtest. Thus the full pipeline is a prediction use and has the leakage condition. **(inference)**
- All the measured numbers above are for company news and sentiment or forecasts. **No source measures leakage in a "stated driver" label or a "theme stage" label on macro news.**
- Reasons to think the risk is not zero for our labels **(inference)**:
  - Macro events are the most salient text in training data, and recall is highest for salient periods (LAP 0.88 in 2020).
  - The teacher can date a passage (98% correct year), so removal of the date does not hide the period.
  - The *stage* label (escalates / continues / eases / resolved) is a judgment. A teacher that knows a theme ended in the next month can move a borderline passage to "eases". This is exactly the signal that the exit test looks for, so a small bias here makes a false lead.
  - The *driver* label is more safe when the passage states the cause in words. It is less safe when the passage is vague and the teacher fills the gap with the later accepted story.
- The error can also go in the opposite direction. Glasserman and Lin show that background knowledge can make labels worse, not better.

## 2. Controls in the literature

| Control | What the sources say | Verdict for this map |
|---|---|---|
| **Test after the cutoff** | "Reliable evaluation ... can only be conducted using data after their knowledge cutoff dates" (Lopez-Lira et al.). Recall and LAP go to approximately zero after cutoff (Lopez-Lira et al.; Gao et al.). Ludwig et al. and Wu et al. recommend the same. | Use as the primary test. |
| **Point-in-time models** | Sarkar and Vafa recommend models with training text only from before the analysis period. ChronoBERT / ChronoGPT have one model for each year from 1999 (He et al.). DatedGPT has twelve 1.3B models, cutoffs 2013-2024, not released at the date of the paper ([arXiv 2603.11838](https://arxiv.org/html/2603.11838v1)). | Clean, but the models are small and weaker readers. Possible as a second labeler for a check, not as the teacher. **(inference)** |
| **Masking of names and dates** | Mixed. Entity Neutering brings company recognition to chance level. But Lopez-Lira et al. find that GPT-4o names the company in 100% of masked Apple, Meta and Microsoft calls and gives the correct quarter 93.2% of the time for Apple. Wu et al.: masking cuts the sentiment coefficient from 2.331 to 0.775 in a direct comparison and "the costs of anonymization may outweigh its benefits". | Do not use as the primary control. For macro news the entities (Fed, OPEC, tariffs) are the theme itself, so masking removes the label content. **(inference)** Use it only as a diagnostic (section 5). |
| **Prompt instruction ("do not use later knowledge")** | Fails. With a false cutoff of 2010 in the system prompt, GPT-4o still gave 98% accuracy after 2010 (Lopez-Lira et al.). Sarkar and Vafa also report the limits of prompt methods. | Do not rely on it. |
| **Placebo and diagnostic tests** | Gao et al.: interact the signal with LAP; a positive interaction shows contamination; repeat after cutoff as placebo. Lopez-Lira et al.: run a recall test in each research setting; a pass is only a lower bound. Wu et al.: the gap between raw and masked labels is a measure. | Use (section 5). |
| **Logit adjustment at inference** | Merchant and Levy ([arXiv 2512.06607](https://arxiv.org/abs/2512.06607)) steer a large model with two small fine-tuned models. Abstract only; no numbers checked. | Needs access to logits. Not possible with API teachers. |

## 3. Model cutoff dates (teachers available in December 2026)

Rule used: the clean window starts after the **later** of the two dates that the vendor gives. The window ends on 2026-12-10. All months are approximate.

One more caution: the vendor date is not exact. Cheng et al., "Dated Data" ([arXiv 2403.12958](https://arxiv.org/abs/2403.12958)), show that the effective cutoff of a model can be different from the reported cutoff for each source. And fine detail thins out before the cutoff. A buffer of 1 to 3 months after the training-data cutoff is prudent. **(inference)**

### 3.1 Anthropic (verified from [models overview](https://platform.claude.com/docs/en/about-claude/models/overview), the model pages, and [model deprecations](https://platform.claude.com/docs/en/about-claude/model-deprecations))

| Model | Reliable knowledge cutoff | Training data cutoff | Clean window to 2026-12-10 | Retirement |
|---|---|---|---|---|
| Fable 5.2, Opus 5.5, Sonnet 5.5, Haiku 5.5 | Jun 2026 | Jun 2026 | ~5 months | Not sooner than Sep-Nov 2027 |
| Opus 5 | May 2026 | May 2026 | ~6 months | Not sooner than 2027-07-24 |
| Opus 4.8, Opus 4.7, Sonnet 5 | Jan 2026 | Jan 2026 | ~10 months | Not sooner than Apr-Jun 2027 |
| Sonnet 4.6 | Aug 2025 | Jan 2026 | ~10 months | Not sooner than 2027-02-17 |
| Opus 4.6 | May 2025 | Aug 2025 | ~15 months | Not sooner than 2027-02-05 |
| Opus 4.5 | May 2025 | Aug 2025 | ~15 months | **2027-01-22** (deprecated) |
| Haiku 4.5 | Feb 2025 | Jul 2025 | ~16 months | Not sooner than 2026-10-15 (date is past; still active) |

Not checked: Fable 5 / 5.1 and Mythos pages (**unverified**).

### 3.2 OpenAI (verified from the [models page](https://developers.openai.com/api/docs/models), model pages and [deprecations](https://developers.openai.com/api/docs/deprecations))

| Model | Knowledge cutoff | Clean window | Shutdown |
|---|---|---|---|
| GPT-6.2 Sol, GPT-6.1 Terra | 2026-06-01 | ~6 months | none listed |
| GPT-6.2 Astra, GPT-6 Luna | 2026-05-18 | ~6.5 months | none listed |
| GPT-5.1 (`gpt-5.1-2025-11-13`) | 2024-09-30 | ~26 months | 2027-04-01 |
| GPT-4.1 (`gpt-4.1-2025-04-14`) | 2024-06-01 | ~30 months | 2027-01-14 |
| GPT-4o (`gpt-4o-2024-08-06`) | Oct 2023, from Lopez-Lira et al. only; vendor page not checked (**unverified**) | ~37 months | 2027-01-14 |
| GPT-5, o3 | not checked (**unverified**) | - | 2026-12-11 (not usable) |

### 3.3 Google (from [the Gemini model pages](https://aistudio.google.com/docs/models))

| Model | Knowledge cutoff | Clean window | Shutdown |
|---|---|---|---|
| Gemini 2.5 Flash-Lite | January 2025 | ~22 months | none listed |
| Gemini 4 Carbon | not found on the model page (**unverified**) | unknown | - |
| Gemini 3.1 Pro (preview) | not found on the model page (**unverified**) | unknown | - |
| Other Gemini 3.x / 4 models | not checked (**unverified**) | unknown | - |

### 3.4 Open-weight models

- Llama-3.3-70B: December 2023, as given by Gao et al. The Meta model card was not checked (**unverified from primary documentation**). Open weights have no retirement date.
- Qwen3 and other open models: cutoff **unverified**. Not checked.

## 4. What this means for the clean test window

1. **The map's history (2010-2025) is almost fully before the cutoff of each capable teacher.** With Opus 4.5 / 4.6 (training data to August 2025), only September-December 2025 is clean: approximately 4 months. With the current frontier models, zero months of 2010-2025 are clean.
2. **The clean window is mostly 2026**, and it needs news from 2026. The map says that the 2026 RSS collection is "not ready". This collection is now more important than its status shows. **(inference)**
3. **Largest clean windows with a strong teacher:** approximately 15 months (Opus 4.5 / 4.6: September 2025 to now). GPT-4.1 gives approximately 30 months and GPT-5.1 approximately 26 months, but these are older models and they shut down on 2027-01-14 and 2027-04-01.
4. **A clean window of 15 months holds few trend ends.** Positions are held for weeks to months (assumed in the map). In 15 months each market gives only a small number of independent trend-exit events. The test must pool many markets, and the pass rule must allow for a small sample. **(inference; no source gives a number for this)**
5. **Deadlines.** The labeling runs with Opus 4.5 must end before 2027-01-22, and with GPT-4.1 before 2027-01-14. Opus 4.6 is not retired sooner than 2027-02-05. After a model is retired, its labels cannot be made again.
6. **There is a trade.** An older teacher gives a longer clean window but is a weaker reader. A newer teacher reads better but has a short clean window. The window also grows with time: each month of new news after December 2026 is clean for all the models in the tables.

## 5. Recommended design for the fixed test (inference)

These steps follow from the sources but are not from one source.

1. **Primary result = post-cutoff window only.** Fix the teacher and its training-data cutoff before the run. Add a buffer of 1 to 3 months. Read the pass rule only on this window.
2. **Secondary result = 2010-2025 history**, reported apart and marked "can contain leakage". Use it for power and for design of the signal layer, not for the call.
3. **Two-vintage placebo.** Label the same passages from the period after an old teacher's cutoff (for example September 2025 to May 2026) with the old teacher (cannot know the future) and with a new teacher (knows the future). If the stage labels of the new teacher lead prices more than those of the old teacher on the same passages, that difference is leakage. This is the label-level form of the vintage comparison in He et al.
4. **Pre/post comparison.** If the overlay's lead is clearly larger before the cutoff than after it, treat the difference as leakage (the logic of the placebo in Gao et al.).
5. **Date-recall diagnostic.** Ask the teacher for the date of each passage (the Lopez-Lira et al. test). Compare the result of the overlay on passages that the teacher can date and cannot date.
6. **Masked-label diagnostic.** On a sample, mask dates and names, label again, and measure the agreement with the raw labels (Entity Neutering logic). Low agreement on the stage label is a warning. Do not use masked text for the main run.
7. **Prompt and input rules.** Give only the passage and the label definitions. Ask for the text span that supports each label; reject a label with no span. Do not give the passage date if the label does not need it. These rules decrease the risk but no source shows that they remove it.
8. **Human validation sample** (Ludwig et al.). A person who labels old news also knows the outcome, so this sample measures label quality, not leakage.

## 6. Limits of this research

- Sarkar and Vafa: abstract only. Entity Neutering: abstract through a search result only. Merchant and Levy: abstract only.
- The long HTML papers were read through an automatic reader that stops at 100,000 characters; later tables were not read.
- No source measures leakage for macro news, for a "stated driver" label, or for a "theme stage" label.
- The claim that masking is not practical for macro themes is an inference.
- Cutoff dates marked **unverified** were not confirmed from vendor documentation.

## Sources

- Lopez-Lira, Tang, Zhu. The Memorization Problem: Can We Trust LLMs' Economic Forecasts? https://arxiv.org/abs/2504.14765
- Gao, Jiang, Yan. Detecting Lookahead Bias in LLM Forecasts. https://arxiv.org/abs/2512.23847
- Sarkar, Vafa. Lookahead Bias in Pretrained Language Models. https://icml.cc/virtual/2025/48685 (SSRN 4754678)
- Glasserman, Lin. Assessing Look-Ahead Bias in Stock Return Predictions Generated By GPT Sentiment Analysis. https://arxiv.org/abs/2309.17322
- He, Lv, Manela, Wu. Chronologically Consistent Large Language Models. https://arxiv.org/abs/2502.21206
- Wu, Yang, Ying, Zhou. Anonymization and Information Loss. https://arxiv.org/abs/2511.15364
- Engelberg, Manela, Mullins, Vulicevic. Entity Neutering. SSRN, 2025 (abstract through seminar listing: https://negocios.uchile.cl/events/seminario-academico-entity-neutering/)
- Ludwig, Mullainathan, Rambachan. Large Language Models: An Applied Econometric Framework. https://arxiv.org/abs/2412.07031
- Cheng et al. Dated Data: Tracing Knowledge Cutoffs in Large Language Models. https://arxiv.org/abs/2403.12958
- Yan, Tang, Gao, Jiang, Lu. DatedGPT. https://arxiv.org/abs/2603.11838
- Merchant, Levy. A Fast and Effective Solution to the Problem of Look-ahead Bias in LLMs. https://arxiv.org/abs/2512.06607
- Anthropic model documentation. https://platform.claude.com/docs/en/about-claude/models/overview and https://platform.claude.com/docs/en/about-claude/model-deprecations
- OpenAI model documentation. https://developers.openai.com/api/docs/models and https://developers.openai.com/api/docs/deprecations
- Google Gemini model documentation. https://aistudio.google.com/docs/models
