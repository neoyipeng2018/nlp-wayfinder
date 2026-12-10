# Ready-made theme and narrative series made from news

Research ticket: [#205](https://github.com/neoyipeng2018/nlp-wayfinder/issues/205). Parent map: [#193](https://github.com/neoyipeng2018/nlp-wayfinder/issues/193). Evidence survey: [#195](https://github.com/neoyipeng2018/nlp-wayfinder/issues/195).
Date of survey: 2026-12-10.

## How to read this file

- **[V]** = verified on 2026-12-10 from a primary page, or from the data file itself (the file was downloaded and its first and last rows were read).
- **[E]** = an estimate, a statement from memory, or a statement from a secondary page. Check it before use.
- "Point-in-time" means: the value for day *t* that you download today is the value that a user could know on day *t*. Three things break this: (1) revision of recent days, (2) normalisation with statistics from the full sample, (3) a text model (topics, lexicon) that was fitted on the full sample.
- Rules from the ticket: paid sources, academic licences and no-redistribution terms are permitted. No source below needs a method that goes around a paywall or a login.

## Short answer

1. **Free daily series exist for 2000 to 2026, but they cover few themes.** The daily series with full coverage are: US policy uncertainty, US trade policy uncertainty, US equity-market uncertainty, infectious-disease volatility, geopolitical risk (with threats and acts), US economic news sentiment, and (from 2003) climate concern with 30 topics. All are US or English-language newspaper measures.
2. **The series with the most themes are monthly or stop early.** The Equity Market Volatility (EMV) trackers have 44 themes but are monthly. The WSJ topic attention of Bybee and others has 180 topics at daily frequency but stops on 2017-06-30, and its topic model was fitted on the full sample.
3. **Only two paid products give theme and tone per market, daily, for the full period.** LSEG MarketPsych Analytics (from 1998, per commodity, currency and country) and RavenPack (from 2000, global macro entities). Prices are not public.
4. **A first test of the signal layer is possible now, before a reader labels one passage.** It can test fade, saturation of attention, and extreme tone. It cannot test "no new facts", disagreement, saturation words ("crowded", "priced in"), or resolution, because no free series measures these. RavenPack (novelty) and MarketPsych are the only ready-made sources that come near.
5. **The first test has one large limit.** The free series give no driver per market. The test must use a fixed map from market group to theme. A negative result thus does not reject the reader idea. A positive result is cheap evidence for it.
6. **No ready-made series counts "crowded trade" or "priced in" in news.** The search found none. This agrees with the evidence survey (#195).

## A. Free academic indices (newspaper counts)

### A1. Economic Policy Uncertainty (EPU), Baker, Bloom, Davis

| Item | Finding |
|---|---|
| Daily US EPU | 1985-01-01 to 2026-12-09, one value per calendar day, CSV. **[V]** file `All_Daily_Policy_Data.csv`, read 2026-12-10. [page](https://www.policyuncertainty.com/us_monthly.html), [file](https://www.policyuncertainty.com/media/All_Daily_Policy_Data.csv) |
| Daily US trade policy uncertainty | 1985-01-01 to 2026-12-09, daily, CSV. **[V]** [page](https://www.policyuncertainty.com/trade_uncertainty.html), [file](https://policyuncertainty.com/media/All_Daily_TPU_Data.csv) |
| Daily US equity market uncertainty | 1985-01-01 to 2026-12-09, daily, CSV. **[V]** [page](https://www.policyuncertainty.com/equity_uncert.html), [file](https://www.policyuncertainty.com/media/All_Daily_Equity_Data.csv) |
| Categorical EPU (US) | **Monthly only**, 1985-01 to 2026-11. Categories: monetary policy, fiscal policy, taxes, government spending, health care, national security, entitlement programs, regulation, financial regulation, trade policy, sovereign debt and currency crises. **[V]** file `Categorical_EPU_Data.xlsx`. [page](https://www.policyuncertainty.com/categorical_epu.html), [term sets](https://www.policyuncertainty.com/categorical_terms.html) |
| Daily AI indices (AI, AI-E, AI-EU) | 2015-01-01 to present, daily. **[V]** from the page; file not read. [page](https://www.policyuncertainty.com/aieu_daily.html) |
| Source text | US newspapers in Access World News (NewsBank). The number of papers increased from 18 in 1985 to more than 1,800 by 2008. **[V]** [page](https://www.policyuncertainty.com/equity_uncert.html) |
| Price and terms | Free. Creative Commons Attribution 4.0. Private machine-learning use is permitted. **[V]** (page footer) |
| Point-in-time | **Not fully.** "Each day we update the data from the previous 30 days, so these data are subject to changes." **[V]** [page](https://www.policyuncertainty.com/us_monthly.html). The level is scaled to a mean of 100 for 1985 to 2010 (one constant, no effect on a rolling z-score). **[V]** No archive of old vintages was found. **[E]** The set of newspapers changes through time, thus the level before 2008 is less stable. **[E]** |

Markets: EPU → equity indices, rates, USD. Trade policy → soybeans and other grains, copper and industrial metals, CNH, AUD, MXN, equity indices. Monetary policy (monthly) → rates, bonds, FX. Sovereign debt and currency crises (monthly) → bonds, EUR, emerging FX. **[E]** (the map is my judgement).

### A2. Equity Market Volatility (EMV) trackers, Baker, Bloom, Davis, Kost

| Item | Finding |
|---|---|
| Dates and frequency | **Monthly**, 1985-01 to 2026-11. The page states that the overall and category trackers are monthly. **[V]** file `EMV_Data.xlsx`. [page](https://www.policyuncertainty.com/EMV_monthly.html) |
| Themes | 44 category trackers. Examples: macro news, inflation, interest rates, labor markets, real estate, trade, commodity markets, financial crises, exchange rates, monetary policy, fiscal policy, taxes, regulation, national security, trade policy, elections, agricultural policy, petroleum markets, infectious disease. **[V]** (column names in the file) |
| Daily member | Infectious Disease EMV tracker: daily, 1985-01-01 to 2026-12-09. **[V]** [page](https://www.policyuncertainty.com/infectious_EMV.html), [file](https://www.policyuncertainty.com/media/All_Infectious_EMV_Data.csv) |
| Source text | 11 large US newspapers. **[V]** |
| Price and terms | Free, CC BY 4.0. **[V]** |
| Point-in-time | **No, by construction.** Each paper is standardised with its 1990 to 2015 statistics, and the level is scaled to the mean of the VIX for 1985 to 2015. **[V]** The category share is a count ratio and is safe; use the ratio of a category to the overall tracker with rolling statistics. **[E]** |

Why it is important: this is the only free family that **attributes a market outcome (equity volatility) to themes**. It is the nearest free series to the "driver" job. Its limits: monthly, US equity only.

### A3. Geopolitical Risk (GPR), Caldara and Iacoviello

| Item | Finding |
|---|---|
| Dates and frequency | Recent index: 10 newspapers, from 1985. Daily data are updated each Monday (last update 2026-12-07). Monthly data are updated on the first day of each month and include 44 country indices. Historical monthly index from 1900. **[V]** [page](https://www.matteoiacoviello.com/gpr.htm). The first day of the daily file was not read (binary file); 1985-01-01 is an **[E]**. |
| Themes | 8 search categories: war threats, peace threats, military buildups, nuclear threats, terror threats, beginning of war, escalation of war, terror acts. Two sub-indices: Threats (categories 1 to 5) and Acts (6 to 8). **[V]** |
| Download | [daily xls](https://www.matteoiacoviello.com/gpr_files/data_gpr_daily_recent.xls), [monthly xls](https://www.matteoiacoviello.com/gpr_files/data_gpr_export.xls). Stata files also. **[V]** |
| Price and terms | Free, Creative Commons BY. Use, distribution and reproduction are permitted with credit. **[V]** |
| Point-in-time | **Best of the free group.** The page keeps old vintages with the file names `data_gpr_daily_recent_YYYYMMDD.xls` and a log of updates. **[V]** The page warns: "The latest data are preliminary and subject to revisions", and minor revisions can go further back. **[V]** The search terms changed in 2021. **[V]** How far back the vintage archive goes was not checked. |

Markets: crude oil and products, natural gas, gold, wheat (Black Sea), safe-haven FX (CHF, JPY, USD), government bonds, equity indices. **[E]** The Threats and Acts split is a ready-made proxy for theme state: threats = escalates or continues, acts = event, and a fall of both = eases. **[E]**

### A4. Trade Policy Uncertainty (TPU), Caldara, Iacoviello, Molligo, Prestipino, Raffo

| Item | Finding |
|---|---|
| Dates and frequency | Monthly 1960-01 to 2026-11. **Daily 2015-01-01 to 2026-12-07**, with the number of articles per day and 7-day and 30-day means. **[V]** file `tpu_web_latest.xlsx`. [page](https://www.matteoiacoviello.com/tpu.htm), [file](https://www.matteoiacoviello.com/tpu_files/tpu_web_latest.xlsx) |
| Source text | 7 newspapers. The index is 100 for an article share of 1 percent (a fixed scale, no full-sample normalisation). **[V]** |
| Price and terms | "These data can be used freely with attribution." **[V]** |
| Point-in-time | Good scale. Revision of recent days is probable, as for GPR. **[E]** |

### A5. Wall Street Journal topic attention, Bybee, Kelly, Manela, Xiu

| Item | Finding |
|---|---|
| Dates and frequency | **Daily, 1984-01-02 to 2017-06-30**, 8,512 days, 180 topics, CSV (28 MB). A monthly file also. **[V]** file `Daily_Topic_Attention_Theta.csv`. [page](https://structureofnews.com/), [file](https://structureofnews.com/data/download/Daily_Topic_Attention_Theta.csv) |
| Themes | 180 topics. Market themes: Federal Reserve, Bond yields, Treasury bonds, European sovereign debt, Oil market, Oil drilling, Commodities, Currencies/metals, Agriculture, Trade agreements, Recession, Financial crisis, Economic growth, Macroeconomic data, Mortgages, China, Japan, Russia, Middle east, Iraq, Terrorism, Elections. Language themes that are near the signal layer: **Record high, Bear/bull market, Optimism, Positive sentiment, Small possibility, Major concerns, Problems, Short sales, Options/VIX, Trading activity**. **[V]** (file header) |
| Price and terms | Free download. The page shows no licence text. **[V]** The data page of one author states that his data "may be used for non-commercial purposes free of charge". **[V]** [page](https://asafmanela.github.io/data/). Private trading research is a grey area; ask the authors. **[E]** |
| Point-in-time | **No.** One topic model was estimated on all articles from 1984 to 2017. **[V]** (page text). The topic definitions thus use later text. The attention shares are per day and are not revised. **[E]** |
| Limit | No data after 2017-06-30. No update was found. **[V]** |

Why it is important: this is the only free series with many market themes at daily frequency, and it has ready-made saturation proxies ("Record high", "Bear/bull market", "Optimism"). It covers 2000 to mid-2017 only.

### A6. San Francisco Fed Daily News Sentiment Index, Shapiro, Sudhof, Wilson

| Item | Finding |
|---|---|
| Dates and frequency | **Daily, 1980-01-01 to 2026-12-06**, approximately 17,100 days, one series. Updated each week. **[V]** file `news_sentiment_data.xlsx`. [page](https://www.frbsf.org/research-and-insights/data-and-indicators/daily-news-sentiment-index/), [file](https://www.frbsf.org/wp-content/uploads/news_sentiment_data.xlsx) |
| Method | Economics articles of at least 200 words from 24 US newspapers (Factiva). A trailing weighted mean with weights that decrease with the age of the article. A statistical adjustment for the change of newspaper mix. **[V]** |
| Themes | None. One tone series for the US economy. **[V]** |
| Price and terms | Free. No data licence on the page. **[V]** |
| Point-in-time | **Uncertain.** The page gives no revision note and no vintages. **[V]** The adjustment for newspaper mix is probably estimated again with each update, thus old values can change. **[E]** |
| Inflation news | A 2022 Economic Letter (Kmetz, Shapiro, Wilson) measures the volume and tone of inflation news. No downloadable daily series was found. **[E]** (search result only) |

Markets: US equity indices, US rates, USD. Use: extreme tone only.

### A7. Climate news

| Series | Dates, frequency | Terms | Notes |
|---|---|---|---|
| Media Climate Change Concerns (MCCC), Ardia, Bluteau, Boudt, Inghelbrecht | **Daily, 2003-01-01 to 2026-06-30.** Aggregate, 4 clusters, 30 topics (for example Carbon Tax, Carbon Credits Market, Renewable Energy, Climate Legislation/Regulations, Hurricanes/Floods, Water/Drought, Agriculture Shifts). **[V]** file read. [page](http://sentometrics-research.com/download/mccc/) | "Free for academic research." **[V]** A private trading use needs permission from the authors. **[E]** | All vintages are kept (6 vintages). A method break is between vintage 2 and 3 (mid-2018). **[V]** |
| Physical Risk and Transition Risk indices, Bua, Kapp, Ramella, Rognone | Daily, from 2005-01, Reuters News, updated twice per year. **[V]** [page](https://www.policyuncertainty.com/Climate_Risk_Indexes.html). File not read. | CC BY 4.0 (host page). **[V]** | Vocabulary from later texts: not point-in-time. **[E]** |
| US Climate Policy Uncertainty, Gavriilidis, Känzig, Raghavan, Stock | Frequency not stated on the page; monthly is an **[E]**. With news intensity and sentiment. [page](https://www.policyuncertainty.com/climate_uncertainty.html) | CC BY 4.0. **[V]** | |
| WSJ Climate Change News index, Engle and others | Monthly, 1984 to 2017. **[E]** (search result; the author data page returned an error) | Not checked | |

Markets: carbon allowances, natural gas, power, and (through weather topics) grains. Few of the 147 markets. **[E]**

### A8. Other free indices (short notes)

| Series | Finding |
|---|---|
| Twitter Economic Uncertainty | Daily from 2011-06. **Stopped**: "we are unable to further update the index" after the loss of academic API access. **[V]** [page](https://www.policyuncertainty.com/twitter_uncert.html) |
| Oil Price Uncertainty, Abiad and Qureshi | **Monthly, 1969-01 to 2019-12**, 50 newspapers. Standardised on the full sample. **[V]** [page](https://www.policyuncertainty.com/oil_uncertainty.html) |
| Energy-Related Uncertainty | Monthly, 28 countries, 1996 to 2022, from EIU country reports. **[V]** [page](https://www.policyuncertainty.com/energy_uncertainty.html) |
| Oil news topics, Calomiris, Çakır Melek, Mamaysky | 7 energy news topics with frequency, sentiment and entropy. The paper states that the measures and code are on GitHub (`hmamaysky/Energy`). Dates, frequency and the presence of the series in the repository were **not** checked. **[E]** [paper](https://www.kansascityfed.org/documents/9269/rwp20-20calomiriscakirmelekmamaysky-v2.pdf) |
| Monetary Policy Uncertainty (Baker-Bloom-Davis; Husted-Rogers-Sun) | Monthly from 1985-01. The Husted series also by FOMC meeting. **[V]** [page](https://www.policyuncertainty.com/monetary.html), [data](https://sites.google.com/site/lucasfhusted/data) |
| US-China Tension index, Rogers, Sun, Sun | Hosted with CC BY 4.0. Dates and frequency were not read. [page](https://www.policyuncertainty.com/US_China_Tension.html) |
| World Uncertainty Index | Quarterly; monthly for 71 countries from 2008-01. From EIU reports, not news. Too slow. **[V]** [page](https://worlduncertaintyindex.com/data/) |
| News Implied Volatility (NVIX), Manela and Moreira | Monthly, 1889-07 to 2016-03, with a split into categories. Non-commercial use. **[V]** [page](https://asafmanela.github.io/data/) |
| Stock market jumps, Baker, Bloom, Davis, Sammon | **Human-coded cause** of each daily US equity move above 2.5%, 16 categories, from next-day newspaper reports; more than 8,000 jumps in 19 countries. **[V]** [page](https://sites.google.com/view/stock-market-jumps/data). File and end date not read. This is not a theme series. It is a ready-made label set for the **driver** job (equity only, large days only). |
| News topics of Larsen and Thorsrud | Built from the Dow Jones Newswires Archive. No public download of the topic series was found. **[E]** |
| Narrative indices after Shiller | No public daily or weekly series was found. **[E]** |
| "Crowded trade" or "priced in" news counts | None found. Crowding measures use holdings and prices (for example MSCI). **[E]** |

## B. Paid vendor series

### B1. LSEG MarketPsych Analytics

| Item | Finding |
|---|---|
| Dates and frequency | "The data goes back to 1998 and is updated in near real-time (every 60 seconds)." Scores per minute, hour and day. **[V]** [brochure 2026](https://www.lseg.com/content/dam/data-analytics/en_us/documents/fact-sheets/marketpsych-brochure-2026.pdf) |
| Coverage | 130,000+ entities: companies, bonds, commodities, currencies, cryptocurrencies, stock indices; countries with their sovereign bonds, interest rates and stock markets. 51 commodities, 44 currencies, 252 countries and regions, 4,000+ news and social media sources. **[V]** brochure and [product page](https://www.lseg.com/en/data-analytics/market-data/quantitative-economic-data-solutions/marketpsych-analytics-and-models) |
| Themes | "50+ sentiment scores" per asset. Fundamental themes "such as Earnings, Interest Rates, Inflation" and emotions "such as Optimism, Fear, Uncertainty". **[V]** The full list of indicators was not found on a public page. From memory, it includes buzz (attention), price forecast, price direction, supply against demand, and a market-risk ("bubble") score. **[E]** |
| Download | API (request, streaming, bulk), SFTP, Snowflake, Databricks. The "Research Accelerator" is the research database with 20+ years of history. **[V]** |
| Price | Not public. A free trial is offered through an LSEG account manager or support@marketpsych.com. **[V]** |
| Terms | A contract. Redistribution is prohibited. **[V]** (brochure footer). The right to train a private model on the scores must be written in the contract. **[E]** |
| Point-in-time | The vendor states "market-leading point-in-time data". **[V]** (a vendor claim). Ask if the history before the product start was made later with the present engine, and if news and social media are separate feeds. **[E]** |

Why it is important: this is the only ready-made source found that gives **attention and tone per commodity, per currency and per country bond market, daily, 1998 to 2026**. It can support fade, saturation of attention and extreme tone for almost all four asset groups.

### B2. RavenPack

| Item | Finding |
|---|---|
| Dates and frequency | Dow Jones Edition on WRDS: **2000-01-01 to 2026-11-30**, updated each month, 363 GiB. Records have a time stamp to the millisecond. **[V]** [WRDS vendor page](https://wrds-www.wharton.upenn.edu/pages/about/data-vendors/ravenpack/), [one-sheet](https://wrds-www.wharton.upenn.edu/documents/1164/RavenPack-one-sheet.pdf) |
| Coverage | Two sets: Equities, and **Global Macro** (organizations, commodities, currencies, places; 200+ economies). Editions: Dow Jones, Web, PR, Full. **[V]** |
| Themes | An event taxonomy (corporate, economic, societal, environmental, political events) with sentiment and media attention scores. **[V]** Novelty and event-similarity scores exist. **[E]** (a search result mentions a 100-day similarity window; from memory the fields are ENS and event similarity days). Novelty is the only ready-made proxy for "no new facts". |
| Download | WRDS (academic subscription of an institution), or a direct licence from RavenPack. **[V]** |
| Price | Not public. **[V]** |
| Terms | The WRDS route is for academic research. **[E]** A trading use, also private, probably needs a direct commercial licence. **[E]** |
| Point-in-time | WRDS states "point-in-time records". **[V]** A new product version (RPA 1.0 against RPNA 4.0) classifies old news again with the new engine, thus the scores are not the scores that were live at that time. **[E]** |

### B3. Bloomberg

- The search found no public primary page that gives field names, start dates or history depth for news heat or story counts. **Not verified.**
- A university library page states that data from the Terminal must be used only on that terminal and must not be sent out. **[E]** (secondary page). The correct route for a bulk history is Bloomberg Data License, a separate contract. [page](https://professional.bloomberg.com/products/data/data-license/) **[V]** (the product exists); price not public.
- From memory: the Terminal has daily news-heat and news-sentiment fields per security, and a keyword story-count history. Depth before approximately 2010 is doubtful. **[E]**
- Use only if the user already has a Terminal and the contract permits the use.

## C. Raw sources to build a series (not ready-made)

| Source | Dates, frequency | Access, price, terms | Point-in-time and limits |
|---|---|---|---|
| GDELT Global Knowledge Graph | GKG 1.0: daily from **2013-04-01**. GKG 2.0: each 15 minutes from **2015-02-19**. Themes and tone per article. **[V]** [data page](https://www.gdeltproject.org/data.html), [2.0 note](https://blog.gdeltproject.org/gdelt-2-0-our-global-world-in-realtime/) | Raw files, or BigQuery table `gdelt-bq.gdeltv2.gkg_partitioned`. BigQuery: the first 1 TiB of queries per month is free, then $6.25 per TiB. **[V]** [pricing](https://cloud.google.com/bigquery/pricing). Terms: "unlimited and unrestricted use for any academic, commercial, or governmental use of any kind without fee"; redistribution is permitted with citation. **[V]** [terms](https://www.gdeltproject.org/about.html) | Files are written in real time. The theme lists and the source list increased through time (new theme lookups in 2019 and 2021), thus counts must be shares of the daily total. **[E]** No data for 2000 to 2013. |
| Google Trends | Website: from 2004; values are scaled 0 to 100 inside each request. **[E]** New API (alpha): values with a consistent scale, daily, but only a rolling window of 1,800 days. **[V]** [note](https://developers.google.com/search/blog/2025/07/trends-api), [API](https://developers.google.com/search/apis/trends) | Website is free. The API is by application for alpha testers. **[V]** | **Not point-in-time** on the website (scale uses the maximum of the window; values are samples). Search interest, not news. No 2000 to 2003. |
| Media Cloud | Online news archive; story counts for a query. A paper states that the index holds stories since 2008. **[E]** (search result). Counts before 2021-09-15 can have duplicates. **[E]** | Free account and API key; 4,000 requests per week by default. **[E]** Terms: lawful use is permitted, but the platform is "not designed for use as a commercial tool". **[V]** [terms](https://www.mediacloud.org/legal/media-cloud-terms-of-use) | Coverage changes much through time. Weak before approximately 2012. **[E]** |
| Wikipedia page views | Present definition: from 2015-05 (files), daily by article in the API from 2015-07. Old page counts: 2007-12 to 2016. **[V]** for 2015-05 and the 2007 to 2016 files, [files](https://dumps.wikimedia.org/other/pageviews/readme.html), [old files](https://dumps.wikimedia.org/other/pagecounts-raw/) | Free, CC0. **[V]** | Point-in-time (raw counts). Two definitions (break in 2015 to 2016). Public attention, not news. No 2000 to 2007. |

## D. Which series can support a first test of the signal layer

| Sign | What the test needs | Free series that can give it | Paid |
|---|---|---|---|
| **Fade** (attention falls) | Attention per theme, daily or weekly | GPR daily (and Threats, Acts); EPU, trade policy and equity uncertainty daily; infectious EMV daily; TPU daily (2015+); WSJ topics daily (to 2017-06); MCCC topics daily (2003+); EMV categories (monthly only) | MarketPsych buzz; RavenPack event counts |
| **Saturation** (attention at an extreme) | The same series, at a high level for a long time | The same. Also WSJ topics "Record high", "Bear/bull market", "Optimism" (to 2017-06) | MarketPsych |
| **Extreme tone** | Tone per market or theme | SF Fed sentiment (US economy only); WSJ "Positive sentiment" and "Optimism" topics (to 2017-06); GDELT tone (2015+, must be built) | MarketPsych sentiment per asset; RavenPack sentiment |
| **No new facts** | Novelty per report | None | RavenPack novelty **[E]** |
| **Disagreement** | Spread of tone between reports | None | Can be built from RavenPack records **[E]** |
| **Saturation words** ("crowded", "priced in") | A phrase count | None found | Not ready-made in either product **[E]** |
| **Resolution** | Theme state | GPR Acts against Threats is a weak proxy for geopolitics only | None |

Market groups for each free theme **[E]** (my judgement, to be fixed before the test):

| Theme series | Market groups |
|---|---|
| GPR, GPR Threats, GPR Acts | Energy (crude, products, gas), gold and silver, wheat, CHF and JPY, government bonds |
| Trade policy uncertainty (both) | Soybeans, corn, cotton, copper and base metals, CNH, AUD, MXN, KRW, equity indices of Asia and Europe |
| EPU daily; equity market uncertainty | Equity indices, US rates, USD index |
| Monetary policy (monthly); WSJ "Federal Reserve", "Bond yields", "Treasury bonds" | Short rates, bonds, USD pairs, gold |
| WSJ "European sovereign debt"; EPU sovereign debt (monthly) | Bund, BTP and OAT futures, EUR, European equity indices |
| WSJ "Oil market", "Oil drilling", "Middle east"; EMV petroleum (monthly) | Energy |
| WSJ "Agriculture", "Commodities", "Currencies/metals" | Grains, softs, metals |
| Infectious disease EMV | All risk assets in 2020 to 2021; energy |
| MCCC topics | Carbon, gas, power; grains through weather topics |
| SF Fed sentiment | US equity indices, US rates |

## E. Ranked short list

Rank is by value for the first test: coverage of 2000 to 2026, daily frequency, link to markets, and point-in-time quality.

1. **Geopolitical Risk daily (GPR, Threats, Acts).** Free, CC BY, 1985 to 2026, daily, vintages kept, and the Threats and Acts split is near the theme-state job. Start here.
2. **Daily EPU family: trade policy uncertainty, EPU, equity market uncertainty, infectious EMV** (plus the Caldara-Iacoviello daily TPU from 2015 as a second measure). Free, CC BY, 1985 to 2026, daily. Limit: the last 30 days change.
3. **WSJ topic attention (Bybee and others), daily, 2000 to 2017-06.** 180 topics, the only free source with many market themes and with saturation-language topics. Limits: stops in 2017, full-sample topic model, licence not clear.
4. **LSEG MarketPsych Analytics (paid, trial first).** The only source with attention and tone per commodity, currency and country, daily, 1998 to 2026. Ask for a trial of the daily macro history. This is the best source if the free test shows a sign of life, and the correct benchmark for the reader later.
5. **RavenPack Global Macro (paid or WRDS).** From 2000. Its novelty score is the only ready-made proxy for "no new facts".
6. **EMV category trackers (monthly) and categorical EPU (monthly).** Use as a slow context variable and as a theme list (44 themes that are known to move equity volatility). Too slow for a 21-day lag target.
7. **SF Fed Daily News Sentiment.** One tone series; use only for the extreme-tone test on US equity and rates.
8. **MCCC climate topics.** Good data and vintages, but it maps to few markets.
9. **GDELT GKG.** Free and open, but it starts in 2013 and must be built into a series. Keep it for the period 2017 to 2026 if the WSJ topics show a result.

Not on the list: Twitter uncertainty (stopped), Oil Price Uncertainty (monthly, stops 2019), NVIX (monthly, stops 2016), World Uncertainty Index (quarterly), Google Trends (not point-in-time, 5-year API window), Media Cloud and Wikipedia (short history, not news themes for markets), Bloomberg (not verified, terms).

## F. First test design (before a reader labels one passage)

- **Data.** Daily GPR (with Threats and Acts), daily trade policy uncertainty, daily EPU, daily equity market uncertainty, and the WSJ daily topics (to 2017-06). Prices and trends: the substitute trend book from [#198](https://github.com/neoyipeng2018/nlp-wayfinder/issues/198) (EWMAC 32/128).
- **Theme of a trend.** A fixed table of market group → theme series (section D), written and committed before any result is seen. No driver detection. Trends in market groups with no theme series are out of the test, and the file states how many.
- **Features, with past data only.** For each theme series: 21-day mean of attention; its z-score with an expanding window that ends 30 days before the date (this removes the revised days of EPU); its fall from the maximum since the trend entry.
- **Alarms on real trends (gain reached 1 R).** Fade: the 21-day mean falls below 50% of its maximum since entry. Saturation: z-score above 2 for 10 trading days. Extreme tone (US equity and rates only): SF Fed sentiment in the direction of the trend above its expanding 95th percentile. Fix the three thresholds before the run.
- **Score.** The pass mark of the map: first-alarm precision, median lag of true alarms (≤ 21 trading days), recall (≥ 0.25), mean R per alarm. Compare with the random-day alarm of #198 (precision 0.63, median lag 43 days) and with the price-only exit.
- **Periods.** Design on 2000 to 2012. Test one time on 2013 to 2024-03 (the WSJ topics end in 2017-06; the other series continue). Record the number of looks.
- **How to read the result.** If fade or saturation gets a lag near 21 days with precision above chance on the test period, buy a MarketPsych trial and repeat per market. If nothing is above chance, the result shows only that broad US uncertainty themes with a fixed map do not time exits. It does not reject a reader that finds the driver per market.

## G. What was not verified

- Prices for MarketPsych, RavenPack and Bloomberg Data License. No public price was found.
- The contract terms of each vendor for private model training. Each needs a written answer from the vendor.
- The full indicator list of MarketPsych, and the RavenPack novelty fields (from memory).
- All Bloomberg facts.
- The first date of the GPR daily file, and how far back the GPR vintage archive goes.
- Revision behaviour of the SF Fed index.
- The files of the Climate Risk indices, the US-China Tension index, the AI indices, the stock market jumps data, and the oil news topics (pages were read, files were not).
- The licence of the WSJ topic attention data for a private trading use.
- The Media Cloud start date and quota, and the Google Trends website scale (secondary pages or memory).
- The map from themes to market groups is a judgement, not a finding.
