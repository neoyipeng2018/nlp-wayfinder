# Text and series that show crowded trades and disagreement

Research for issue #207 (parent map #193). Date of the checks: 2026-12-10.

## How to read this file

- **[V]** = verified today from a primary page, a primary data file, or a direct call to the primary API.
- **[S]** = read from a secondary page (a search result summary, a university guide, a third-party catalogue). Treat as probable, not proven.
- **[E]** = estimate or my own judgement.
- **[N]** = not verified. I could not open the primary page, or the page does not give the fact.
- Access rules of the ticket: paid sources, academic licences and no-redistribution terms are permitted. Private use only. Data is deleted after training. No pirated copies. No method that goes around a paywall or a login.

## Short answer

1. **Saturation words are rare in all text sources.** On CNBC, the phrase "crowded trade" occurs in about 20 to 120 caption clips for each year. "Priced in" occurs in about 500 to 1,300 clips for each year. [V, counts below] This is sufficient for a market-wide monthly or weekly count. It is not sufficient for a daily count for each of 124 markets. [E]
2. **The cleanest direct measure of crowding is not text.** It is positioning data (CFTC Commitments of Traders, weekly, free, 1986 to 2026) and survey data (bullish consensus series, 1963/1983/1987 to 2026). Use these as the numeric check and as a possible weak label for the reader. [E]
3. **The best text source for saturation and disagreement is television captions** (CNBC from 2009-07, Bloomberg TV from 2013-12, Fox Business from 2012-08), through the GDELT TV API. Two hard limits: no data before 2009-07, and the GDELT index stops at 2024-10-09. [V]
4. **No dated text source that I verified covers 2000 to 2008 for these signs**, apart from a licensed news archive (Barron's through a Dow Jones licence; outside this ticket, see the macro news archive ticket). Before 2009, only the numeric series exist. [E]

## Which sources go back before 2015

| Source | True start | Before 2015? | Covers 2000? |
|---|---|---|---|
| CFTC COT legacy futures-only | 1986-01-15 [V] | Yes | Yes |
| CFTC COT legacy combined | 1995-03-21 [V] | Yes | Yes |
| CFTC COT disaggregated, TFF | 2006-06-13 [V] | Yes | No |
| CFTC supplemental (index traders) | 2006-01-03 [V] | Yes | No |
| Investors Intelligence advisors sentiment | 1963 [S] | Yes | Yes |
| Market Vane Bullish Consensus | 1964 [S] | Yes | Yes |
| Consensus Inc. Bullish Sentiment Index | 1983 [V] | Yes | Yes |
| AAII Sentiment Survey | 1987-07 [V] | Yes | Yes |
| Daily Sentiment Index (DSI) | 1987 [V] | Yes | Yes |
| Barron's full text (Factiva) | 1987 or 1988 or 2008 (guides disagree) [S] | Yes | Probably |
| sentix | 2001-02 [S] | Yes | No (2001) |
| Google Trends | 2004 [E, not verified from a primary page] | Yes | No |
| Reddit dumps (Arctic Shift) | 2005-06 [V] | Yes, but finance volume is small before about 2012 [E] | No |
| NAAIM Exposure Index | about 2006 [S] | Yes | No |
| Wikipedia legacy page counts | 2007-12 [V] | Yes | No |
| CNBC captions | 2009-07-02, with no items in 2011 [V] | Yes | No |
| Hedge Fund Alpha letters | 2011 [V] | Yes | No |
| Fox Business captions | 2012-08-20 [V] | Yes | No |
| BofA FMS "most crowded trade" | about 2013 [S] | Yes | No |
| Bloomberg TV captions | 2013-12-05 [V] | Thin (one year) | No |
| Wikipedia Pageviews API | 2015-07-01 [V] | **No** | No |
| Odd Lots podcast | 2015-11 [S] | **No** | No |
| MacroVoices transcripts | 2017 seen; 2016 not found [V/S] | **No** | No |
| X (pay-per-use API) | full archive route not verified [N] | Not verified | No |
| StockTwits | not verified [N] | Not verified | No |

## 1. Television captions (CNBC, Bloomberg TV, Fox Business)

**What exists**

- The Internet Archive TV News Archive holds the broadcasts. Item counts from the Archive search API, by broadcast year [V, https://archive.org/advancedsearch.php with `collection:TV-CNBC`, `TV-BLOOMBERG`, `TV-FBC`]:
  - CNBC: 2009=1,536; 2010=1,123; **2011=0**; 2012=3,143; 2013=3,475; 2014=3,070; 2015=2,890; 2016=2,990; 2017=2,998; 2018=3,002; 2019=3,335; 2020=3,388; 2021=3,592; 2022=3,313; 2023=2,821; 2024=2,347; 2025=2,226; 2026=1,918. First item 2009-07-02. Last item 2026-12-09. Total 47,175.
  - Bloomberg: 2013=392; 2014=5,040; 2015=6,328; 2016=5,998; 2017=6,106; 2018=5,648; 2019=5,181; 2020=4,269; 2021=3,818; 2022=3,380; 2023=2,891; 2024=2,264; 2025=1,235; 2026=871.
  - Fox Business: 2012=1,701; 2013=4,682; 2014=3,999; 2015=4,192; 2016=4,987; 2017=5,134; 2018=4,802; 2019=5,710; 2020=5,100; 2021=3,479; 2022=2,906; 2023=3,514; 2024=3,651; 2025=3,229; 2026=2,659.
- The GDELT TV API station list gives: CNBC 2009-07-02 to **2024-10-09**; Bloomberg 2013-12-05 to **2024-10-10**; Fox Business 2012-08-20 to **2024-10-10**. [V, https://api.gdeltproject.org/api/v2/tv/tv?mode=stationdetails&format=json]
- The GDELT index stopped at the time of the cyberattack on the Archive in October 2024. A GDELT post of 2025-02-27 says the later period is processed for the Visual Explorer and that the return of the TV explorers is prepared. [V, https://blog.gdeltproject.org/?p=22682] The station list still ends in 2024-10 today. [V]

**Access routes**

1. **GDELT 2.0 TV API** (free, no key). It splits each broadcast into 15-second clips. It returns the caption text of each matching clip, the station, the show and the time. JSON or CSV output gives up to 3,000 clips for each query. Timeline modes give counts by day. No formal terms on the page. [V, https://blog.gdeltproject.org/gdelt-2-0-television-api-debuts/]
2. **GDELT TV Ngram 2.0** (free download). 1-grams to 5-grams, 10-minute resolution, for each show, gzip TSV, daily file lists from 2009-07-02, also in BigQuery (`gdelt-bq.gdeltv2.iatv_1gramsv2` to `iatv_5gramsv2`). It lists CNBC, Bloomberg and Fox Business. No licence on the page. [V, https://blog.gdeltproject.org/announcing-the-television-news-ngram-2-0-dataset/] The file lists for 2024-10-09 have 130 files for the three business stations. The lists for 2024-10-12, 2024-11-01, 2025-06-01 and 2026-11-01 have none. [V, https://data.gdeltproject.org/gdeltv3/iatv/ngramsv2/20241009.txt]
3. **Full caption files at the Archive are not public.** For one CNBC broadcast the metadata marks the caption files (`.cc5.txt`, `.cc1.txt`, `.srt`) as private. A direct request returns HTTP 401. [V, https://archive.org/metadata/CNBC_20150824_190000_Closing_Bell/files] Do not try to go around this. A research agreement with the Archive is the legal route for full captions and for 2024-10 to 2026; I found no public page with the procedure or the price. [N] The Archive states that it does not sell or license the content. [S, https://blog.archive.org/tag/tv-news-archive/]
4. A public corpus of Archive captions exists on Harvard Dataverse (about 2.5 million items, 2009 to mid-2023, deposit marked CC0, captions keep their owners' rights). The page does not say that it includes CNBC or Bloomberg. [V, https://github.com/notnews/archive_news_cc] Station coverage: [N].

**How much saturation text is there?** Raw count of matching 15-second clips for each year, GDELT TV API, mode `timelinevol`, `datanorm=raw` [V, queries of the form https://api.gdeltproject.org/api/v2/tv/tv?query=%22crowded%20trade%22%20station:CNBC&mode=timelinevol&format=csv&datanorm=raw&dateres=year ]:

| Phrase | Station | 2009 | 2010 | 2012 | 2013 | 2014 | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024* |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| "crowded trade" | CNBC | 61 | 27 | 86 | 54 | 48 | 122 | 63 | 61 | 54 | 53 | 20 | 41 | 18 | 32 | 30 |
| "crowded trade" | Bloomberg | – | – | – | 0 | 9 | 44 | 28 | 87 | 89 | 68 | 33 | 35 | 13 | 23 | 21 |
| "crowded trade" | Fox Business | – | – | 5 | 9 | 3 | 8 | 2 | 3 | 6 | 5 | 10 | 8 | 8 | 20 | 21 |
| "priced in" | CNBC | 285 | 173 | 544 | 538 | 504 | 654 | 750 | 921 | 844 | 1,198 | 724 | 639 | 1,339 | 1,155 | 711 |
| "priced in" | Bloomberg | – | – | – | 34 | 281 | 559 | 1,119 | 1,579 | 1,588 | 1,893 | 1,123 | 1,091 | 1,633 | 1,225 | 914 |
| "priced in" | Fox Business | – | – | 71 | 119 | 68 | 97 | 114 | 166 | 165 | 302 | 214 | 178 | 321 | 185 | 195 |
| "consensus trade" | CNBC | 0 | 0 | 2 | 4 | 10 | 28 | 8 | 9 | 17 | 4 | 7 | 11 | 17 | 2 | 1 |
| "consensus trade" | Bloomberg | – | – | – | 0 | 2 | 5 | 9 | 55 | 38 | 19 | 49 | 28 | 24 | 15 | 13 |

\* 2024 ends on 2024-10-09. 2011 is 0 for all stations (no CNBC items in the Archive for 2011). "everybody is long" gives 0 to 5 clips for each year.

**Assessment [E]**

- Directness: high. The speakers say "crowded", "priced in", "consensus" and they disagree with each other on air. This is the only verified source where disagreement between named persons is dated to the minute.
- Volume: "priced in" on the three stations gives about 2,000 to 3,400 clips for each year from 2016. This supports a weekly count for a sector (rates, equity, oil, dollar). It does not support a count for each market.
- Noise: captions have errors, no speaker labels and advertisements. A 15-second clip is short context for the reader. Adjacent clips can be joined.
- Markets: equity and rates are dense. FX, metals, energy are moderate. Grains, softs and livestock are almost absent. [E]
- Terms: GDELT pages give no licence. The Archive holds the captions under its own non-consumptive research position. Private machine-learning use of short snippets is not addressed in writing. [V that the pages are silent]

## 2. Positioning data: CFTC Commitments of Traders (numeric check)

- Free. Weekly (positions on Tuesday, publication on Friday). United States Government work; I found no licence limit [E].
- Dates from the CFTC public reporting API (min and max `report_date_as_yyyy_mm_dd`, row count) [V, https://publicreporting.cftc.gov/resource/6dca-aqww.json and the other dataset ids]:
  - Legacy futures-only (`6dca-aqww`): 1986-01-15 to 2026-12-01, 293,429 rows.
  - Legacy futures-and-options combined (`jun7-fc8e`): 1995-03-21 to 2026-12-01, 282,673 rows.
  - Disaggregated futures-only (`72hh-3qpy`): 2006-06-13 to 2026-12-01, 188,162 rows.
  - Traders in Financial Futures futures-only (`gpe5-46if`): 2006-06-13 to 2026-12-01, 47,706 rows.
  - Supplemental commodity index traders (`4zgm-a668`): 2006-01-03 to 2026-12-01, 13,818 rows.
- The CFTC history page says: futures-only from 1986; before 1992-09-30 only mid-month and month-end data; combined from March 1995; supplemental from January 2006. Text and Excel zip files by year. [V, https://www.cftc.gov/MarketReports/CommitmentsofTraders/HistoricalCompressed/index.htm] The page text gives "September 2009" for the disaggregated files, but the API has back-filled rows from 2006-06-13. [V]
- Markets: United States futures in all four sectors. Markets on Eurex, ICE Europe, LME, SGX, and other non-US exchanges are not in the CFTC report. [E] ICE Europe and LME publish their own reports; not checked. [N]
- Directness: this is the standard numeric measure of crowding (net position of non-commercials, managed money, leveraged funds, as a percentile of history). It does not show words. It lags 3 days. [E]

## 3. Surveys that give a bullish-consensus number

| Source | True dates | Frequency | Markets | Route and price | Terms | Status |
|---|---|---|---|---|---|---|
| **AAII Sentiment Survey** | 1987-07 to now | Weekly (Thursday) | US stocks, individual investors | Excel file "Download Complete Historical Data". The file URL https://www.aaii.com/files/surveys/sentiment.xls returned HTTP 200 (1.3 MB) with no login. The survey page says the full history is for members. | Terms page not read [N] | [V, https://www.aaii.com/sentimentsurvey , https://www.aaii.com/sentimentsurvey/sent_results ] |
| **Investors Intelligence Advisors Sentiment** | 1963 ("back to the 1960's") to now | Weekly | US stocks, newsletter writers | Subscription USD 420 for each year [V, https://investorsintelligence.com/subscribe/packages ]. Historic data set about USD 1,890 [S, search summary of investorsintelligence.com pages]. | Not read [N] | Mixed |
| **NAAIM Exposure Index** | "more than twenty years" (about 2006 [S]) to now | Weekly (Wednesday) | US equity exposure of active managers | From 2026-08-01 by subscription. Free view has a 3-month delay. Professional tier USD 600 for each year [S, https://members.naaim.org/ap/Membership/Application/GrZAe6L1 ]. | "Express permission must be sought from NAAIM for use of this data for commercial purposes." | [V, https://naaim.org/programs/naaim-exposure-index/ ] |
| **Consensus Inc. Bullish Sentiment Index** | 1983 to now | Weekly [S] | "all stock and financial markets, metals, agriculture markets, livestock, currencies"; 32 markets [S] | Paid subscription, historical data sold by the company; also on Bloomberg for a fee [S]. Price not on the page. | Not read [N] | [V for 1983 and markets, https://www.consensus-inc.com/ ] |
| **Daily Sentiment Index (Jake Bernstein)** | 1987 to now | **Daily**, 4:00 PM Central | "all active US markets"; history for 32 US futures markets; a European version (DSIE) | History "at no additional charge to annual subscribers"; "Historical data cost is $99/year to non-subscribers". Subscription price not on the page. | The page permits use "in your own trading program". | [V, https://www.trade-futures.com/dailyindex.php ] |
| **Market Vane Bullish Consensus** | 1964 [S, CQG help page] | Daily and weekly [E] | US futures, all sectors [E] | The site did not open (TLS error). Route and price: [N] | [N] | Not verified |
| **sentix** | 2001-02 [S] to now | Weekly | Equity indices, bonds, currencies, commodities; more than 400 indicators [S] | Paid data licence; REST API and Excel add-in; sentix says it supports academic work [S, https://www.sentix.de/index.php/en/Terms/faq/Print.html ]. Price: [N] | Licence needed; commercial and non-commercial use are different licences [S] | Primary licence page returned HTTP 404 |
| **BofA Global Fund Manager Survey, "most crowded trade"** | about 2013 [S: a 2020 SentimenTrader report speaks of "the past 7 years", https://sentimentrader.com/blog/daily_report_09_16_2020 ] to now | Monthly | Names one trade in any asset class (examples: long US dollar 2022-08, long Magnificent 7 2023-04 to 2025, long gold 2025-06, long global semiconductors 2026) [S] | The report goes to BofA clients. No public dated archive found. A record can be rebuilt from dated press reports. | BofA research terms not read [N] | [N] for the start date and the full record |

Assessment [E]: DSI and Consensus are the only verified series that give a bullish-consensus number for each futures market in all four sectors before 2006. DSI is daily, which fits the day-level need. A reading above about 85 to 90 is the usual definition of a crowded market. These are numbers, not text. The BofA question is the only source that names "the most crowded trade" directly, but it is monthly, starts about 2013, and names one trade for the whole world.

## 4. Search and page-view counts

- **Wikipedia Pageviews API**: daily counts for each article from **2015-07-01**. A request for 2015-01-01 to 2015-07-10 returned the first row at 2015-07-01. Free, no key. [V, https://wikimedia.org/api/rest_v1/metrics/pageviews/per-article/en.wikipedia/all-access/user/Carry_(investment)/daily/20150101/20150710 ]
- **Wikipedia legacy page counts**: hourly files 2007 to 2016; the aggregate API returns data from 2007-12-09. Not unique visits; includes robots; outages are recorded. For each article, the user must process the raw hourly dump files. [V, https://dumps.wikimedia.org/other/pagecounts-raw/ and https://wikimedia.org/api/rest_v1/metrics/legacy/pagecounts/aggregate/en.wikipedia/all-sites/daily/2007120100/2007121500 ] The two series use different definitions, so 2015 to 2016 has a break. [V, the dump page states the change of method]
- **Google Trends**: a sampled series, normalized to 0 to 100 for each request. [V, https://support.google.com/trends/answer/4365533] The website covers 2004 to now [E; the help page does not state it]. Daily data needs short windows that must be joined [E]. The official API (alpha, by application) gives only a rolling window of the last 5 years. [S, https://developers.google.com/search/blog/2025/07/trends-api]
- Assessment [E]: these measure public attention, not saturation of professional positions. They are a possible fade measure (attention decreases). Low directness. Useful only for themes with a clear article or search term.

## 5. Podcasts, letters, columns, sites

- **MacroVoices**: free transcripts on the site. New episodes (2026) have a machine transcript on the page; a formatted PDF needs a free registration. The transcript list goes back at least to 2017-12-27 [V, https://www.macrovoices.com/podcast-transcripts?start=465 ]; PDF transcripts from 2017-01 exist; none found for 2016 [S]. Weekly, about 550 episodes. Macro, energy, dollar, rates, gold. No terms for machine use found. [N]
- **Odd Lots (Bloomberg)**: the show starts 2015-11 [S]. Bloomberg pages returned HTTP 403, so the transcript archive and the terms are [N]. Third-party transcript sites exist; I do not propose them because their rights are not clear.
- **Hedge fund and CTA letters**: Hedge Fund Alpha sells a structured data set of letters and conference notes "catalogued since 2011", for institutional buyers, under a non-disclosure agreement, with the permitted use agreed before access. Price not public. [V, https://hedgefundalpha.com/structured-hedge-fund-data/] Letters are quarterly or monthly and mostly about single stocks; macro and CTA letters are a small part [E]. Low value for a day-level signal.
- **Barron's "Up and Down Wall Street"**: weekly column that often discusses consensus and contrary signs. Full text is in Factiva (guides give 1987, 1988 or 2008 as the start) [S, https://research.lib.buffalo.edu/factivaguide/publications ]. Universities forbid text mining in Factiva; ProQuest TDM Studio is the approved academic route for the Wall Street Journal at NYU [V, https://library.answers.nyu.edu/faq/269848 ]; whether Barron's is in TDM Studio is [N]. A direct Dow Jones data licence is the commercial route; price [N].
- **Magazine covers**: the Citi study (Marks and Donnelly) used 44 Economist covers from 1998 to 2016 and found them contrary 68% of the time after one year. [S, https://en.wikipedia.org/wiki/Magazine_cover_indicator] No data set found. About 2 events for each year: too few for the test. [E]
- **Seeking Alpha**: terms forbid a "robot, spider ... or other manual or automatic device" to "download, retrieve, index", "data mine" or "scrape", and permit only "personal, non-commercial use". [V, https://about.seekingalpha.com/terms] No licensed bulk route verified. Exclude unless Seeking Alpha grants a licence.
- **FXStreet**: reproduction is prohibited "except for personal and private use"; the terms do not mention automatic access. [V, https://www.fxstreet.com/info/terms-conditions]
- **ForexLive (investingLive from 2025-07-21)**: content "must not be copied, transmitted and/or published in any form whatsoever" without consent. [V, https://investinglive.com/terms-of-use] Archive depth: [N].
- **DailyFX, Investing.com analysis, ZeroHedge**: not checked. [N]
- **SentimenTrader**: paid data API (a "Light Data API" at USD 300 for each year; an API agreement must be signed). It repackages survey and positioning series. [S, https://sentimentrader.com/light-data-api] A possible single route to many series; terms [N].

## 6. Social media

- **Reddit**: Arctic Shift publishes monthly dumps from **2005-06 to 2026-10** on Academic Torrents (the combined 2005-06 to 2025-12 archive is about 3.8 TB), with sets by subreddit. [V, https://github.com/ArthurHeitmann/arctic_shift and its `download_links.md`] The project states no licence. Reddit's Public Content Policy (2024) says commercial use and AI training need a contract with Reddit; the research programme is for non-commercial academics. [S, https://www.axios.com/2024/05/09/reddit-public-data-content-policy-ai-privacy] I could not open Reddit's own terms page. [N] **Legal status for a private trading use: not clean. The user must decide or ask Reddit.** Content: retail equity and crypto; little on rates, FX, commodities [E].
- **X**: the API is pay-per-use: USD 0.005 for each post read, with a limit of 3 million post reads for each month; above that, an Enterprise plan. [V, https://docs.x.com/x-api/getting-started/pricing] The page does not say that full-archive search is in pay-per-use. [N] At this price 1 million posts cost USD 5,000. I found no current academic programme. [N] Public academic sets are short (for example 9 million cashtag posts, 2017-05 to 2017-09, on Zenodo [S, https://zenodo.org/records/2686862]).
- **StockTwits**: the terms (2026-07-10) forbid automatic access except through an approved API or developer offer [S; the terms page returned HTTP 403 to me]. A call to the old public API without a key returned HTTP 403. [V, https://api.stocktwits.com/api/2/streams/symbol/SPY.json] History, price and licence: [N]. Posts have a user label "Bullish" or "Bearish", which is a direct disagreement measure, but mostly for single stocks [E].

## 7. Ranking

Signal-to-noise for the stop signs (saturation, disagreement, fade), with history and legal route included. [E]

1. **CFTC COT** (legacy + disaggregated + TFF). Numeric crowding. Free, clean, 1986 to 2026, all four sectors (US markets). Not text.
2. **CNBC / Bloomberg TV / Fox Business captions through the GDELT TV API.** The best text for saturation words and on-air disagreement. 2009-07 to 2024-10 only, 2011 missing, snippets of 15 seconds.
3. **Daily Sentiment Index** (daily, 32 futures markets, 1987 to now, USD 99 for each year for history) and **Consensus Inc.** (weekly, 32 markets, 1983 to now). Direct consensus numbers for each market. Paid, low price.
4. **AAII** (free file, 1987) and **Investors Intelligence** (paid, 1963): equity only.
5. **BofA FMS most crowded trade**: the most direct name of a crowded trade, but monthly, from about 2013, no clean archive.
6. **MacroVoices transcripts** (2017 to now, weekly): good driver and disagreement text for macro themes; small volume.
7. **sentix** (2001, weekly, four sectors): good if the licence price is acceptable; European investor base.
8. **Wikipedia page views and Google Trends**: fade of public attention only.
9. **Reddit, X, StockTwits, Seeking Alpha**: equity retail content, unclear or closed legal routes. Not recommended for this test.
10. **Letters, magazine covers**: too few events.

For the two reader jobs: only items 2 and 6 give passages that a reader can label for *driver* and *theme state*. Items 1, 3, 4, 5, 7, 8 are series for the signal layer, with no reader.

## 8. Cleanest direct measure of crowding for each sector

| Sector | One source | Why | Before 2006 |
|---|---|---|---|
| Equity index futures | **CFTC TFF** (asset manager and leveraged funds net positions), 2006-06 to now | Actual positions, weekly, free. AAII (1987) is the simplest free second series. The BofA crowded-trade answer is more direct but monthly and not archived. | COT legacy (1986), AAII (1987), Investors Intelligence (1963) |
| Bond and rates futures | **CFTC TFF** (leveraged funds and asset managers in Treasury and SOFR/Eurodollar futures) | No free survey covers rates. | COT legacy (1986); DSI or Consensus |
| FX futures | **CFTC TFF / legacy non-commercial net position** in CME currency futures | The market standard for "crowded dollar" claims. Covers only CME futures, not the spot market. | COT legacy (1986) |
| Commodities | **CFTC disaggregated, managed money net position**, 2006-06 to now | Managed money is the trend-follower group itself. | COT legacy (1986); DSI (1987) for a daily number |

If the user wants one **text** source for all sectors: the GDELT TV API on CNBC and Bloomberg TV. If the user wants one **daily** number for each market: the Daily Sentiment Index.

## 9. What I could not verify

- The start date and a complete dated record of the BofA "most crowded trade" question.
- Market Vane (site did not open): dates, markets, price.
- Prices for Consensus Inc. history, sentix, DSI subscription, Hedge Fund Alpha data, Dow Jones licence.
- The Investors Intelligence history price (secondary only).
- A research access procedure at the Internet Archive for full captions, and captions after 2024-10-10.
- Reddit's own terms page (fetch blocked), StockTwits terms and API status, full-archive search on the X pay-per-use plan.
- Odd Lots transcripts and Bloomberg terms (HTTP 403).
- Whether Barron's is in ProQuest TDM Studio, and its true start in Factiva.
- The start year of Google Trends from a primary page.
- DailyFX, Investing.com, ZeroHedge, ICE Europe and LME positioning reports: not checked.
- No source's terms say in writing that private machine-learning use is permitted. Where a page is silent, I wrote that it is silent.
