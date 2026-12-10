# Wire market reports that state the cause of each move

Ticket: [#204](https://github.com/neoyipeng2018/nlp-wayfinder/issues/204). Map: [#193](https://github.com/neoyipeng2018/nlp-wayfinder/issues/193). Earlier, narrower answer: [#194](https://github.com/neoyipeng2018/nlp-wayfinder/issues/194) ([file](https://github.com/neoyipeng2018/nlp-wayfinder/blob/research/macro-news-archive/research/macro-news-archive.md)). Date of research: 2026-12-10.

**Scope.** #194 examined free sources only. This file examines the sources that #194 refused: paid archives, academic licences, and sources with no-redistribution terms. It does not repeat the #194 findings on the Guardian, CC-NEWS, GDELT, and the central-bank texts. No pirated copy and no method that goes around a paywall or a login is proposed.

**Marks.** Each claim has one of these marks:

- **[V]** verified today from a primary page (vendor page, licence page, dataset card, official document), or from a test that this research ran.
- **[S]** from a secondary source only (trade press, a library guide, a search result summary). Not verified on the primary page.
- **[E]** an estimate or an inference of this research.

## Answer

1. **Only one product covers 2000 to 2026 with wire market reports for all four sectors: the LSEG Machine Readable News archive (Reuters news from 1996).** It has no public price. The user must get a quotation and a written clause for private machine-learning use.
2. **The second product is the Dow Jones Newswires archive (Factiva Analytics "Snapshots", also sold on AWS Data Exchange).** The only price found is USD 15,000 for each year for a five-year archive, from a 2019 trade-press report **[S]**.
3. **Two free sources let the user measure the cause rate before the user pays:**
   - The NIST Reuters corpora (RCV1 and TRC2): the full Reuters wire for 1996-08 to 1997-08 and 2008-01 to 2009-02, free, on a signed research agreement. A company can sign.
   - The Wayback Machine copies of the Reuters daily index pages, 2007 to 2014. A test in this research found 47 to 118 market report headlines for each sampled day. About 59% of those headlines state a cause in the headline alone.
4. **Library products do not fit.** A Factiva library subscription forbids text mining. ProQuest TDM Studio forbids commercial use and forbids the export of a trained language model.
5. **Low-cost news APIs do not give wire market reports before 2014.** They are useful only as a supplement for the test period.
6. **Grains and metals:** the public Reuters website carried few grains reports. Daily grains and metals reports are in the full wire archives only (LSEG, Dow Jones, the NIST corpora) **[E]**.

**Recommended route:** do the free check (item 3) first. Then get quotations from LSEG and Dow Jones for a small slice: market reports only, not the full archive. See "Recommended route" and "Cheap first check".

## What this research measured (Wayback Machine test)

This is new evidence. #194 had no sample.

**Method [V].** The Wayback Machine CDX index was queried for `reuters.com/resources/archive/us/*`. These are the Reuters website pages that list each article of one day. Eight days were then downloaded from the Wayback Machine (2007-09-12, 2008-10-15, 2009-06-04, 2010-06-15, 2011-08-09, 2012-05-23, 2013-03-12, 2014-07-08). Headlines with a Reuters market report tag at the start (for example `GLOBAL MARKETS-`, `US STOCKS-`, `TREASURIES-`, `FOREX-`, `PRECIOUS-`) were counted. A headline was counted as "states a cause" if the text after the tag has a cause word (`on`, `as`, `after`, `amid`, `ahead of`, `fears`, `hopes`, and equivalent words). The rule is simple and is not exact.

**Results [V].**

| Measure | Result |
|---|---|
| Daily index pages in the Wayback Machine (unique URLs, HTTP 200) | 3,157 in total. By year: 2007: 369, 2008: 372, 2009: 368, 2010: 368, 2011: 380, 2012: 379, 2013: 377, 2014: 307, 2015: 150, 2016: 48, 2017: 36 |
| Article links on one index page | 1,364 to 5,095 |
| Market report headlines on one sampled day | 47 to 118 (557 in 8 days). This includes updates of the same report |
| Headlines that state a cause, all tags | 327 of 557 = 59% |
| Report bodies that the Wayback Machine holds | 10 of 40 sampled URLs = 25% (availability API; possibly low because of URL variants) |
| 2015 and later: URLs of the form `reuters.com/article/global-markets-id...` | 13,615 unique URLs. First capture by year: 2015: 99, 2016: 1,506, 2017: 1,204, 2018: 2,568, 2019: 2,118, 2020: 4,239, 2021: 1,556, 2022: 153, 2023: 44, 2025: 128. The count includes other language editions and duplicate URLs with tracking parameters |
| 2015 and later: `reuters.com/article/us-global-markets-id...` | 6,691 unique URLs. First capture by year: 2015: 50, 2016: 766, 2017: 692, 2018: 384, 2019: 542, 2020: 1,329, 2021: 891, 2022: 1,993, 2023: 21, 2025: 23 |
| 2015 and later: `reuters.com/article/usa-stocks-id...` | 14,693 unique URLs. First capture by year: 2015: 185, 2016: 1,928, 2017: 1,459, 2018: 4,140, 2019: 2,268, 2020: 2,040, 2021: 2,370, 2022: 273, 2023: 28, 2025: 2 |

**Cause rate in the headline, by tag [V] (8 days; small sample).**

| Sector | Tag | Headlines | With a cause word | Share |
|---|---|---|---|---|
| Equity | `US STOCKS` | 89 | 68 | 76% |
| Equity, all sectors | `GLOBAL MARKETS` | 47 | 37 | 79% |
| Bond | `TREASURIES` | 54 | 40 | 74% |
| Bond | `EURO GOVT` | 23 | 11 | 48% |
| FX | `FOREX` | 71 | 47 | 66% |
| Energy | `NYMEX` | 18 | 15 | 83% |
| Metals | `PRECIOUS` | 14 | 11 | 79% |
| Metals | `METALS` | 10 | 7 | 70% |
| Grains | `CBOT` | 2 | 1 | - |
| Softs | `SUGAR`, `COTTON` | 2 | 1 | - |

**Report bodies [V].** Four report bodies were read (2013-03-12 and 2013-03-13: FX, Latin America stocks, US stocks, Treasuries). Each one states the cause in the first sentence. Example, Treasuries: prices rose "as a recent spike in yields lured investors". The sample is too small for a rate.

**What the test shows [E].**

- A Reuters market report headline is itself a driver statement in most cases. The headline alone can feed the driver job of the reader.
- A report appears each day for each market. Thus the series can show fade, no new facts, and resolution: the cause in the headline changes or stays the same from day to day.
- The public website did not carry the daily grains and softs reports in a useful quantity (4 headlines in 8 days). The full wire has them (`GRAINS-`, `SOFTS-` reports), but this research did not count them.
- The Wayback Machine holds few Reuters report pages after 2022. The Reuters website changed its URL form in that period; this research did not count the new form.
- The test did not complete for the URL forms of bonds, FX, oil, metals and grains after 2015. One count script reached its time limit. Only the `global-markets`, `us-global-markets` and `usa-stocks` counts are complete.

## Candidates

### 1. LSEG Machine Readable News archive (Reuters)

| Item | Finding |
|---|---|
| Dates | "historical news dating back to 1996"; "30 years of long point-in-time streamed news data" **[V]** [LSEG MRN page](https://www.lseg.com/en/data-analytics/financial-news-service/machine-readable-news). Reuters news from 1996, third-party news from 2003 **[S]** (LSEG brochure, read through a search summary only: [brochure PDF](https://www.lseg.com/content/dam/data-analytics/en_us/documents/brochures/lseg-human-generated-machine-readable-brochure_v4.pdf)) |
| Volume | "more than 10 million news stories" each year in the full feed **[V]** (same page). Market reports only: about 15,000 to 40,000 items each year **[E]**, from the 47 to 118 items for each day in the test above; the full wire has more than the website |
| Format | JSON; "streaming, request-response as well as bulk files" **[V]** (same page). Delivery by the Real-Time Platform or SFTP **[V]** [LSEG news catalogue](https://www.lseg.com/en/data-catalogue/news). A university copy has headline, story body, and time fields in a PostgreSQL database, "dated from 1996 to now" **[V]** [Stevens Hanlon Lab](https://fsc.stevens.edu/lseg-machine-readable-news/) |
| Access route | A contract with LSEG. Some universities hold a copy for their students (Stevens, above). The desktop API is not a route: a university user reports only 15 months of news history through the Eikon Data API **[S]** [LSEG developer forum](https://community.developers.lseg.com/discussion/133525/clarification-on-academic-licence-permissions-for-accessing-news-text-and-earnings-call-transcripts) |
| Price | **Not public.** No figure found on a primary or secondary page |
| Terms for private machine learning | Not on the public pages. LSEG lists "LLM-based financial analysis" and algorithmic trading as use cases of the product **[V]** [LSEG news catalogue](https://www.lseg.com/en/data-catalogue/news). The right to train a private model, and the deletion rule, must be in the contract |
| Sectors | Equity, bond, FX, energy, metals, grains and softs: Reuters writes a tagged report for each **[E]** (the tags are verified in the Wayback test for all sectors except grains and softs) |
| Cause rate | Highest of all candidates **[E]**. Headline alone: 59% in the test. Lead paragraph: 4 of 4 in the sample |

### 2. Dow Jones Newswires archive (Factiva Analytics Snapshots; AWS Data Exchange)

| Item | Finding |
|---|---|
| Dates | The Newswires archive goes back "over 30 years" **[S]** (trade press, [Jinfo](https://www.jinfo.com/go/blog/73759), [Finextra](https://www.finextra.com/pressarticle/11188/dow-jones-news-archives-for-algorithmic-trading-offers-20-years-of-market-info)). True start date not verified |
| Volume | Not found |
| Format | Snapshots: a bulk extraction of the Factiva archive by query and date range **[S]** ([Python client documentation](https://factiva-analytics-python.readthedocs.io/en/dev/factiva.analytics/snapshotextraction.html)). The tool could not open `dowjones.com` and `developer.dowjones.com` |
| Access route | A contract with Dow Jones, for each project. "Researchers must obtain written permission from Dow Jones"; "A separate license will be needed and there may be a fee" **[V]** [Northeastern library guide](https://subjectguides.lib.neu.edu/textdatamining/vendorpolicies) |
| Price | USD 15,000 for each year for a five-year English Newswires archive on AWS Data Exchange, with a free one-week sample **[S]** (2019 report, [MediaPost](https://www.mediapost.com/publications/article/353323/dow-jones-to-make-content-data-available-on-aws-d.html); the page did not open, the figure is from a search summary). Current price not verified |
| Terms for private machine learning | Dow Jones sells the archive for machine learning, and the licence gives storage rights during the contract **[S]** (search summary of the Dow Jones developer platform). Dow Jones also sells licences for generative AI use through Factiva **[S]** [journalism.co.uk](https://www.journalism.co.uk/dow-jones-factiva-surpasses-8-000-licensed-sources-for-genai-applications/) |
| Sectors | "equities, fixed income, foreign exchange and commodities and energy markets" **[S]** (MediaPost). Grains and metals are in the Dow Jones commodities service **[E]** |
| Cause rate | High **[E]**. Not sampled |

Factiva also carries Reuters, AP and AFP text. Thus one Dow Jones contract can possibly give more than one wire. Not verified.

### 3. NIST Reuters corpora: RCV1 and TRC2 (free; the check before a purchase)

| Item | Finding |
|---|---|
| Dates | RCV1: 1996-08-20 to 1997-08-19. TRC2: 2008-01-01 to 2009-02-28 **[V]** [NIST Reuters corpora](https://trec.nist.gov/data/reuters/reuters.html) |
| Volume | RCV1: about 810,000 stories. TRC2: 1,800,370 stories **[V]** (same page) |
| Format | Web download after approval; allow seven business days **[V]** (same page). RCV1 has topic codes for equity, bond, money and FX, and commodity markets **[E]** (from the corpus paper; the counts were not read today) |
| Access route | An organization signs an agreement and sends it to NIST. Each researcher signs an individual agreement **[V]** (same page). The organization can be a "Corporation/Partnership/Legal Entity" **[V]** [organization agreement](https://trec.nist.gov/data/reuters/org_appl_reuters_v4.html) |
| Price | No cost is stated **[V]** |
| Terms | Use only "for research and development of" language-processing, retrieval or document-understanding systems. No distribution. On termination: "delete all copies" **[V]** (organization agreement). The agreement has no clause that names trading use; the user must judge if a private reader model is "research and development" |
| Sectors | The full wire: all four sectors, with grains and metals **[E]** |
| Cause rate | The same report types as candidate 1 **[E]** |

Limit: two short periods. It cannot be the base of the 2000 to 2026 test. Its use is to count cause statements for each sector on the true wire, and to make the first labels. TRC2 includes the 2008 crisis.

### 4. Wayback Machine copies of reuters.com (free; index and headlines)

| Item | Finding |
|---|---|
| Dates | Daily index pages: 2007 to 2014 almost complete, 2015 to 2017 partial **[V]** (test above). Article pages: 2015 to 2021 good for `global-markets`, thin after 2021 **[V]** (test above) |
| Volume | About 47 to 118 market report headlines each day, 2007 to 2014 **[V]**. About 25% of the report bodies are held **[V]** (small sample) |
| Format | HTML. The CDX index gives the URL list. [CDX server documentation](https://github.com/internetarchive/wayback/tree/master/wayback-cdx-server) |
| Access route | Public. No login and no paywall is involved for these captures |
| Price | Free |
| Terms | **Not verified.** The Internet Archive terms page did not load in the tool ([terms](https://archive.org/about/terms.php)). The text stays the copyright of Reuters. The user carries that risk |
| Sectors | Equity, bond, FX, oil, precious and base metals: good. Grains and softs: almost absent **[V]** |
| Cause rate | 59% of headlines **[V]**; lead paragraphs 4 of 4 **[V]** (small sample) |

Limit: no data before 2007 on these pages. A gap after 2021.

### 5. LDC English Gigaword Fifth Edition (AP and AFP wire, to 2010)

| Item | Finding |
|---|---|
| Dates | Copyright years 1994 to 2010 for AFP, AP and NYT **[V]** [LDC2011T07](https://catalog.ldc.upenn.edu/LDC2011T07). **Gaps that matter:** AP English "was not delivered from August 1999 to August 2001" (parts recovered); AFP has about 54 months missing, May 1997 to December 2001 **[V]** [corpus README](https://catalog.ldc.upenn.edu/docs/LDC2011T07/0readme.txt) |
| Volume | 9,876,086 documents: AP 3,107,777; AFP 2,479,624; NYT 1,962,178; Xinhua 1,744,025 **[V]** (catalogue page). About 26 GB **[V]** |
| Format | SGML-type text; each document has an ID with the date, a headline, a dateline and paragraphs **[V]** (README) |
| Access route | LDC licence for an organization; "LDC User Agreement for Non-Members" **[V]** (catalogue page) |
| Price | Shown only after login **[V]**. USD 2,000 for non-members in 2011 **[S]** (LDC blog, search summary) |
| Terms | Most LDC corpora have "research-only licenses" **[V]** [LDC, obtaining data](https://www.ldc.upenn.edu/language-resources/data/obtaining). A private trading use possibly needs a different licence; ask LDC |
| Sectors | AP and AFP wrote daily stock, bond, dollar, oil and commodity reports **[E]**. Not sampled |
| Cause rate | Moderate to high **[E]**. AP reports are for a general reader and are less dense than Reuters reports |

Limit: stops in 2010, and 2000 to 2001 is weak for AP and AFP. This corrects #194, which gave Gigaword as the text for 2000 to 2010.

### 6. Library and academic products

| Product | Finding | Fit |
|---|---|---|
| Factiva (library subscription) | "Data mining may not be done from the licensed site" **[V]** [Northeastern guide](https://subjectguides.lib.neu.edu/textdatamining/vendorpolicies). One library: the subscription is "for reading and research purposes only", with no API **[V]** [NTU library FAQ](https://libfaq.ntu.edu.sg/faq/279351) | No. Use candidate 2 |
| ProQuest TDM Studio | Terms of 2026-07-06: no "commercial use of TDM Studio"; "Large Language Models trained on publisher content within TDM Studio may not be exported"; derived data can be exported "solely for teaching, learning, research and analysis" **[V]** [supplemental terms](https://about.proquest.com/en/about/Supplemental-Terms-of-Use-TDM-Studio). Sold to institutions; price by quotation; a 30-day trial exists **[V]** [product page](https://about.proquest.com/en/products-services/TDM-Studio). Which wire titles are included: not verified | No for the reader model. A scholar with access could export only scores |
| LexisNexis Nexis Data+ | "decades-deep news archive", "more than 100,000" sources, API; price by quotation; no wire service is named and no training right is stated **[V]** [Nexis Data+ news page](https://www.lexisnexis.com/en-int/products/nexis-data/data-sets/news-media). Bulk delivery for universities **[V]** [academic page](https://www.lexisnexis.com/en-gb/products/data/solutions/academic-government-research) | Possible third quotation (AP and AFP text). Wire content not verified |
| TREC Washington Post corpus | 2012-01 to 2020-12, 728,626 documents, NIST agreement **[V]** [NIST](https://trec.nist.gov/data/wapost/) | Weak. A newspaper, not wire market reports |

### 7. News APIs with a low price

| API | Dates | Text | Price | Terms | Fit |
|---|---|---|---|---|---|
| Tiingo News | "Data going back from 1995"; "70+ million articles" **[V]** [product page](https://www.tiingo.com/products/news-api). Old articles are backfilled: a large gap between crawl date and publication date shows this **[V]** [documentation](https://www.tiingo.com/documentation/news) | Title and description; no full text field **[V]** | USD 30 or 50 each month gives a three-month window only. Full history and bulk files are for institutional clients, by quotation, with a one-year commitment **[V]** | "Internal Use Only" **[V]** | Weak. Web sources, not wire reports; tagged for equity, FX and crypto |
| EODHD Financial News | Start date not stated; "Full history" on paid plans **[V]** [product page](https://eodhd.com/financial-apis/financial-news-api) | "Full article body" **[V]** | From USD 19.99 each month **[V]** | Personal and commercial plans are separate **[V]** | Weak to moderate. Sorted by ticker; sources are finance portals |
| Event Registry (NewsAPI.ai) | From 2014 **[V]** [plans](https://newsapi.ai/plans) | Full text **[V]** | USD 90 each month for 5,000 tokens; an article search costs 5 tokens for each searched year **[V]** | Not on the plans page; not verified | Moderate for 2014 to 2026. Which wire sites it holds: not verified |
| Trading Economics | Date range parameters `d1`, `d2`; fields `title`, `description`, `date`, `category`, `symbol`; news types "markets" and "economy" **[V]** [docs](https://docs.tradingeconomics.com/news/by-parameter). Earliest date not stated | A short commentary of about 400 characters for each market move **[V]** (one example read) | Not verified (the pricing page did not load) | Not verified | **Good for grains and metals [E]:** one short text for each commodity move, with a symbol. Not a wire. Check the start date |
| RTTNews | Archive depth not stated **[V]** [licensing page](https://www.rttnews.com/contentlicensing.aspx) | Market commentary for US, Europe, Asia, "commodities, bonds, and currencies" **[V]** | From USD 250 each month **[V]** | Content licence; terms not read | Moderate. Ask for the archive depth |
| Benzinga | Not verified | Not verified | Not verified | Not verified | Company news in the main; not examined further |

### 8. Other sources that the obvious search misses

- **Reuters archive sample on AWS Marketplace.** A free 30-day Reuters archive sample (September 2019) is listed **[S]** ([AWS listing](https://aws.amazon.com/marketplace/pp/prodview-qwmkdffmmjesa); the page gave no content to the tool). It is a second way to inspect the LSEG format at no cost.
- **Wire agencies sell archive licences for AI.** Reuters and AP have such contracts; no price is public **[S]** ([Press Gazette](https://pressgazette.co.uk/publishers/wires_and_agencies/thomson-reuters-boss-says-ai-licensing-deals-only-involve-archive-text/), [PBS](https://www.pbs.org/newshour/economy/chatgpt-creator-openai-signs-deal-with-ap-to-license-news-stories)). These contracts are for large companies.
- **USDA monthly outlook reports (grains).** The Wheat Outlook is monthly, free, with an archive filter back to 1936 **[V]** [USDA ESMIS](https://esmis.nal.usda.gov/concern/publications/cz30ps64c). Equivalent reports exist for feed grains and oil crops **[E]**. They are public domain, state causes of price moves, and fill part of the grains gap at a monthly frequency.
- **University copies of the LSEG archive.** A collaboration with a university that holds the archive is a legal route only if its licence permits the use; the Stevens page states no licence condition for its students **[V]** [Stevens Hanlon Lab](https://fsc.stevens.edu/lseg-machine-readable-news/). Do not use such a copy for the trading book without the permission of LSEG.

## Ranked short list

Rank is by cause statements for each sector and for each unit of cost, for the two reader jobs.

| Rank | Source | Period | Sectors with daily cause statements | Cost | Main risk |
|---|---|---|---|---|---|
| 1 | LSEG Machine Readable News archive, market reports only | 1996 to 2026 | All four, with grains and metals | Quotation | Price; the training clause |
| 2 | Dow Jones Newswires archive (Snapshots or AWS) | 30 years or more **[S]** | All four | USD 15,000 each year for 5 years of archive **[S]**, 2019 | Price for 26 years; start date |
| 3 | NIST RCV1 and TRC2 | 1996-97, 2008-09 | All four | Free | Two short periods; research-only words |
| 4 | Wayback Machine, Reuters index pages and reports | 2007 to 2021 | Equity, bond, FX, oil, metals; not grains | Free | Copyright risk; 25% of bodies; gap after 2021 |
| 5 | Trading Economics news API | Not verified | Commodities with grains and metals, plus indexes, FX, bonds | Not verified | Start date; not a wire |
| 6 | LDC Gigaword 5 (AP, AFP) | 1994 to 2010, weak 1999 to 2001 | Equity, bond, FX, oil | About USD 2,000 **[S]** | Stops in 2010; research-only |
| 7 | Event Registry | 2014 to 2026 | Not verified | USD 90 each month and up | Sources not verified |

Signal-to-noise for the signs that a theme stops **[E]**:

- **Fade and no new facts:** best in ranks 1 to 4. One report for each market for each day gives a fixed denominator. A count of web articles (rank 7, CC-NEWS, GDELT) changes with the size of the crawl.
- **Resolution and state (escalates, continues, eases):** best in ranks 1 and 2. The lead paragraph names the cause and its direction each day.
- **Saturation ("priced in", "crowded") and disagreement:** these are in the body of a report and in analyst quotes, not in the headline. Thus they need full text (ranks 1, 2, 3).

## Recommended route

1. **Do the cheap first check (below).** Cost: zero. Time: about two weeks, most of it for the NIST reply.
2. **Ask LSEG and Dow Jones for a quotation for a slice, not the full archive.** Ask for: market reports only (by topic code or headline tag), 2000 to 2026, bulk files, one user. The slice is about 0.2% to 0.4% of the full feed **[E]**. Ask each vendor to put three clauses in writing: private training of a model is permitted; no redistribution; the user deletes the text after training and can keep the model and the scores.
3. **Select LSEG if the two prices are near.** Reasons: one publisher and one format from 1996 to 2026 across the train and test periods; the same text as the free NIST corpora and the Wayback sample, so the first labels move across directly; and a tagged report for each sector, with grains.
4. **If the two prices are too high:** use the Wayback Machine headlines (2007 to 2021) for the driver job on equity, bond, FX, oil and metals, add the Trading Economics text for grains and metals if its start date is early, and add the public-domain texts of #194. This route has no wire text for 2000 to 2006 and is weak after 2021.

## Cheap first check

1. Send the NIST organization agreement for RCV1 and TRC2 ([forms](https://trec.nist.gov/data/reuters/reuters.html)). Read the permitted-use words first.
2. While the reply is pending, download the 3,157 Reuters daily index pages from the Wayback Machine (a small download). Extract the tagged market report headlines. This gives a dated driver series for 2007 to 2014 at once.
3. In TRC2 (2008-01 to 2009-02), count for each sector: the reports for each day, and the share of lead paragraphs that state a cause. Do this for grains, softs and metals in particular.
4. Label 200 leads with the teacher model for the two reader jobs. Measure agreement with a human.
5. Go to the quotations only if the cause rate is 50% or more in each sector and the labels agree.

## Not verified

- **LSEG:** the price, the minimum contract, the training clause, and the deletion clause. The brochure PDF was not readable; the "Reuters from 1996, third-party from 2003" statement comes from a search summary.
- **Dow Jones:** the tool could not open `dowjones.com`, `developer.dowjones.com`, the MediaPost page, or the AWS listing. The archive start date, the current price, and the terms are from secondary sources.
- **AWS Marketplace listings** for the Reuters sample and the Dow Jones archive: the pages gave no product content to the tool.
- **LDC fee** for Gigaword (shown only after login), and if LDC permits a private trading use.
- **Internet Archive terms of use:** the page did not load.
- **Wayback counts** for the bond, FX, oil, metals and grains URL forms after 2015: not complete. One count script was stopped at its time limit. The 25% body capture rate is from 40 URLs.
- **The cause rate in report bodies:** only 4 bodies were read. The 59% rate is for headlines and comes from a simple word rule on 557 headlines.
- **The count of grains and softs reports in the full wire.** The claim that the wire has them each day is from general knowledge.
- **RCV1 topic code counts** (the paper PDF was not readable).
- **Trading Economics:** start date, price, terms. **Benzinga:** all items. **Event Registry:** terms and wire sources. **RTTNews:** archive depth.
- **ProQuest TDM Studio and Nexis Data+:** which wire titles they hold, and their prices.
- **Bloomberg, MarketWatch and AFP archives** were not examined as separate products. MarketWatch is a Dow Jones title and is probably in candidate 2 **[E]**.
