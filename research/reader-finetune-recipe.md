# Fine-tune recipe for the 4B reader

**Retrieval date:** 2026-12-10
**Scope:** Research for [Find the best fine-tune recipe for a 4B open model](https://github.com/neoyipeng2018/nlp-wayfinder/issues/213), under the map [Decide if news themes can time trend exits](https://github.com/neoyipeng2018/nlp-wayfinder/issues/193). It builds on [Screen candidate models on dev](https://github.com/neoyipeng2018/nlp-wayfinder/issues/142), [Find label sources that can lift the models past the GPT-6.1 teacher](https://github.com/neoyipeng2018/nlp-wayfinder/issues/189), [Prove or make FinSentQwen top in class](https://github.com/neoyipeng2018/nlp-wayfinder/issues/187) and the memo `research/specialist-gap-techniques.md` on its branch. It does not repeat them. Bidirectional attention is not in this memo. It has its own ticket.
**Sources:** Papers, model cards and official pages. No model was trained. No model call was made.
**How the sources were read:** A fetch tool read each page and gave a report. The tool cuts a page at 100,000 characters. The section [What was read](#what-was-read) gives the read level of each source. Open a link before you rely on a number.

## Answer

1. **The best recipe in 2026 is a plain recipe.** Use vanilla LoRA on a 4-bit base, on all linear layers, with a tuned learning rate. Read the label in one forward pass. Three 2026 studies show that the LoRA variants give no gain when the learning rate is tuned.
2. **Tune the learning rate first.** It is the largest proven lever in the adapter. Different methods need learning rates that differ by a factor of 10.
3. **The largest possible gain is in the training target, not in the adapter.** The options are soft labels from the panel and a reason that the model writes after its label. The evidence is from small models, thus test them on dev.
4. **Qwen3-4B stays the base.** No source shows a large and proven gain from Qwen3.5-4B, Gemma 4 E4B or Phi-4-mini after a fine-tune.
5. **No technique here lifts the student above the teacher.** All gains in this memo are small. They move the student nearer to its labels. The label quality stays the limit (#189).
6. **Use three seeds or more for each comparison.** The one-seed noise on dev is about 0.01 (#142). Most gains below are of that size.

## Default recipe

One fit of Qwen3-4B took 3.3 hours on a T4 (#142). This memo uses that as "one fit".

| Part | Default | Reason |
|---|---|---|
| Base | Qwen3-4B, causal, thinking off | Settled base. See [Base model](#base-model-check). |
| Precision | 4-bit NF4 with double quantisation (QLoRA) in training and in inference | NF4 matches 16-bit after the fine-tune ([QLoRA](https://arxiv.org/abs/2305.14314)). It fits a T4. |
| Adapter | Vanilla LoRA | The variants give no proven gain. See [Adapter](#adapter-and-optimiser). |
| Target modules | All linear layers in each block: attention and MLP | Necessary to match a full fine-tune ([QLoRA](https://arxiv.org/abs/2305.14314)). The MLP layers give most of the gain ([Biderman et al., 2024](https://arxiv.org/abs/2405.09673)). |
| Rank and alpha | r = 16, alpha = 32, dropout 0.05 | Rank has little effect when all layers have an adapter (QLoRA). Alpha = 2r is the Biderman rule. |
| Learning rate | 1e-4 (the value from #142), linear or cosine decay, short warmup | Sweep it first. See test 1. |
| Read-out | One forward pass. Take the last token. Use a softmax on the class tokens only, or a linear head on the last hidden state. | A head is equal to or better than generated text in the evidence, and it is faster. See [Objective](#training-objective). |
| Two jobs | One adapter. Each job has its own prompt and its own class set. | Lowest daily cost. The evidence is weak, thus see test 5. |
| Loss | Cross-entropy. Use the full vote vector as the target when panel votes exist. | Free. See [Objective](#training-objective). |
| Rare classes | No special loss. Correct the class prior on the logits and tune the decision rule on dev. | The earlier memo gives the evidence (logit adjustment). |
| After training | One temperature for each job, fitted on dev. Thresholds tuned on dev. | Cheap. The earlier models had ECE 0.007 (#187), thus expect a small change. |
| Seeds | Three seeds. Report the mean and the range. | The noise is as large as most gains. |

## Options to test on dev

The order is by expected gain for each GPU hour. Each gain is my estimate, unless the row names a source. Macro-F1 on dev is the measure.

| Order | Test | Evidence | Expected gain | Cost on Qwen3-4B |
|---:|---|---|---|---|
| 1 | **Learning-rate sweep**: 5e-5, 1e-4, 2e-4, 4e-4. Keep the batch size constant. | With a tuned rate, 5 LoRA methods are within 1–2% of each other on 0.6B, 1B and 7B models ([Lee et al., 2026](https://arxiv.org/abs/2602.04998)). LoRA is more sensitive to the rate than a full fine-tune; other rates did not reach 90% of the best score (Biderman, 7B). | 0 to +0.02. A bad rate can cost more than that. | 3 more fits, one seed each. Then 2 more seeds at the best rate. |
| 2 | **Soft labels against hard labels**, if panel votes or teacher log-probabilities exist. | Soft labels beat hard labels "in most cases" for pretrained models (WRENCH, in the earlier memo). An industry report gives +10% AUCPR on three classifiers; it does not name the student ([Superhuman, 2026](https://blog.superhuman.com/soft-label-distillation-pipeline/)). | 0 to +0.02. Better calibration is more probable than better F1. | 1 fit. No new labels. |
| 3 | **Reason after the label.** Train the model to write the label and then a short reason from the teacher. At inference, read only the label token. | With LoRA on a 400M decoder, a reason after the verdict adds 4.0 points and closes the gap to a full fine-tune; an empty sentence of equal length adds nothing ([Alderete et al., 2026](https://arxiv.org/abs/2610.33813), abstract). With rationales as a second task, T5-220M gains +1.1 to +6.0 accuracy at full data on 4 tasks ([Hsieh et al., 2023](https://arxiv.org/abs/2305.02301)). | 0 to +0.03. No evidence at 4B. | 1 fit, approximately 1.2 to 1.5 times longer because of the longer target. The teacher must supply reasons. No added inference cost. |
| 4 | **Three-seed logit average.** | LoRA ensembles of 5 give better accuracy and calibration on a 13B model; the base loads once and each adapter is approximately 30 MB ([Wang et al., 2023](https://arxiv.org/abs/2310.00035)). No number against one adapter is in the text. | Less than +0.01 in the mean. Lower variance. | No new fit after test 1. Inference cost is 3 times higher. Use it only if the daily cost permits. |
| 5 | **One adapter for two jobs against two adapters.** | A shared adapter can cause negative transfer, and separate adapters are the simple cure ([Ostapenko et al., 2024](https://arxiv.org/abs/2405.11157), search extract only). No controlled test on LLM classification was found. | −0.01 to +0.01. | 2 more fits. Two adapters on one base add almost no memory. |
| 6 | **Rank 64**, alpha 128. | Ranks 16–64 were not sufficient for code tasks at 7B (Biderman). Rank had no relation to the result on QLoRA tasks. Classification is a simpler task. | Approximately 0. | 1 fit, a little slower. |
| 7 | **Qwen3-Embedding-4B as the start point**, causal, last-token pooling, with a linear head. | The checkpoint comes from Qwen3 with contrastive training on approximately 150M pairs. MTEB English classification: 4B 89.84, 8B 90.43 ([Zhang et al., 2025](https://arxiv.org/abs/2506.05176)). No controlled test against the base model was found. | Not known. Possibly a faster fit. | 1 fit, same cost. Only possible with a head, not with class tokens. |
| 8 | **Qwen3.5-4B as the base.** | See [Base model](#base-model-check). | Not known. | 1 fit and new code paths. Test it last. |

## Techniques to drop

| Technique | Reason |
|---|---|
| DoRA | No supported gain in 7 audited cells; it fails at high rates and high rank ([Lee and Kim, AACL 2026](https://aclanthology.org/2026.aacl-short.32/), abstract). On Llama 3.1 8B financial tasks, DoRA averaged 69.53 against 74.74 for LoRA ([FinLoRA](https://arxiv.org/abs/2505.19819)). It is also slower in training. |
| rsLoRA | It only changes the scale at high rank. At 7B, 3 of 10 seeds became worse at alpha/√r = 4 (AACL audit). FinLoRA: 73.82 against 74.74. At r = 16 it is a learning-rate change, and test 1 covers that. |
| PiSSA, MiLoRA, other initialisations | Same peak as LoRA after a rate sweep (Lee et al.). The PiSSA gain on GSM8K reverses at 7B: −1.58 points, p ≈ 0.004 (AACL audit). PiSSA also needs a different rate. |
| AdaLoRA | Fails because of its schedule (AACL audit). |
| Full fine-tune | It does not fit a 16 GB T4 at 4B. LoRA at rank 128 was approximately equal to a full fine-tune for instruction tuning at 8B ([FinDaP](https://arxiv.org/abs/2501.04961)). On a 400M model, a 2–3 point gap closed when both rates had the same search (Alderete et al., abstract). |
| Domain-adaptive or continued pretraining | LoRA is poor at continued pretraining (Biderman: 0.224 against 0.263 on HumanEval after 20B tokens). At 8B it needs a full fine-tune and mixed general data, or the model forgets instructions (FinDaP: MT-Bench fell from 7.9 to approximately 1). News gains were +0.0 and +1.6 on a much smaller encoder (Gururangan, in the earlier memo). The cost is high and the gain is not proven. |
| Label smoothing | It removes the class-similarity signal that distillation uses ([Müller et al., 2019](https://arxiv.org/abs/1906.02629), abstract). Soft labels and a temperature do its job better. |
| Focal loss, class-weighted loss | Results conflict between studies (search extracts only). The Henning survey abstract gives no winner. Prior correction and thresholds are free and reversible. |
| Noise-robust losses | Approximately zero gain (#189). |
| SetFit or a contrastive stage | It is a method for few labels ([Tunstall et al., 2022](https://arxiv.org/abs/2209.11055), abstract). The reader has thousands of teacher labels. No evidence of a gain there. |
| Layer-wise learning-rate decay | No study of it with LoRA on a decoder was found. Its evidence is from full fine-tunes of encoders. |
| Generated label text with thinking | Slower with no gain: 2.49 against 11.37 training samples per second and 3.54 against 4.54 at inference on a 1B model ([Yousefiramandi and Cooney, 2025](https://arxiv.org/abs/2512.12677)). Prompts were also more brittle. |
| Verbalised confidence from one teacher as a soft label | LLM confidence is badly calibrated: mean ECE 0.40 ([2605.11954](https://arxiv.org/abs/2605.11954)). In the Superhuman report it was worse than log-probabilities. |
| Weight averaging of seed adapters (model soup) | The evidence is from full fine-tunes of image models with one start point ([Wortsman et al., 2022](https://arxiv.org/abs/2203.05482), abstract). LoRA adapters from different seeds have different random starts. Use the logit average. |
| A new quantisation after training | See [After training](#after-training). |

## Adapter and optimiser

- **LoRA variants.** [Lee et al., 2026](https://arxiv.org/abs/2602.04998) compared LoRA, DoRA, PiSSA, MiLoRA and Init[AB] on Qwen3-0.6B, Gemma-3-1B and Llama-2-7B. The tasks were mathematics and code, not classification. With a rate sweep from 1e-6 to 1e-3, the peaks were within 1–2%. On Gemma-3-1B the range was 20.46 to 20.98. The paper says that the rate is more critical than the batch size. A second paper found that the batch size alone can move the result by more than 10%, and that tuned vanilla LoRA matches PiSSA and MiLoRA ([Lee and Lee, 2026](https://arxiv.org/abs/2602.09492), Llama-2-7B).
- **Audit with paired seeds.** [Lee and Kim, AACL 2026](https://aclanthology.org/2026.aacl-short.32/) audited DoRA, PiSSA, AdaLoRA and rsLoRA on models from 125M to 7B. Only 2 of 15 confirmed cells kept their gain, and 4 reversed. The instability follows the effective rate lr × alpha/√r. Below approximately 5e-4 on BERT-base, all 40 runs were stable. The default here uses the standard scale alpha/r = 2. rsLoRA with the same settings uses alpha/√r = 8, which gives 1e-4 × 8 = 8e-4 and is above that boundary. The authors call the boundary "calibrated, not universal". How the audit applies the formula to standard LoRA was not read. Thus include a low rate in test 1.
- **LoRA against a full fine-tune.** [Biderman et al., 2024](https://arxiv.org/abs/2405.09673) used Llama-2-7B. For instruction tuning, LoRA at rank 256 matched the full fine-tune (0.498 against 0.497 on HumanEval; 0.634 against 0.642 on GSM8K). Low ranks were behind on code. LoRA forgot less. The best LoRA rate was approximately 10 times the full fine-tune rate. Attention-only adapters were worse than MLP or all modules.
- **4-bit training.** [QLoRA](https://arxiv.org/abs/2305.14314): NF4 with double quantisation matched 16-bit on T5 from 80M to 11B (for example 55.3 against 55.4 at 3B) and on LLaMA MMLU (mean 53.1 against 53.0). LoRA on query and value only did not match a full fine-tune. Dropout 0.05 helped at 7B and 13B.
- **Financial tasks.** [FinLoRA](https://arxiv.org/abs/2505.19819) used Llama 3.1 8B. LoRA 8-bit r = 8 scored 74.74, QLoRA 4-bit r = 4 scored 74.29, rsLoRA 73.82 and DoRA 69.53. The settings were not tuned for each method, and precision and rank changed together. Thus it shows that the variants are fragile, not that they are worse at their best.
- **Cost.** All defaults are one line each in PEFT. The current code already does a 4-bit LoRA fit (#142).

## Training objective

- **Head against generated text.** [Yousefiramandi and Cooney, 2025](https://arxiv.org/abs/2512.12677) used 4-bit LoRA on models from 1B to 8B and two patent datasets of approximately 1,500 training examples. On the single-label set, the head on the last token gave 0.860 on Llama-3.2-3B against 0.828 for generated labels. Mistral-7B went the other way (0.826 against 0.853). On the multi-label set, generation was a little better. The differences are near the noise for 400 test examples. [Li et al., 2023](https://arxiv.org/abs/2310.01208) used LLaMA-2-7B with LoRA and a head: 91.87 on Twitter financial news against 68.72 for instruction tuning and 90.95 for RoBERTa-large. Last-token pooling was the best pooling with the causal mask (96.67 against 55.92 for the mean on SST2). The instruction-tuned baseline there is weak.
- **Class tokens in one pass.** [SALSA](https://arxiv.org/abs/2510.22691) maps each class to one token and takes the softmax on those logits. On Llama 3.3 70B with LoRA r = 8 it beat RoBERTa-large on 7 GLUE tasks (for example MNLI 92.8 against 90.2). The paper gives no number against a linear head. It gives no calibration measure. After the fine-tune, the choice of class tokens changed RTE by only 94.0–95.4.
- **Verdict.** Both forms need one forward pass and give probabilities. No source shows a clear difference between them. Use the form that the code has. Class tokens make one adapter for two jobs simpler. A head is necessary for the embedding start point.
- **Soft labels.** See test 2. The [2605.11954](https://arxiv.org/abs/2605.11954) study trained BERT on verbalised confidence. It reports calibration only: ECE fell from 0.403 to 0.228. It has no hard-label baseline and no accuracy. Thus it does not prove an F1 gain.
- **Reasons.** See test 3. Both sources use models below 1B. The Hsieh gain is against plain fine-tuning with gold labels, and the largest gains were with little data.
- **Two jobs in one model.** No controlled result on LLM classification was found. The driver job and the theme-state job use the same text domain, thus transfer is plausible. Test 5 decides.

## Pretraining before the fine-tune

- **Continued pretraining.** [FinDaP](https://arxiv.org/abs/2501.04961) trained Llama3-8B on approximately 6B financial tokens with a full fine-tune. The full recipe lifted FPB from 73.09 to 91.13. That number is against the base model with no fine-tune. The paper gives no number for the added gain above task tuning in its text. With continued pretraining, a full fine-tune was significantly better than LoRA. That does not fit a T4.
- **Embedding start point.** [Qwen3 Embedding](https://arxiv.org/abs/2506.05176) keeps causal attention and takes the last-token state. Thus it is not a bidirectional method and it is in the scope of this ticket. No source compares it with the base model as a start for a classification fine-tune. It is test 7.

## After training

- **Temperature.** One scalar for each job, fitted on dev. In one RTE test, temperature scaling cut the ECE of a LoRA model from 11.92% to 6.17% ([2405.16747](https://arxiv.org/abs/2405.16747), search extract only). A temperature fitted on dev can fail on new text, thus check it on a later dev slice.
- **Seeds.** See test 4.
- **Quantised inference.** Run the adapter on the same NF4 base that it saw in training. Then there is no new loss from quantisation. Do not merge the adapter and quantise again without a dev check. On Qwen3-4B with no fine-tune, 8-bit is lossless (MMLU 69.8 against 69.7). 4-bit loses 2.1 points with the best method (GPTQ, groups of 128) and 6.7 points with plain rounding. 3-bit falls to 43.9 or lower ([Zheng et al., 2025](https://arxiv.org/abs/2505.02214)). If a GGUF or GPTQ file is necessary, use 8-bit, or measure 4-bit on dev first.
- **Thresholds.** Tune the decision rule on dev after the temperature. This is free.

## Base model check

| Model | Facts from the card | Evidence after a fine-tune | Verdict |
|---|---|---|---|
| Qwen3-4B | 4.0B parameters, 36 layers, Apache-2.0, 32,768 tokens of native context, a Base checkpoint exists ([card](https://huggingface.co/Qwen/Qwen3-4B)) | The project's own runs: 0.824 pooled dev against 0.840 for 8B (#142) | Keep |
| Qwen3.5-4B | Apache-2.0, 32 layers, a hybrid of Gated DeltaNet and attention blocks, a vision encoder, 5B parameters in the weight file, needs the latest `transformers`, thinking on by default ([card](https://huggingface.co/Qwen/Qwen3.5-4B)) | In one LoRA extraction study it scored 0.9660 F1 against 0.9624 for Gemma 3 4B ([2606.08051](https://arxiv.org/abs/2606.08051)). No test against Qwen3-4B was found. The card has no Qwen3-4B column. | Test 8 only. Not proven. |
| Gemma 4 E4B | Apache-2.0, 4.5B effective parameters but 8B with embeddings, text, image and audio ([card](https://gemma.ai/models/gemma-4/model-card/)). MMLU Pro 69.4, against 79.1 on the Qwen3.5-4B card; the two cards use different test setups. | None found | Drop. Larger in memory, no evidence. |
| Phi-4-mini | 3.8B, MIT, February 2025 ([card](https://huggingface.co/microsoft/Phi-4-mini-instruct)). Its card compares it only with older models. | None found | Drop |
| Spark-X2.6-4B | Released October 2026 according to news pages only | None found | Not verified. Ignore. |

Vendor benchmarks are for chat use with thinking. They do not predict a classification fine-tune. #187 found that 14B and 4B are within noise on this type of task, thus a base of the same size is not likely to give a large gain. The hybrid layers of Qwen3.5 also need new checks for 4-bit loading and for the attention mask code of the project.

## What was read

**Full text through the fetch tool** (the tool cuts at 100,000 characters; "part" shows a cut):

- Lee et al., "Learning Rate Matters" (part: first 100k of 190k characters)
- Lee and Lee, "Beware of the Batch Size"
- Biderman et al., "LoRA Learns Less and Forgets Less" (part: 100k of 128k)
- Dettmers et al., QLoRA (part: 100k of 114k)
- FinLoRA
- Yousefiramandi and Cooney, "Fine-Tuning Causal LLMs for Text Classification"
- Li et al., "Label Supervised LLaMA Finetuning" (ar5iv copy)
- SALSA
- Hsieh et al., "Distilling Step-by-Step"
- FinDaP (part: 100k of 135k; the compute table was not read)
- Wang et al., "LoRA Ensembles"
- Zheng et al., Qwen3 quantisation study
- Zhang et al., Qwen3 Embedding
- 2605.11954 (soft labels from verbalised confidence)
- 2606.08051 (LoRA on Gemma 3 and Qwen 3.5)
- The Superhuman engineering post (an industry report, not reviewed)
- Model cards: Qwen3-4B, Qwen3.5-4B, Gemma 4, Phi-4-mini

**Abstract only:**

- Lee and Kim, AACL 2026 audit (the PDF was not readable by the tools)
- Alderete et al., 2610.33813 (the full text was not readable by the tools)
- rsLoRA; Müller et al. (label smoothing); SetFit; Model Soups; Henning et al. (class imbalance survey); Gururangan et al. (the numbers come from the earlier memo)

**Search extract only (not opened):**

- Ostapenko et al. (LoRA library) and Ortho-LoRA, for multi-task adapters
- 2405.16747, for the temperature result
- The focal-loss and weighted-loss studies
- BTZSC (a zero-shot benchmark with Qwen3-4B and Phi-4-mini)
- Spark-X2.6-4B news pages

**Not read at all:** the original DoRA and PiSSA papers. Their claims are known only through the 2026 audits.

## Claims that are not verified

- Every "expected gain" with no source is an estimate. No source measures these techniques on Qwen3-4B, on these two jobs, or with LLM teacher labels on financial news.
- The reason-after-label gain (+4.0 points) is from an abstract and from a 400M model.
- No source compares Qwen3.5-4B, Gemma 4 E4B or Phi-4-mini with Qwen3-4B after a fine-tune.
- No source compares the Qwen3-Embedding start point with the base model for classification.
- No source compares class tokens with a linear head by number.
- The training-time factor for test 3 is an estimate.
- The statement that a full fine-tune does not fit a T4 is a memory calculation, not a test.
- The stability boundary of the AACL audit was measured on BERT-base, with support at 7B. It was not measured on Qwen3-4B.
