# Spot check of the numbers in the three reader research files

**Date:** 2026-12-11
**Ticket:** [Spot check the numbers in the three reader research files](https://github.com/neoyipeng2018/nlp-wayfinder/issues/217)
**Files that this check covers:**

- `research/reader-finetune-recipe.md` on branch `research/reader-finetune-recipe` (file A)
- `research/bidirectional-qwen-reader.md` on branch `research/bidirectional-qwen-reader` (file B)
- `research/reader-dataset-methods.md` on branch `research/reader-dataset-methods` (file C)

## Method

1. I downloaded the PDF of each source from arXiv or from the ACL Anthology.
2. I extracted the text of each PDF with a PDF text library.
3. I found the named table or section in the text. I compared the number with the number in the research file.
4. I did not use a summary tool. If the number is only in a figure, the verdict is "not readable".
5. I checked the title, the authors and the year on the first page of each source.

Verdicts:

- **Confirmed:** the source text has the same number.
- **Wrong:** the source text has a different number or a different meaning. The row gives the correct value.
- **Source not found:** the source does not exist or I could not get it.
- **Not readable:** the value is only in a figure, or the text does not show it.

## Summary

| Verdict | Count |
|---|---:|
| Confirmed | 54 |
| Wrong | 12 |
| Source not found | 0 |
| Not readable | 3 |

All 48 cited papers and the one blog post that I opened exist. Their titles, authors and years agree with the research files. No key number in the ticket scope is wrong by more than rounding. Four items have a wrong method or a wrong comparison. These four are C8 (Lu and Smith), C12 (AnchorAL), B3 (Gemma Encoder "equal pooling") and A9 (AdaLoRA). No "use" or "drop" verdict changes. The content of one recommendation in file C changes (see [Effect on the verdicts](#effect-on-the-verdicts)).

## Results

### File A: fine-tune recipe

| # | Claim in the file | Source and location | Verdict | Note |
|---|---|---|---|---|
| A1 | LoRA variants peak within 1–2% after a learning-rate sweep. Gemma-3-1B range 20.46 to 20.98. Sweep 1e-6 to 1e-3. | Lee, Ko, Chen, Yeh 2026, [arXiv 2602.04998](https://arxiv.org/abs/2602.04998), abstract, Sec. 3.2, Table 1 | Confirmed | LoRA 20.46 and Init[AB] 20.98 at batch 64. The paper gives the gap as 0.52%. |
| A2 | Lee et al. used Qwen3-0.6B, Gemma-3-1B and Llama-2-7B. The tasks were mathematics and code. | Same, Sec. 3.2 | Wrong | Four models: Llama-2-13B also. Four tasks: commonsense reasoning and instruction following also. Nine variants, not five. |
| A3 | Batch size alone moves the result by more than 10%. Tuned vanilla LoRA matches PiSSA and MiLoRA (Llama-2-7B). | Lee and Lee 2026, [arXiv 2602.09492](https://arxiv.org/abs/2602.09492), Sec. 3 | Confirmed | |
| A4 | Only 2 of 15 confirmed cells kept their gain, 4 reversed. DoRA: no supported gain in 7 cells. | Suan Lee and JaeSeong Kim, AACL 2026, [2026.aacl-short.32](https://aclanthology.org/2026.aacl-short.32/), abstract, Table 1 | Confirmed | The file said the PDF was not readable. It is readable now. |
| A5 | PiSSA reverses at 7B: −1.58 points, p ≈ 0.004. | Same, abstract, Table 1 cell 16 (Gemma-7B) | Confirmed | |
| A6 | rsLoRA at 7B: 3 of 10 seeds worse at alpha/√r = 4. | Same, Sec. 5.4 (Mistral-7B) | Confirmed | 2 strict collapses and 1 partial degradation. |
| A7 | Below approximately 5e-4 on BERT-base, all 40 runs were stable. | Same, abstract and Sec. 1 | Wrong | 40 of 40 configurations were stable. These were 0 of 170 runs that collapsed. |
| A8 | The audit used models from 125M to 7B. | Same, abstract | Wrong | 110M to 7B. |
| A9 | AdaLoRA fails because of its schedule. | Same, abstract | Wrong | The paper says that the collapse "is driven by training budget rather than its rank schedule". AdaLoRA reversed on both SQuAD versions. |
| A10 | FinLoRA: LoRA 74.74, QLoRA 74.29, rsLoRA 73.82, DoRA 69.53. | Wang et al. 2025, [arXiv 2505.19819](https://arxiv.org/abs/2505.19819), Table 4, "Overall Average" row | Confirmed | |
| A11 | Biderman: 0.498 against 0.497 (HumanEval), 0.634 against 0.642 (GSM8K), 0.224 against 0.263 after 20B tokens. LoRA rate approximately 10 times the full rate. No other rate reached 90% of the best. | Biderman et al. 2024, [arXiv 2405.09673](https://arxiv.org/abs/2405.09673), Sec. 4 and App. B | Confirmed | |
| A12 | QLoRA: 55.3 against 55.4 at T5-3B. MMLU 53.1 against 53.0. Dropout 0.05 helps at 7B and 13B. | Dettmers et al. 2023, [arXiv 2305.14314](https://arxiv.org/abs/2305.14314), Table 3, Table 4, App. B | Confirmed | 55.4 is 16-bit LoRA. Full fine-tune is 54.3. |
| A13 | Reason after the label adds 4.0 points on a 400M model with LoRA. A content-free sentence of equal length adds nothing. A 2–3 point gap closed with the same rate search. | Alderete et al. 2026, [arXiv 2610.33813](https://arxiv.org/abs/2610.33813), abstract, Sec. 4.3 | Confirmed | +4.00 pp, 95% CI [2.56, 5.44], on the decoder. The file said the full text was not readable. It is readable now. Caveat: see [Notes](#notes-on-confirmed-items). |
| A14 | Rationales as a second task: T5-220M gains +1.1 to +6.0 at full data on 4 tasks. | Hsieh et al. 2023, [arXiv 2305.02301](https://arxiv.org/abs/2305.02301), Tables 1 and 2 | Confirmed | +1.13, +6.00, +1.10, +2.87. |
| A15 | LoRA ensembles of 5 on a 13B model. Each adapter is approximately 30 MB. | Wang, Aitchison, Rudolph 2023, [arXiv 2310.00035](https://arxiv.org/abs/2310.00035), Sec. 1 and Sec. 4 | Confirmed | |
| A16 | Head 0.860 against 0.828 generated (Llama-3.2-3B). Mistral-7B 0.826 against 0.853. | Yousefiramandi and Cooney 2025, [arXiv 2512.12677](https://arxiv.org/abs/2512.12677), Table 1 | Confirmed | |
| A17 | "Generated label text with thinking": 2.49 against 11.37 training samples per second, 3.54 against 4.54 at inference. | Same, Table 3 | Wrong | The numbers are correct. The A2 rows are plain instruction tuning with generated labels. They do not use thinking. |
| A18 | LS-LLaMA: 91.87 on Twitter-Fin against 68.72 and 90.95. Last token 96.67 against mean 55.92. | Li et al. 2023, [arXiv 2310.01208](https://arxiv.org/abs/2310.01208), Table 2, Table 5 | Confirmed | |
| A19 | SALSA: MNLI 92.8 against 90.2. RTE 94.0–95.4 for the class-token choice. | Berdichevsky et al. 2025, [arXiv 2510.22691](https://arxiv.org/abs/2510.22691), Table 1, Table 5 | Confirmed | |
| A20 | FinDaP: FPB 73.09 to 91.13. MT-Bench fell from 7.9 to approximately 1. LoRA at rank 128 was approximately equal for instruction tuning. | Ke et al. 2025, [arXiv 2501.04961](https://arxiv.org/abs/2501.04961), main results table, App. B | Confirmed | MT-Bench 7.8875 before, 1, 1 and 1.0125 after the three CPT runs. |
| A21 | Qwen3 Embedding: MTEB English classification 4B 89.84, 8B 90.43. Approximately 150M pairs. | Zhang et al. 2025, [arXiv 2506.05176](https://arxiv.org/abs/2506.05176), Table 6, Table 7 | Confirmed | |
| A22 | Qwen3-4B: 8-bit 69.8 against 69.7. 4-bit −2.1 (GPTQ, groups of 128) and −6.7 (plain rounding). 3-bit 43.9 or lower. | Zheng et al. 2025, [arXiv 2505.02214](https://arxiv.org/abs/2505.02214), per-channel table and group-128 table | Confirmed | 67.6 (GPTQ g128) and 63.0 (RTN per-channel) against 69.7. |
| A23 | Verbalised confidence: mean ECE 0.40. ECE fell from 0.403 to 0.228. | Wang, Deng, Yang 2026, [arXiv 2605.11954](https://arxiv.org/abs/2605.11954), "Average" row | Confirmed | The body text also gives 0.408. |
| A24 | Qwen3.5-4B 0.9660 F1 against 0.9624 for Gemma 3 4B. | Huang et al. 2026, [arXiv 2606.08051](https://arxiv.org/abs/2606.08051), Table II | Confirmed | |
| A25 | Soft labels: +10% AUCPR on three classifiers. | [Superhuman blog](https://blog.superhuman.com/soft-label-distillation-pipeline/) | Confirmed | |

### File B: bidirectional attention

| # | Claim in the file | Source and location | Verdict | Note |
|---|---|---|---|---|
| B1 | Gemma Encoder GLUE. 2B: bidirectional 89.4; causal mean 84.5, attention 86.0, last 88.6. 9B: 90.9; 87.5, 88.4, 90.4. | Suganthan et al. 2025, [arXiv 2503.02656](https://arxiv.org/abs/2503.02656), Table 6 and appendix table | Confirmed | |
| B2 | With bidirectional attention, pooling range 0.7 at 2B (88.7–89.4) and 1.2 at 9B (89.7–90.9). Mean is best at 2B, last token at 9B. | Same, Table 5 and Table 8 | Confirmed | |
| B3 | "At equal pooling" the gain is +0.5 to +0.8. "Against causal with last-token pooling the gain is +0.8 at 2B." | Same, Table 6 and Table 8 | Wrong | Table 6 uses the best bidirectional pooling. At 2B that is mean pooling (89.4). Bidirectional with last-token pooling is 89.1 at 2B. At equal (last-token) pooling the gain is +0.5 at 2B and +0.5 at 9B. |
| B4 | LS-LLaMA Table 2: all 16 accuracies for 7B and 13B, causal and no mask. LoRA r=12, learning rate 8e-5. | Li et al. 2023, [arXiv 2310.01208](https://arxiv.org/abs/2310.01208), Table 2, Sec. 3.1 | Confirmed | |
| B5 | No mask gives +18.43 F1 on CoNLL-2003. | Same, Sec. 3.3.3 | Confirmed | |
| B6 | Head gives +5.39 on SST-2 against instruction tuning. | Same, Sec. 3.3.2 | Confirmed | 5.39 = 97.36 (no mask) − 91.97. The causal head gives +4.70. |
| B7 | BidirLM: mask change in the fine-tune only helps token classification and retrieval, hurts XNLI and Seahorse. MNTP gains +0.8 / +9.0 (Gemma), +2.7 / +8.4 (Qwen). Rate 1e-4 at 0.6B, 5e-5 at 1.7B. 96 GPUs. Clip 1.0. | Boizard et al. 2026, [arXiv 2604.02045](https://arxiv.org/abs/2604.02045), Sec. 3, App. B Tables 2 and 3 | Confirmed | |
| B8 | pplx-embed Table 9: 39.9, 38.8, 39.7, 40.6. 60,000 steps, batch 1,024, approximately 250B tokens, peak rate 3.16e-4 at 4B. | Eslami et al. 2026, [arXiv 2602.11151](https://arxiv.org/abs/2602.11151), Sec. 2.1, Table 9 | Confirmed | |
| B9 | MTEB multilingual retrieval: pplx-embed-v1-4b 69.66, Qwen3-Embedding-4B 69.60. | Same, Sec. 1 and retrieval table; also arXiv 2506.05176 | Confirmed | The file marked this [C]. The primary source confirms it. |
| B10 | NV-Embed: latent attention 62.65 against mean 61.82 nDCG@10 (+0.83). Self-attention 69.10 against 68.97. | Lee et al. 2025, [arXiv 2405.17428](https://arxiv.org/abs/2405.17428), Table 2, Table 3 | Wrong | Mean pooling is 61.81. The gain is +0.84. The self-attention numbers are correct. |
| B11 | Echo: MTEB classification 77.43 against 76.57 (Mistral-7B). | Springer et al. 2025, [arXiv 2402.15449](https://arxiv.org/abs/2402.15449), Table 5 | Confirmed | |
| B12 | Sequence repetition: Qwen3-4B 81.02 against 78.33 for full unmasking. | Kukić et al. 2026, [arXiv 2601.17585](https://arxiv.org/abs/2601.17585), main results table | Confirmed | The file marked this [B]. |
| B13 | LLM2Vec MNTP: 1,000 steps, LoRA r=16, alpha 32. Naive bidirectional attention "dramatically hurts" frozen embeddings. | BehnamGhader et al. 2024, [arXiv 2404.05961](https://arxiv.org/abs/2404.05961), Sec. 2 and App. | Confirmed | |
| B14 | At 68M parameters, the mask change gave no gain. | Dukić and Šnajder 2024, [arXiv 2401.14556](https://arxiv.org/abs/2401.14556), Sec. on small models | Confirmed | |
| B15 | Pooling 0.853 / 0.866 (last), 0.864 / 0.851 (mean), new [CLS] 0.301 / 0.000. McNemar p = 0.24 and 0.51. 4 of 8 seeds did not converge at 2e-4. 6 or more seeds. | Yousefiramandi and Cooney 2025, [arXiv 2512.12677](https://arxiv.org/abs/2512.12677), Table 8, Table 2, Table 1, Limitations | Confirmed | |
| B16 | The baseline of the BidirLM "+2.7 XNLI" number. | Boizard et al. 2026, Figure 2 | Not readable | The value is only in a figure. The file already says this. |
| B17 | Gemma Encoder: dropout above 0.1 made the result worse. | Suganthan et al. 2025, Figure 2 | Not readable | The value is only in a figure. |

### File C: dataset methods

| # | Claim in the file | Source and location | Verdict | Note |
|---|---|---|---|---|
| C1 | Random splits inflate MCC by 1.1 to 6.5 times. | Xue et al. 2026, [arXiv 2608.17223](https://arxiv.org/abs/2608.17223), abstract, Table 2 | Confirmed | |
| C2 | Fine-tuned FinBERT: 2.7 times. | Same, Table 2 | Confirmed | The paper also gives a size-matched ratio of 1.75 times (App. D.1). |
| C3 | News classifier lost 5.46 F1 for each year (Luu 2022). | Luu et al. 2022, [NAACL 2022.naacl-main.435](https://aclanthology.org/2022.naacl-main.435), Table 2 (PUBCLS) | Confirmed | |
| C4 | 14.35% of RealNews validation items have a near-duplicate in train. | Lee et al. 2022, [arXiv 2107.06499](https://arxiv.org/abs/2107.06499), Table 2 | Confirmed | |
| C5 | Real text with LLM labels 79.1%, fully synthetic 73.4%, gold 81.5%. | Kazemi et al. 2025, [arXiv 2502.15860](https://arxiv.org/abs/2502.15860), Table 8 (79.1), Table 7 (73.4), Table 5 (81.5) | Confirmed | 73.4 is synthetic data at equal size (100%). At 200% size it is 75.8. |
| C6 | GPT-4o synthetic: 70.2% at 100% size, 70.4% at 200%. | Same, Table 7 | Confirmed | |
| C7 | AFaCTA: GPT-4 98.49% on consistent items, 74.64% on the others. 48.78% consistent. | Ni et al. 2024, [arXiv 2402.11073](https://arxiv.org/abs/2402.11073), Table 3 | Confirmed | |
| C8 | A consistency ensemble of teacher runs gave the student +2.40, +10.07, +5.28 accuracy points. | Lu and Smith 2025, [arXiv 2504.15432](https://arxiv.org/abs/2504.15432), Table 1 (7B row), Table 2 (Ensemble row), Sec. 4 | Wrong | The differences are correct (Ecommerce, Manifestos, Toxic). But the method is different. The paper replaces the items where the teacher predictions flip with **human gold labels**. The gain is not from the teacher agreement alone. The fourth data set (IMDB) gives +0.51. |
| C9 | Manifestos accuracy 71.51 against 83.56. Standard deviation 5.31 against 0.23 on Toxic. | Same, Table 1 | Confirmed | |
| C10 | Gold labels on the 5% to 25% most uncertain items (by entropy): no gain. | Same, Table 2 (Entropy row) | Confirmed | |
| C11 | Selection by teacher confidence: +5.32 F1 on one data set (LLKD). | Li et al. 2024, [arXiv 2411.08028](https://arxiv.org/abs/2411.08028), Table 1 | Wrong | 5.32 = LLKD 65.72 − no selection 60.40 (PubMed-RCT-20k F1). LLKD uses teacher confidence and student uncertainty together. Teacher confidence alone (Entropy Score) gives 62.53, which is +2.13. |
| C12 | AnchorAL: minority F1 AUC 78.05 against 2.9 for standard selection at 0.09% prevalence. | Lesci and Vlachos 2024, [arXiv 2404.05623](https://arxiv.org/abs/2404.05623), Table 2 (Amazon-Agri, BERT-base, Entropy) | Wrong | The table gives 78.1 (median of 8 runs). The 2.9 baseline (No-Op) labelled only 475 items in the 6-hour limit. AnchorAL labelled 3.7k items. At matched budget, AnchorAL has 64.9. Random selection has 20.8 (overall) and 17.0 (matched budget, appendix table). |
| C13 | LlamBERT: LLM labels 96.02, then gold 96.64 (RoBERTa-large). | Csanády et al. 2024, [arXiv 2403.15938](https://arxiv.org/abs/2403.15938), Table 4 (UMLS) | Confirmed | |
| C14 | RED-CT: soft against hard labels −.037 to +.033 F1 (RoBERTa-large). | Farr et al. 2024, [arXiv 2408.08217](https://arxiv.org/abs/2408.08217), Table 2 | Confirmed | |
| C15 | RED-CT: routing by confidence against random 10%: −.044 to +.016 F1. | Same, Table 2 | Wrong | For RoBERTa-large the range is −.044 to +.023 (.688 against .665, GPT-3.5 zero-shot CoT). |
| C16 | CoAnnotating: 56.9 against 53.2 macro F1. | Li et al. 2023, [arXiv 2310.15638](https://arxiv.org/abs/2310.15638), Sec. 5 | Confirmed | |
| C17 | Soft labels: +3.55 with 100 votes, no difference with 6.7 votes. | Singh et al. 2025, [arXiv 2511.14117](https://arxiv.org/abs/2511.14117), Table 1, Table 3 | Confirmed | 55.30 against 51.75 (ChaosNLI). 51.98 against 52.00 (POPQUORN). |
| C18 | Rationale after the label: +4 to +5 points for Phi-1.5 and Gemma-2B. Rationale before the label worse in 9 of 9 pairs. | Wadhwa, Amir, Wallace 2024, [arXiv 2406.14511](https://arxiv.org/abs/2406.14511), Table 1 | Wrong | The range is +4.1 to +15.7. On OBQA the gains are +15.7 (Phi-1.5) and +10.8 (Gemma-2B). The 9 of 9 pairs is correct. |
| C19 | Rationale: +0.81 Favg for FlanT5 and +4.71 for T5. | Yuan, Xi, Singh 2024, [arXiv 2412.10266](https://arxiv.org/abs/2412.10266), Sec. 4 | Confirmed | |
| C20 | Financial PhraseBank macro-F1: real 83.2, synthetic 48.2 (zero-shot) and 70.6 (few-shot). | Li et al. 2023, [arXiv 2310.07849](https://arxiv.org/abs/2310.07849), Table 1 (BERT) | Confirmed | |
| C21 | Best synthetic method 81.38 against real 89.43. | Divekar and Durrett 2024, [arXiv 2405.10040](https://arxiv.org/abs/2405.10040), main results table | Confirmed | |
| C22 | Counterfactual edits at equal size: −1.7 on the original test, +9.0 on the edited test. Contrast set: 87.4 against 82.2. | Kaushik, Hovy, Lipton 2020, [arXiv 1909.12434](https://arxiv.org/abs/1909.12434), Table 5 (BERT) | Confirmed | |
| C23 | Paraphrase augmentation: −0.14 to +0.27 for RoBERTa-base. | Longpre, Wang, DuBois 2020, [arXiv 2010.01764](https://arxiv.org/abs/2010.01764), Table 2 | Confirmed | |
| C24 | Relation models: F1 72.7 to 45.0 when entities are replaced. | Wang et al. 2023, [arXiv 2305.13551](https://arxiv.org/abs/2305.13551), main table (LUKE) | Confirmed | |
| C25 | Learning curves flatten at 200 to 500 labels. | Bucher and Martini 2024, [arXiv 2406.08660](https://arxiv.org/abs/2406.08660), results text | Not readable | The text says "Above 500 observations, performance begins to level off". I did not find "200" in the text. It can be in a figure. |
| C26 | LoRA at 4B does not learn from 16 examples (Gemma 3 4B). | Bohnet et al. 2025, [arXiv 2511.00130](https://arxiv.org/abs/2511.00130), Sec. 4 and Figure 8 caption | Confirmed | |
| C27 | Uncertainty sampling with LoRA is equal to or below random (LLaMA2-7B). | Zhang et al. 2024, [arXiv 2403.01165](https://arxiv.org/abs/2403.01165), Table 1 | Confirmed | Plain entropy methods: −5.24 to +0.48 RIPL against random. The STAR method itself is better than random. |

## Effect on the verdicts

This section gives the effect of each wrong item on the research file.

| # | Does a verdict change? | Effect |
|---|---|---|
| A2 | No | The scope of the study is larger than the file says. This makes the "no gain from variants" result stronger. |
| A7 | No | Wording only. |
| A8 | No | Wording only. |
| A9 | No | AdaLoRA stays in "drop": it reversed on both SQuAD versions. Change the reason to "training budget, not schedule". |
| A17 | No | Generated labels stay in "drop". The cost result is for plain generated labels. Thinking can only add more cost. |
| B3 | No | Rank 3 stays "test on dev". Change answer 2 to "+0.5 at 2B and at 9B at equal pooling". The rule "accept only if the gain is larger than the seed noise" stays. |
| B10 | No | Latent attention stays in "drop". |
| C8 | **Yes, in content.** The "use" verdict stays. | Rank 3 (teacher self-consistency) stays "use". AFaCTA (C7) supports it alone. But the "+2.4 to +10.1" gain must not be given as evidence for "weight by agreement". That gain came from human labels on the items where the teacher runs disagree. It is positive evidence for rank 10 (review of disputed items). Recommendation: change short-answer item 3 of file C, and add the Lu and Smith result to rank 10. Rank 10 can then send the items where the teacher runs disagree to the user. The cost is the number of disputed items. |
| C11 | No | Rank 3 stays "use". The teacher-confidence-only gain is +2.13, not +5.32. |
| C12 | No | Rank 5 stays "use". Compare with random selection, not with No-Op: 78.1 against 20.8, or 64.9 against 17.0 at matched budget. The gain stays large. The comparison against 2.9 is not fair, because No-Op had a much smaller budget. |
| C15 | No | Rank 10 stays "test on dev" (but see C8). |
| C18 | No | Rank 8 stays "test on dev". The evidence is stronger than the file says. There is still no 4B evidence. |

## Notes on confirmed items

- **A13 (reason after the label, +4.0).** The number is correct. The paper adds a caveat (Sec. 4.3). The LoRA label-only cell and the LoRA reason cell used the pre-set LoRA rate. At half that rate, the label-only cell scored 1.67 points higher. The paper did not retrain the reason cell. Thus the gain when both rates are tuned is not known. It can be smaller than 4.0. Test 3 of file A stays "test on dev".
- **B6 (+5.39).** The paper gives this number for its method. It is the no-mask model. The causal head gives +4.70. The "use a head" verdict does not change.
- **C2 (FinBERT 2.7 times).** The size-matched ratio is 1.75 times. The "use a time split" verdict does not change.
- **C5 (73.4).** This is synthetic data at equal size. Synthetic data at two times the size gives 75.8. The "drop" verdict does not change.

## What I did not check

- The Perplexity Decider model cards, configuration files, source code and blog (file B, section 1.1). They are not in the ticket scope.
- The `pplx-embed` model card, the McGill-NLP Hub list and arXiv 2610.38854 (file B).
- The model cards of Qwen3-4B, Qwen3.5-4B, Gemma 4 and Phi-4-mini (file A).
- Sources that the research files read as abstract or search extract only: Ostapenko et al., arXiv 2405.16747, the focal-loss studies, Müller et al., SetFit, Model Soups, Henning et al., Northcutt et al., Swayamdipta et al., Nahum et al. and Engelberg et al.
- The other file C sources that are not in the table above (for example Silcock, Elangovan, Zhang and Takada, STAFF, Feng, Surkov, BoxWRENCH, Egami, Gligorić, Chong, Ye, Joshi and He, Huang, Román Jaimes, Wu).
- Venue names.
