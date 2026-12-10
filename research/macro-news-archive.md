# A dated macro news archive for the trend-exit test

Ticket: [#194](https://github.com/neoyipeng2018/nlp-wayfinder/issues/194). Map: [#193](https://github.com/neoyipeng2018/nlp-wayfinder/issues/193). Date of research: 2026-12-10.

**Scope.** The ticket asked for ten or more years. The coordinator changed the scope during the work: the test needs news from **2000 to 2026** (train 2000 to 2014, test 2015 to 2026, with 2021 to 2026 and the months after mid-2025 reported separately). The markets are futures in four sectors: equity, bond, FX and commodities. This file answers the changed scope.

## Answer

- **Only one free source with full text can cover 2000 to 2026 alone: the Guardian Open Platform (Content API).** Its archive starts in 1999 (secondary sources). It gives full article text and a publication time for each article. A free key is for non-commercial use.
- **This is the primary source, with a condition.** This research could not open the Guardian terms pages. The user must read the terms before use (see "Not verified"). A private trading book is possibly not "non-commercial".
- **If the Guardian is not usable, no single free source covers 2000 to 2026.** The best combination is in the section "Fallback combination". It has a known weak period: 2011 to 2016 has headlines and abstracts only, not full text.
- **Add in each case: Federal Reserve and EIA texts.** They are public domain, have exact dates, and reach before 2005. They help most for the bond and commodity sectors. Their frequency is too low to be the only source.
- **No free source gives the wire market reports (Reuters, Bloomberg, Dow Jones) for 2000 to 2026 with clear rights.** Those archives are paid products.

## How far back each source reaches

| Source | Reaches before 2015? | Reaches before 2005? | Covers 2000 to 2026 alone? |
|---|---|---|---|
| Guardian Open Platform | Yes | Yes, from 1999 (not verified on the Guardian pages) | **Yes, if the 1999 start and the terms are confirmed** |
| NYT Archive API | Yes | Yes, from 1851 (secondary sources) | Dates yes, but headline and abstract only, no full text |
| CC-NEWS | No. Starts 2016-09 | No | No |
| GDELT GKG | Only from 2013-04-01 (GKG 1.0); 2015-02-19 (GKG 2.x) | No | No |
| Federal Reserve texts | Yes | Yes (FOMC materials from 1936) | Yes, but 8 times each year |
| EIA This Week in Petroleum | Yes | Yes, from 2002 | No. 2002 to 2025, oil only |
| BIS central bankers' speeches | Yes | Start year not verified | Not verified; not market reports |
| HF `financial-news-multisource` | Yes | Yes for some subsets (NYT headlines from 1990, NYT articles from 2000) | Nominal 1990 to 2025, but the market-news subsets are short and the dates are weak |
| FNSPID | Yes | Yes, from 1999 | 1999 to 2023; company news, not macro |
| Reuters RCV1 and TRC2 | Two short periods: 1996-08 to 1997-08, and 2008-01 to 2009-02 | Only 1996 to 1997 | No |
| LDC English Gigaword 5 | Yes, to 2010-12 | Yes (start year not verified) | No. Stops in 2010 |
| Paid wire archives | Yes | Yes | Yes, but not low cost; not examined |

## Full comparison

| Source | Volume | Access | Terms for private research | Timestamp | Reports that give the cause of a move |
|---|---|---|---|---|---|
| Guardian Open Platform | Not verified | REST API with a free developer key. 500 calls for each day (verified from a staff reply, June 2026) | Developer key is for non-commercial use. Storage limits and machine-learning limits: **not verified** | Publication time for each article (field name not verified) | Probable: the business section has daily market reports. **Not verified by a sample** |
| CC-NEWS | 47.1 TiB compressed, 2016 to 2025 | WARC files, S3 or HTTPS, no key | Limited licence for research; the user carries the copyright risk of the pages | File and record time is crawl time. Publication time must come from the page HTML | Yes, if the publisher is in the crawl. Which wire sites are in the crawl: **not verified** |
| GDELT GKG 2.x | Not verified (one file each 15 minutes) | Raw files, Google BigQuery | "Unlimited and unrestricted use"; cite GDELT | 15-minute batch time, near publication. A precise publication time for about 33% of articles from 2016-04-21 | No text. Titles only from September 2019 |
| GDELT GKG 1.0 | Daily files | Raw files | Same | Day | No text, no titles |
| Federal Reserve texts | Small | Website | Public domain; cite the Board | Exact release date | Partly. The texts describe conditions and market developments |
| EIA This Week in Petroleum | About 50 each year | Website archive | Public domain; give the source | Release date (weekly) | Yes, for oil and fuel prices only |
| BIS central bankers' speeches | 21,778 speeches | Website, with a download section | Non-commercial use permitted | Speech date | No. Policy views, not market reports |
| HF `financial-news-multisource` | 57.1 million rows, 24 subsets, 21.4 GB | Hugging Face, gated | Non-commercial research; each source keeps its terms | Mixed. Many rows are day-level, set to midnight UTC. The card shows samples with wrong dates | Partly. Bloomberg text 2006 to 2013; a "market recaps" subset 2008 to 2024 |
| FNSPID | 15.7 million records, 29.6 GB | Hugging Face | CC BY-NC 4.0 | Date for each record; precision not verified | Few. It is company news for stock symbols |
| Reuters RCV1, TRC2 | 810,000; 1.8 million stories | Signed agreement with NIST | Research agreement for an organization | Story date | Yes, but the periods are short |
| LDC English Gigaword 5 | 9.9 million documents | LDC licence, with a fee | LDC user agreement | Story date | Yes (AP, AFP wire text), but it stops in 2010 |
| NYT Archive API | Metadata for each month | API key | **Not verified** | Publication date | Weak. Headline and abstract only |
| Paid wire archives (LSEG, Factiva, Bloomberg) | Large | Contract | Contract | Publication time to the second | Yes. Cost and terms **not verified** |

## Fallback combination (if the Guardian is not usable)

No single free source covers 2000 to 2026. The best combination is:

| Period | Text for the reader | Counts and index |
|---|---|---|
| 2000 to 2010 | LDC Gigaword 5 (AP, AFP, NYT wire text; fee), or NYT headlines and abstracts | Counts from the same text |
| 2011 to 2016-08 | **Weak period.** NYT headlines and abstracts; Bloomberg text to 2013 from the Hugging Face set | GDELT GKG from 2013-04 |
| 2016-09 to 2026 | CC-NEWS full text | GDELT GKG |
| All years | Federal Reserve texts; EIA weekly oil text (2002 to 2025) | - |

Problems of the combination:

- The source changes inside the train period and again at the train and test limit. A change of source can look like a change of theme state. The test must control for this.
- Train (2000 to 2014) and test (2015 to 2026) would use different publishers. A rule fitted on wire text is then tested on web news.
- The work is large: an LDC licence, a 47 TiB download, and HTML extraction.

For these reasons the Guardian is much better for this test, if its terms permit the use: one publisher and one format across the train and test periods.

## The four sectors

This is an estimate. No sample was read.

- **Equity:** the best coverage in all news sources. Daily market reports are usual.
- **FX:** good in a UK newspaper for sterling, the dollar and the euro. Probably thin for other pairs.
- **Bond:** moderate in newspapers. The Federal Reserve texts add direct text on rates.
- **Commodities:** oil is frequent in newspapers, and the EIA weekly text adds causes for oil moves from 2002. Grains and metals are probably thin in each free source.

The first check on the primary source must count the reports for each sector and each period (2000 to 2014, 2015 to 2020, 2021 to 2026, after mid-2025).

## Findings for each source

### Guardian Open Platform

- A developer key has a limit of 500 calls for each day. A Guardian staff member confirmed this limit on 2026-06-12 in the official API group: "We shall revert the key back to 500/day at the end of the month." The same thread shows that the team increases the limit for a short time for academic work on request. The requester in that thread collects text for 1999 to 2019. [guardian-api-talk thread](https://groups.google.com/g/guardian-api-talk/c/0wQo0zETrgI)
- The official client shows that a query can filter by section and by date, and can return the article body (`showFields("body")`). [guardian/content-api-scala-client](https://github.com/guardian/content-api-scala-client)
- Limits: it is one UK newspaper. Web content for 1999 to about 2005 is possibly thinner than for later years; this is not verified.

### CC-NEWS (Common Crawl)

- "The news crawl started in 2016." WARC files are released each day. The path is `crawl-data/CC-NEWS/yyyy/mm/CC-NEWS-yyyymmddHHMMSS-nnnnn.warc.gz`. "The timestamp (`yyyymmddHHMMSS`) indicates the time the first record in the WARC file was created." Thus the file time is crawl time. [CC-NEWS index](https://data.commoncrawl.org/crawl-data/CC-NEWS/index.html)
- Compressed size for each year, in TiB: 2016 0.151, 2017 1.504, 2018 2.548, 2019 3.449, 2020 5.263, 2021 6.435, 2022 7.754, 2023 8.102, 2024 6.072, 2025 5.842. The total is 47.1 TiB. (same page)
- The first example file is dated 2016-09-26. [Announcement, 2016-10-04](https://commoncrawl.org/blog/news-dataset-available)
- The crawler "relies on RSS/Atom feeds and news sitemaps to find links to news articles". [commoncrawl/news-crawl](https://github.com/commoncrawl/news-crawl) Inference: a page is fetched soon after publication, so crawl time is a good upper limit for publication time. The repository does not state the delay.
- Terms: a "limited, non-assignable, non-transferable, non-sublicensable, non-exclusive" licence, for "innovation, education and research". The user must obey the law, respect the copyright of the page owners, and carry the risk. [Common Crawl terms of use](https://commoncrawl.org/terms-of-use)
- The `news-please` tool (Apache 2.0) extracts the headline, main text and publication date from the WARC files, with a filter for publisher and date period. [fhamborg/news-please](https://github.com/fhamborg/news-please)
- Limits: no data before 2016. The years 2016 to 2018 are small (4.2 TiB).

### GDELT

- GDELT 2.0 "data streams only stretch back to late morning February 19, 2015", with an update each 15 minutes. [GDELT 2.0 post](https://blog.gdeltproject.org/gdelt-2-0-our-global-world-in-realtime/) GKG 1.0 starts 2013-04-01, with daily files. [GDELT data page](https://www.gdeltproject.org/data.html)
- Terms: "available for unlimited and unrestricted use" for "any academic, commercial, or governmental use of any kind without fee"; a citation and a link are necessary. [GDELT terms](https://www.gdeltproject.org/about.html)
- The GKG holds themes, tone and the article URL. It holds no article text.
- Titles are in the GKG only from September 2019. [Title post](https://blog.gdeltproject.org/gkg-2-0-now-includes-page-titles/), [unescape post](https://blog.gdeltproject.org/unescaping-article-titles-in-the-gkg-2-0/)
- A precise publication time (`PAGE_PRECISEPUBTIMESTAMP`) is available from 2016-04-21 for about 33% of articles. [Metadata fields post](https://blog.gdeltproject.org/?p=3176)
- The DOC 2.0 API is not an archive: it "searches a rolling window of the last 3 months". [DOC API post](https://blog.gdeltproject.org/gdelt-doc-2-0-api-debuts/)
- The GDELT Article List (URL, title, date) starts 2020-01-01. [GAL post](https://blog.gdeltproject.org/announcing-the-gdelt-article-list/)
- Use: an index of dates, URLs and report counts for the test period only. It does not help the train period 2000 to 2014, apart from 2013-04 to 2014. It cannot feed the reader, because the reader needs passages.

### Central-bank and agency texts

- Federal Reserve: "information on Board's website is in the public domain" and "may be copied and distributed without permission". [Disclaimer](https://www.federalreserve.gov/disclaimer.htm) The Beige Book is published "eight times per year". [Beige Book](http://www.federalreserve.gov/monetarypolicy/publications/beige-book-default.htm) FOMC historical materials have a page for each year from 1936. [FOMC historical materials](https://www.federalreserve.gov/monetarypolicy/fomc_historical_year.htm)
- EIA: "U.S. government publications are in the public domain". [EIA reuse](https://www.eia.gov/about/copyrights_reuse.php) This Week in Petroleum has a weekly archive from 2002. Many editions give the cause of a price move (example: WTI below zero in April 2020, from low liquidity and small storage). EIA has stopped the publication; the last editions are in 2025. [TWIP archive](https://www.eia.gov/petroleum/weekly/)
- BIS: 21,778 central-bank speeches, with a download section. [BIS speeches](https://www.bis.org/cbspeeches/index.htm) Non-commercial download and redistribution are permitted. [BIS terms](https://www.bis.org/terms_conditions.htm)

### Public financial-news datasets

- `Brianferrell787/financial-news-multisource`: "57,100,000+ rows across 24 subsets", 1990 to 2025, gated, "for non-commercial research/education only". Day-level rows have the time set to midnight UTC. The card shows samples with dates outside the period of their subset. Subsets with market news and their periods: `nyt_headlines_1990_2020`, `nyt_articles_2000_present` (2000 to 2025), `djia_stock_headlines` (2000 to 2016), `gold_news_kaggle` (2000 to 2021), `bloomberg_reuters` (Bloomberg text 2006 to 2013, Reuters titles 2007 to 2013), `sp500_daily_headlines` (2008 to 2024), `cnbc_headlines` (2017 to 2020). [Dataset card](https://huggingface.co/datasets/Brianferrell787/financial-news-multisource)
- FNSPID: 1999 to 2023, "15.7 million time-aligned financial news records" for "4,775 S&P500 companies", CC BY-NC 4.0. It is company news. [Paper](https://arxiv.org/abs/2402.06698), [dataset card](https://huggingface.co/datasets/Zihan1004/FNSPID)
- Use: a fast pilot (for example, to draft the theme list) before the primary source is ready. Not the base of the fixed test.

### Wire and newspaper archives

- Reuters RCV1 (1996-08-20 to 1997-08-19, about 810,000 stories) and TRC2 (2008-01-01 to 2009-02-28, 1,800,370 stories) need a signed agreement from an organization. [NIST Reuters corpora](https://trec.nist.gov/data/reuters/reuters.html)
- LDC English Gigaword Fifth Edition: AFP, AP, NYT and others, to December 2010, 9,876,086 documents, with a fee. [LDC2011T07](https://catalog.ldc.upenn.edu/LDC2011T07)
- None of these reaches the test period 2015 to 2026.

## Not verified

- **Guardian terms and access page.** The tool could not open `theguardian.com` or `open-platform.theguardian.com`. Not verified: the 1999 start, the limit on calls for each second, the page size, the rule on how long text can stay in storage, any rule on machine learning, and the definition of "non-commercial". Pages to read: `https://open-platform.theguardian.com/access/` and `https://www.theguardian.com/open-platform/terms-and-conditions`.
- **Guardian market reports.** No sample was read. The claim that the business section states the cause of market moves each day comes from general knowledge. The number of reports for each sector and each year is not known.
- **NYT APIs.** The tool could not open `developer.nytimes.com`. Fields, limits and terms come from secondary sources only.
- **CC-NEWS publishers.** It is not verified which sites (for example Reuters, CNBC, MarketWatch) are in the crawl, or from which date. It is not verified if a URL index exists for CC-NEWS; if not, each WARC file must be read in full.
- **GKG `DATE` field.** The codebook PDF could not be read. Secondary copies say that the field is the publication date and has the same value for all rows of a 15-minute file.
- **Gigaword start year, LDC fee, BIS start year, Beige Book archive start on the website.** Not shown on the pages that were read.
- **Kaggle headline sets** (Benzinga, CNBC, Reuters, Guardian headlines). The pages did not load.
- **Paid archives.** Prices and research terms of LSEG, Factiva and Bloomberg were not examined.

## Next steps

1. The user reads the two Guardian pages and makes a decision on the terms.
2. If the terms are acceptable: get a key, download the business sections for three sample years (for example 2003, 2012, 2023), and count the reports that state a cause, for each of the four sectors.
3. If the terms are not acceptable, or the count is too low: use the fallback combination, or get a price for a paid wire archive.
4. In each case, add the Federal Reserve and EIA texts, and use the GDELT GKG for report counts in the test period.
