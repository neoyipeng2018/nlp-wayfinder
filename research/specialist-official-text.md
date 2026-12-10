# Specialist and official text for commodities, rates and FX

Ticket: [#206](https://github.com/neoyipeng2018/nlp-wayfinder/issues/206). Map: [#193](https://github.com/neoyipeng2018/nlp-wayfinder/issues/193). Earlier answer: [#194](https://github.com/neoyipeng2018/nlp-wayfinder/issues/194). Date of research: 2026-12-10.

**Rules used.** Paid sources, academic licences and no-redistribution terms are permitted (private use, data deleted after training). No pirated copy and no method that goes around a paywall or a login is proposed. Wire market reports (Reuters, Dow Jones, Bloomberg) belong to ticket #204 and are only named here.

**Marks.** **[V]** = verified on the primary page on 2026-12-10 (URL given). **[S]** = from a secondary page or a search result, not confirmed on the primary page. **[E]** = estimate of this research. A page that refused the automated fetch (HTTP 403 or 402) is listed in "Not verified".

## Answer

- **Official text is strong for grains, oilseeds, livestock, cotton, sugar, oil, natural gas, and for rates.** It is public domain or free to use, it has exact release dates, and most series reach before 2000.
- **Official text is weak for base metals, precious metals, coffee and cocoa, and for the FX pairs.** For these, the useful text is trade press, free bank notes, or the paid wire reports of ticket #204.
- **The largest limit is frequency, not rights.** Most official series are monthly or eight times each year. The pass mark needs a median lag of 21 trading days or less. A monthly source gives one or two observations in that time. The daily sources are trade press and bank notes, and they start late (2011 to 2017) and have stricter terms.
- **Two frequent official series stopped.** EIA stopped *This Week in Petroleum* (last issue 2025-10-29) and the *Natural Gas Weekly Update* (last issue 2026-01-22). Official energy text is thinner in 2026.
- **One candidate is closed by its terms.** The IEA terms forbid model training and use to inform investment without written consent. Do not use the IEA Oil Market Report without that consent.
- **The WASDE `.txt` file has no narrative.** The narrative (the part that gives causes) is only in the PDF. Read the PDF.

## 1. Agriculture: grains, oilseeds, softs, livestock

| Source | True dates | Frequency | Volume | Format | Access and terms | Markets | Driver and theme state |
|---|---|---|---|---|---|---|---|
| USDA WASDE | 1973-09 to 2026-11 on ESMIS [V] ([ESMIS](https://esmis.nal.usda.gov/concern/publications/3t945q76s)) | Monthly, 12:00 ET, fixed dates [V] ([USDA](https://www.usda.gov/about-usda/general-information/staff-offices/office-chief-economist/commodity-markets/wasde-report)) | About 320 issues for 2000 to 2026 [E]; 70 list pages [V] | PDF, TXT, XLS, XML [V]. The TXT of 2026-11 has tables only (downloaded and read) [V] ([file](https://www.usda.gov/oce/commodity/wasde/wasde1126.txt)) | Free. ESMIS has a public API (OpenAPI) [V] ([API](https://esmis.nal.usda.gov/apidoc/index.html)). US government work, public domain [E]; the USDA policy page refused the fetch | Wheat, rice, corn and coarse grains, oilseeds, cotton, US sugar, meat, poultry, eggs, milk [V] | Medium. Short narrative for each crop gives reasons for forecast changes [E]. It is about supply and use, not about a price move |
| USDA ERS outlook reports (Wheat, Feed, Oil Crops, Rice, Cotton and Wool, Sugar and Sweeteners, Livestock-Dairy-Poultry) | Livestock, Dairy, and Poultry Outlook: 1995-01 to 2025-09 on ESMIS [V] ([ESMIS](https://esmis.nal.usda.gov/concern/publications/g445cd121)); newer issues on the ERS site (2026-11-17) [V] ([ERS](http://www.ers.usda.gov/topics/farm-economy/commodity-outlook)) | Monthly, some days after WASDE [E] | 41 list pages for the livestock series [V]; 7 main series [V] ([ERS list](https://www.ers.usda.gov/publications?series=outlook-reports)) | PDF plus XLSX [V] | Free; public domain [E] | Wheat, corn, soybeans and products, rice, cotton, sugar, cattle, hogs, milk | **High for official text.** Prose explains prices, margins, weather, trade and demand [E, no sample opened: sample URLs gave 404] |
| USDA FAS circulars (*Grain: World Markets and Trade*, and the oilseeds, cotton, sugar, coffee, livestock circulars) | Grain circular: 1999-12 to 2025-08 on ESMIS [V] ([ESMIS](https://esmis.nal.usda.gov/concern/publications/zs25x844t)); later issues on fas.usda.gov (fetch refused) | Monthly for grain, oilseeds, cotton; twice each year for sugar and coffee [E] | About 300 grain issues [E] | PDF [V] | Free; public domain [E] | World wheat, corn, rice, soy, palm oil, cotton, sugar, coffee, beef, pork | High. Front pages give export price moves and their causes [E] |
| USDA FAS attaché reports (GAIN) | Reports from 1995 [S] ([UNT archive of a FAS fact sheet](https://webarchive.library.unt.edu/web/20080917181243/http:/www.fas.usda.gov/info/factsheets/reports.pdf)) | Irregular; scheduled by country and crop | 2,000 to 3,000 reports each year [S] (two secondary sources disagree) | PDF | Free search site ([GAIN](https://gain.fas.usda.gov/)); the page loaded only a maintenance note, so the API is not verified | All farm markets, by country (Brazil, Argentina, China, India, EU, and others) | Medium. Good for foreign supply themes (drought, export bans, policy). Not a price report |
| USDA NASS Crop Progress | 1995-04 to 2026-11-30 [V] ([ESMIS](https://esmis.nal.usda.gov/concern/publications/8336h188j)) | Weekly, April to November [V] | About 1,100 releases [E from 112 list pages] | PDF, TXT [V] | Free; public domain [E] | Corn, soybeans, wheat, cotton | **Low as text.** It is condition tables. Use it as a number series, not for the reader |
| USDA AMS Market News | Not verified (the API page did not answer) ([AMS](https://mymarketnews.ams.usda.gov/mymarketnews-api)) | Daily | Large [E] | API, text | Free with a key [E] | Cattle, hogs, grain bids, cotton | Low to medium. Short trade notes ("steady", "higher"); few causes [E] |
| International Grains Council, Grain Market Report | Summaries GMR497 (2019-03-28) to GMR582 (2026-11-19) are listed on the public page [V] ([IGC](https://www.igc.int/en/gmr_summary.aspx)). Full archive start not verified | Monthly | 86 public summaries [V] | HTML; full report web-based | Full report £900 / $1,170 each year; weekly Grain Market Indicators £830 / $1,079 [V] ([prices](https://www.igc.int/en/subscriptions/subscription.aspx)). Terms on machine use: not stated on the page | Wheat, maize, rice, soyabeans, barley, freight | **High.** Sample: "Price declines were driven by expectations for large southern hemisphere crops" [V] |
| ICO Coffee Market Report | Page shows 2025-10 to 2026-10; older start not verified [V for the list] ([ICO](https://ico.org/resources/coffee-market-report-statistics-section/)) | Monthly | 12 each year | PDF | "Available free-of-charge" [V]; reuse terms not stated | Arabica, robusta | High [E]: a monthly price review with causes |
| ICAC, *Cotton This Month* | Not verified | Monthly | 12 each year | PDF | $400 each year [V] ([ICAC](https://icac.org/publications)) | Cotton | Medium [E] |
| ISO sugar reports | Not verified | Monthly and quarterly [E] | - | PDF | Paid; price not found | Sugar | Not verified |
| farmdoc daily (University of Illinois) | 2011 to 2026 [V] ([about](https://farmdocdaily.illinois.edu/about)) | One article each business day [V] | About 3,900 articles [E: 250 x 15.5 years] | HTML | Free to read. Reuse terms not verified (copyright page gave 404) | Corn, soybeans, wheat, farm policy, biofuel | Medium. Research analysis, less tied to the day's move |
| Daily Livestock Report (Steiner) | Not verified | Daily [E from the name] | - | PDF | Login with a free trial; copyright Len Steiner, Inc. [V] ([site](https://www.dailylivestockreport.com/)) | Cattle, hogs | High [E] |
| Farm trade press (Farm Progress, DTN, AgWeb) | Not verified (fetch refused or terms page not readable) | Several each day [E] | Large [E] | HTML | DTN: "all rights reserved", terms in a subscription agreement [V] ([DTN](https://www.dtnpf.com/agriculture/web/ag/news/article/terms)) | Grains, oilseeds, livestock | High [E]: daily closing comments state causes. Needs a licence request |

## 2. Energy

| Source | True dates | Frequency | Volume | Format | Access and terms | Driver and theme state |
|---|---|---|---|---|---|---|
| EIA Short-Term Energy Outlook | 1983 (quarterly); monthly from 1997-02 to 2026-12 [V] ([EIA](https://www.eia.gov/outlooks/steo/outlook.php)) | Monthly | About 360 monthly issues [E] | PDF for each issue [V] | Public domain; cite EIA with the date [V] ([EIA reuse](https://www.eia.gov/about/copyrights_reuse.php)) | High. Gives the price path and its causes for crude, products, gas, coal [E] |
| EIA This Week in Petroleum | 2002 to 2025-10-29; **discontinued** [V] ([EIA](https://www.eia.gov/petroleum/weekly/)). Issues from 2024 are data tables, earlier ones are analysis [V] | Weekly | About 1,100 analysis issues [E] | HTML | Public domain [V] | High for 2002 to 2023; none after |
| EIA Natural Gas Weekly Update | 1996-05-13 to 2026-01-22; **final edition published** [V] ([archive](https://www.eia.gov/naturalgas/weekly/includes/archive.php), [last issue](https://www.eia.gov/naturalgas/weekly/)) | Weekly | About 1,500 issues [E] | PDF to 2001, HTML after [V] ([old archive](https://www.eia.gov/naturalgas/weekly/archivenew_ngwu/)) | Public domain [V] | **High.** Sample: "Prices in the broader South rose this report week due to cooling regional temperatures" [V] |
| EIA Today in Energy | 2011 to 2026-12-09 [V] ([archive](https://www.eia.gov/todayinenergy/archive.php)) | Most weekdays [V] | About 3,500 articles [E] | HTML | Public domain [V] | Medium. Explainer articles; some are on price moves |
| OPEC Monthly Oil Market Report | Archive from 2001 [S] ([guide](https://casrai.org/guides/opec-monthly-oil-market-report)) | Monthly | About 300 issues [E] | PDF | Free. opec.org refused the automated fetch (HTTP 403 and 402) [V]. A 2019 issue says reuse needs written permission [S] | High [E]: the "Crude Oil Price Movements" chapter gives causes. No sample read from the primary site |
| IEA Oil Market Report | Schedule lists editions back to 2001; "publicly available three months after their release" [V] ([IEA](https://www.iea.org/data-and-statistics/data-product/oil-market-report-omr)) | Monthly | About 300 issues [E] | PDF | €3,570 for 12 months, 1 user [V]. **Terms forbid use for "development, creation, training, pre-training, fine-tuning" of AI without written consent, and forbid derived material that informs investment** [V] ([terms](https://www.iea.org/terms/terms-of-use-for-non-cc-material)) | High, but **closed without IEA consent** |
| OilPrice.com | Not verified | Daily | Large [E] | HTML | Terms: personal use only; no "robot, spider, other automatic device" [V] ([terms](https://oilprice.com/terms-and-conditions)) | Medium; **automated collection is forbidden** |
| Argus, S&P Global Platts free news | Not verified (both refused the fetch) | Daily | - | HTML | Paid products; free pages have limited text [E] | High [E]. Cost and terms need a sales contact |

## 3. Metals

| Source | True dates | Frequency | Format | Access and terms | Driver and theme state |
|---|---|---|---|---|---|
| World Bank Commodity Markets Outlook | 1994-11 to 2026-10. Quarterly 1994 to 1998, about monthly 1999 to 2012, twice each year from 2014 [V] ([archive](https://worldbank.org/en/research/commodity-markets/report-archive)). Pink Sheet is monthly and is data [V] ([page](https://www.worldbank.org/en/research/commodity-markets)) | See dates | PDF | Free; the page points to CC BY [V] | High quality, low frequency. Covers energy, farm, fertilizer, base and precious metals in one report |
| ICSG copper press release | List shows 2023 to 2026 only [V] ([ICSG](https://icsg.org/press-releases/)) | Monthly | PDF | Free download [E] | Low. Balance figures, few causes |
| World Gold Council, Gold Demand Trends | Start not verified (20 list pages) [V] ([WGC](https://www.gold.org/goldhub/research/gold-demand-trends)) | Quarterly | HTML | Terms: personal, non-commercial use; no scraping; commercial use needs written consent [V] ([terms](https://www.gold.org/terms-and-conditions)) | Medium; **needs written consent** |
| Silver Institute, World Silver Survey | Not verified ([page](https://www.silverinstitute.org/silver-supply-demand/)) | Yearly | PDF | Not verified | Low (yearly) |
| Kitco News | Start not verified. Items have a date and a time [V] ([Kitco](https://www.kitco.com/news/category/commodities)) | 5 to 7 items each day in the sample [V] | HTML | Terms page not read | **High [E]**: daily gold and silver reports give the cause. Best frequency for precious metals |
| Mining.com | Not verified (terms page refused the fetch) | Daily [E] | HTML | Not verified | Medium to high [E] for copper, iron ore, battery metals |
| LME, CME commentary | Not verified (LME refused the fetch; CME did not answer) | - | - | - | Not verified |
| Hellenic Shipping News, commodities section | 7,271 list pages; items dated by day [V] ([page](https://www.hellenicshippingnews.com/category/commodities/)) | About 10 items each day in the sample [V] | HTML | It republishes Platts and other credited text [V]; its own terms page gave 404. Rights stay with the first publisher | High, but the rights are mixed |

## 4. Rates and government bonds

| Source | True dates | Frequency | Volume | Format | Terms | Driver and theme state |
|---|---|---|---|---|---|---|
| FOMC minutes | Current form from 1993-02; released 3 weeks after the decision from 2005 [V] ([Fed](https://www.federalreserve.gov/monetarypolicy/fomc_historical.htm)) | 8 each year | About 270 [E] | HTML, PDF | Public domain; cite the Board [V] ([Fed](https://www.federalreserve.gov/disclaimer.htm)) | **High.** Sample (2026-10 minutes): yields rose "mostly in response to economic data that pointed to a strong economy"; the dollar rose "reflecting the widening of U.S.–AFE yield differentials" [V] ([minutes](https://www.federalreserve.gov/monetarypolicy/fomcminutes20261028.htm)) |
| Fed Tealbook and Greenbook | 1964 to about 2020, with a five-year lag [V] (same Fed page) | 8 each year | - | PDF | Public domain [V] | High, but the lag makes it train-period text only |
| Beige Book | Published from 1983-06; Board site lists 1996 to 2025 (and 2026 on the current page) [V] ([archive](https://www.federalreserve.gov/monetarypolicy/beige-book-archive.htm), [history](https://www.federalreserve.gov/monetarypolicy/fomc_historical.htm)) | 8 each year | About 250 since 1996 [E] | HTML | Public domain [V] | Medium. District text on farm, energy and prices. No market moves |
| BIS central bankers' speeches | 1996 to 2026; 21,778 speeches [V] ([list](https://www.bis.org/cbspeeches/index.htm), [download](https://www.bis.org/speeches/central-bank/download)) | Daily flow | One zip, 124 MB; one zip for each year [V] | UTF-8 text files [V] | "Noncommercial purposes" only [V]; other use needs written permission [V] ([terms](https://www.bis.org/terms_conditions.htm)). **A trading book is probably commercial: ask the BIS, or take each speech from its central bank** | Medium. Policy views of many countries; good for theme state (inflation, tightening), weak on the cause of a market move |
| ECB monetary policy accounts | From 2015-02-19 (meeting of 2015-01-22) [V] ([first account](https://www.ecb.europa.eu/press/accounts/2015/html/mg150219.en.html), [index](https://www.ecb.europa.eu/press/accounts/html/index.en.html)) | Each 6 weeks, 4 weeks after the meeting [V] | About 95 [E] | HTML | Free use with the ECB as source [V] ([ECB](https://www.ecb.europa.eu/services/disclaimer/html/index.en.html)) | High. Opens with a review of financial markets (Bunds, euro, oil) |
| ECB speeches dataset | All Executive Board speeches; start year not stated; updated monthly (2026-12-01) [V] ([ECB](https://www.ecb.europa.eu/press/key/html/downloads.en.html)) | Monthly update | One CSV | CSV, `|` separator, date field [V] | Same ECB terms [V] | Medium |
| Bank of Japan minutes | 1998 to 2026, English [V] ([BoJ](https://www.boj.or.jp/en/mopo/mpmsche_minu/minu_all/index.htm)) | 8 each year [E] | About 300 [E] | PDF, HTML [E] | Not read | High for JGB and yen themes [E] |
| RBA board minutes | Meetings from 2006-10; 8 each year; 2 weeks after the meeting [V] ([RBA](https://www.rba.gov.au/monetary-policy/rba-board-minutes/)) | 8 to 11 each year | About 210 [E] | HTML | "Subject to copyright"; all rights reserved [V] | High; has a financial-markets section [E] |
| Bank of Canada, summary of deliberations | From 2023 [V] ([BoC](https://www.bankofcanada.ca/publications/summary-governing-council-deliberations/)) | 8 each year | About 30 | HTML | Not read | Medium; too short a history |
| Bank of England MPC minutes | From 1997 [E]; 8 each year [V] ([BoE](https://www.bankofengland.co.uk/monetary-policy-summary-and-minutes/monetary-policy-summary-and-minutes)) | 8 to 12 each year | - | HTML, PDF | Not read | High [E] |
| Riksbank minutes, Norges Bank reports, SNB bulletin | Riksbank publishes minutes [V] ([Riksbank](https://www.riksbank.se/en-gb/monetary-policy/monetary-policy-report/)); Norges Bank: 4 reports each year, list back to 1996, no minutes [V] ([Norges Bank](https://www.norges-bank.no/en/news-events/publications/Monetary-Policy-Report/)); SNB page gave 404 | 4 to 8 each year | - | PDF | Not read | Medium |
| BIS Quarterly Review | March, September, December (June only at times) [V] ([BIS](https://www.bis.org/quarterlyreviews/index.htm)); start year not on the page | 3 to 4 each year | - | PDF, HTML | BIS terms: non-commercial [V] | High quality, low frequency. Reviews bonds, FX, equity and credit |

## 5. FX

No official source gives a daily or weekly FX report. The usable text is:

| Source | True dates | Frequency | Terms | Driver and theme state |
|---|---|---|---|---|
| FOMC minutes, staff review of the financial situation | 1993 to 2026 [V] | 8 each year | Public domain [V] | High for the dollar against the main and emerging currencies (sample above) |
| NY Fed, *Treasury and Federal Reserve Foreign Exchange Operations* | 1999 to 2026 on the page; press release plus PDF [V] ([NY Fed](https://www.newyorkfed.org/markets/quar_reports.html)) | Quarterly | Not read | Probably high [E]; the PDF content was not opened (the guessed URL gave 404) |
| Minutes and accounts of the ECB, BoJ, RBA, BoE and others | See section 4 | 8 each year | See section 4 | Medium to high for EUR, JPY, AUD, GBP, CAD, CHF, SEK, NOK |
| ING THINK (FX, rates, commodities notes) | Start year not on the page (about 2017 [E]) ([ING](https://think.ing.com/about/)) | Daily notes for FX, rates and commodities [E] | ING licenses use of its own content if "ING Bank N.V." is credited as copyright owner; nothing on automated access [V] ([terms](https://think.ing.com/about/terms-of-use/)) | **High [E].** A daily note states the cause of the day's move and the status of the theme. Best free daily source for FX |
| Scotiabank Economics | Daily Points, Closing Points, Foreign Exchange, Commodities; HTML and PDF [V] ([Scotiabank](https://www.scotiabank.com/ca/en/about/economics/economics-publications.html)) | Daily | Not read | High [E] for CAD, MXN, Latin America |
| Saxo (SaxoStrats) | Items dated 2026-12-04 to 2026-12-09; "Commodities weekly" and a weekly COT note [V] ([Saxo](https://www.home.saxo/insights/news-and-research/commodities)) | Several each week | Not read | High. The COT note also states positioning ("defensive", "appetite fades"), which helps the saturation sign |
| Commerzbank, Rabobank, Danske, Nordea, SEB | Commerzbank sends research through its client advisors [S]; Rabobank refused the fetch; Danske page had no content; Nordea and SEB not found | - | - | Not verified. Do not plan on them |

## 6. Ready-made corpora

| Corpus | Content | Dates | Licence | Use |
|---|---|---|---|---|
| BIS speeches bulk zip | 21,778 speeches, text files [V] ([BIS](https://www.bis.org/speeches/central-bank/download)); Python loader `gingado` [V] | 1996 to 2026 | Non-commercial [V] | The primary copy. Use this, not the mirrors |
| `istat-ai/cb-speeches` | BIS speeches with a cleaner institution field; 192 MB Parquet; gated [V] ([HF](https://huggingface.co/datasets/istat-ai/cb-speeches)) | 1996 to 2024-09 | MIT on the card [V]; the BIS terms still apply to the text [E] | Ready format |
| `samchain/BIS_Speeches_97_23` | About 12,000 speeches as 909,877 sentence pairs [V] ([HF](https://huggingface.co/datasets/samchain/BIS_Speeches_97_23)) | 1997 to 2023 | Apache-2.0 on the card [V] | Poor fit: sentence pairs, no dates in the fields |
| `gtfintechlab/WCB_380k_sentences` | 380,200 sentences from 25 central banks (Fed, ECB, BoE, BoJ, RBA, BoC, SNB, PBoC and others); 25,000 labelled [V] ([GitHub](https://github.com/gtfintechlab/WorldCentralBanks)) | 1996 to 2024 | CC BY-NC-SA 4.0 [V] | Best ready set for minutes of many countries; sentence level |
| ECB speeches CSV | Full text with dates [V] ([ECB](https://www.ecb.europa.eu/press/key/html/downloads.en.html)) | To 2026-12 | ECB free use [V] | Ready |
| `TheFinAI/beige_book` | Beige Book and Redbook text with dates, from 1970 [S] ([HF](https://huggingface.co/datasets/TheFinAI/beige_book/viewer/default/train)) | 1970 to not verified | Not read | Ready, check the card |
| `JasonShi80/fomc-statements-minutes` | FOMC statements and minutes from 2000 [S] ([HF](https://huggingface.co/datasets/JasonShi80/fomc-statements-minutes)) | 2000 to not verified | Not read | Ready; 1993 to 1999 must come from the Fed |
| Gold news headlines (Sinha and Khandait) | 11,412 labelled gold headlines [S] ([arXiv](https://arxiv.org/abs/2009.04202)) | 2000 to 2019 or 2021 (sources disagree) | Not read | Headlines only; more useful for ticket #208 |
| WASDE or USDA text corpus | None found [V: one search] | - | - | Build it from ESMIS PDFs |

## 7. Rank by signal-to-noise

Scores are estimates of this research. "Driver" = the text gives the cause of a move. "State" = the text lets a reader mark a theme as escalates / continues / eases / resolved. "Stop signs" = fade, no new facts, disagreement, saturation, resolution.

| Rank | Source | Driver | State | Stop signs it can show | Main limit |
|---|---|---|---|---|---|
| 1 | FOMC minutes + ECB accounts + BoJ, RBA, BoE minutes | High | High | Disagreement (votes, "some participants"), resolution | 8 each year |
| 2 | USDA ERS outlooks + FAS circulars + WASDE PDF narrative | High | High | No new facts (unchanged forecasts), resolution (harvest done) | Monthly |
| 3 | EIA STEO, TWIP (to 2023), Natural Gas Weekly (to 2026-01) | High | High | Resolution, no new facts | Two series stopped |
| 4 | Free bank daily notes (ING THINK, Scotiabank, Saxo) | High | High | Saturation ("priced in", positioning), disagreement, fade | Start about 2017; terms need a check |
| 5 | Trade press (Kitco, Mining.com, farm press, Hellenic Shipping News) | High | Medium | Fade (report counts), saturation | Rights; several forbid automated access |
| 6 | OPEC MOMR | High | Medium | No new facts | Monthly; site blocks automated fetch; permission needed |
| 7 | IGC Grain Market Report (paid), ICO Coffee Market Report | High | Medium | No new facts | Monthly; IGC cost |
| 8 | BIS speeches (all central banks) | Low | High | Disagreement, fade (count of speeches on a theme) | Non-commercial terms |
| 9 | World Bank CMO, BIS Quarterly Review, IMF WEO commodity feature | High | Medium | Resolution | 2 to 4 each year |
| 10 | Beige Book, Crop Progress, AMS, ICSG | Low | Low to medium | - | Little cause text |
| - | IEA Oil Market Report | High | High | - | **Terms forbid the use without consent** |

Saturation ("crowded", "priced in") appears almost only in ranks 4 and 5. Official text does not use that language [E].

## 8. Best two sources for each sector

| Sector (markets) | Best | Second | Daily or weekly filler |
|---|---|---|---|
| Grains and oilseeds (wheat, corn, soy, rice) | USDA ERS outlooks + FAS *Grain* and *Oilseeds* circulars | IGC Grain Market Report (paid; free summaries from 2019) | farmdoc daily (2011+); farm press if licensed |
| Softs (cotton, sugar, coffee, cocoa) | USDA ERS *Cotton and Wool* and *Sugar and Sweeteners* outlooks | ICO Coffee Market Report | World Bank CMO; cocoa has no good official source found |
| Livestock (cattle, hogs) | USDA ERS *Livestock, Dairy, and Poultry Outlook* (1995+) | Daily Livestock Report (login; terms not verified) | AMS Market News (thin text) |
| Energy (crude, products, natural gas) | EIA: STEO (1997+), TWIP (2002 to 2025), Natural Gas Weekly (1996 to 2026-01) | OPEC MOMR (2001+) | EIA Today in Energy (2011+) |
| Base metals (copper, aluminium, zinc, nickel) | World Bank CMO (1994+, low frequency) | Mining.com or paid Argus / Fastmarkets (not verified) | ING THINK commodities notes |
| Precious metals (gold, silver, platinum) | Kitco News (daily; terms not verified) | World Gold Council reports (consent needed) | Saxo commodity notes |
| Government bonds and short rates | Central bank minutes: FOMC (1993+), BoJ (1998+), RBA (2006+), ECB (2015+), BoE | BIS speeches (1996+; non-commercial) or the 25-bank `WCB_380k_sentences` set | ING THINK rates notes |
| FX (19 pairs) | FOMC minutes staff review + minutes of the other central banks | ING THINK and Scotiabank FX notes (daily, from about 2017) | NY Fed quarterly FX report (1999+) |

## 9. Ranked short list (what to collect first)

1. **Federal Reserve: FOMC minutes (1993+) and Beige Book (1996+).** Public domain, exact dates, direct cause text for rates and the dollar.
2. **USDA through the ESMIS API: ERS outlooks, FAS circulars, WASDE PDFs (1995+ / 1973+).** One access route for grains, oilseeds, cotton, sugar and livestock.
3. **EIA: STEO, TWIP, Natural Gas Weekly Update, Today in Energy.** Public domain. Note the two series that stopped.
4. **Central bank minutes of other countries (BoJ, RBA, ECB, BoE) and the ECB speeches CSV.** Free, dated. Read each bank's terms.
5. **BIS speeches bulk file.** Largest ready corpus (21,778 texts). Ask the BIS for permission, because the terms say non-commercial.
6. **ING THINK, Scotiabank and Saxo notes.** The only free daily text for FX, rates and metals. Ask for permission for automated collection.
7. **OPEC MOMR and World Bank CMO.** Monthly oil view and the only official metals text.
8. **IGC Grain Market Report (£900 each year) and ICO coffee reports.** Buy the IGC report only if grains text from USDA is too slow.
9. **Trade press for metals and farm markets (Kitco, Mining.com, DTN, Farm Progress).** Highest frequency, but each needs a licence request.

**Consequence for the test.** For grains, softs, livestock and most rates markets, the official text gives 8 to 12 dated observations each year. That is enough to label the driver theme of a trend. It is probably too slow to give an alarm inside 21 trading days [E]. The daily flow for these sectors must come from the wire reports of ticket #204 or from licensed trade press.

## Not verified

- USDA public-domain statement (the USDA policy page refused the fetch). US government works are public domain by law; this is an estimate here.
- OPEC MOMR: archive start, volume, terms and sample text (opec.org returned HTTP 403 and 402).
- The start year of ING THINK, Kitco, Mining.com, Saxo and Scotiabank archives, and whether old notes stay online.
- Terms for automated collection at Kitco, Mining.com, Saxo, Scotiabank, DTN, Farm Progress, AgWeb, Hellenic Shipping News, the BoJ, the BoE and the Bank of Canada.
- No sample was read from the ERS outlooks, FAS circulars, OPEC MOMR, ICO report or the NY Fed FX report. Their "driver" scores are estimates.
- GAIN report counts and API; AMS Market News API; LME and CME commentary; Argus and Platts free text; ISO sugar; Silver Institute; SNB; Commerzbank, Rabobank, Danske, Nordea and SEB research.
- The first year of the ICO, ICAC, WGC and BIS Quarterly Review archives.
- All volumes marked [E], and all scores in section 7.
- Prices and terms of paid trade sources (Argus, Platts, Fastmarkets, DTN). They need a sales contact.
