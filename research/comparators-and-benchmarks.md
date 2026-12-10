# Comparators and public benchmarks for FinSentQwen

**Retrieval date:** 2026-12-10
**Scope:** Research for [#188](https://github.com/neoyipeng2018/nlp-wayfinder/issues/188) (map [#187](https://github.com/neoyipeng2018/nlp-wayfinder/issues/187)). It lists the open-weight models a reader could call the same class as FinSentQwen-4B / 14B, and the public benchmarks that could judge them.
**Sources:** Papers, model cards, dataset cards, licence files and the Hugging Face API (licence tag, parameter count, creation date, revision), all read on the retrieval date. "Unverified" marks anything not confirmed from a primary source. Nothing here was run; every score is a published one.
**Builds on:** [comparison-systems-evidence.md](comparison-systems-evidence.md), [open-aspect-survey.md](open-aspect-survey.md), [compact-model-review.md](compact-model-review.md), and the `specialist-gap-techniques`, `encoder-candidates` and `opus-parity-models` memos on their branches.

## Bottom line

1. **No open model does FinSentQwen's exact job.** Nothing else open takes a news passage plus a named company and returns four aspect labels and an overall label. The only fair same-task comparison is on the **overall company sentiment** cell. The four aspect cells can only be compared with zero-shot LLMs given the same rules prompt.
2. **The class has three kinds of member**, and the comparison needs at least one of each:
   - **General LLMs under the GPU cap, zero-shot with the project's rules prompt.** These are the strongest likely rivals and the only ones that can fill all five cells. Base Qwen3-4B / 14B are the controls that show what the fine-tune adds.
   - **Target-level specialists** (FinABSA, the DeBERTa ABSA checkpoint). They take a target but were trained on headlines or reviews.
   - **Sentence-level finance models** (FinBERT family, FinGPT, FinSenti, NOSIBLE). They cannot take a company. They are the "ignores the target" floor that every reader will ask about.
3. **Two public benchmarks are close enough to judge the overall cell: FinEntity and SEntFiN.** FiQA Task 1 is usable with a mapping. SENTiVENT is the only one with full company news articles, but it needs a derived task. Financial PhraseBank is sentence-level and is a sanity check only.
4. **Every benchmark is evaluation-only for us.** None has a licence that covers both labels and text for training an Apache-2.0 release (SEntFiN is CC BY-NC on its official page; FinEntity text is Reuters; FiQA has no stated grant; PhraseBank is CC BY-NC-SA).
5. **Published scores on these benchmarks are not comparable with what we would measure.** Most come from models fine-tuned on the benchmark's own train split, and the FinEntity headline numbers also score entity extraction. A zero-shot FinSentQwen run should be set beside zero-shot runs of the comparators on the same items, with the fine-tuned numbers shown as context only.

## What FinSentQwen is (from its card)

- LoRA adapter + 3-class head on `Qwen/Qwen3-14B` (14.77B parameters; 4B sibling on `Qwen/Qwen3-4B`). Apache-2.0. 4-bit NF4, about 12 GB VRAM, input capped at 1,024 tokens.
- Input: `Company:` line + `Passage:`. Output: positive / negative / no signal for financial performance, demand, operations, outlook, and overall company sentiment.
- Trained on 5,134 open-licence news passages (VOA, Global Voices and others) with GPT-6.1 labels. Never trained on any benchmark below.
- Source: [model card](https://huggingface.co/neoyipeng/FinSentQwen-14B).
- `clean-rules.md` (the prompt named in the ticket) is **not in this repo's tree or in the Hugging Face model or data repos**. I could not read it. The zero-shot rows below assume it exists somewhere the next ticket can reach.

**Label mapping used throughout.** Benchmark `positive` → positive, `negative` → negative, `neutral` → no signal. This is safe in one direction only: in every benchmark below the target is always present in the text, so "no signal because the company is absent or incidental" is never tested. FinSentQwen's no-signal class is broader than a benchmark's neutral class, and a model trained on neutral-only data is not penalised for that difference on these sets.

## 1. Comparators

Parameter counts, licences and revisions are from the Hugging Face API unless a card is cited. "Fits" means one GPU of about 16 GB with 4-bit weights where needed; it is my arithmetic (about 0.6–0.7 GB per billion parameters at 4-bit, plus context), not a measured figure, unless a card is cited.

### 1a. General LLMs, zero-shot with the rules prompt (can take a company; can fill all five cells)

| Model | Params | Licence | Released | Fits ~16 GB | Notes |
|---|---:|---|---|---|---|
| [`Qwen/Qwen3-14B`](https://huggingface.co/Qwen/Qwen3-14B) @ `40c069824f` | 14.77B | Apache-2.0 | 2025-04 | Yes, 4-bit (the card's own base) | **Control for the 14B.** Same weights without the adapter. |
| [`Qwen/Qwen3-4B`](https://huggingface.co/Qwen/Qwen3-4B) @ `1cfa9a7208` | 4.02B | Apache-2.0 | 2025-04 | Yes, fp16 | **Control for the 4B.** |
| [`Qwen/Qwen3-8B`](https://huggingface.co/Qwen/Qwen3-8B) | 8.19B | Apache-2.0 | 2025-04 | Yes | Middle size; optional. |
| [`Qwen/Qwen3.5-9B`](https://huggingface.co/Qwen/Qwen3.5-9B) @ `c202236235` | 9.65B | Apache-2.0 | 2026-02 | Yes, 4-bit | Newer generation than the base. Vision-language model used text-only. |
| [`Qwen/Qwen3.5-4B`](https://huggingface.co/Qwen/Qwen3.5-4B) @ `851bf6e806` | 4.66B | Apache-2.0 | 2026-02 | Yes | Newer-generation rival in the 4B class. |
| [`google/gemma-4-12B-it`](https://huggingface.co/google/gemma-4-12B-it) | 11.96B | Apache-2.0 | 2026-05 | Yes, 4-bit | Gemma 4 is Apache-2.0 (Gemma 3 was under the Gemma terms and gated). |
| [`google/gemma-4-E4B`](https://huggingface.co/google/gemma-4-E4B) | 8.0B stored (4.5B effective per the earlier memo) | Apache-2.0 | 2026-03 | Yes | 4B-class rival. |
| [`mistralai/Ministral-3-14B-Instruct-2512`](https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512) | 13.95B | Apache-2.0 | 2025-10 | Yes, 4-bit | Also an 8B (8.92B) and a 3B. |
| [`microsoft/phi-4`](https://huggingface.co/microsoft/phi-4) | 14.66B | MIT | 2024-12 | Yes, 4-bit | Older; [`Phi-4-mini-instruct`](https://huggingface.co/microsoft/Phi-4-mini-instruct) is 3.84B, MIT. |
| [`openai/gpt-oss-20b`](https://huggingface.co/openai/gpt-oss-20b) | 20.9B (3.6B active, MoE) | Apache-2.0 | 2025-08 | Yes: the card says it runs "within 16GB of memory" with MXFP4 | Largest model that still meets the cap by its own card. Needs the harmony chat format. |
| [`ibm-granite/granite-4.2-8b`](https://huggingface.co/ibm-granite/granite-4.2-8b) | 8.79B | Apache-2.0 | 2026-08 | Yes | Optional; a 3B (3.66B) also exists. |
| [`meta-llama/Llama-3.1-8B-Instruct`](https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct) | 8.03B | Llama 3.1 licence, gated | 2024-07 | Yes | Needed only as the base of older financial LLMs. No newer small dense Llama exists on the hub. |

Outside the cap (not comparators): `Qwen/Qwen3.6-27B` and `Qwen3.8-27B` (27.8B), `Qwen/Qwen4-35B-A3B` (2026-12-03), Mistral Small 4 (119B), Gemma 4 26B/31B. I did not find a Qwen3.6, Qwen3.8 or Qwen4 model at 14B or below in the `Qwen` org listing.

Published evidence for this group on target-level financial sentiment is old and weak:
- On 1,334 Bloomberg article–target pairs, zero-shot macro-F1 was Llama 3 8B 0.63, Gemma 2 9B 0.66, Gemma 2 27B 0.69, ChatGPT-4o 0.77, DeepSeek-R1 0.81; fine-tuned `deberta-v3-base-absa-v1.1` scored 0.66 ([Muhammad et al., CLiC-it 2025, Table 3](https://aclanthology.org/2025.clicit-1.74.pdf)).
- On FinEntity with extraction, zero-shot F1 was Llama 3 8B 0.350, Gemma 2 9B 0.367, Mistral 7B 0.368, Qwen 2 72B 0.483, GPT-4o 0.523, Claude 3.5 Sonnet 0.655 ([FLaME, Table 2](https://arxiv.org/abs/2506.15846)).
- On Financial PhraseBank (all-agree), zero-shot Qwen 2.5 reached 92.1% accuracy, level with FinBERT-Tone at 91.7% and not significantly below Claude Opus 4.5 at 93.6% ([Bisharat & Hean, arXiv 2609.20198, July 2026](https://arxiv.org/abs/2609.20198)). The Qwen 2.5 size is not stated in the text I extracted.
- No published target-level score exists for any 2025–2026 small model in this table. These rows are the least predictable part of the comparison.

### 1b. Target-level specialists (can take a company)

| Model | Params | Licence | Input form | Labels | Trained on | Notes |
|---|---:|---|---|---|---|---|
| [`amphora/FinABSA`](https://huggingface.co/amphora/FinABSA) @ `10a5aa4701` | 738M (T5-Large) | Apache-2.0 | Text with the target replaced by `[TGT]`; generates a label | positive / neutral / negative (neutral not shown in the `-Longer` card's examples; **unverified** there) | SEntFiN 1.0 | Card reports ~87% accuracy on an "arbitrarily extracted" SEntFiN split. Warns that long input hurts. |
| [`amphora/FinABSA-Longer`](https://huggingface.co/amphora/FinABSA-Longer) @ `5c26170528` | 738M | Apache-2.0 | Same | Same | SEntFiN 1.0 + unspecified augmentation | "More robust on longer sequences." The better choice for passages. |
| `amphora/FinABSA-DeBERTa` | not in metadata | none stated | Unverified | Unverified | Unverified | Exists on the hub; card not read. |
| [`yangheng/deberta-v3-base-absa-v1.1`](https://huggingface.co/yangheng/deberta-v3-base-absa-v1.1) @ `10c9dff335` | 184M | MIT | Text pair: passage + aspect term (pass the company name) | Negative / Neutral / Positive | SemEval-2014/2016, MAMS and other review ABSA sets; no finance | 512 tokens. The only target-level encoder with a published finance result (0.66 macro-F1 after fine-tuning on Bloomberg data, above). A `-large` (435M, MIT) also exists. |
| [`fhamborg/roberta-targeted-sentiment-classification-newsarticles`](https://huggingface.co/fhamborg/roberta-targeted-sentiment-classification-newsarticles) | not in metadata (RoBERTa-base class) | Apache-2.0 | Sentence with a marked target (NewsSentiment library) | positive / neutral / negative | NewsMTSC political news, person targets | News-domain target model, wrong target type. Optional. |
| [`microsoft/Sentiment-Analysis-7B`](https://huggingface.co/microsoft/Sentiment-Analysis-7B) | 7.24B (Mistral-7B-Instruct-v0.2) | MIT | System prompt defines the "Target"; user message | Negative / Neutral / Positive | ~300 internal examples, RL with an LLM judge | Released 2026-10. Built for user messages aimed at a product or agent, not news. Card reports 72.8% accuracy on an unnamed set. Not a finance model; listed because it takes a target. |
| SEntFiN paper baselines (RoBERTa, FinBERT with target masking) | ~110–125M | — | Headline with `Target` / `Other` placeholders | 3-class | SEntFiN | **No official checkpoints.** [`tahp0604/finbert-sentfin`](https://huggingface.co/tahp0604/finbert-sentfin) (109M, MIT tag, 2026-04) is a community re-fine-tune of `ProsusAI/finbert`; its MIT tag conflicts with the base model's CC BY-NC-SA 4.0. |
| FinEntity paper models (BERT-CRF, FinBERT-CRF) | ~110M | — | Paragraph; tags entity spans and sentiment itself | 3-class per span | FinEntity | **No published checkpoint.** The [repo](https://github.com/yixuantt/FinEntity) has training notebooks only. |
| STRIDE (T5-Base policy + frozen Llama 3.2 1B) | ~0.25B + 1B | none stated | Headline + aspect | 3-class | SEntFiN, FinEntity | **No weights released**; [repo](https://github.com/sujayrittikar/stride_sentiment_analysis) has a notebook and data files. |
| SILC-EFSA (fine-tuned LLaMA2-7B-Finance + correction stage) | 7B | none stated | Text; extracts entity–sentiment pairs | 3-class | FinEntity, SEntFiN-Span | Code and data on [GitHub](https://github.com/NLP-Bin/SILC-EFSA); weights **unverified**. |

### 1c. Sentence-level finance models (cannot take a company)

These classify the whole input. To run them on a target-level item, the fair options are (i) pass the passage as is and copy the label to the company, or (ii) pass only the sentences that name the company. Both must be declared before scoring.

| Model | Params | Licence | Labels | Trained on | Notes |
|---|---:|---|---|---|---|
| [`ProsusAI/finbert`](https://huggingface.co/ProsusAI/finbert) @ `0bc2ac10dd` | 109M | **CC BY-NC-SA 4.0** (card now states it; the 2026-09 memo found no licence) | positive / negative / neutral | Reuters TRC2 (pretraining), Financial PhraseBank | 3.3M downloads a month: the model every reader expects. Non-commercial. |
| [`yiyanghkust/finbert-tone`](https://huggingface.co/yiyanghkust/finbert-tone) | ~110M (not in metadata) | none stated | Positive / Negative / Neutral | Analyst reports (per its paper; card not re-read) | 0.62 macro-F1 after fine-tuning on the Bloomberg target set. |
| [`mrm8488/distilroberta-finetuned-financial-news-sentiment-analysis`](https://huggingface.co/mrm8488/distilroberta-finetuned-financial-news-sentiment-analysis) | 82M | Apache-2.0 tag | 3-class | Financial PhraseBank | Tag is Apache-2.0 although the training data is CC BY-NC-SA. |
| [`ahmedrachid/FinancialBERT-Sentiment-Analysis`](https://huggingface.co/ahmedrachid/FinancialBERT-Sentiment-Analysis) | ~110M | none stated | 3-class | Financial PhraseBank | Popular (154k downloads a month). |
| [`Jean-Baptiste/roberta-large-financial-news-sentiment-en`](https://huggingface.co/Jean-Baptiste/roberta-large-financial-news-sentiment-en) | 355M | MIT | 3-class | Own Canadian news set + PhraseBank 75%-agree | |
| [`tabularisai/ModernFinBERT`](https://huggingface.co/tabularisai/ModernFinBERT) @ `b9b7b7b219` | 150M (ModernBERT-base) | Apache-2.0 | not listed on card | "Synthetic and real financial data" cleaned by an agentic pipeline | 2025-07. Card: FiQA accuracy 0.80 vs FinBERT 0.48; loses to FinBERT on two of three sets. |
| [`AnkitAI/FinSense-ModernBERT-Financial-News-Sentiment-Analysis`](https://huggingface.co/AnkitAI/FinSense-ModernBERT-Financial-News-Sentiment-Analysis), [`mrm8488/ModernBERT-base-ft-financial-news-sentiment-analysis`](https://huggingface.co/mrm8488/ModernBERT-base-ft-financial-news-sentiment-analysis), [`tsphua/modernbert-fingpt`](https://huggingface.co/tsphua/modernbert-fingpt) | 150M each | Apache-2.0 tags | 3-class (FinGPT one has more) | PhraseBank / FinGPT sentiment train | 2024-12 to 2026-07. Cards not read; metadata only. |
| `SALT-NLP/FLANG-BERT`, `FLANG-ELECTRA` | ~110M | none stated | none (masked-LM only) | — | Not runnable as classifiers without fine-tuning. FLUE: FPB accuracy 0.912 / 0.919 ([Shah et al., 2022](https://arxiv.org/abs/2211.00083)). |
| [`NOSIBLE/financial-sentiment-v1.1-base`](https://huggingface.co/NOSIBLE/financial-sentiment-v1.1-base) (also `v1.2-base`, 2026-04) | 596M (Qwen3-0.6B) | Apache-2.0 | positive / neutral / negative (constrained decoding) | ~100k search-result snippets, LLM-labelled; PhraseBank used for evaluation only | Claims to beat FinBERT on PhraseBank; the number is only in a plot. Same model family as ours, much smaller. |
| [`Ayansk11/FinSenti-Qwen3-4B`](https://huggingface.co/Ayansk11/FinSenti-Qwen3-4B) and siblings (Qwen3 0.6B–8B, Qwen3.5 0.8B–9B) | 4.02B (9.65B for `-Qwen3.5-9B`) | Apache-2.0 | positive / negative / neutral, with `<reasoning>` text | `Ayansk11/FinSenti-Dataset`, ~15k samples with teacher chain-of-thought; SFT then GRPO | 2026-04. **Same base as FinSentQwen-4B.** Headline or 1–3 sentence input, no target field. Benchmark results "forthcoming" on the card. |
| FinGPT: [`FinGPT/fingpt-sentiment_llama2-13b_lora`](https://huggingface.co/FinGPT/fingpt-sentiment_llama2-13b_lora), [`fingpt-mt_llama3-8b_lora`](https://huggingface.co/FinGPT/fingpt-mt_llama3-8b_lora) | LoRA on 13B / 8B | MIT tag on adapters; bases are Llama 2 / Llama 3 licences | negative / neutral / positive via instruction | `fingpt-sentiment-train` (76.8k news and tweet items; includes FPB / FiQA / TFNS / NWGI training data per the project, split overlap **unverified**) | Weighted F1 from the [repo](https://github.com/AI4Finance-Foundation/FinGPT): v3.3 (13B) FPB 0.882, FiQA-SA 0.874, TFNS 0.903, NWGI 0.643; FinBERT 0.880 / 0.596 / 0.733 / 0.538. No published score for the Llama 3 adapter. |
| FinMA: [`TheFinAI/finma-7b-full`](https://huggingface.co/TheFinAI/finma-7b-full) | 6.74B (LLaMA-1) | MIT tag, gated; base LLaMA is research-only | Instruction | PIXIU instruction data incl. FPB and FiQA-SA | [PIXIU Table 5](https://arxiv.org/abs/2306.05443): FPB F1 0.86–0.88, FiQA-SA F1 0.79–0.87. 2023 model. |
| [`TheFinAI/Fin-o1-14B`](https://huggingface.co/TheFinAI/Fin-o1-14B) / `Fin-o1-8B` | 14.77B / 8.19B | Apache-2.0, auto-gated | Chat | FinCoT reasoning data (FinQA, DocMath, XBRL) | 2025-05. **Same base as FinSentQwen-14B (Qwen3-14B).** Trained for numeric reasoning, not sentiment; no sentiment score on the card. Usable only as a zero-shot LLM. |
| [`DragonLLM/Qwen-Open-Finance-R-8B`](https://huggingface.co/DragonLLM/Qwen-Open-Finance-R-8B) | 8B (Qwen3-8B) | Apache-2.0, gated | Chat | ~2M finance, translation and general samples | General finance LLM (EN/FR/DE). No sentiment results. |
| [`SUFE-AIFLM-Lab/Fin-R1`](https://huggingface.co/SUFE-AIFLM-Lab/Fin-R1) | 7.6B (Qwen2.5-7B) | Apache-2.0 per README badge; none in metadata | Chat | Chinese + English financial reasoning | 2025-03. Card: TFNS 71.0 vs 68.0 for its base. |
| `instruction-pretrain/finance-Llama3-8B`, `AdaptLLM/finance-LLM`, `TheFinAI/FinLLaMA-instruct` | 8.0B / 6.7B / 8.0B | Llama 3 / none / Llama 3 (gated) | Chat | Finance news and filings | 2023–2024 domain-adapted LLMs. Cards not re-read. Low priority. |

Not usable: BloombergGPT (no weights), `yixuantt/InvestLM-mistral-AWQ` (46.7B, over the cap), Fin-o1 siblings above 14B, the 2026 QLoRA benchmark models of [Luo, arXiv 2608.04200](https://arxiv.org/abs/2608.04200) (no released adapters found in the text read). That paper is still useful context: QLoRA on Qwen2.5-7B / Llama 3 8B / Mistral-7B reached 0.86–0.88 macro-F1 on a pooled five-source sentence-level test, against 0.73 for zero-shot Qwen2.5-7B and 0.68 for off-the-shelf FinBERT.

## 2. Benchmarks

| Benchmark | Text | Target given? | Labels → ours | Size | Licence; eval-only use | Best published scores |
|---|---|---|---|---|---|---|
| **FinEntity** ([Tang et al., EMNLP 2023](https://aclanthology.org/2023.emnlp-main.956/)) | Reuters news paragraphs | Entity spans annotated (companies, organisations, asset classes). ~60% of paragraphs have several entities. | Positive / Negative / Neutral → direct | 979 paragraphs, 2,131 entities (503 / 498 / 1,130). One `train` split on HF; the paper used a random 80/20 split. | Annotations **ODC-BY** ([repo](https://github.com/yixuantt/FinEntity), [HF card](https://huggingface.co/datasets/yixuantt/FinEntity)). Text is from the Refinitiv Reuters database; neither card addresses the text rights. Evaluation use is the normal research use; redistribution of the text by us is not cleared. | *With extraction, fine-tuned:* FinBERT-CRF macro-F1 0.85 (paper Table 3); SILC-EFSA 0.891, fine-tuned LLaMA2-7B-Finance 0.868 ([SILC, COLING 2025](https://aclanthology.org/2025.coling-main.333/)). *With extraction, zero-shot:* GPT-3.5 0.56 (paper); GPT-4o 0.73 (SILC); Claude 3.5 Sonnet 0.655, o1-mini 0.662 (FLaME). *Target given, trained:* STRIDE F1 0.933, macro-F1 0.923, accuracy 0.942 ([Rittikar & Ramanna, 2026](https://proceedings.mlr.press/v318/rittikar26a.html); split not documented in the repo). |
| **SEntFiN 1.0** ([Sinha et al., JASIST 2022](https://arxiv.org/abs/2305.12257)) | Indian financial headlines (Economic Times), 2011–2015 | Yes, entity from a curated database. 2,847 multi-entity headlines; 1,233 with conflicting sentiment. | positive / negative / neutral → direct | 10,753 headlines, 14,404 entity–sentiment pairs (5,074 / 3,814 / 5,516). No official split. | **Conflicting.** The authors' [Kaggle page](https://www.kaggle.com/datasets/ankurzing/aspect-based-sentiment-analysis-for-financial-news) says CC BY-NC 4.0 (read from the Kaggle API today). The [`pyRis/SEntFiN`](https://github.com/pyRis/SEntFiN) GitHub repo ("Dataset and codes for SEntFiN") carries an MIT licence, as does the `tasksource/sentfin` mirror. Treat as non-commercial; research evaluation is fine under either. | *Fine-tuned, 5-fold CV:* RoBERTa 94.29% accuracy, FinBERT 93.27% F1 (paper). STRIDE F1 0.946, accuracy 0.950. FinABSA ~87% accuracy on its own split. *With extraction (SEntFiN-Span):* SILC 0.790; GPT-4o zero-shot 0.595. No zero-shot score with the target given was found. |
| **FiQA 2018 Task 1** ([site](https://sites.google.com/view/fiqa/home)) | Microblog posts and news headlines | Yes: target company or entity, plus a taxonomy aspect | Continuous score in [−1, 1] → needs thresholds. The usual 3-class cut is ±0.1 (BloombergGPT / PIXIU convention; **not re-verified here**). | 1,173 items; common split 822 / 117 / 234 ([`TheFinAI/en-fiqa-absa`](https://huggingface.co/datasets/TheFinAI/en-fiqa-absa)) | Organiser site states no licence for Task 1. FLUE and PIXIU list it as "Public"; the gated HF copy is tagged MIT by a redistributor. Evaluation use is common practice; no explicit grant. | *Regression, fine-tuned:* FLANG-ELECTRA MSE 0.034–0.039 ([FLUE](https://arxiv.org/abs/2211.00083)); FinRoBERTa-TRC2 + HiAGM claims −5.6% MSE vs prior best (earlier memo). *3-class "FiQA-SA", trained on its train split:* FinGPT v3.3 weighted F1 0.874, FinMA-30B F1 0.87, fine-tuned OpenAI model 0.887. *Zero-shot:* GPT-4 0.630, FinBERT 0.596 (FinGPT repo). These FiQA-SA scores **ignore the target**. |
| **Financial PhraseBank** ([Malo et al., 2014](https://huggingface.co/datasets/takala/financial_phrasebank)) | Single sentences from company news (OMX Helsinki, LexisNexis) | **No** | positive / negative / neutral → direct | 4,846 (≥50% agree), 4,217, 3,453, 2,264 (all agree). No official split. | **CC BY-NC-SA 3.0**; commercial use needs the authors' licence. Evaluation is fine. | *Trained on it:* FLANG-ELECTRA accuracy 0.919; FinGPT v3.3 weighted F1 0.882; FinBERT 0.880. *Zero-shot, all-agree:* Claude Opus 4.5 93.6% accuracy; Qwen 2.5 92.1%; Claude 3.5 Sonnet F1 0.944 and Gemma 2 9B 0.940 (FLaME, config **unverified**). |
| **SENTiVENT** ([Jacobs & Hoste, 2021](https://doi.org/10.3390/electronics10202554); [HF card](https://huggingface.co/datasets/GillesJacobs/sentivent)) | **Full English business news articles** about 30 S&P 500 companies, 2016-06 to 2017-05 | Sentiment targets annotated (entity, aspect or event), with implicit, investor-view polarity | Polarity per target tuple → needs a derived company-level label (aggregate tuples whose target is the company). Polarity label set not listed on the card (**unverified**). | 288 articles, 6,883 sentences, 4,429 sentiment–target tuples; split 228 / 30 / 30 articles | Annotations **CC BY 4.0**; code Apache-2.0. The [licence notice](https://huggingface.co/datasets/GillesJacobs/sentivent/blob/main/LICENSES/NOTICE.md) says the source news articles are covered by neither licence. Article text is in the rows. | No company-level baseline exists. The paper's triplet task is a different metric. A derived task would be ours to define, which weakens it as a "public" benchmark. |
| **Bloomberg TBFSA** ([Muhammad et al., CLiC-it 2025](https://aclanthology.org/2025.clicit-1.74.pdf)) | Full Bloomberg articles, 2023-09 to 2024-01, four companies (Alphabet, Amazon, Netflix, Nvidia) | Yes | positive / neutral / negative → direct | 1,162 articles, 1,334 article–target pairs (45% / 27% / 28%) | Only URLs and labels are public ([repo](https://github.com/iftikharm895/Target-Based_Sentiment_Analysis_in_Financial_News), no licence file); text needs a Bloomberg Terminal. | Fine-tuned DeBERTa ABSA 0.66 macro-F1; zero-shot DeepSeek-R1 0.81; 5-shot 0.87. **Closest in form to our task, but we cannot obtain the text.** |
| **SemEval-2017 Task 5** ([Cortis et al.](https://aclanthology.org/S17-2089/)) | Microblogs (track 1) and headlines (track 2) | Yes: cashtag or company | Score in [−1, 1] → thresholds | 2,510 microblog items; 1,647 headlines | Not stated in the paper (**unverified**). | Weighted cosine; winners Jiang et al. (track 1) and Mansar et al. (track 2). Top scores are in a figure I could not read (**unverified**; about 0.78 and 0.75 from memory). Largely superseded by FiQA Task 1. |

Also checked and set aside:
- **FLaME** ([Matlin et al., 2025](https://arxiv.org/abs/2506.15846)) and **FinBen**: benchmark suites that reuse FinEntity, FPB and FiQA. They add zero-shot LLM rows, no new target-level data.
- **SEntFiN-Span** and **FinEntCN** (SILC-EFSA): re-tagged SEntFiN and a Chinese set. Extraction-format; no licence stated.
- **EFSA** (Chinese event-level), **FinLin** (automobile-sector reports, news and StockTwits with entity scores; availability and licence not confirmed), **NewsMTSC** (person targets), **PerSenT** (person targets): wrong language or target type.
- **Twitter Financial News Sentiment** (`zeroshot/twitter-financial-news-sentiment`, MIT tag) and **NWGI**: sentence-level, no target.
- **MSTDS** ([`rvv-karma/mstds-multi-source-target-dependent-sentiment`](https://huggingface.co/datasets/rvv-karma/mstds-multi-source-target-dependent-sentiment), 2026-10) and [`hhieupt/sentfin-fiqa-absa`](https://huggingface.co/datasets/hhieupt/sentfin-fiqa-absa) (2026-11): repackagings of the sets above with frozen splits. No new annotations. The second is a convenient loader (SEntFiN 80/10/10 grouped split, FiQA and FinEntity in one schema), but its MIT tag does not override the upstream terms.
- **CCFinance** ([Gawronsky, arXiv 2611.30737](https://arxiv.org/abs/2611.30737), 2026-11): 5.22M Common Crawl news articles with issuer links. Not a sentiment benchmark (its company-sentiment check is 400 model-judged mentions, called exploratory). Relevant to #187's "wider text" question, not to this one.

**No new human-annotated, company-targeted, English financial news benchmark from 2025–2026 was found** in arXiv search, web search or Hugging Face dataset search. I could have missed one that uses different wording.

## 3. Which comparisons are apples-to-apples

| Comparison | Verdict | Why |
|---|---|---|
| FinSentQwen vs zero-shot base Qwen3-4B / 14B, same prompt rules, same items | **Fair, and the cleanest.** | Same weights, same input, same label set. Isolates what the adapter adds. Works on the sealed test (all five cells) and on public benchmarks (overall cell). |
| FinSentQwen vs other zero-shot LLMs under the cap (Gemma 4 12B, Qwen3.5-9B, Ministral 3 14B, Phi-4, gpt-oss-20b) | **Fair on our sealed test and on public benchmarks**, with two conditions. | The prompt must be frozen before scoring and be the same for every LLM. Generation settings (thinking on or off, constrained decoding) must be fixed in advance; they change both score and cost. |
| FinSentQwen vs FinABSA / DeBERTa ABSA on FinEntity or FiQA headlines, target given, nobody trained on the set | **Fair** on the overall cell. | All take a target, all are out-of-distribution. FinEntity is the fairest ground: news paragraphs, neither side trained on it. |
| Any model vs FinABSA or `finbert-sentfin` **on SEntFiN** | **Not fair to us.** | They were trained on SEntFiN, and FinABSA's split is "arbitrary", so test items cannot be separated from its training items. Report FinABSA on SEntFiN as an in-domain upper reference only. |
| FinSentQwen vs FinBERT-family on target-level sets | **Fair only as a floor**, with the input rule declared. | They cannot take a company. On multi-entity items with conflicting sentiment (1,233 SEntFiN headlines; ~60% of FinEntity paragraphs are multi-entity) they must fail by design. Report single-entity and multi-entity slices separately. |
| FinSentQwen vs FinBERT-family / FinGPT / FinMA **on Financial PhraseBank or FiQA-SA** | **Not fair to us, and not our task.** | They trained on those sets, and the task has no target. A reader will still ask for it. Report it as a sentence-level sanity check, with "trained on this set" flagged per model. |
| Our zero-shot scores vs published fine-tuned scores (FinEntity 0.85–0.93, SEntFiN 0.93–0.95) | **Not comparable.** | Those models trained on the benchmark's own split, often with cross-validation and no fixed split. |
| Our target-given scores vs FinEntity extraction scores (FinBERT-CRF 0.85, SILC 0.891, FLaME rows) | **Not comparable.** | Those score span extraction and sentiment jointly, and the paper counts an example correct only if every span and label is right. Only STRIDE reports a target-given setup, with an undocumented split. |
| Any benchmark's neutral vs our no signal | **Partly fair.** | Maps cleanly, but benchmarks never test "company absent or incidental", which is part of our no-signal class. Our sealed test is the only place that shows it. |
| Aspect cells (financial performance, demand, operations, outlook) | **No public benchmark.** | FiQA's aspect taxonomy (Corporate / Stock / Market / Economy) does not match. Only the sealed test and zero-shot LLMs can judge these cells. |
| Headlines and posts (SEntFiN, FiQA) vs our passages | **Fair but out of our stated domain.** | The card says the model is untested on headlines and social text. A loss here is a finding about scope, not about the class claim; decide in advance whether it counts. |

Two further cautions:
- **Contamination runs against us.** FinEntity (2023), SEntFiN (2022), FiQA (2018) and PhraseBank (2014) are all old enough to be in the pretraining data of every 2025–2026 LLM, including Qwen3 itself. This affects all LLM rows about equally, and it is one more reason the sealed test must carry the claim.
- **FinEntity includes non-company entities** (organisations, asset classes such as cryptocurrencies). Our model is defined for a named company. Either filter to company entities with a rule fixed in advance, or report both.

## 4. Recommended shortlist

**Comparators (run all on the sealed test's overall cell and on the public benchmarks; LLM rows also on the four aspect cells):**

| # | Model | Class member because | 14B class | 4B class |
|---|---|---|---|---|
| 1 | `Qwen/Qwen3-14B` / `Qwen/Qwen3-4B`, zero-shot, rules prompt | Own base, no adapter | ✔ | ✔ |
| 2 | `google/gemma-4-12B-it` (Apache-2.0, 11.96B) | Newest strong general model under the cap | ✔ | `gemma-4-E4B` |
| 3 | `Qwen/Qwen3.5-9B` (Apache-2.0, 9.65B) | Newer Qwen generation | ✔ | `Qwen3.5-4B` |
| 4 | `openai/gpt-oss-20b` (Apache-2.0, 16 GB per card) or `microsoft/phi-4` (MIT, 14.66B) | Third vendor; largest that fits | ✔ | `Phi-4-mini-instruct` |
| 5 | `amphora/FinABSA-Longer` (Apache-2.0, 738M) | Only open finance model built to take a target | ✔ | ✔ |
| 6 | `yangheng/deberta-v3-base-absa-v1.1` (MIT, 184M) | Target-level encoder with a published finance result | ✔ | ✔ |
| 7 | `ProsusAI/finbert` (CC BY-NC-SA 4.0, 109M) | The model every reader expects; sentence-level floor | ✔ | ✔ |
| 8 | `Ayansk11/FinSenti-Qwen3-4B` (Apache-2.0, 4.02B) and `TheFinAI/Fin-o1-14B` (Apache-2.0, 14.77B) | Other finance fine-tunes of the **same bases** | Fin-o1-14B | FinSenti-Qwen3-4B |
| 9 | `FinGPT/fingpt-mt_llama3-8b_lora` or `fingpt-sentiment_llama2-13b_lora` | Best-known open financial LLM for sentiment | optional | optional |

Optional extras if time allows: `tabularisai/ModernFinBERT` (the newest finance encoder), `NOSIBLE/financial-sentiment-v1.2-base` (0.6B Qwen3), `mistralai/Ministral-3-14B-Instruct-2512`.

**Benchmarks:**

| # | Benchmark | Role | Condition |
|---|---|---|---|
| 1 | **FinEntity** (979 paragraphs, 2,131 entity labels; annotations ODC-BY) | **Primary public benchmark.** News paragraphs, entity-level, nobody on the shortlist trained on it. | Target given; score all 2,131 (no train split used by anyone zero-shot); company-entity filter fixed in advance. |
| 2 | **SEntFiN 1.0** (10,753 headlines, 14,404 pairs; CC BY-NC 4.0 on Kaggle) | Large target-level set with 1,233 conflicting-sentiment headlines: the best test of "does it use the target". | Headlines are out of our domain; FinABSA is in-domain here. Use the `hhieupt` frozen split or the full set, chosen before scoring. |
| 3 | **FiQA Task 1, headlines and posts** (1,173 items; no stated licence) | Third target-level set; lets FinGPT / FinMA rows appear. | Thresholds fixed in advance; flag models trained on it. |
| 4 | **Financial PhraseBank, all-agree** (2,264 sentences; CC BY-NC-SA 3.0) | Sentence-level sanity check only. | Reported outside the class claim. |

SENTiVENT is the only public set with full company news articles and usable annotation rights, so it is worth a follow-up if the class claim needs article-length public evidence. It needs a derived label and has no baseline, so it should not be in the first pass.

## Could not verify

- `clean-rules.md`: not found in the repo or on Hugging Face.
- SemEval-2017 Task 5 top scores and data licence; FinLin availability and licence.
- FiQA ±0.1 thresholds (convention recalled, source not re-read).
- Whether FinGPT's training set overlaps the FPB / FiQA test splits it reports on; PIXIU's split details.
- FinABSA-Longer's neutral label; `amphora/FinABSA-DeBERTa` entirely.
- Parameter counts where the hub has no safetensors metadata (finbert-tone, FinancialBERT, FLANG, NewsMTSC RoBERTa).
- SILC-EFSA weights; STRIDE's train/test split; whether the 2608.04200 adapters are public.
- 16 GB fit for every LLM except Qwen3-14B (project-measured) and gpt-oss-20b (card claim).
- The FPB config used in FLaME; the Qwen 2.5 size in Bisharat & Hean. The FLaME numbers were read from its Table 2 by column position in the HTML and should be re-checked against the PDF before they are quoted.
- Cards for the ModernBERT PhraseBank fine-tunes, `finance-Llama3-8B`, `AdaptLLM/finance-LLM` and `FinLLaMA` were not read; their rows come from hub metadata.
