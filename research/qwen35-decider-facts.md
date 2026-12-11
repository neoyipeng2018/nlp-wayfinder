# Qwen3.5-4B and Perplexity Decider: verified facts

**Retrieval date:** 2026-12-11
**Scope:** [Verify the Qwen3.5-4B and Perplexity Decider facts](https://github.com/neoyipeng2018/nlp-wayfinder/issues/216). This memo checks the claims of [ticket 212](https://github.com/neoyipeng2018/nlp-wayfinder/issues/212) and of [research/bidirectional-qwen-reader.md](https://github.com/neoyipeng2018/nlp-wayfinder/blob/research/bidirectional-qwen-reader/research/bidirectional-qwen-reader.md).
**No model was trained. No Kaggle quota was used.** The memory numbers in section 4 are a calculation. They are not a test.

## How I read the sources

All sources are primary. I read each source directly, in full, with `curl`. I used no summary tool.

| Source | What I read |
|---|---|
| `Qwen/Qwen3.5-4B` on the Hub | `config.json`, the model card, `model.safetensors.index.json`, the safetensors headers of the two weight shards (tensor names and shapes), `LICENSE`, the Hub API record (revision `851bf6e8`) |
| `transformers` source | `models/qwen3_5/modeling_qwen3_5.py` on `main` and at the tags v5.2.0 to v5.27.0; `models/auto/modeling_auto.py`; `modeling_layers.py`; `conversion_mapping.py`; `integrations/sdpa_attention.py`; PyPI release list |
| 7 Decider repositories | All 7 model cards in full; `config.json`, `decision_config.json`, `joint_config.json`, `requirements*.txt`, `release-manifest.json`, `NOTICE`; the source code in `source/` (v1, v1.1, v1.3); `training/config.json` and `training/train.sbatch` (v1.1); `configs/training.json` and `configs/train.sh` (v1); the Hub API record of each repository |
| `readout.safetensors` | The decision head of `pplx-decider-flash-v1.2` and `-v1.3`. I compared it with the embedding rows of Qwen3.5-4B (section 2.4). |
| [Perplexity blog post](https://www.perplexity.ai/hub/blog/perplexity-decider), 2026-11-12 | The full HTML text. **Limit:** the figures (FIG. 01 to FIG. 18) are images. I did not read the images. |
| [arXiv 2610.17205](https://arxiv.org/abs/2610.17205) | The full HTML text. It has a LoRA decision-head recipe for Qwen3.5-4B. |

## 1. Qwen3.5-4B

### 1.1 Attention layers

- The model has 32 decoder layers. `config.json` gives `full_attention_interval: 4` and a `layer_types` list.
- **8 layers have full attention:** layers 3, 7, 11, 15, 19, 23, 27 and 31 (0-based). These are "Gated Attention" layers: 16 query heads, 4 key-value heads, head size 256, and a sigmoid output gate.
- **24 layers have linear attention:** "Gated DeltaNet" layers. These layers are recurrent. A recurrence reads the tokens in order. Thus these layers are causal by construction. An attention mask cannot make them bidirectional.
- The card gives the same layout: "8 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN))".
- In `transformers`, `Qwen3_5Attention` sets `is_causal = True`. `Qwen3_5TextModel` builds a causal mask for `full_attention` and a recurrent padding mask for `linear_attention`.

### 1.2 Vision encoder, and the text part alone

- The model has a vision encoder. The card says "Causal Language Model with Vision Encoder". `config.json` has a `vision_config` (24 blocks, width 1024, patch size 16). The architecture is `Qwen3_5ForConditionalGeneration`. The Hub task is `image-text-to-text`.
- The checkpoint also has a multi-token prediction block (`mtp.*`, 1 layer).
- **The text part can load alone.** In `transformers`, `AutoModelForCausalLM` maps `qwen3_5` to `Qwen3_5ForCausalLM` (comment: "VLM compatibility"). This class ignores the `mtp.*` and `model.visual.*` weights at load time. `conversion_mapping.py` removes the `language_model` prefix for `qwen3_5_text`.
- The card also gives a text-only vLLM option (`--language-model-only`).

### 1.3 `transformers` version and classes

| Item | First release with it | Source |
|---|---|---|
| `models/qwen3_5` (all Qwen3.5 code) | v5.2.0 (not in v5.1.0 or v4.57.6) | tag check of `modeling_qwen3_5.py` |
| `Qwen3_5ForSequenceClassification` (multimodal backbone) | v5.3.0 | tag check |
| `Qwen3_5TextForSequenceClassification` (text backbone only) | v5.9.0 (not in v5.8.1) | tag check |
| `attention_mask` given as a dictionary per layer type | v5.13.0 (not in v5.12.1) | tag check |
| Version that Perplexity pins for the Decider | `transformers==5.17.0`, `torch==2.14.0` | Decider `requirements.txt` |
| Latest release on PyPI | 5.27.0 | PyPI |

- `config.json` says `transformers_version: 4.57.0.dev0`. That was a development build. The card says: install `transformers` from `main`. That instruction is older than the releases above.
- **Sequence classification classes exist.** Both classes use `GenericForSequenceClassification`. It adds `score = nn.Linear(hidden_size, num_labels, bias=False)` with **new random weights**, and it reads the logits at the last token that is not padding.
- `AutoModelForSequenceClassification` maps `qwen3_5` to `Qwen3_5ForSequenceClassification` (this keeps the vision encoder) and `qwen3_5_text` to `Qwen3_5TextForSequenceClassification`.
- Recommended minimum for our code: **`transformers` 5.13.0 or later**, because the Decider mask hook (section 2.2) gives a dictionary mask. Pin 5.17.0 to match Perplexity.

### 1.4 Licence and gating

- Licence: Apache-2.0 (card metadata and the `LICENSE` file).
- Gated: no. Private: no (Hub API).

### 1.5 Parameter count

I added the tensor shapes from the safetensors headers. These are exact counts.

| Part | Parameters |
|---|---:|
| Token embedding (248,320 × 2,560, tied to the output layer) | 635,699,200 |
| 8 full-attention decoder layers | 859,877,376 |
| 24 linear-attention decoder layers | 2,710,172,160 |
| Final norm | 2,560 |
| **Text decoder, total** | **4,205,751,296** |
| **Text decoder, without the embedding** | **3,570,052,096** |
| Vision encoder | 333,514,240 |
| Multi-token prediction block | 120,599,552 |
| **All tensors in the checkpoint** | **4,659,865,088** |

- The output layer is tied to the embedding (`tie_word_embeddings: true`). Thus it adds no parameters.
- The card says "4B". The text decoder is 4.21B. The full checkpoint is 4.66B.
- The Decider flash checkpoints have 4,539,265,536 parameters. That is the Qwen3.5-4B checkpoint without the multi-token prediction block. Thus the flash models keep the vision encoder.

## 2. Perplexity Decider

### 2.1 Models and bases

| Repository | Base (card and `decision_config.json`) | Created (Hub API) | Attention | Readout position |
|---|---|---|---|---|
| `pplx-decider-v1-27b` | Qwen3.8-27B | 2026-10-01 | Causal (no mask code) | Last token |
| `pplx-decider-v1.1-27b` | Qwen3.8-27B | 2026-10-05 | Noncausal full-attention layers | Last token |
| `pplx-decider-v1.2` | Qwen3.8-27B | 2026-10-15 | Noncausal | Marker `<|fim_suffix|>` per question |
| `pplx-decider-flash-v1.2` | Qwen3.5-4B, revision `851bf6e8` | 2026-10-15 | Noncausal | Marker |
| `pplx-decider-flash-gguf-v1.2` | `pplx-decider-flash-v1.2` (q8_0 GGUF and a vision projector file) | 2026-10-18 | Not stated | Not stated |
| `pplx-decider-v1.3` | Qwen3.8-27B | 2026-11-09 | Noncausal, isolated questions | Marker |
| `pplx-decider-flash-v1.3` | Qwen3.5-4B, revision `851bf6e8` | 2026-11-09 | Noncausal, isolated questions | Marker |

- Qwen3.8-27B uses the same `qwen3_5` model type. It has 64 layers with `full_attention_interval: 4`.
- The flash base revision `851bf6e8` is the current revision of `Qwen/Qwen3.5-4B`.

### 2.2 What Perplexity changed

**The architecture change is the mask and the head. The training is more than a mask change.**

Architecture:

- The full-attention layers become noncausal. The linear-attention layers stay causal. The v1.3 card says: "Full-attention layers are **noncausal** over the sequence ... the linear-attention layers keep their causal behaviour."
- The code is a forward pre-hook of about 25 lines (`enable_noncausal_full_attention` in v1.1 and v1.3). It gives the text model a dictionary mask. The `full_attention` entry is the padding mask only. The `linear_attention` entry is the normal recurrent padding mask. Because the mask is not `None`, SDPA does not set `is_causal`. The hook needs SDPA and refuses a KV cache.
- In v1.3 the default inference mode is `separate`: one question per sequence. The training layout is "isolated questions": the state attends to all questions, and each question attends to the state and to itself.
- A new decision head (section 2.4) reads the hidden state at a marker token (v1.2 and later) or at the last token (v1 and v1.1).
- There is no conversion pretraining. The v1.1 run starts from the pinned base model (`initial_checkpoint: null`). The blog describes only fine-tune stages.

Training (blog, v1.3):

1. Stage 1: a full fine-tune of the 27B model on large data, with cross-entropy.
2. Stage 2: LoRA on targeted data. They merge the LoRA into the model "with a weight".
3. Stage 3: a vision LoRA, merged with a weight.
4. For the two text stages, they average the weights of three runs with different seeds.
5. The 4B model gets the same three stages. The loss is the KL divergence to the output distribution of the 27B teacher.
6. Locate (span extraction) is one more stage: a new token, a span head and a LoRA adapter. They keep this adapter unmerged.

### 2.3 Ablation numbers

- **The blog gives no number for the attention ablation.** The full text says only: "Our ablation studies showed that making the backbone's full-attention layers bidirectional improves performance". I did not read the figure images.
- The v1.1 card gives Decision Index 56.4 (v1) to 61.56 (v1.1). It says: "Most of the gains are driven by the lifting of the causal mask and training on more data". It does not divide the gain. The training data grew from 73,000 rows to 626,033 rows at the same time.
- The v1.2 card gives v1.1 a score of 62.30 on "Decision Index 0.3". That is a different index version from the 61.56.
- Numbers that exist, but are not about the mask:
  - v1.2 card: joint requests against one question per request, per task (for example SATA-Bench +11.3, ToolRet −4.8 at 27B; ACOS −20.1 at 4B).
  - Flash v1.2 card: Decision Index 58.88 (joint) and 60.05 (one question per request), against 68.09 for the 27B model.
  - Blog: v1.3 results on internal and public suites (for example 91.6% mean accuracy on 63 classification tasks for the 27B model). The blog gives no number for the distillation-against-cross-entropy result.

### 2.4 The 255 head rows

- The head is `readout.safetensors`: BF16, shape `[255, hidden_size]` (`[255, 2560]` at 4B, `[255, 5120]` at 27B), no bias.
- Each row is one answer code. The codes are the 26 letters `A` to `Z`, then 229 two-letter codes (`AA` to `JT`). The code keeps only the codes that are one token, and stops at 255 (`MAX_OPTIONS = 255`). Some pairs are missing (for example `BQ`, `CJ`), because they are two tokens.
- The v1 and v1.1 code starts the head with `self.readout.weight.copy_(original.lm_head.weight[self.token_ids])`. The blog says the same.
- **My check:** I compared the flash v1.2 and v1.3 heads with the Qwen3.5-4B embedding rows of the 255 code tokens. The mean cosine similarity is 0.99999. 81 rows are bit-exact. The largest absolute difference is 0.0006. Thus the 4B head is almost exactly the base output rows. This agrees with `readout_frozen: true` in the flash `decision_config.json`.
- In v1.1 (27B) the head was trainable, because the code sets `requires_grad` on all weights.

### 2.5 Published recipe

The recipe in ticket 212 is the **v1.1 27B** recipe. It is correct for that model. Source: `training/config.json`, `training/train.sbatch`, `train.py`, `optim.py` of `pplx-decider-v1.1-27b`.

| Setting | Value |
|---|---|
| Weights trained | All weights (backbone, vision encoder and head) |
| Loss | Cross-entropy to the target distribution (`brier_weight: 0`) |
| Data | 626,033 rows, 1 epoch, 2,446 steps |
| Learning rate | 2e-6, AdamW, weight decay 0.01 |
| Schedule | Linear warm-up for 15% of steps, then cosine to 10% of the peak (`0.1 + 0.45 × (1 + cos)`) |
| Batch | 32 per step, effective 256; maximum length 8,192 tokens |
| Gradient clip | 1.0 |
| Precision | BF16 weights on the GPU; FP32 master weights and AdamW state on the CPU (`CPUOffloadAdamW`) |
| Other | Gradient checkpointing; 8 GPUs; SDPA; `attention_mode: noncausal_full_attention`; `pooling: last` |

- The code default for warm-up is 5%. The v1 run used 5% (hard-coded) and 2e-6 on 73,000 rows. It kept update 200 of 286.
- **Not published:** the hyperparameters of the v1.2 and v1.3 stages (full fine-tune, LoRA, vision LoRA, merge weights) and of the 4B distillation. For flash v1.3, `decision_config.json` gives only the loss weights: distillation 1.0, temperature 2.0, cross-entropy 0.0, readout frozen, `joint_peer_prob 0.5`.
- For v1.3 (27B), `decision_config.json` gives cross-entropy 1.0, distillation 0.0, readout frozen.

### 2.6 Licence and access

- Licence: Apache-2.0 for all 7 repositories. The `NOTICE` of flash v1.3 says: "Derived from Qwen/Qwen3.5-4B, revision 851bf6e8..., under Apache License 2.0."
- The Hub API shows `private: false` and `gated: false` for all 7 repositories on 2026-12-11.
- The v1.1, v1.2 and v1.3 cards still say "The repository is private". This text is out of date. Anonymous download worked.
- The blog says: "available on Hugging Face under Apache license".
- Code: v1 and v1.1 have training code (`autojev`). v1.2 and v1.3 have inference code only (`pplx_decider`).

## 3. Does a source compare Qwen3.5-4B with Qwen3-4B on classification?

**I found no such source.**

- The Qwen3.5-4B card compares with other models (GPT-OSS, Qwen3-Next, Qwen3-30B-A3B, Qwen3.5-9B). It does not list Qwen3-4B. It has no classification benchmark.
- Two web searches found only community LoRA cards. Each card uses one model on its own task. None trains the two models on the same task.
- [arXiv 2610.17205](https://arxiv.org/abs/2610.17205) has a LoRA decision-head recipe for Qwen3.5-4B, but it does not test Qwen3-4B. Facts that apply to us:
  - Qwen3.5-4B zero-shot: 63.6 on its OpenDecisions score. The 31B recipe (LoRA learning rate 2e-5) gave no gain (63.0).
  - Three changes gave 66.6: LoRA learning rate 1e-4, soft targets from a larger teacher, and half of the questions in the evaluation format. The authors chose these changes on the same set, so 66.6 is optimistic.
  - LoRA rank 32, alpha 64, no dropout, on all attention and MLP projections, including `in_proj_qkv`, `in_proj_z` and `out_proj` of the linear-attention layers. Head learning rate 1e-4. The head starts from a slice of the output layer.
  - Ranks 16 to 128 gave almost the same score (one seed each).
  - The model was causal in this paper.

## 4. Memory for a 4-bit LoRA fine-tune on one T4

**This is a calculation. It is not a test.** Settings: text decoder only, NF4 weights (bitsandbytes), FP16 compute, LoRA rank 16 on all linear projections of the 32 layers, batch 1, 3,072 tokens, gradient checkpointing, a small head at the last token. 1 GiB = 2^30 bytes.

| Item | Calculation | Memory |
|---|---|---:|
| Embedding, FP16 (bitsandbytes does not quantize `nn.Embedding`) | 635.7M × 2 B | 1.18 GiB |
| Decoder linear weights, NF4 with double quantization | 3.570B × about 4.13 bits | 1.72 GiB |
| LoRA weights, gradients and AdamW state, FP32 | 32.5M × 16 B | 0.48 GiB |
| Checkpointed layer inputs | 32 × 3,072 × 2,560 × 2 B | 0.47 GiB |
| Peak of one recomputed layer (MLP 3,072 × 9,216 tensors; attention or DeltaNet chunks) | estimate | 0.3 to 1.2 GiB |
| CUDA context and allocator | estimate | 0.5 to 1.0 GiB |
| **Total** | | **about 4.7 to 6.1 GiB** |

- LoRA count: each linear-attention layer has about 1.03M LoRA parameters (`in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj`, `gate_proj`, `up_proj`, `down_proj`). Each full-attention layer has about 0.96M (`q_proj` is 2,560 → 8,192 because it includes the output gate). Total: 24 × 1.03M + 8 × 0.96M = 32.5M.
- The T4 has 16 GB. About 15 GiB is free for PyTorch. Thus the calculation shows a margin of about 9 GiB at batch 1. Each more sequence of 3,072 tokens adds about 0.5 to 1.5 GiB.
- **Do not compute the full-vocabulary logits.** At 3,072 tokens they need 3,072 × 248,320 × 2 B = 1.42 GiB in FP16 (2.84 GiB in FP32), plus the gradient. Use the last-token head or the 255-row head.
- With the vision encoder (`Qwen3_5ForSequenceClassification`), add about 0.2 GiB in NF4.
- **FP16 without NF4 also fits by calculation:** text decoder 4.21B × 2 B = 7.83 GiB, plus the same LoRA, activation and context items (about 1.8 to 3.2 GiB). Total about 9.6 to 11.0 GiB.

Risks that the calculation does not cover (not verified in this ticket):

- The T4 is a Turing GPU (compute capability 7.5). I did not read an NVIDIA source for its BF16 support or for the SDPA kernels that PyTorch selects on it. If PyTorch uses the "math" SDPA path for the 8 full-attention layers, one layer needs about 16 × 3,072² × 2 B = 0.28 GiB per score tensor, and more for the backward pass. The table includes this in the upper estimate.
- The fast DeltaNet kernels come from `flash-linear-attention` (Triton). I did not verify them on a T4. Without them, `transformers` uses a PyTorch fallback (`torch_chunk_gated_delta_rule`). The fallback is slower and can need more memory.
- Qwen3.5 keeps some DeltaNet tensors in FP32 (`A_log`, `mamba_ssm_dtype: float32`). I did not verify the FP16 stability of the model.

## 5. Verdicts on the claims of ticket 212

| # | Claim | Verdict | Correct fact or note |
|---|---|---|---|
| 1 | The Decider is a family of classification models from October and November 2026. | Confirmed | Created 2026-10-01 to 2026-11-09; blog 2026-11-12. |
| 2 | `pplx-decider-flash-v1.3` is a Qwen3.5-4B with noncausal attention and a classification head. | Confirmed, with a limit | Only the 8 full-attention layers are noncausal. The head has 255 rows and reads a marker token. The flash model keeps the vision encoder. |
| 3 | Licence Apache-2.0; weights not gated. | Confirmed | Also `private: false`. |
| 4 | `pplx-embed` is a different work, MIT licence. | Confirmed | `pplx-embed-v1-4b`: `license:mit`, not gated. I did not check the other `pplx-embed` claims. |
| 5 | Perplexity used no pretraining step. | Confirmed | v1.1 starts from the pinned base. The blog describes only fine-tune stages. |
| 6 | Perplexity changed the mask only. | Partly wrong | The architecture change is the mask and a new head at a marker token. The v1.3 training also has LoRA stages merged with a weight, a vision LoRA, 3-seed weight averaging and, at 4B, KL distillation. v1.3 also uses an "isolated questions" mask. |
| 7 | The release table (bases, dates, attention per version). | Confirmed, one omission | Ticket 212 omits `pplx-decider-flash-gguf-v1.2` (2026-10-18). |
| 8 | Qwen3.5-4B has full attention in 8 of 32 layers; the other 24 stay causal. | Confirmed | Layers 3, 7, ..., 31. The 24 DeltaNet layers are recurrent, so a mask cannot change them. |
| 9 | Recipe: full fine-tune, 2e-6, warm-up 15%, cosine to 10%, BF16 with FP32 master weights, for the 27B model. | Confirmed for v1.1 only | This is the v1.1 recipe. The v1.3 recipe has three stages, and its hyperparameters are not published. Add: gradient clip 1.0, all weights trained including the vision encoder and the head. |
| 10 | Weight decay 0.01; batch 32, effective 256; maximum length 8,192; 1 epoch; 626,033 rows. | Confirmed | 2,446 steps on 8 GPUs. |
| 11 | The causal v1 model used 2e-6 on 73,000 rows. | Confirmed | Warm-up 5%. The release is update 200 of 286. |
| 12 | The code default for warm-up is 5%, and the noncausal run used 15%. | Confirmed | `--warmup-ratio` default 0.05 in v1.1 `train.py`. |
| 13 | The head is a linear layer with 255 rows and no bias, copied from the `lm_head` rows of the code tokens (A, B, C and so on). | Confirmed | 26 letters and 229 two-letter codes. At 4B the head stays almost equal to the base rows (cosine 0.99999). |
| 14 | The model reads the hidden state at a marker token. It does not generate text. | Confirmed for v1.2 and later | The marker is `<|fim_suffix|>`. v1 and v1.1 read the last token. |
| 15 | The flash card says "distilled from the 27B model"; distillation weight 1.0, temperature 2.0, cross-entropy 0.0, readout frozen. | Confirmed | `decision_config.json` of flash v1.3. |
| 16 | The flash v1.2 card says that it combines training runs with weight averaging. | Confirmed | "model souping (weight averaging)". |
| 17 | v1.1 card: Decision Index 56.4 to 61.56; "most of the gains" from the mask and more data; no division. | Confirmed | The v1.2 card gives v1.1 62.30 on Decision Index 0.3. |
| 18 | Blog: the ablation shows a gain; no number and no table. | Confirmed for the text | I read the full text. I did not read the figure images. |
| 19 | Blog: "letting the state see the questions matters a lot for several tasks". | Confirmed | Exact quotation. |
| 20 | Blog: distillation "outperforms cross-entropy on the same training data". | Confirmed, with a limit | The blog also says that cross-entropy is better on benchmarks with their own training data. It gives no number. |
| 21 | Blog: span-extraction adapters stay unmerged because a merge "causes some regression on decision requests". | Confirmed | |
| 22 | Decider averages the weights of 3 seeds. | Confirmed | For both text stages. |
| 23 | v1 card: FinancialPhraseBank 84.18% against 75.68% for the base Qwen3.8-27B. | Confirmed | Measured through the Perplexity API. |
| 24 | The cards say "private", but anonymous download works. | Confirmed | Hub API: `private: false`. |
| 25 | The v1.3 repository has inference code only; v1 and v1.1 have the 27B training code. | Confirmed | |
| 26 | For Qwen3.5 the Decider source has a mask hook of about 25 lines. | Confirmed | It needs `transformers` 5.13.0 or later. Perplexity pins 5.17.0. |
| 27 | `Qwen3ForSequenceClassification` already gives the last-token head (cost "Low"). | Wrong for Qwen3.5 | For Qwen3.5-4B the classes are `Qwen3_5TextForSequenceClassification` (v5.9.0 and later) and `Qwen3_5ForSequenceClassification` (v5.3.0 and later). Their `score` head starts random, not from the `lm_head` rows. |
| 28 | No LLM2Vec MNTP adapter exists for Qwen3.5. | Confirmed | McGill-NLP has only `A3-Qwen3.5-*` web-agent models. |
| 29 | At 4B, load FP16 without NF4 "about 8 GB". | Confirmed, with a limit | Text decoder only: 8.41 GB (7.83 GiB). With the vision encoder: 9.08 GB. |
| 30 | The training recipe of the 4B flash model (learning rate, steps) is not published. | Confirmed | Only the loss weights are published. |
| 31 | Decider gives a zero-shot test option for our reader. | Not verifiable here | The inference code exists. The card asks for a GPU with about 8.5 GiB of BF16 weights. I did not verify that it runs on a T4. |
| 32 | The size of the Decider mask gain. | Not verifiable | No number is published. |

## 6. Code changes for Qwen3.5-4B

I could not read `train5.py` of ticket 142. It is not in the repository. This list uses the description in ticket 142: NF4 load, FP16, an LLM2Vec merge, and a swap of `modeling_qwen3.create_causal_mask`.

1. **Pin the versions.** Use `transformers>=5.13` (pin 5.17.0, as Perplexity does). Check that the Kaggle image has a `torch` that this `transformers` version accepts.
2. **Load the text part only.** Use `Qwen3_5TextForSequenceClassification` or `Qwen3_5ForCausalLM` (or `AutoModelForCausalLM`) with the text config. This drops the vision encoder (0.33B) and the multi-token prediction block (0.12B). Do not use `AutoModelForSequenceClassification` on the full config, because it keeps the vision encoder.
3. **Replace the mask swap.** The swap of `modeling_qwen3.create_causal_mask` does not apply to Qwen3.5. Copy the Decider hook: register a forward pre-hook on the text model that gives `attention_mask` as a dictionary, with the padding mask for `full_attention` and `create_recurrent_attention_mask(...)` for `linear_attention`. Use `attn_implementation="sdpa"` and `use_cache=False`.
4. **Change the startup check.** The check "position 0 changes when the last token changes" is still valid, because the 8 full-attention layers carry the change back. Add a second check: a linear-attention layer output at position 0 must not change. Also check that the causal mode still gives the old outputs.
5. **Drop the LLM2Vec MNTP step.** No adapter exists for Qwen3.5. Remove the FP16 merge on the CPU.
6. **Change the LoRA target modules.** Add the DeltaNet projections: `in_proj_qkv`, `in_proj_z`, `out_proj` (and optional `in_proj_a`, `in_proj_b`). Keep `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`. Note that `q_proj` has 2 × the normal output size (query and gate). Do not quantize or adapt `conv1d`, `A_log`, `dt_bias` or the norms.
7. **Head start.** The library head starts random. To copy the Decider design, start the head from the embedding rows of the label tokens (the output layer is tied to the embedding). Read the head at the last token or at a marker token.
8. **Do not compute full-vocabulary logits.** At 3,072 tokens they need 1.4 to 2.8 GiB.
9. **Padding side and pad token.** The tokenizer pad token is `<|endoftext|>`. `GenericForSequenceClassification` finds the last token that is not padding, for left and right padding. The Decider uses left padding.
10. **Chat template.** The Qwen3.5 template adds a thinking block by default. Use `enable_thinking=False`, as the Decider code does, or do not use the chat template.
11. **Kernels.** Try `flash-linear-attention` on the T4. If it fails, the PyTorch fallback runs. Measure the speed of one batch before a full run.
12. **Learning rate.** The 1e-4 of ticket 142 diverged at 8B with the mask change. Published values: 2e-6 for a full fine-tune (Decider v1.1); 2e-5 for LoRA, which did not help Qwen3.5-4B, and 1e-4 for LoRA on Qwen3.5-4B, which helped a little (arXiv 2610.17205, causal model). Start the screen with 2e-5 and 1e-4, warm-up 15%, gradient clip 1.0, 3 seeds.

## 7. What is not verified

- The figures of the blog post (images). They can contain ablation numbers.
- The hyperparameters of the v1.2 and v1.3 training stages and of the 4B distillation.
- Whether the Decider flash model and the `flash-linear-attention` kernels run on a T4.
- The memory numbers in section 4. They are a calculation, not a test.
- The BF16 and SDPA kernel support of the T4. I did not read an NVIDIA source.
- The FP16 stability of Qwen3.5-4B.
- That `Qwen3_5TextForSequenceClassification.from_pretrained` loads the `model.language_model.*` weights correctly. The source (`conversion_mapping.py`) shows a prefix rule, but I did not run it.
- A direct comparison of Qwen3.5-4B and Qwen3-4B on classification. None exists in the sources that I found.
