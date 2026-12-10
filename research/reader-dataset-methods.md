# Dataset methods for the reader training set

Ticket: "Find dataset methods that make a better training set for the reader" (#214). Map: "Decide if news themes can time trend exits" (#193). Date: 2026-12-10.

This file gives a recommendation. It trains no model.

## Short answer

1. **The split is the most important decision.** Split by time. Put all copies of one wire story in one split. Random splits made financial news scores 1.1 to 6.5 times too high (Xue 2026).
2. **Label real passages with the teacher. Select them at random, with strata.** Fully synthetic passages lost 8.1 points where teacher labels on real text lost 2.4 points (Kazemi 2025). Uncertainty sampling with a LoRA model was not better than random selection (STAR 2024).
3. **Run the teacher more than one time and use the agreement.** GPT-4 was 98.49% correct on items where its runs agreed and 74.64% correct on the other items (AFaCTA 2024). A consistency ensemble gave a student +2.4 to +10.1 accuracy points (Lu and Smith 2025).
4. **Use the human gold set as the test key first.** A second fine-tune stage on gold labels adds approximately 0.5 points only (LlamBERT 2024).
5. **Find the rare class "resolved" with a similarity search.** Standard selection found almost no rare items. The search from known rare items gave a minority F1 AUC of 78.05 against 2.9 (AnchorAL 2024).
6. **Drop these methods:** fully synthetic passages, paraphrase augmentation, curriculum order, plain active learning, entity masking of the student input.
7. **No source uses a 4B decoder model as the student.** Almost all evidence is from encoder models of 66M to 435M parameters. Each gain below is thus an estimate for Qwen3-4B.

## Ranked list

"Use" = put it into the teacher labeling run or the reader specification. "Test on dev" = compare it with the baseline on the development split before you use it. "Drop" = do not spend effort.

Cost assumptions: `p` is the teacher cost for one label of one passage. The only measured price in the sources is 1.17 to 3.23 USD for 10,000 short items with GPT-4o (Zhang and Takada 2025, Table VII). The passages here are longer (approximately 500 tokens). The USD figures below are estimates and are not verified.

| Rank | Method | Evidence (measured gain, task, model size) | Cost on Qwen3-4B | Risk | Verdict |
|---:|---|---|---|---|---|
| 1 | Time split, story clusters, group split | Random against time split: MCC 1.1x to 6.5x too high, fine-tuned FinBERT 2.7x (financial news, Xue 2026). News classifier lost 5.46 F1 for each year of time difference (Luu 2022, GPT-2). 14.35% of RealNews validation items have a near-duplicate in train (Lee 2022). Random against document-grouped split: more than 10 F1 (Elangovan 2021, BioBERT). | 0 labels. Some GPU hours for embeddings. | The test set becomes smaller. A bad cluster threshold lets copies through. | Use |
| 2 | Real passages, teacher labels, random selection with strata, learning curve | Real text + LLM labels 79.1% against fully synthetic 73.4% and gold 81.5% (Kazemi 2025, BERT). LoRA + uncertainty sampling equal to or below random (STAR 2024, LLaMA2-7B). Curves flatten at 200 to 500 labels for 2 or 3 classes (Bucher 2024, encoders). LoRA at 4B does not learn from 16 examples (Bohnet 2025, Gemma 3 4B). | 250 to 8,000 labels for each job. Estimate: 8,000 x 2 jobs x 3 runs = 48,000 teacher calls, tens of USD at mini-model prices, not verified. | The curve for a 4B model above 1,000 labels is not known. | Use |
| 3 | Teacher self-consistency: 3 runs or a panel, weight by agreement | 98.49% against 74.64% accuracy on consistent against inconsistent items (AFaCTA 2024, GPT-4). Consistency ensemble: +2.40, +10.07, +5.28 accuracy points for the student (Lu and Smith 2025, RoBERTa-base). Selection by teacher confidence: +5.32 F1 on one dataset (LLKD 2024, RoBERTa-base). | 3p for each passage in place of p. | Related errors of the runs look like agreement. If you remove all disputed items, you remove the hard cases. | Use |
| 4 | Human gold set as test key and for bias correction | With 100 gold labels, interval coverage went from 0.6% to 96.2% (DSL, Egami 2023). Confidence-driven selection of items for human labels: 25% fewer human labels for equal precision (Gligorić 2024). | 200 to 300 labels for each job, approximately 6 to 10 hours of the user. 0 USD. | The gold sample must be random with a known probability. Gold items used for training cannot be test items. | Use |
| 5 | Similarity search for rare-class candidates ("resolved") | Minority F1 AUC 78.05 against 2.9 for standard selection, at 0.09% prevalence (AnchorAL 2024, BERT-base). Class weights and re-sampling give "small to moderate gains" (Henning 2023). | 20 to 50 seed passages. Some hundreds of additional teacher labels. | The training set gets a different class rate from real news. Keep the test set at the natural rate. | Use |
| 6 | Entity-substitution test set and a contrast test set (diagnostic only) | Fine-tuned relation models: F1 72.7 to 45.0 when entities are replaced (Wang 2023). Contrast sets show shortcuts that the usual test hides (Kaushik 2020: 87.4 on original against 82.2 on revised). | 100 to 200 edited passages. The teacher checks each edit. | Edits that do not flip the true label (Sen 2023). | Use as tests |
| 7 | Second fine-tune stage on a part of the gold set | LLM labels 96.02, then gold 96.64 accuracy, with 1,000 gold items (LlamBERT 2024, RoBERTa-large). Less than 1% gain on 6 of 8 datasets (Zhu 2023). | 0 new labels. It uses approximately 100 gold items that are then not test items. | A smaller test key. | Test on dev |
| 8 | Teacher rationale after the label, as extra training text | +0.81 Favg for FlanT5 and +4.71 for T5 on 3-class stance (Yuan 2024, 80M to 780M). +4 to +5 points for Phi-1.5 and Gemma-2B on choice questions (Wadhwa 2024). A rationale before the label was worse in 9 of 9 pairs. | More teacher output tokens. No source reports the cost. Estimate: 2 to 4 times the output cost. | A wrong rationale teaches a wrong cause. The reader must not write the rationale during operation. | Test on dev |
| 9 | Soft labels from the panel consensus | Soft against hard labels from LLM log-probabilities: -.037 to +.033 F1 (RED-CT 2024, RoBERTa-large). Human labels: +3.55 points with 100 votes for each item, no difference with 6.7 votes (Singh 2025). | 0. The consensus of #209 gives the probabilities. | No stable gain with a panel of 3 to 5 members. | Test on dev |
| 10 | Review of disputed items by a person or a stronger model | Gold labels on the 5% to 25% most uncertain items: no gain (Lu and Smith 2025). Routing by confidence against random 10%: -.044 to +.016 F1 (RED-CT 2024). Routing by entropy: 56.9 against 53.2 macro F1 (CoAnnotating 2023). | 100 to 400 yes/no answers. | A person who sees the teacher label agrees too frequently (Wang 2024, summary only). Hide the teacher label. | Test on dev |
| 11 | Out-of-fold error hunt (loss ranking, confident learning) for review | Loss ranking finds human label errors: AUPR 0.38 to 0.68 (Chong 2022, DeBERTa-v3-base). Classic noise methods on LLM labels: -0.4 to +2 points (Ye 2025, BERT). No source tests confident learning on LLM teacher labels. | Approximately 5 additional training runs. | Hard and rare items look like errors. Do not delete them without review. | Test on dev |
| 12 | Counterfactual edits and hard negatives in the training set | At equal size, edits cost 1.7 points on the original test and gave +9.0 on the edited test (Kaushik 2020, BERT). No advantage against the same quantity of new real data (Huang 2020, RoBERTa-base). Edits made the negation bias worse (Joshi 2022). Training on contrast items only: -5.3 points; mixed: -1.0 (Román Jaimes 2025). | 500 to 2,000 edits. Each edit needs a second teacher check. | A new shortcut on the edited words. A shift away from real news style. | Test on dev, small mix only |
| 13 | Rule members and weak supervision | Rules stay useful above 1,000 clean labels on tasks with many classes (BoxWRENCH 2025). Keyword rules written by an LLM: precision 0.15 and 0.26 against 0.91 and 0.70 for expert rules. No source tests a panel of rules and LLMs. | Some hours to write rules. | Rules with low precision decrease the consensus. | Test on dev (as in #209) |
| 14 | Fully synthetic passages | Financial PhraseBank macro-F1: real 83.2, synthetic 48.2 (zero-shot) and 70.6 (few-shot) (Li 2023, BERT). Best synthetic method 81.38 against real 89.43 (SynthesizRR 2024, DeBERTa-v3-large). A detector calls only 4% to 20% of synthetic text "real" (Veselovsky 2023). | Generator tokens. | Shift away from real news. A synthetic validation set gives a false high score. | Drop. Exception: a small supplement for the rare class, test on dev (Møller 2024). |
| 15 | Paraphrase augmentation | -0.14 to +0.27 accuracy points for RoBERTa-base at 500 to full size (Longpre 2020). | Generator tokens. | None, but no gain. | Drop |
| 16 | Plain active learning, coreset selection | See rank 2. Random is 0.9 to 2.0 points behind the best coreset method. Some methods are much worse than random (STAFF 2024, 7B to 13B, generation tasks). | Many training runs. | A selected set is biased. | Drop |
| 17 | Curriculum order | Full data: differences within approximately 1 point, with both signs (Feng 2025, RoBERTa-base). "Random sampling performs either as well or better" (Surkov 2021). | Low. | None, but no gain. | Drop |
| 18 | Entity, date or number masking of the student input | Zero-shot LLMs: correlation of raw and masked sentiment 0.864 to 0.879; the loss is largest for numbers and dates (Wu 2025). Simple NER masking leaves the firm identifiable in 57% to 82% of texts. No source measures a fine-tuned student. | A masking pipeline. | For macro news, the names are the theme (#196). | Drop |

## What to put into the teacher labeling run

1. **Cluster the stories before you select passages.** First remove exact and near-exact copies with MinHash. Then group edited reprints with embedding similarity and connected components. N-gram hashing alone found reprinted wire stories badly: Adjusted Rand Index 73.7 against 91.5 for a trained bi-encoder (Silcock 2023, old newspaper scans; the difference can be smaller for clean digital text). Label one passage for each cluster.
2. **Give each passage a cluster number and a date.** Keep them after the news text is deleted. The split and each later audit need them.
3. **Select passages at random inside strata.** Strata: year, market group, theme. This gives a training set that covers all periods and themes.
4. **Add a rare-class search.** Take 20 to 50 passages that the teacher or the user labels "resolved". Get their nearest passages from the pool. Let the teacher label them. Record which passages came from the search.
5. **Run the teacher 3 times, or use the panel of #209.** Record each run, not only the consensus. Record the agreement for each passage.
6. **Ask for a short rationale after the label** on a part of the passages (for example 2,000). This permits the test of rank 8 with no second teacher run. The reason: the news text is deleted after training.
7. **Draw the human gold set at random from the same strata**, and record the sampling probability. Do not show the teacher label to the user during gold labeling.
8. **Do not send Opus labels into the training set** (#158).
9. **Do all dev tests before the text is deleted.** The learning curve, the error hunt and the contrast set all need the text.

## What to put into the reader specification

1. **Split.** Train, dev and test by time. A cluster is in one split only. Report the test score for items with and without a near neighbour in the training set.
2. **Clean test window.** The primary test is after the cutoff of the teacher (#196). The student has its own knowledge. The Qwen3 technical report and the model card give no cutoff date. The model came out at the end of April 2025. Thus treat news before that date as possibly known to the student.
3. **Learning curve.** Train at 250, 500, 1,000, 2,000, 4,000 and 8,000 labels for each job. Stop when the gain for each doubling is inside the noise between seeds. This schedule is a proposal of this file, not a source result.
4. **Scores.** Report the score for each class, with "resolved" apart. Keep the test set at the natural class rate.
5. **Training weights.** Start with consensus labels, with a weight from the agreement. Compare with hard labels and with soft labels on dev.
6. **Diagnostics.** An entity-substitution set and a contrast set of 100 to 200 passages (same passage, stage or target changed, checked by the teacher). A large drop on these sets shows a shortcut.
7. **LoRA rank.** One vendor article on Qwen3-4B says that rank 8 and above equal full fine-tuning to 30,000 examples (Baseten 2025). It is a generation task and not a primary paper. Use it as a start value only.

## Evidence for each area

### Label quality

- **Self-consistency.** Ni et al. (AFaCTA) use three reasoning paths with GPT-4. 48.78% of items are consistent. The student (RoBERTa-base) trained on consistent items follows the gold curve; the student trained on inconsistent items is "much lower" (figure only). Lu and Smith use Qwen2.5 3B and 7B teachers and a RoBERTa-base student. Students on LLM labels were far below gold on hard tasks (Manifestos accuracy 71.51 against 83.56) and were unstable (standard deviation 5.31 against 0.23 on Toxic). The consistency ensemble was the one repair that helped.
- **Label-error detection.** Nahum et al. flag items where an ensemble of four LLMs disagrees with the given label with high confidence. Above 95% confidence, more than two thirds of the flagged labels are real errors. Repair of the training set gave "up to 4%". The labels there are human labels, not teacher labels. Chong et al. show that a loss ranking from a fine-tuned model finds errors better than confident learning (AUPR 0.60 against 0.24 on IMDB, but the models are different). Ye et al. say that LLM label noise depends on the item. Confident learning assumes noise that depends on the class only.
- **Soft labels.** Evidence for a small panel is weak. Soft labels help accuracy with many votes for each item. With few votes they help calibration only (Singh 2025).
- **Gold set.** Three uses have evidence: test key, bias correction of estimates (DSL, prediction-powered inference), and a second training stage. The alternative annotator test (Calderon 2025) needs three human labels for each item, so one user cannot run it.
- **Not found:** confident learning or training-dynamics maps on LLM teacher labels; a higher loss weight for gold items; relabel by a stronger LLM with a measured student gain.

### Which passages to label

- **Active learning.** With encoders, the gain against random is 0 to 5 points and is not stable (Margatina 2021; Schröder 2022). With an LLM annotator and a BERT student, uncertainty selection gave +4 F1 at 500 labels on entity tasks (LLMaAA 2023). With LoRA on a 7B model, uncertainty sampling was equal to or below random (STAR 2024). Full LLM labeling of 10,000 items cost 1 to 3 USD and was more accurate than the active-learning classifier (Zhang and Takada 2025). When a label costs cents, more random labels are the safe choice.
- **Rare class.** See rank 5. The Henning survey says that reports must give per-class scores.
- **How many labels.** No primary source gives a learning curve for a LoRA classifier of 1B to 8B parameters above 1,000 labels. This is the largest gap.

### Synthetic and changed data

- **Synthetic.** The loss is small for objective topic labels (AG News -3.8 to -6.0) and large for subjective and finance labels (-10 to -41). The driver and theme-state labels need judgment, so they are nearer to the finance case. More synthetic data did not help (GPT-4o: 70.2% at 100% size, 70.4% at 200%).
- **Counterfactual edits.** They help on edited tests and on some out-of-domain tests when the base set is small (below approximately 2,000 examples). With a stronger pretrained model the gain becomes a loss (RoBERTa: 73.8 to 70.0 on MNLI, Joshi 2022). Positive results with LLM edits (DISCO 2023; Li 2024) have no baseline of equal size with real data.
- **Hard negatives.** Adversarial collection helped on adversarial tests and cost 4 to 10 F1 on standard tests (Kaushik 2021, question answering). A safer source for this project is real passages that name the theme while the teacher gives a different cause. This is an inference of this file.
- **Not found:** a study of style shift for synthetic finance news passages of approximately 500 tokens; a tested ratio of synthetic to real data for classification.

### Leakage and time

- **Time.** All sources that measured it show that a random split gives a score that is too high. Fine-tuning made the difference larger than frozen features did (Xue 2026). New labeled data from the newer period helps more than other adaptation (Luu 2022; Agarwal and Nenkova 2022). Thus the reader needs a plan to add new labels each year.
- **Duplicates.** No source measures how much reprinted wire stories inflate a classifier score. The nearest evidence is in rank 1.
- **Masking.** See rank 18. Entity neutering (Engelberg 2025) hides the firm from an LLM (identification 0.11%) and keeps 96% label agreement, on company news. It masks numbers and dates, which carry the stage information here.
- **Point-in-time models.** ChronoBERT (149M, MIT licence, one model for each year 1999 to 2024) is available as a clean comparison model.
- **Purged splits.** No source applies purged or embargoed splits to news text labels. The labels here come from the text only, so the cluster split and the time split do this job. This is an inference of this file.

## What was read in full and what was not

The reading was done through helper agents on 2026-12-10. For most sources, a fetch tool extracted the HTML full text and a small model read it. Thus a spot check of each number against the named table is necessary before publication. Values that are only in figures were not readable.

**Full text (body and tables):** Kazemi 2025; Li 2023; Veselovsky 2023; Divekar and Durrett 2024; Kaushik 2020; Huang 2020; Joshi and He 2022; Chen 2023 (DISCO); Li 2024; Longpre 2020; Dai 2023; Kaushik 2021; Román Jaimes 2025 (these were read from the PDF files). Nahum 2024; Chong 2022; Ye 2025; Lu and Smith 2025; Ni 2024; Li 2024 (LLKD); Li 2023 (CoAnnotating); Farr 2024 (RED-CT); Singh 2025; Zhu 2023; Csanády 2024; Egami 2023; Gligorić 2024; Calderon 2025; Margatina 2021; Margatina and Aletras 2023; Schröder 2022; Zhang 2023 (LLMaAA); Xiao 2023; Zhang 2024 (STAR); Luccioli 2025; Zhang and Takada 2025; Zhang 2024 (STAFF); Henning 2023; Lesci and Vlachos 2024; Bucher and Martini 2024; Bohnet 2025; Surkov 2021; Feng 2025; Hsieh 2023; Wadhwa 2024; Yuan 2024; Smith 2022; Zhang 2025 (BoxWRENCH); Søgaard 2021; Lazaridou 2021; Agarwal and Nenkova 2022; Luu 2022; Guo 2023; Elangovan 2021; Lewis 2021; Lee 2022; Glasserman and Lin 2023; Engelberg 2026 (survey); Wang 2023; Qwen3 technical report and model card; He 2025 (two papers); Yan 2026 (version 1).

**Partial (the end of a long page was not read):** Xue 2026; Wu 2025; Silcock 2023; Xia 2025 (survey); Sen 2023 and Møller 2024 (results are in figures; conclusions only).

**Abstract or summary only:** Northcutt 2021 (confident learning); Swayamdipta 2020 (dataset cartography); Uma 2021; Angelopoulos 2023; Jiang and Liang 2026; Sarkar and Vafa 2024; Wang 2024 (publisher summary only); Engelberg 2025 "Entity Neutering" (code README only; SSRN refused the request).

**Not verified:**

- Most venue names (they are from memory or from search results).
- The "up to 4%" gain of Nahum 2024 (per-bar values are in a figure).
- The statement of Lu and Smith that repairs recover 60% to 75% of the gap.
- All USD figures in this file.
- The Qwen3 knowledge cutoff (no official value exists in the sources that were read).
- The transfer of each gain from encoder students to a 4B decoder student.
- Found by search and not read: arXiv 2610.06542 and 2609.01244 (Qwen3 size trends); 2606.07630 (active learning with imbalance); 2402.13468 (STENCIL); 2605.26246 (hard and soft labels mixed); 2510.05431; 2506.03857; 2311.01108; 2504.12185.

## Sources

Label quality

- Nahum et al., "Are LLMs Better than Reported? Detecting Label Errors and Mitigating Their Effect on Model Performance", https://arxiv.org/abs/2410.18889
- Chong, Hong, Manning, "Detecting Label Errors by using Pre-Trained Language Models", EMNLP 2022, https://arxiv.org/abs/2205.12702
- Northcutt, Jiang, Chuang, "Confident Learning", JAIR 2021, https://arxiv.org/abs/1911.00068
- Swayamdipta et al., "Dataset Cartography", EMNLP 2020, https://arxiv.org/abs/2009.10795
- Ye et al., "Calibrating Pre-trained Language Classifiers on LLM-generated Noisy Labels via Iterative Refinement", https://arxiv.org/abs/2505.19675
- Lu, Smith, "Feeding LLM Annotations to BERT Classifiers at Your Own Risk", https://arxiv.org/abs/2504.15432
- Ni et al., "AFaCTA", https://arxiv.org/abs/2402.11073
- Li et al., "Learning with Less: Knowledge Distillation from Large Language Models via Unlabeled Data", https://arxiv.org/abs/2411.08028
- Li et al., "CoAnnotating", https://arxiv.org/abs/2310.15638
- Farr et al., "RED-CT", https://arxiv.org/abs/2408.08217
- Wang et al., "Human-LLM Collaborative Annotation Through Effective Verification of LLM Labels", CHI 2024, https://megagon.ai/publications/human-llm-collaborative-annotation-through-effective-verification-of-llm-labels/
- Uma et al., "Learning from Disagreement: A Survey", JAIR 2021, https://doi.org/10.1613/jair.1.12752
- Singh et al., "Distributions In, Distributions Out: The Case for Soft-Label Training", https://arxiv.org/abs/2511.14117
- Jiang, Liang, "Capturing Epistemic Uncertainty in LLM-Based Soft Labeling", https://aclanthology.org/2026.gem-main.21/
- Zhu et al., "Weaker Than You Think: A Critical Look at Weakly Supervised Learning", https://arxiv.org/abs/2305.17442
- Csanády et al., "LlamBERT", https://arxiv.org/abs/2403.15938
- Egami et al., "Using Imperfect Surrogates for Downstream Inference", https://arxiv.org/abs/2306.04746
- Angelopoulos et al., "Prediction-Powered Inference", https://arxiv.org/abs/2301.09633
- Gligorić et al., "Can Unconfident LLM Annotations Be Used for Confident Conclusions?", https://arxiv.org/abs/2408.15204
- Calderon, Reichart, Dror, "The Alternative Annotator Test for LLM-as-a-Judge", https://arxiv.org/abs/2501.10970

Selection, quantity, curriculum, rationales, rules

- Margatina et al., "Active Learning by Acquiring Contrastive Examples", https://arxiv.org/abs/2109.03764
- Margatina, Aletras, "On the Limitations of Simulating Active Learning", https://arxiv.org/abs/2305.13342
- Schröder, Niekler, Potthast, "Revisiting Uncertainty-based Query Strategies for Active Learning with Transformers", https://arxiv.org/abs/2107.05687
- Zhang et al., "LLMaAA", https://arxiv.org/abs/2310.19596
- Xiao et al., "FreeAL", https://arxiv.org/abs/2311.15614
- Xia et al., "From Selection to Generation: A Survey of LLM-based Active Learning", https://arxiv.org/abs/2502.11767
- Zhang et al., "STAR: Constraint LoRA with Dynamic Active Learning", https://arxiv.org/abs/2403.01165
- Luccioli et al., "LLM on a Budget", https://arxiv.org/abs/2511.11574
- Zhang, Takada, "Applying LLMs to Active Learning", https://arxiv.org/abs/2502.16892
- Zhang et al., "Speculative Coreset Selection for Task-Specific Fine-tuning", https://arxiv.org/abs/2410.01296
- Henning et al., "A Survey of Methods for Addressing Class Imbalance in Deep-Learning Based NLP", https://arxiv.org/abs/2210.04675
- Lesci, Vlachos, "AnchorAL", https://arxiv.org/abs/2404.05623
- Bucher, Martini, "Fine-Tuned 'Small' LLMs (Still) Significantly Outperform Zero-Shot Generative AI Models in Text Classification", https://arxiv.org/abs/2406.08660
- Bohnet et al., "A Comparative Analysis of LLM Adaptation: SFT, LoRA, and ICL in Data-Scarce Scenarios", https://arxiv.org/abs/2511.00130
- Baseten Research, "practical LoRA research" (vendor article, not a primary paper), https://labs.baseten.co/articles/practical-lora-research
- Surkov, Mosin, Yamshchikov, "Do Data-based Curricula Work?", https://arxiv.org/abs/2112.06510
- Feng, Liu, Schütze, "Your Pretrained Model Tells the Difficulty Itself", https://arxiv.org/abs/2507.09758
- Hsieh et al., "Distilling Step-by-Step!", https://arxiv.org/abs/2305.02301
- Wadhwa, Amir, Wallace, "Investigating Mysteries of CoT-Augmented Distillation", https://arxiv.org/abs/2406.14511
- Yuan, Xi, Singh, "Reasoner Outperforms: Generative Stance Detection with Rationalization for Social Media", https://arxiv.org/abs/2412.10266
- Smith et al., "Language Models in the Loop", https://arxiv.org/abs/2205.02318
- Zhang et al., "Stronger Than You Think: Benchmarking Weak Supervision on Realistic Tasks", https://arxiv.org/abs/2501.07727

Synthetic and changed data

- Li et al., "Synthetic Data Generation with Large Language Models for Text Classification: Potential and Limitations", https://arxiv.org/abs/2310.07849
- Veselovsky et al., "Generating Faithful Synthetic Data with Large Language Models", https://arxiv.org/abs/2305.15041
- Divekar, Durrett, "SynthesizRR", https://arxiv.org/abs/2405.10040
- Kazemi et al., "Synthetic vs. Gold: The Role of LLM Generated Labels and Data in Cyberbullying Detection", https://arxiv.org/abs/2502.15860
- Møller et al., "The Parrot Dilemma", https://arxiv.org/abs/2304.13861
- Kaushik, Hovy, Lipton, "Learning the Difference that Makes a Difference with Counterfactually-Augmented Data", ICLR 2020, https://arxiv.org/abs/1909.12434
- Huang, Liu, Bowman, "Counterfactually-Augmented SNLI Training Data Does Not Yield Better Generalization Than Unaugmented Data", https://arxiv.org/abs/2010.04762
- Joshi, He, "An Investigation of the (In)effectiveness of Counterfactually Augmented Data", https://arxiv.org/abs/2107.00753
- Chen et al., "DISCO: Distilling Counterfactuals with Large Language Models", https://arxiv.org/abs/2212.10534
- Li et al., "Prompting Large Language Models for Counterfactual Generation: An Empirical Study", https://arxiv.org/abs/2305.14791
- Sen et al., "People Make Better Edits", https://arxiv.org/abs/2311.01270
- Kaushik et al., "On the Efficacy of Adversarial Data Collection for Question Answering", https://arxiv.org/abs/2106.00872
- Román Jaimes, "Mitigating Spurious Correlations in NLI via LLM-Synthesized Counterfactuals and Dynamic Balanced Sampling", https://arxiv.org/abs/2512.18462
- Longpre, Wang, DuBois, "How Effective is Task-Agnostic Data Augmentation for Pretrained Transformers?", https://arxiv.org/abs/2010.01764
- Dai et al., "AugGPT", https://arxiv.org/abs/2302.13007

Leakage and time

- Søgaard et al., "We Need to Talk About Random Splits", EACL 2021, https://aclanthology.org/2021.eacl-main.156
- Lazaridou et al., "Mind the Gap: Assessing Temporal Generalization in Neural Language Models", https://arxiv.org/abs/2102.01951
- Agarwal, Nenkova, "Temporal Effects on Pre-trained Models for Language Processing Tasks", https://arxiv.org/abs/2111.12790
- Luu et al., "Time Waits for No One! Analysis and Challenges of Temporal Misalignment", https://aclanthology.org/2022.naacl-main.435
- Guo, Hu, Yang, "Predict the Future from the Past? On the Temporal Data Distribution Shift in Financial Sentiment Classifications", https://aclanthology.org/2023.emnlp-main.65
- Xue et al., "Temporal Leakage in Financial News NLP: A Multi-Architecture Audit with a Regime-Specific M&A Signal", https://arxiv.org/abs/2608.17223
- Elangovan, He, Verspoor, "Memorization vs. Generalization: Quantifying Data Leakage in NLP Performance Evaluation", https://aclanthology.org/2021.eacl-main.113
- Lewis, Stenetorp, Riedel, "Question and Answer Test-Train Overlap in Open-Domain Question Answering Datasets", https://aclanthology.org/2021.eacl-main.86
- Lee et al., "Deduplicating Training Data Makes Language Models Better", https://arxiv.org/abs/2107.06499
- Silcock et al., "Noise-Robust De-Duplication at Scale", https://arxiv.org/abs/2210.04261
- datasketch, MinHash LSH documentation, https://ekzhu.com/datasketch/lsh.html
- scikit-learn, cross-validation guide (group splits), https://scikit-learn.org/stable/modules/cross_validation.html
- Glasserman, Lin, "Assessing Look-Ahead Bias in Stock Return Predictions Generated By GPT Sentiment Analysis", https://arxiv.org/abs/2309.17322
- Engelberg et al., "Entity Neutering", https://papers.ssrn.com/sol3/papers.cfm?abstract_id=5182756 ; code https://github.com/LukaVuli/Entity_Neutering
- Engelberg et al., "Lookahead Bias in Large Language Models: Measurement and Mitigation", https://arxiv.org/abs/2612.05165
- Wu et al., "Anonymization and Information Loss", https://arxiv.org/abs/2511.15364
- Sarkar, Vafa, "Lookahead Bias in Pretrained Language Models", https://icml.cc/virtual/2025/48685
- Wang et al., "How Fragile is Relation Extraction under Entity Replacements?", https://arxiv.org/abs/2305.13551
- Yang et al., "Qwen3 Technical Report", https://arxiv.org/abs/2505.09388 ; model card https://huggingface.co/Qwen/Qwen3-4B
- He et al., "Chronologically Consistent Large Language Models", https://arxiv.org/abs/2502.21206
- He et al., "Instruction Tuning Chronologically Consistent Language Models", https://arxiv.org/abs/2510.11677
- Yan et al., "DatedGPT", https://arxiv.org/abs/2603.11838
