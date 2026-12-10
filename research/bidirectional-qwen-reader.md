# Bidirectional attention for the Qwen 4B reader

**Retrieval date:** 2026-12-10
**Scope:** Evidence for [Find if bidirectional attention makes the Qwen reader better](https://github.com/neoyipeng2018/nlp-wayfinder/issues/212).
**Builds on:** [research/encoder-candidates.md](https://github.com/neoyipeng2018/nlp-wayfinder/blob/research/encoder-candidates/research/encoder-candidates.md) (ticket 141) and the dev screen of ticket 142. This memo does not repeat that work.
**Sources:** Papers, model cards, configuration files and released source code. Each number that is not from a source has the mark **estimate** or **hypothesis**.
**No model was trained for this memo.**

## How to read the evidence marks

- **[A]** I read the applicable sections, tables or code directly.
- **[B]** I read the source through a page summary tool. The numbers can have errors.
- **[C]** I read only the abstract or a search result.

## Answer

1. **The start point is the Perplexity Decider. It is not `pplx-embed`.** The Decider is a family of classification models that Perplexity released in October and November 2026. The small model, `pplx-decider-flash-v1.3`, is a Qwen3.5-4B with noncausal attention and a classification head. Its licence is Apache-2.0. Thus it is almost the same design as our reader.
2. **Bidirectional attention makes sense as a dev test. It is not a proven gain.** At equal pooling, the best controlled measurement is +0.5 to +0.8 GLUE points (Gemma 2, 9B and 2B). Our own result is +0.010 with one seed. Perplexity says that its ablations show a gain, but it gives no number.
3. **The best method is the simplest one.** Change the mask during the fine-tune, use a low learning rate, and use a classification head. Perplexity did this without a pretraining step. Diffusion pretraining, latent attention and repeated input do not pay for a 4B classifier.
4. **A classification head is better than generated label text at this size.** Start the head from the output rows of the label tokens.
5. **The 8B divergence probably came from the recipe.** The learning rate of 1e-4 was tuned for causal attention. A published run shows the same failure: LLaMA-2-13B without a causal mask fell far below the 7B model with the same recipe.

## Ranked verdicts

| # | Technique | Measured gain and task | Model size in the evidence | Cost on a 4B Qwen | Verdict |
|---|---|---|---|---|---|
| 1 | Classification head at the last token or at a marker token. Start the head from the `lm_head` rows of the label tokens. | Head against generated label: equal or better micro-F1 on patent classification (difference not significant, p = 0.24). +5.39 accuracy points on SST-2 against instruction tuning. | 1B to 8B; LLaMA-2-7B; Decider at 4B and 27B | Low. About 20 lines. `Qwen3ForSequenceClassification` already gives the last-token head. | **Use** |
| 2 | `pplx-decider-flash-v1.3` as the start weights (Qwen3.5-4B, noncausal, trained on some hundreds of classification data sets). | Zero-shot results from the vendor only. No independent test. | 4B | Low for a zero-shot test: the repository has the inference code. Medium for a fine-tune: no training code is in the v1.3 repository. | **Test on dev** (zero-shot first) |
| 3 | Mask change during the fine-tune only, with a low learning rate. | GLUE 89.4 against 88.6 (2B) and 90.9 against 90.4 (9B), bidirectional against causal with last-token pooling. Decider: "improves performance", no number. | 2B, 9B, 4B, 27B | Low. Ticket 142 has the code for Qwen3. For Qwen3.5 the Decider source has a hook of about 25 lines. | **Test on dev** (3 seeds) |
| 4 | LLM2Vec MNTP adapter, then the mask change. | Ours: +0.010 pooled dev, one seed. BidirLM: a masking phase is necessary for sequence classification at 0.6B (XNLI +2.7 for Qwen3-0.6B). | 0.6B to 8B | Low for Qwen3-4B (the adapter exists). High for Qwen3.5-4B (no adapter exists; you must train one). | **Test on dev** as one arm of test 3, Qwen3-4B only |
| 5 | Target first in the prompt (market or theme before the passage) with causal attention. | No direct measurement. Decider says that the state must see the question. | 4B, 27B | Zero. A prompt change. | **Test on dev** |
| 6 | Pooling: last token for causal; mean or last token for bidirectional. | With causal attention, last token 88.6 against mean 84.5 (GLUE, 2B). With bidirectional attention, no pooling method is best at the two sizes (range 0.7 to 1.2 points). | 2B, 9B, 3B | Zero. | **Use** last token or marker. **Drop** attention pooling. |
| 7 | Soft teacher labels (KL loss to the teacher distribution). | Decider: better than cross-entropy on the same data. No number. | 27B to 4B | Low if the teacher gives probabilities. | **Test on dev** |
| 8 | Echo or repeat-the-input prompt. | MTEB classification 77.43 against 76.57 for embeddings (Mistral-7B). Token labelling: Qwen3-4B 81.02 against 78.33 for the full mask change. | 1.7B to 9B | The input length is two times or more. Thus the daily cost is two times or more. | **Drop** |
| 9 | Diffusion or masked pretraining of our own (Perplexity `pplx-embed`, BidirLM). | Retrieval only: 40.6 against 39.9 nDCG@10 at 0.6B. BidirLM: XNLI +2.7 at 0.6B. | 0.6B, 1.7B, 4B | Very high. Perplexity used about 250B tokens. BidirLM used 10B tokens on 96 GPUs. | **Drop** |
| 10 | `pplx-embed-v1-4b` as the backbone. | Retrieval only. No classification result. | 4B | Medium. Custom code, INT8 tanh output. | **Drop** |
| 11 | NV-Embed latent attention layer. | Retrieval +0.83 nDCG@10 against mean pooling. Self-attention pooling gave no gain. | 7B | Medium. | **Drop** |
| 12 | Gemma Encoder and T5Gemma. | See ticket 141. | 2B, 9B | Gemma licence, gated weights. Not a Qwen model. | **Drop** for the Qwen reader |
| 13 | Qwen3-Embedding models (causal, last-token pooling). | No classification fine-tune evidence. | 0.6B to 8B | Low. | **Drop** as the backbone |

## 1. What the Perplexity work is

### 1.1 Perplexity Decider (the start point)

The words of the user were "the bidirectional attention of Qwen in the Perplexity Decider". The Decider is a real product. The blog post has the date 2026-11-12: [Perplexity Decider](https://www.perplexity.ai/hub/blog/perplexity-decider) **[B]**.

Releases on Hugging Face **[A]** (dates from the Hub API):

| Model | Base | Created | Attention |
|---|---|---|---|
| [`pplx-decider-v1-27b`](https://huggingface.co/perplexity-ai/pplx-decider-v1-27b) | Qwen3.8-27B | 2026-10-01 | Causal, readout at the last token |
| [`pplx-decider-v1.1-27b`](https://huggingface.co/perplexity-ai/pplx-decider-v1.1-27b) | Qwen3.8-27B | 2026-10-05 | Noncausal full-attention layers |
| [`pplx-decider-v1.2`](https://huggingface.co/perplexity-ai/pplx-decider-v1.2), [`pplx-decider-flash-v1.2`](https://huggingface.co/perplexity-ai/pplx-decider-flash-v1.2) | Qwen3.8-27B, Qwen3.5-4B | 2026-10-15 | Noncausal |
| [`pplx-decider-v1.3`](https://huggingface.co/perplexity-ai/pplx-decider-v1.3), [`pplx-decider-flash-v1.3`](https://huggingface.co/perplexity-ai/pplx-decider-flash-v1.3) | Qwen3.8-27B, Qwen3.5-4B | 2026-11-09 | Noncausal |

**What it did to Qwen** **[A]**:

- It changed the mask only. The v1.3 card says: "Full-attention layers are **noncausal** over the sequence (the state and the question being answered); the linear-attention layers keep their causal behaviour."
- The Qwen3.5-4B configuration has 32 layers. Only each fourth layer is a full-attention layer (`full_attention_interval: 4`). Thus 8 layers become bidirectional and 24 layers stay causal.
- There was no conversion pretraining. The v1.1 training configuration starts from the pinned base model (`initial_checkpoint: null`) with `attention_mode: noncausal_full_attention`.
- The head is a linear layer with 255 rows and no bias. The v1 source copies the rows from the output layer: `self.readout.weight.copy_(original.lm_head.weight[self.token_ids])`. The rows are the tokens of the option codes (A, B, C and so on).
- The prompt lists the options with their codes. The model reads the hidden state at a marker token. It does not generate text.

**The training recipe of the 27B model** **[A]** (from `training/config.json` and `train.py` of v1.1):

- Full fine-tune of all weights, cross-entropy loss, 1 epoch, 626,033 rows.
- Learning rate 2e-6. Warm-up 15% of the steps. Then a cosine curve down to 10% of the peak rate.
- Weight decay 0.01. Batch 32, effective batch 256. Maximum length 8,192 tokens.
- BF16 weights on the GPU. The optimizer keeps FP32 master weights in host memory.
- The causal v1 model used the same learning rate (2e-6) on 73,000 rows.

**The 4B model** **[A]**: The flash card says that it is "distilled from the 27B model". Its `decision_config.json` shows a distillation weight of 1.0, a distillation temperature of 2.0, a cross-entropy weight of 0.0 and a frozen readout. The flash v1.2 card says that it combines some training runs with weight averaging.

**What it measured**:

- v1.1 card **[A]**: the Decision Index increased from 56.4 to 61.56. "Most of the gains are driven by the lifting of the causal mask and training on more data." The card does not divide the gain between the two causes. The training data increased from 73,000 rows to 626,033 rows at the same time.
- Blog **[B]**: "Our ablation studies showed that making the backbone's full-attention layers bidirectional improves performance". The blog gives no number and no table.
- Blog **[B]**: a layout where the state does not see the question is not the default, because "letting the state see the questions matters a lot for several tasks".
- Blog **[B]**: distillation from the teacher distribution "outperforms cross-entropy on the same training data".
- Blog **[B]**: the adapters for span extraction stay unmerged, because a merge "causes some regression on decision requests".
- v1 card **[A]**: FinancialPhraseBank 84.18% (27B, causal), against 75.68% for the base Qwen3.8-27B.

**Weights and licence** **[A]**: Apache-2.0. The Hub API shows `gated: false`. The cards say "The repository is private", but anonymous download of the cards, the configuration and the source was possible on 2026-12-10. The licence permits a classification fine-tune. The v1.3 repository has inference code only. The v1 and v1.1 repositories have the training code for the 27B model.

### 1.2 Perplexity `pplx-embed` (a different work)

Source: [Diffusion-Pretrained Dense and Contextual Embeddings, arXiv 2602.11151](https://arxiv.org/abs/2602.11151) **[A for Section 2.1 and Table 9, B for the remainder]** and the [`pplx-embed-v1-4b` card](https://huggingface.co/perplexity-ai/pplx-embed-v1-4b) **[B]**.

- Base models: Qwen3-0.6B-Base and Qwen3-4B-Base (the 2025 Qwen3 models, with full attention in all layers).
- Conversion: it removed the causal mask and trained a masked diffusion objective. 60,000 steps, batch 1,024, length 4,096, about 250B tokens. Peak learning rate 3.16e-4 for 4B, in bf16.
- It then trained three contrastive stages and used mean pooling with INT8 tanh quantization.
- It measured retrieval only. There is no classification result.
- The one ablation (Table 9, 0.6B, English retrieval, average nDCG@10): causal with last token 39.9, causal with mean 38.8, diffusion with last token 39.7, diffusion with mean 40.6. The paper tells of "∼1 percentage point on average".
- There is no ablation of a mask change without the diffusion step.
- On MTEB Multilingual retrieval, `pplx-embed-v1-4b` has 69.66 and the causal Qwen3-Embedding-4B has 69.60 **[C]**. Thus the full diffusion step gave almost no lead on the public benchmark.
- Weights: MIT, not gated. Only the contrastive embedding models are released. The diffusion backbone without the contrastive stages is not on the Hub.

BidirLM (below) found that contrastive-only models lose quality in a fine-tune. Thus `pplx-embed` is a bad start point for a classifier.

## 2. The methods

### 2.1 Mask change only

- **Gemma Encoder** ([arXiv 2503.02656](https://arxiv.org/abs/2503.02656), Tables 5 to 7) **[A]**. Full fine-tune on GLUE, mask change during the fine-tune only, dropout 10%.
  - 2B: bidirectional 89.4. Causal: mean 84.5, attention 86.0, last token 88.6.
  - 9B: bidirectional 90.9. Causal: mean 87.5, attention 88.4, last token 90.4.
  - **Correction to ticket 141.** Ticket 141 gave "84.5 → 89.4" as the gain. The 84.5 is causal attention with mean pooling, which is a bad pairing. Against causal with last-token pooling the gain is +0.8 at 2B and +0.5 at 9B.
  - With bidirectional attention, the pooling results are in a range of 0.7 at 2B (88.7 to 89.4) and 1.2 at 9B (89.7 to 90.9). Mean pooling is best at 2B. Last-token pooling is best at 9B. The authors say that no one pooling method is best at the two sizes.
  - Dropout of 0.1 on the attention softmax and the feed-forward outputs helped. More than 0.1 made the result worse.
- **LS-LLaMA** ([arXiv 2310.01208](https://arxiv.org/abs/2310.01208), Table 2) **[A]**. LoRA r=12, learning rate 8e-5. Accuracy on SST-2 / AGNews / Twitter-Fin / SST-5:
  - LLaMA-2-7B causal: 96.67 / 95.38 / 91.87 / 62.31.
  - LLaMA-2-7B without mask: 97.36 / 95.68 / 91.54 / 60.50.
  - LLaMA-2-13B causal: 96.90 / 95.66 / 91.20 / 62.17.
  - LLaMA-2-13B without mask: 92.77 / 95.44 / 87.94 / 52.99.
  - The mask change helped on the two large data sets and hurt on the two small ones. The authors say that the model without a mask "needs more training samples".
  - For named entity recognition the mask change gave +18.43 F1 on CoNLL-2003.
- **BidirLM** ([arXiv 2604.02045](https://arxiv.org/abs/2604.02045), Section 3) **[A for the text, the per-task bars are in a figure that I did not read]**. Qwen3-0.6B and Gemma3-270M, full fine-tune. The mask change during the fine-tune only "improves token classification and retrieval" but "degrades performance on XNLI and Seahorse".
- **Decider**: mask change only, at 4B and 27B, see 1.1.
- **Small models** ([arXiv 2401.14556](https://arxiv.org/abs/2401.14556)) **[A for the result paragraphs]**: at 68M parameters the mask change gave no gain on token labelling.

**Read:** the mask change alone works at 2B and more, when the fine-tune has sufficient data and a low learning rate. It can hurt with little data or a small model.

### 2.2 LLM2Vec (MNTP, then contrastive)

- [arXiv 2404.05961](https://arxiv.org/abs/2404.05961) **[A]**. The MNTP step is small: 1,000 steps, LoRA r=16, alpha 32, on Wikitext-103, in bf16 for the 7B and 8B models.
- "Naively applying bidirectional attention dramatically hurts performance in most cases" for frozen embeddings. Mistral-7B is the exception.
- The paper has no supervised sequence classification fine-tune.
- The [`LLM2Vec-Qwen3-4B-mntp`](https://huggingface.co/McGill-NLP/LLM2Vec-Qwen3-4B-mntp) and [`-8B-mntp`](https://huggingface.co/McGill-NLP/LLM2Vec-Qwen3-8B-mntp) cards are empty (licence MIT only) **[A]**. The adapter configuration shows r=16, alpha 32, dropout 0.05 on all attention and MLP projections. The training steps for the Qwen3 adapters are not published.
- No LLM2Vec MNTP adapter exists for Qwen3.5 on the McGill-NLP Hub page (list read on 2026-12-10) **[A]**.
- **BidirLM** **[A]** supports the MNTP step: with MNTP on 10B tokens, the paper gives "notable gains on XNLI and Seahorse (Gemma: +0.8 and +9.0; Qwen: +2.7 and +8.4)". MNTP was better than MLM. The best mask ratio for Qwen3-0.6B was 30%. The contrastive step alone "sacrifices performance on tasks requiring full-parameter fine-tuning".
- The BidirLM weights are Apache-2.0, but the largest Qwen model is 1.7B.

**Read:** a masking phase helps sequence classification at 0.6B. No source measures it at 4B. The contrastive step is of no use for our reader.

### 2.3 Diffusion or masked pretraining (Perplexity)

See 1.2. The cost is about 250B tokens. The measured gain is about 1 point of retrieval at 0.6B. There is no classification evidence. **Drop.**

### 2.4 NV-Embed latent attention

[arXiv 2405.17428](https://arxiv.org/abs/2405.17428), Section 5.2 **[A]**. Mistral-7B, contrastive training with the causal mask removed. Latent attention pooling gave 62.65 against 61.82 nDCG@10 for mean pooling on 15 retrieval tasks. An added self-attention layer gave no gain (69.10 against 68.97 MTEB). The paper has no classification fine-tune. Gemma Encoder found attention pooling worse than simple pooling on GLUE. **Drop.**

### 2.5 Gemma Encoder and T5Gemma

Ticket 141 has the data. The Gemma Encoder method is the mask change of 2.1, which we can apply to Qwen. The models have the Gemma licence and gated weights. **Drop** the models. I did not read T5Gemma again **[C]**.

### 2.6 Qwen3-Embedding (causal, last token)

[arXiv 2506.05176](https://arxiv.org/abs/2506.05176) **[A for the method section]**: "we utilize LLMs with causal attention, appending an [EOS] token". These are contrastive embedding models. BidirLM shows that contrastive-only training hurts fine-tune quality. **Drop** as the backbone. The models show that causal attention with last-token pooling stays competitive (see the 69.60 against 69.66 in 1.2).

### 2.7 Echo and repeated input

- Echo embeddings ([arXiv 2402.15449](https://arxiv.org/abs/2402.15449), Table 5) **[A for the abstract and Table 5]**: fine-tuned Mistral-7B, MTEB classification 77.43 for echo against 76.57 for the usual causal embedding. The input is given two times, thus the compute is two times.
- Sequence repetition ([arXiv 2601.17585](https://arxiv.org/abs/2601.17585)) **[B]**: token labelling only. Qwen3-4B: 81.02 micro-F1 with 8 repetitions, against 78.33 for the full mask change. No sequence classification result.
- For a sequence label with a last-token readout, the last token already sees all the input. The repeated input thus has less to give. This is my inference, not a measured result.
- **Drop**, because the reader must have a low daily cost.

### 2.8 Pooling

- Causal attention: use the last token. Gemma Encoder: 88.6 (last) against 84.5 (mean) at 2B **[A]**.
- [arXiv 2512.12677](https://arxiv.org/abs/2512.12677), Table 8 **[A]**: Llama-3.2-3B, causal, LoRA. Last token 0.853 / 0.866 and mean 0.864 / 0.851 micro-F1 on the two data sets. Max pooling was 1 to 2.5 points lower. A new learnable [CLS] token failed (0.301 and 0.000).
- Bidirectional attention: there is no consistent winner between mean and last token (Gemma Encoder: mean is best at 2B, last token is best at 9B). BidirLM uses mean pooling for bidirectional models. LS-LLaMA found max pooling best without a mask. Decider reads a marker token.
- **Use** the last token or a marker token. Do not add a new [CLS] token. Do not add attention pooling.

## 3. Answers to the other questions

### 3.1 Does bidirectional attention help more for a label that depends on a named target?

**No source measures this directly.** The indirect evidence says "probably yes, a little":

- Decider **[B]**: "letting the state see the questions matters a lot for several tasks". The state is the passage. The question is our market or theme.
- Token-level tasks get the largest gains from a mask change (LS-LLaMA: +18.43 F1 on CoNLL-2003 **[A]**). A target-dependent label is between a token task and a sequence task.
- Our dev screen: the bidirectional 4B model gained +0.037 on the negative class, with one seed.

A causal model can get part of this gain without a mask change. Put the market or theme **before** the passage. Then each passage token can attend to the target. Put the question again at the end, before the readout. This is my inference. It costs nothing to test.

### 3.2 Is a classification head better than generated label text at 4B?

**Yes, use a head.**

- [arXiv 2512.12677](https://arxiv.org/abs/2512.12677) **[A]**: 1B to 8B models, 4-bit QLoRA. The head "matches or exceeds" instruction tuning on single-label classification with 5.6M to 42M trainable parameters. The difference is not significant (McNemar p = 0.24 and p = 0.51). On AG News all good configurations are near 0.92 to 0.93, with no consistent winner. The head gives calibrated probabilities and has no label format failures.
- LS-LLaMA **[A]**: the head gave "an absolute improvement of 5.39%" on SST-2 against instruction tuning of LLaMA-2-7B.
- Decider **[A]**: a 4B production classifier with a head, not generation. It starts the head from the `lm_head` rows of the label tokens. This keeps the knowledge of the generated label and gives the speed of a head.
- A head needs one forward pass and gives probabilities for a threshold. These are necessary for the theme state job, where the stages have an order.

### 3.3 The stable recipe

Each line gives the source. Lines with **hypothesis** have no direct source.

| Setting | Recommendation | Source |
|---|---|---|
| Learning rate, full fine-tune | 2e-6, warm-up 15%, cosine to 10% of the peak | Decider v1.1 configuration **[A]** |
| Learning rate, LoRA with a mask change | 2e-5 to 5e-5, warm-up 10% to 15% | **Hypothesis.** Published LoRA head recipes for causal models use 8e-5 (LS-LLaMA) and 2e-4 (arXiv 2512.12677), and the second had seeds that did not converge. Our 1e-4 diverged at 8B. |
| Gradient clip | 1.0 | BidirLM Tables 2 and 3; arXiv 2512.12677 **[A]** |
| Precision | bf16 with FP32 for the trainable weights. On a T4, keep the LoRA weights and the head in FP32. | Decider optimizer **[A]**. All the mask-change sources that give precision use bf16 (LLM2Vec, arXiv 2401.14556, `pplx-embed`, Decider). No source used fp16. |
| Quantization | At 4B, load fp16 without nf4 if the memory permits (about 8 GB). | **Hypothesis.** The MNTP adapter is a small r=16 change. The nf4 error can be as large as that change. |
| Adapter merge | Merge the MNTP adapter in FP32, then change the precision. Keep the task adapter unmerged for inference, or compare merged and unmerged on dev. | Decider blog: a merge "causes some regression" **[B]**. Ticket 142 merged in fp16. |
| Dropout | 0.1 on the attention and feed-forward outputs, or LoRA dropout 0.05 to 0.1 | Gemma Encoder **[A]** |
| Head | Linear, no bias, started from the `lm_head` rows of the label tokens | Decider source **[A]** |
| Seeds | 3 or more. Decider averages the weights of 3 seeds. | Decider blog **[B]**; arXiv 2512.12677 recommends 6 or more **[A]** |
| Startup check | Keep the check from ticket 142 that position 0 changes when the last token changes | Ticket 142 |

## 4. What explains the 8B divergence

These are hypotheses. No source tested Qwen3-8B with a mask change.

1. **The learning rate was too high for a model that must learn a new attention pattern.** Decider uses 2e-6 for a full fine-tune. Its code default for warm-up is 5%, and the noncausal run used 15%. BidirLM selected the learning rate for each model with a grid, and the selected rate decreased with size (1e-4 at Qwen3-0.6B, 5e-5 at Qwen3-1.7B for the masking phase) **[A]**.
2. **A published run failed in the same way.** In LS-LLaMA Table 2, LLaMA-2-13B without a mask got 92.77 / 87.94 / 52.99 on SST-2 / Twitter-Fin / SST-5. The 7B model without a mask got 97.36 / 91.54 / 60.50 with the same recipe. The causal 13B model was normal **[A]**. Thus a larger model with a mask change can fail at a recipe that is good for the smaller model.
3. **The MNTP adapter is a small adaptation.** The LLM2Vec recipe is 1,000 LoRA steps. Perplexity used 60,000 steps and BidirLM used 10B tokens. The classification fine-tune must thus do most of the adaptation, and 13k rows are few. LS-LLaMA gives the same explanation for small data sets.
4. **fp16 and nf4.** No source used fp16 for a model with a mask change. The causal 8B run was stable in fp16, thus precision is not the only cause.
5. **One seed is weak evidence.** In arXiv 2512.12677, 4 of 8 seed runs of a causal Llama-3.2-3B head did not converge at 2e-4 with the same code **[A]**.

A retry is not necessary for the 4B reader. If you do a retry: learning rate 2e-5, warm-up 15%, clip 1.0, 3 seeds.

## 5. What is new since 2026-10

- **Perplexity Decider** (2026-10-01 to 2026-11-12). It is the first production evidence that a mask change without pretraining works for a 4B Qwen classifier. It gives a full open recipe for the 27B model.
- **`pplx-embed-v2-context`** ([arXiv 2610.38854](https://arxiv.org/abs/2610.38854), 2026-10-28) **[C]**. The abstract does not tell of an attention ablation. It is a retrieval model.
- **The Qwen3.5 architecture.** Qwen3.5-4B has full attention in only 8 of 32 layers. A mask change on Qwen3.5 is thus a part change. The LLM2Vec adapters are for the 2025 Qwen3 models only.
- I found no new paper from October to December 2026 on this subject with one search. The search was not complete.

Sources that are older than 2026-10 but that tickets 141 and 142 did not use: BidirLM (2026-04), arXiv 2512.12677 v3 (2026-05), sequence repetition (2026-01), `pplx-embed` (2026-02), and the pooling tables of Gemma Encoder.

## 6. Recommendation for the 4B reader specification

1. **Decide the base model first.** If the reader is Qwen3.5-4B, the Decider flash model is the nearest start point and the LLM2Vec adapter is not available. If the reader is the 2025 Qwen3-4B, the code and the adapter of ticket 142 apply.
2. **Use a head** at the last token or a marker, started from the label token rows.
3. **Run one zero-shot dev test** of `pplx-decider-flash-v1.3` on the two reader jobs. Driver is a `choice` question. Theme state is a `choice` or `score` question. This test needs no training.
4. **Run one dev screen with 3 seeds for each arm:** causal with the target first; mask change only; MNTP adapter and mask change (Qwen3-4B only). Use the recipe of 3.3. Measure the target-dependent classes apart.
5. **Accept bidirectional attention only if the gain is larger than the seed noise.** The published gain at equal pooling is less than 1 point.
6. **Do not spend effort** on diffusion pretraining, latent attention, repeated input or embedding models.

## Claims that are not verified

- The Decider ablation result has no number. The quotations from the blog came through a summary tool **[B]**.
- The division of the v1 to v1.1 gain (+5.16 Decision Index) between the mask change and the larger data is unknown.
- No source measures a mask change on a target-dependent label.
- No source measures a mask change, MNTP or diffusion pretraining for supervised classification at 4B on Qwen3 or Qwen3.5, apart from the Decider statement.
- The baseline of the BidirLM "+2.7 XNLI" number (causal base or mask change only) is in a figure. I did not read the figure.
- The LoRA learning rate of 2e-5 to 5e-5, the nf4 explanation and the fp16 explanation are hypotheses.
- The training recipe of the Qwen3 MNTP adapters is not published. I assumed the recipe of the LLM2Vec paper.
- The exact training recipe of the 4B flash model (learning rate, steps) is not published. Only the loss weights are in the configuration.
- The Decider cards say that the repository is private, but anonymous access was possible. The access status can change.
- The sequence repetition numbers and most `pplx-embed` training details came through a summary tool **[B]**.
- The MTEB numbers 69.66 and 69.60 came from a search result **[C]**.
