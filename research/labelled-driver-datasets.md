# Labelled datasets that map text to market drivers

Research ticket: [#208](https://github.com/neoyipeng2018/nlp-wayfinder/issues/208). Map: [#193](https://github.com/neoyipeng2018/nlp-wayfinder/issues/193). Date of the search: 2026-12-10.

## How to read this file

- **[V]** = verified on a primary page in this session (the paper text, the dataset card, the licence page, or the repository metadata). The URL follows the claim.
- **[E]** = estimate, or a fact from a secondary page (a search summary, an abstract page that cites the paper). Do not rely on it before a check.
- The two reader jobs are: **driver** (passage + market → the theme that the report gives as the cause of the move) and **theme state** (passage + theme → direction and stage: escalates / continues / eases / resolved).
- Uses: **(a)** seed the theme list, **(b)** check the labels of a teacher, **(c)** help the 4B reader specification.
- Rule of the ticket: paid sources, academic licences and no-redistribution terms are permitted (private use, data deleted after training). No pirated copy and no method that goes around a paywall or a login is proposed here.

## Answer in short

1. No dataset has the driver label for commodity, FX or rates futures on usual days. No dataset has the four-stage theme state label for market themes. The gap is stated in full in the last section.
2. The nearest set for the **driver** job is the Baker-Bloom-Davis-Sammon jump data: human coders read next-day newspaper reports and code the cause that the journalist gives. It covers only large daily moves of stock indexes and of the US 10-year yield.
3. The nearest set for the **theme state** job is CrudeOilNews: human labels for event type, polarity, modality and intensity (an event gets stronger or weaker) on crude oil news. It is small and covers 2015-12 to 2020-01.
4. For the rates sector, the central bank sets (Trillion Dollar Words, WCB) give human labels for stance, forward-looking and certainty. Their licence is non-commercial, which is a question for a private trading use.
5. ACLED forbids all machine-learning use of its data. Do not use ACLED for labels.

## Ranked short list

| Rank | Dataset | Nearest job | Use | Why |
|---|---|---|---|---|
| 1 | Baker-Bloom-Davis-Sammon stock and bond jump codings | driver | a, b, c | Only human-coded "cause that the report gives" label with dates, 1900–2020. Has journalist confidence, which is near the "disagreement" sign. |
| 2 | CrudeOilNews / Commodity News Corpus | theme state (and event type) | a, b, c | Only commodity set with human labels for event type, polarity, modality and intensity. |
| 3 | WCB 25k and Trillion Dollar Words (central bank sentences) | theme state for the rates theme | b, c | Human labels for stance, time and certainty, 1996–2024, 25 banks. |
| 4 | Gold commodity headlines (Sinha and Khandait) | filter step before the driver job | b, c | 11,412 headlines, 2000–2019, high agreement. Labels are price direction and past/future, not cause. |
| 5 | FinCausal 2020 | driver (span format) | c | Cause and effect spans on 2019 financial news, CC0. Mostly company text. |
| 6 | EventStatus corpus (LDC2017T09) | theme state (stage design) | c | Human PAST / ON-GOING / FUTURE labels; shows the agreement that a status label can reach (κ 0.78–0.80). Civil unrest text only. |
| 7 | Kelly-Su-Zhang WSJ recap reasons (2026) | driver (method) | c | Same idea as the driver job with an LLM on one WSJ recap per day, 2002–2024. No data release found. |
| 8 | GPR Threats / Acts index, GDELT Goldstein scale | theme state for geopolitical themes (series, not passage labels) | b (weak) | Rule-made. Open terms. A coarse cross-check only. |

## Group 1: cause of a market move (driver job)

### Baker, Bloom, Davis, Sammon: "What Triggers Stock Market Jumps?"

- **Size and dates.** 1,150 US stock jumps (daily move ≥ 2.5%) from 1900 to 2020; 6,200 daily stock jumps in 16 national markets (UK from 1930, 14 other markets from the 1980s); plus 450 jumps in the US bond market from 1970 to 2020 (daily change in the 10-year constant maturity Treasury rate). [V] https://eprints.lse.ac.uk/113913/1/dp1789.pdf
- The project site states "more than 8,000" jumps in 19 national markets, so the site data is larger than the paper version that was read. [V] https://www.stockmarketjumps.com/
- **Label scheme.** The coder classifies the reason "based on the journalist's characterization" into 17 categories: Macroeconomic News & Outlook; Unknown & No Explanation; Corporate Earnings & Outlook; Sovereign Military & Security Actions; Monetary Policy & Central Banking; Government Spending; Commodities; Regulation; Other Non-Policy; Elections & Political Transitions; Other Policy; Foreign Stock Markets; Taxes; Exchange Rate Policy & Capital Controls; International Trade Policy; Terrorist Attacks & Non-State Violence; plus No Article Found. Primary and secondary reasons are coded. Other fields: journalist confidence (1–3), ease of coding (1–3), geographic source of the news. [V] https://eprints.lse.ac.uk/113913/1/dp1789.pdf
- **Text type.** Next-day articles in the Wall Street Journal, New York Times, Washington Post, Chicago Tribune, Los Angeles Times (US), and the newspaper of record in other countries. [V] same URL.
- **Label origin.** Human coders, trained with a coding guide and 50 training articles; several reads per jump. [V] same URL.
- **Label quality.** Pairwise agreement of coders on the primary category: 43% before World War II and 54% after it for the 17 categories (chance level 13%); 75% and 80% for the policy / non-policy split. Bond jumps: macro news and monetary policy are 72% of the jumps. [V] same URL.
- **Licence.** The site shows "© 2021 Baker, Bloom, Davis, Sammon" and a link to a Google Sheet. No licence text was found. [V] https://www.stockmarketjumps.com/ . Terms for private machine-learning use: not stated; ask the authors. [E]
- **Limits.** Only jump days. Only stock indexes and the US 10-year yield. No FX and no commodity market. It was not verified that the sheet has the article text or the article reference; the paper says the WSJ codings are on the site. The articles themselves come from paid archives. [E]
- **Use.** (a) The 17 categories are a tested first level for the theme list. (b) A teacher can be checked on the jump days if the same next-day article is available from a licensed archive; the agreement of 54% is the human ceiling for a 17-class driver label. (c) The fields "Unknown & No Explanation" and journalist confidence must be in the reader specification: a reader must be able to answer "the report gives no cause".

### Kelly, Su, Zhang: "Explaining Realized Returns: Roll's R² 40 Years Later" (NBER w35885, 2026)

- An LLM extracts the reasons that one Wall Street Journal market recap gives each trading day, 2002–2024, and removes text that restates the price move. The reasons explain about 30–40% of daily and monthly S&P 500 return variation out of sample. Themes: corporate news, macro conditions, monetary policy, sentiment, geopolitics. [E] The NBER page was out of service and the VoxEU page refused the fetch; these facts come from search summaries of https://www.nber.org/papers/w35885 and https://cepr.org/voxeu/columns/explaining-stock-market-why-it-still-so-hard
- **Label origin.** LLM. The model name was not verified. No public data release was found. [E]
- **Use.** (c) only: it is a direct precedent for the driver job (one recap per day, cause text with price words removed). It covers stocks only.

### BIS Working Paper 1294: "Parsing the pulse: decomposing macroeconomic sentiment with LLMs" (2025)

- LLM labels on US news split growth and inflation sentiment into demand and supply parts and then into finer drivers. The page links two Excel data files. [V] https://www.bis.org/publ/work1294.htm
- Dates (2000-01 to 2025-04), the models (GPT-4.1 mini, GPT-5 mini) and the supply-driver classes (commodity prices, supply-chain disruption, government policy, other) are from a search summary. [E]
- **Label origin.** LLM (OpenAI models [E]). The released files are probably index series, not labelled passages. [E]
- **Use.** (a) its driver classes can seed macro themes. A rights question applies if LLM labels are used for training (see the rights section).

### FinCausal (2020, 2022, 2025)

- **2020.** Task 1 (is the text section causal?): 29,444 text sections, 2,136 causal (7.24%). Task 2: cause span and effect span in the causal sections (about 2,400 sections in trial, practice and evaluation sets). Text: 2019 financial news from Qwam, collected on 14,000 websites, sections of 1 to 3 sentences. Licence: "Data are released under the CC0 License". Annotation: one annotator proposes, two others revise until agreement. No agreement figure in the main text. [V] https://aclanthology.org/2020.fnp-1.3.pdf
- **2025.** 5,000 fragments, question-answer format, English (UK annual reports, 2017) and Spanish (annual reports 2014–2018), made by four linguists. Licence not stated in the paper. [V] https://aclanthology.org/2025.finnlp-1.21.pdf
- **Limits.** The effect must be a quantified fact; the text is mostly company news and reports, not macro or commodity market reports. [E]
- **Use.** (c): the cause-span / effect-span format is a tested form for the driver job; the 7% causal rate shows that most passages give no cause.

### DataTales (2024)

- 4.9k market reports paired with tables, for equity, treasury, currency and commodity markets (gold, oil, cattle, corn, dairy, lean hog, soybean, wheat). Sources: Investrade, Totalfarmmarketing, VT Markets, LeapRate. Sentence classes (market movement, market context, external events and influence, prediction) were made with ChatGPT; causal analysis was marked by hand in only 295 sentences of 20 reports. The paper says that the publishers' terms permit non-commercial use. Report dates were not found (one sample is 2023). [V] https://arxiv.org/html/2410.17859v2
- **Label origin.** LLM (ChatGPT) for the sentence classes; human for a small sample.
- **Use.** (c) weak: it is a source of market-wrap text for grains and livestock, where news archives are thin. It has no cause label.

### Other sets near the driver job

- **NIFTY headlines.** Daily top headlines 2010-01-06 to 2023, with Rise / Fall / Neutral labels of the US stock market made from prices (rule). No cause label. [V] https://arxiv.org/pdf/2405.09747
- **FNSPID.** More than 10 million stock news records, no human label, CC BY-NC 4.0. [V] https://huggingface.co/datasets/Zihan1004/FNSPID
- **FinSen.** About 160,000 records, 197 countries, 2007–2023, text from Trading Economics; sentiment is made by FinBERT (model, not human). Repository licence MIT. [V] https://arxiv.org/pdf/2408.01005 , https://api.github.com/repos/EagleAdelaide/FinSen_Dataset/license . The text is short macro and market notes with dates, so it is a possible passage source; rights to the Trading Economics text are not verified. [E]
- **CAMEF (2025).** Six types of US macro releases, 2008 to 2024-04, with intraday prices of five US assets; counterfactual texts are made by an LLM. No cause label from news. [V] https://arxiv.org/pdf/2502.04592
- **EDT (2021).** 9,721 articles with 11 corporate event types (human) and 303,893 press releases (2020-03 to 2021-04). Company events only. [V] https://arxiv.org/pdf/2105.12825
- **EconCausal, EconNLI, MacroLens.** Question sets on economic causal reasoning from papers, not labels on dated news. [E] https://arxiv.org/html/2510.07231v3 , https://arxiv.org/pdf/2407.01212 , https://arxiv.org/pdf/2606.24950
- **RavenPack (paid).** Rule-made event taxonomy (WRDS lists 6,895 event categories for RPA 1.0 and 2,064 for RPNA 4.0), event sentiment and novelty scores, more than 20 years, with macro, currency and commodity entities. [E] https://wrds-www.wharton.upenn.edu/pages/about/data-vendors/ravenpack/ . It labels event type and novelty, not the stated cause of a move. Price and machine-learning terms are by contract and were not verified.
- **Reuters RCV1 / TRC2 (agreement with NIST, no cost stated).** RCV1: about 810,000 stories, 1996-08-20 to 1997-08-19, with editor topic codes. TRC2: 1,800,370 stories, 2008-01-01 to 2009-02-28. Made available "for use in research and development of natural language processing, information retrieval, and machine learning systems". [V] https://trec.nist.gov/data/reuters/reuters.html . The codes give the market or topic, not the cause.

## Group 2: commodity text with event labels

### CrudeOilNews (LREC 2022) and the Commodity News Corpus (2021)

- **Size.** 425 documents, 7,059 sentences, about 11,000 events. 175 seed documents are human-annotated (25 are the adjudicated test set); the rest comes from data augmentation and human-in-the-loop active learning. [V] https://arxiv.org/pdf/2204.03871
- **Dates and text.** Crude oil news from 2015-12 to 2020-01 (50 months). Sources: Investing.com, Reuters, CNBC, Hellenic Shipping News, OilPrice.com, MarketWatch, MarketPulse, FXEmpire. Only links and annotation files are given, because of copyright; augmented data is given in full. [V] https://arxiv.org/pdf/2204.03871 , https://github.com/meisin/CrudeOilNews-Corpus
- **Label scheme.** Entities, event triggers, argument roles, and 18–19 event types in six groups: geopolitical (civil unrest, embargo, geopolitical tension, trade tension, crisis), macro-economic (strong economy, weak economy, negative sentiment), supply (oversupply, shortage, increase, decrease, deliberate cut or increase), demand, price movement (up, down, flat, position), forecast change. Event properties: **polarity** (positive / negative), **modality** (asserted / other), **intensity** (neutral / intensified / eased). [V] same URLs.
- **Label quality.** Cohen's κ: event type 0.79, argument role 0.78, polarity 0.70, modality 0.63, **intensity 0.59**; trigger span F1 0.75. Negative polarity is only 3% of events. [V] https://arxiv.org/pdf/2204.03871
- **Licence.** The arXiv abstract page states CC BY 4.0 and "available for academic research purpose"; the repository states MIT and academic research use. The two differ. [V] https://arxiv.org/abs/2204.03871 , https://github.com/meisin/CrudeOilNews-Corpus
- **2021 corpus.** Same team and the same six groups; κ 0.787 on 150 documents; repository licence MIT, links only. The document count was not found. [V] https://arxiv.org/pdf/2105.08214 , https://github.com/meisin/Commodity-News-Corpus
- **Use.** (a) the event types are a tested theme list for energy. (b) the intensity label is the nearest human label to "escalates / eases"; a teacher can be checked on it, but the human ceiling is κ 0.59 and the news text must be collected again from the links. (c) modality (asserted or not) and polarity (did not occur) must be separate fields in the reader output.

### Gold commodity news headlines (Sinha and Khandait, 2020)

- **Size and dates.** 11,412 headlines, 2000–2019, from Reuters, The Hindu, The Economic Times, Bloomberg, Kitco, MetalsDaily and others. [V] https://arxiv.org/pdf/2009.04202
- **Label scheme.** Nine binary dimensions: price or not price; price up (4,747), price constant (523), price down (4,230); past price information; future price information (381); other past information (1,598); other future information (82); asset comparison (2,150). [V] same URL.
- **Label origin and quality.** Three human subject experts, then a consensus series. Cohen's κ 0.88 to 0.99 for each dimension. [V] same URL.
- **Licence.** Kaggle metadata: "Data files © Original Authors". The headlines are from commercial publishers. [V] https://www.kaggle.com/api/v1/datasets/view/daittan/gold-commodity-news-and-dimensions
- **Limits.** No cause label and no theme label. Headlines only. It was not verified that the file has a date for each headline (the card states 12 columns). [E]
- **Use.** (b) check a teacher on the first step: "does this passage report a price move, in which direction, past or expected". (c) the split of past information and future information is a tested field for the reader.

### Forex News Annotated Dataset (Zenodo 7976208)

- 2,291 headlines, 2023-01 to 2023-05 (86 days), Forex Live and FXStreet, pairs AUDUSD, EURCHF, EURUSD, GBPUSD, USDJPY. Human label: positive / negative / neutral for the probable short-term effect on the pair. CC BY 4.0. [V] https://zenodo.org/records/7976208
- **Use.** (b) small check of direction for FX. No cause and no stage. Note: the label is the annotator's view of the effect, not what the text states, which is against the rule of the reader ("only what is true in the text").

### Twitter financial news topic

- 21,107 tweets, 20 topic labels (for example Fed | Central Banks, Treasuries | Corporate Debt, Energy | Oil, Currencies, Gold | Metals | Materials, Macro, Politics). MIT. The label method and the dates are not stated on the card. [V] https://huggingface.co/datasets/zeroshot/twitter-financial-news-topic
- **Use.** (a) weak: topic names only.

## Group 3: central bank text (rates themes)

### Trillion Dollar Words (ACL 2023)

- **Size and dates.** 2,480 labelled sentences (1.98k train, 496 test) from FOMC minutes (1996–2022), press conferences (2011–2022) and speeches (1996–2022); the sentences are sampled from a filtered pool (20,618 + 5,086 + 12,465 sentences). [V] https://arxiv.org/pdf/2305.07972 , https://huggingface.co/datasets/gtfintechlab/fomc_communication
- **Labels.** Dovish / Hawkish / Neutral. Two human annotators with a written guide. Agreement 89% to 95% by text type. [V] https://arxiv.org/pdf/2305.07972
- **Licence.** CC BY-NC 4.0. [V] https://huggingface.co/datasets/gtfintechlab/fomc_communication

### WCB: "Words That Unite The World" (2025)

- **Size and dates.** 25 central banks, 1996–2024, more than 380,000 sentences of meeting minutes; 25,000 sentences (1,000 for each bank) have human labels. [V] https://arxiv.org/abs/2505.17048 , https://huggingface.co/datasets/gtfintechlab/WCB_380k_sentences
- **Labels.** Stance (hawkish / dovish / neutral / irrelevant), time (forward looking / not forward looking), certainty (certain / uncertain). [V] https://huggingface.co/datasets/gtfintechlab/all_annotated_sentences_25000
- **Label origin and quality.** Human: two annotators for each sentence, resolution of disagreements, a second expert review; 104 annotators. Agreement statistics are in an appendix that was not read. [V for the method] https://arxiv.org/pdf/2505.17048v2 ; [E] the agreement level.
- **Licence.** CC BY-NC-SA 4.0. [V] both Hugging Face cards.

### CentralBankCommunication (Pfeifer and Marohl, 2023)

- 6,205 Fed speech sentences (1948–2023) with a human label for the economic agent, and 6,683 sentences with positive / negative sentiment. MIT. [E] from a search summary of https://huggingface.co/datasets/Moritz-Pfeifer/CentralBankCommunication

### ECB sets

- No public ECB hawkish / dovish label set was found apart from the ECB part of WCB. Two 2025–2026 papers (DIW dp2137; Banca d'Italia QEF 1075) make ECB stance indexes, and no data release was found. [E] https://www.diw.de/documents/publikationen/73/diw_01.c.972687.de/dp2137.pdf , https://www.bancaditalia.it/pubblicazioni/qef/2026-1075/QEF_1075_26.pdf

**Use of the group.** (b) check a teacher on direction and on forward-looking / certainty for the monetary policy theme. (c) "hawkish / dovish" is the direction field of one theme; "certain / uncertain" is near the disagreement sign. The labels are on central bank text, not on market reports. **Rights:** the non-commercial licence can exclude use for a private trading book; the user must decide. The source texts are public and can be labelled again.

## Group 4: event stage, status and causal relations (general news)

- **EventStatus corpus (LDC2017T09).** About 3,000 English and 1,500 Spanish Gigaword articles on civil unrest (source years 1993–2010). Each event is PAST, ON-GOING or FUTURE (future: PLANNED, ALERT, POSSIBLE). Three human annotators; κ 0.78 (English) and 0.80 (Spanish) for the status label. Access: LDC agreement for non-members; the fee is shown only after login. [V] https://catalog.ldc.upenn.edu/LDC2017T09 , https://aclanthology.org/D16-1005.pdf . Use: (c) it shows that a three-state status label reaches κ ≈ 0.8; it has no "eases" or "resolved" class.
- **MAVEN-ERE.** 4,480 documents (Wikipedia event articles [E]), 1,216,217 temporal relations (BEFORE, OVERLAP, CONTAINS, SIMULTANEOUS, BEGINS-ON, ENDS-ON), 57,992 causal relations (CAUSE, PRECONDITION), 15,841 subevent relations. GPL-3.0. Human. [V] https://github.com/THU-KEG/MAVEN-ERE . Use: (c) weak; not news and not market text.
- **MAVEN-Fact.** 112,276 events with factuality labels CT+, CT-, PS+, PS-, Uu; most events (more than 80%) are CT+. [V] https://arxiv.org/pdf/2407.15352 . Use: (c) the "asserted / possible / did not occur" field.
- **Causal News Corpus.** 3,559 sentences (v1) and 3,767 (v2) from protest news; binary causal label and cause / effect / signal spans (1,982 causal sentences, 2,754 relations). CC0-1.0. Human. [V] https://github.com/tanfiona/CausalNewsCorpus . Use: (c) the "signal" span (the causal word) is a useful output field.
- **SENTiVENT.** 288 English business news articles on 30 S&P 500 companies, company event types with modality and realis, plus sentiment. CC BY 4.0. [V for the licence] https://huggingface.co/datasets/GillesJacobs/sentivent ; [E] size, from a search summary. Company events only.
- **SEntFiN 1.0.** 10,753 headlines with entity sentiment (human; pairwise agreement 80% to 98%). Indian business news. [V] https://arxiv.org/pdf/2305.12257 . **FinEntity.** 979 paragraphs [E], 2,131 entities with sentiment, Reuters text, Jaccard agreement 0.754; no licence file in the repository. [V] https://arxiv.org/pdf/2310.12406 . Both are company sets with no cause and no stage.
- **News timeline and story-stage sets.** No set was found that labels the stage of a news story (new / develops / fades / resolved). NewsEdits (1.2 million articles with versions) follows revisions, not stages. A set of 2,200 New York Times extracts marks ongoing event triggers. [E] search summary; https://cs.uns.edu.ar/~mmaisonnave/resources/ED_data

## Group 5: conflict event data as a source of escalate / ease labels

- **ACLED.** The Content Usage Terms forbid use "To train, test, develop, or improve any machine learning (ML) models, large language models (LLMs)", and the rule "applies regardless of whether such use is commercial, academic, or experimental in nature." [V] https://acleddata.com/contentusage . **Do not use ACLED.**
- **GDELT.** Event records from 1979, with CAMEO codes and the Goldstein scale (rule-made, machine-coded). Terms: "available for unlimited and unrestricted use for any academic, commercial, or governmental use of any kind without fee", with citation. [V] https://www.gdeltproject.org/about.html . The Goldstein scale gives conflict or cooperation intensity for each event, not the stage of a theme. Machine coding is noisy. [E]
- **ICEWS and POLECAT.** ICEWS (1995 to 2023 [E]) and its successor POLECAT (2018 onward, PLOVER ontology, 18 event types, weekly files) are machine-coded. The Dataverse terms could not be read. [E] https://dataverse.harvard.edu/dataset.xhtml?persistentId=doi:10.7910/DVN/28075 , https://doi.org/10.7910/DVN/AJGVIT
- **Geopolitical Risk index (Caldara and Iacoviello).** Automated search in ten newspapers from 1985 (three from 1900). Sub-indexes: **Threats** (war threats, peace threats, military build-ups, nuclear threats, terror threats) and **Acts** (beginning of war, escalation of war, terror acts). CC BY 4.0. [V] https://www.policyuncertainty.com/gpr.html . The page describes monthly data; a daily series exists on the authors' site. [E] It is a series, not a passage label. It belongs with the ready-made theme series ticket.
- **Croicu and von der Maase (2025).** About 2.16 million Factiva newswire articles, 2015-01 to 2023-04, labelled in part by a link to UCDP GED human-coded events; escalation and de-escalation are defined from the change in fatalities, not from the text. The text is from Factiva (paid). No release of the corpus was found. [V for the method] https://arxiv.org/pdf/2501.03928 ; [E] the release status.
- **Use of the group.** (b) weak: on geopolitical themes, a daily count of teacher labels "escalates" can be compared with GPR Acts and with GDELT Goldstein means. None of these gives a human stage label on a market passage.

## Rights question: labels made by an LLM

Map note: "Opus labels cannot train a model (#158)". The same question applies to public label sets that an LLM made.

| Dataset | Label origin | Remark |
|---|---|---|
| BBDS jumps, CrudeOilNews seed set, gold headlines, FinCausal, TDW, WCB 25k, EventStatus, Causal News Corpus, MAVEN-ERE, Forex Zenodo | Human | No LLM rights question. |
| CrudeOilNews (250 of 425 documents) | Model-in-the-loop with human correction, plus augmentation | Use the 175 seed documents for checks. |
| FinSen | FinBERT (open model) | Not a human label; low value. |
| DataTales sentence classes | ChatGPT | OpenAI terms apply to the label maker; check before training use. |
| BIS WP 1294 | GPT-4.1 mini / GPT-5 mini [E] | Same. |
| Kelly-Su-Zhang | LLM, name not verified | No release found. |
| CAMEF counterfactual texts | LLM | Synthetic text. |
| GDELT, ICEWS, POLECAT, GPR, RavenPack, NIFTY | Rule or machine coder | No LLM rights question; vendor terms apply to RavenPack. |

Use for **checks** (job b) does not train a model, so the rights question is smaller there. The decision is for the user.

## The gap: label types that do not exist

1. **Driver labels on usual days for futures markets.** No set gives (passage, market) → the cause that the report gives, for commodities, FX or rates, on days that are not jumps. The BBDS data has the cause label only for jump days of stock indexes and of the US 10-year yield. CrudeOilNews has event types near a price move, but no link "this event is the cause of this move" as a separate label.
2. **Four-stage theme state.** No set anywhere labels a market theme as escalates / continues / eases / resolved. The nearest labels are: intensity in CrudeOilNews (intensified / eased, κ 0.59, oil only), PAST / ON-GOING / FUTURE in EventStatus (civil unrest only), and hawkish / dovish for the one theme "monetary policy". No set has a "resolved" class.
3. **Signs that a theme stops.** No labelled set exists for saturation ("priced in", "crowded"), for fade, for "no new facts", or for disagreement between reports. Journalist confidence in the BBDS data and certain / uncertain in WCB are the only near labels.
4. **Coverage.** No human-labelled set covers all four sectors, and no set covers 2000 to 2026. Grains, softs, livestock, base metals and most FX pairs have no labelled set.

Consequence for the map: the theme list and the stage labels must be made in this project. The public sets can supply the first level of the theme list (BBDS categories, CrudeOilNews event types), a check of a teacher on parts of the two jobs, and the fields of the reader output. They cannot replace the teacher labelling run or a small human-labelled check set for the stage label.

## What was not verified

- The content and terms of the BBDS Google Sheet (article references, text, licence). The research page of the site returned 404.
- The Kelly-Su-Zhang paper (NBER site out of service; VoxEU refused the fetch) and the body of BIS WP 1294 (only the summary page was read).
- The WCB agreement statistics (appendix not read) and the list of the 25 banks.
- The fee for LDC2017T09 for non-members, and the Reuters agreement text at NIST.
- The ICEWS and POLECAT terms on Dataverse; the daily GPR file.
- RavenPack price, taxonomy detail and machine-learning terms (contract only).
- The licences of SEntFiN, EDT, FinCausal 2022–2025 and the Croicu corpus.
- "ComEx" and "RiskData" were named in the brief; no dataset with these names was found.
- The check that the gold headline file has a date column.
