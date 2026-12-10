# Do news themes lead the end of a trend? A survey of the evidence

Research ticket: [#195](https://github.com/neoyipeng2018/nlp-wayfinder/issues/195). Parent map: [#193](https://github.com/neoyipeng2018/nlp-wayfinder/issues/193).
Date of survey: 2026-12-10.

## How to read this file

- **Scope.** Text measures that come before the end of a price trend, a momentum crash, or a slow loss of trend profit. The target is the slow end during weeks in macro futures. Sharp reversals are out of scope.
- **Level of verification.** Each source was checked at the level of its abstract or its publisher page, through web search. The full text of most papers is behind a paywall and was **not** read. Numbers are from abstracts unless a note says otherwise. Items marked **[unverified]** come from a secondary summary, a working-paper version, or from memory, and must be checked before use.
- **No test of the exact idea was found.** The search found no published paper and no manager paper that tests the state of news themes as an exit overlay on a time-series trend signal across equity index, rate, FX and commodity futures. All evidence below is adjacent evidence.

## Short answer

1. The exact idea is not tested in the published work that this survey found. The evidence is indirect.
2. The measures with the best support for a lead of weeks are:
   - **Extreme tone that later reverses** (over-reaction). Shown in FX at a monthly horizon, in commodity futures at a weekly horizon, and in US stocks for firms with much media coverage.
   - **Stale news** (reports with no new facts). Prices over-react to stale news and then reverse, during 1 week in US stocks and during approximately 30 trading days in commodity futures.
3. **Unusual news** (high entropy) with negative tone predicts volatility and drawdowns months to one year ahead in equity indices. This supports a decrease of risk. It is not a direct sign that a trend ends.
4. **Disagreement** has support only in equities: a newspaper measure predicts lower market returns. No futures test was found.
5. **Fade** (fewer reports) has no direct support. The indirect evidence points the other way: trends that form on a quiet, continuous flow of information continue longer, and trends with much media coverage reverse more. Thus the evidence favors **saturation** above fade, but only indirectly.
6. **Saturation or crowding language** ("crowded", "priced in") and **resolution of the cause** have no text-based test that this survey found. The crowding evidence uses prices and holdings, not text.
7. The support is **weak to moderate**. Most effects are in single stocks, most are short (days to one month), few papers report results after costs, and no paper compares a text exit with a price-only exit rule. The price-only work on trend turning points is a strong baseline.

## Evidence by measure

### 1. Extreme tone and later reversal (over-reaction)

| Source | Market | Measure | Horizon | Result |
|---|---|---|---|---|
| Tetlock (2007), *Journal of Finance* 62(3) | US equity index (DJIA) | Pessimism in a daily WSJ column | Days | High pessimism predicts downward price pressure, then a return to fundamentals. Supports a sentiment effect, not new information. [abstract](https://econpapers.repec.org/RePEc:bla:jfinan:v:62:y:2007:i:3:p:1139-1168) |
| Garcia (2013), *Journal of Finance* 68(3) | US equity index, 1905-2005 | Positive and negative words in NYT columns | Days | In recessions, a 1 SD shock moves the DJIA 12 bp during one day. A partial reversal during the next few days is in the working paper **[unverified for the published version]**. [working paper](https://leeds-faculty.colorado.edu/garcia/media_v33.pdf) |
| Filippou, Taylor, Wang (2024), *JFQA* 59(3) | 48 FX rates, 35 years, 1.2 million articles | Media sentiment per currency | Monthly **[horizon unverified]** | Sentiment is a strong **negative** predictor of currency excess returns. Long low-sentiment and short high-sentiment currencies gives significant returns. [journal page](https://ideas.repec.org/a/cup/jfinqa/v59y2024i3p1401-1429_14.html) |
| Fernandez-Perez, Fuertes, Miffre, Zhao (2025), *Journal of Banking & Finance* 178 | 26 commodity futures | Tone of commodity newswires, used as an **overlay** on standard signals (which include momentum) | Short term (weekly **[unverified]**) | Overlay portfolios do better than the plain portfolios. The authors attribute this to a temporary over-reaction of futures prices to newswire tone. The gain increases with the salience of the tone. [RePEc](https://ideas.repec.org/a/eee/jbfina/v178y2025ics0378426625001219.html) |
| Hillert, Jacobs, Müller (2014), *Review of Financial Studies* 27(12) | US stocks, 2.2 million articles, 45 newspapers, 1989-2010 | Media coverage and tone | Momentum horizon (months), reversal in the long run | Firms with media coverage show stronger momentum. The effect depends on tone and **reverses in the long run**. Supports an over-reaction cause of momentum. [RePEc](https://ideas.repec.org/a/oup/rfinst/v27y2014i12p3467-3501..html) |
| Soo (2018), *Review of Financial Studies* 31(10) | US housing, 34 cities | Tone of local housing news | Leads prices by almost 2 years | Not futures and much slower, but it shows that media tone can lead a slow turn in a market with strong trends. [RePEc](https://ideas.repec.org/a/oup/rfinst/v31y2018i10p3689-3719..html) |

**Reading.** This is the family with the most papers and the only one with tests in FX and commodity futures. The sign is consistent: very positive tone comes before lower returns. For a long trend position, this supports "tone at an extreme in the direction of the trend" as an exit sign. Two limits: the futures tests are cross-sectional (rank the markets), not time-series, and none of them conditions on a trend position.

### 2. Stale news and novelty (no new facts)

| Source | Market | Measure | Horizon | Result |
|---|---|---|---|---|
| Tetlock (2011), *Review of Financial Studies* 24(5) | US stocks, Dow Jones newswire | Staleness = text similarity to the 10 stories before | 1 week | Returns respond less to stale news. The return on a stale-news day **negatively** predicts the return in the next week. The working paper gives a difference of 26 bp in the week after **[working-paper figure, unverified for the published version]**. [RePEc](https://ideas.repec.org/a/oup/rfinst/v24y2011i5p1481-1512.html) |
| Chi, El-Jahel, Vu (2024), *Energy Economics* 140 | Commodity futures, Thomson Reuters TRNA | Sentiment of novel news and of old news, daily | Approximately 30 trading days | Both types correlate with returns. **Only old-news sentiment causes an over-reaction** on the news day, and most of it reverses during the next 30 trading days. The effect is larger in stress periods. [RePEc](https://ideas.repec.org/a/eee/eneeco/v140y2024ics014098832400714x.html) |

**Reading.** This is the best fit for the candidate sign "no new facts", and the commodity paper gives a horizon of weeks in futures. The support is still thin: two papers, effect sizes are small or not stated in the abstract, and the measure is a reaction to one day of news, not a state of a theme during weeks.

### 3. Unusual news (entropy) and risk

| Source | Market | Measure | Horizon | Result |
|---|---|---|---|---|
| Calomiris and Mamaysky (2019), *Journal of Financial Economics* 133(2) | 51 country equity markets, Reuters, 1998-2015 | Topic-specific sentiment, frequency, and entropy (unusual word flow) | 1 month and 1 year | The measures forecast returns, volatility and **the maximum drawdown in the next year**. Significance is larger for the one-year horizon. The effects **change by country type and through time**. Out-of-sample tests support the value. [NBER w24430](https://www.nber.org/papers/w24430) |
| Glasserman and Mamaysky (2019), *JFQA* 54(5) | 50 large financial firms, 360,000 articles, 1996-2014 | Unusual news crossed with tone | Several months | Unusual negative news predicts higher volatility. Unusual positive news predicts lower volatility. Aggregate volatility reacts more slowly than firm volatility. Articles that are explicitly about "the market" do **not** forecast volatility. [RePEc](https://ideas.repec.org/a/cup/jfinqa/v54y2019i05p1937-1974_00.html) |
| Calomiris, Çakır Melek, Mamaysky (NBER w29379; Kansas City Fed RWP 20-20) | Oil spot, oil futures, energy stocks | Text measures from energy news | **[horizon unverified]** | Text measures are as good as traditional predictors for oil futures returns in and out of sample. Traditional variables are better for volatility. [KC Fed](https://www.kansascityfed.org/research/research-working-papers/predicting-the-oil-market/) |

**Reading.** These papers use the best designs (out-of-sample, drawdown as a target) and the slowest horizons. They predict risk and drawdown, which is what a risk overlay wants. They do not show that a trend ends. They are also a warning: the same authors report that the relation between text and returns is not stable through time.

### 4. Disagreement

| Source | Market | Measure | Horizon | Result |
|---|---|---|---|---|
| Hillert, Jacobs, Müller (2018), *Journal of Financial Markets* 41 | US stocks and the market, newspapers 1989-2010 | Dispersion of tone between articles on the same firm, aggregated | **[horizon unverified]** | Disagreement **negatively** forecasts the market return, most of all in recessions. [RePEc](https://econpapers.repec.org/RePEc:eee:finmar:v:41:y:2018:i:c:p:57-76) |
| "Aggregate News Tone, Stock Returns, and Volatility" (AEA 2014 conference paper, **authors not confirmed, not peer-reviewed as found**) | S&P 500 | Dispersion of news tone between firms | 1 month | A 1 SD increase predicts a 1.91% lower S&P 500 return in the next month and higher volatility. **[unverified]** [conference copy](https://aeaweb.org/conference/2014/retrieve.php?pdfid=744) |
| Brandt and Gao (2019), *Journal of Empirical Finance* 51 | Crude oil, RavenPack | Sentiment by event type | Short and long run **[exact horizons unverified]** | Geopolitical news causes more uncertainty and more trading volume, which agrees with disagreement, but it has **no** predictive power for later returns. [RePEc](https://ideas.repec.org/a/eee/empfin/v51y2019icp64-94.html) |

**Reading.** Support exists only for equities. In oil, the news type that causes disagreement does not predict returns. Support for futures: weak.

### 5. Fade (news volume decreases) against saturation (news volume is high)

No paper was found that tests a decrease in news volume about a driver as a sign that a trend ends. The indirect evidence:

- **Da, Gurun, Warachka (2014), *Review of Financial Studies*, "Frog in the Pan".** Momentum is stronger and continues longer when information arrives in small, continuous steps that get little attention. A secondary summary gives 5.94% for continuous information against -2.07% for discrete information during a six-month hold **[unverified, secondary]**. [summary](https://alphaarchitect.com/2015/11/frog-in-the-pan-identifying-the-highest-quality-momentum-stocks/). Implication: low attention is a sign that a trend **continues**, not that it ends.
- **Hillert, Jacobs, Müller (2014)** (above). High coverage gives stronger momentum and then a reversal. Implication: high attention is a sign of later reversal.
- **Chan (2003), *Journal of Financial Economics* 70(2).** Stocks with news show drift, most of all after bad news. Large price moves **with no news** reverse. The effects are mainly in small, illiquid stocks. [RePEc](https://econpapers.repec.org/RePEc:eee:jfinec:v:70:y:2003:i:2:p:223-260). Implication: a price move that continues after its news stops is more likely to reverse. This is the nearest support for fade, and it is in small stocks at a monthly horizon.

**Reading.** The map says that fade and saturation are opposites and that the test must show which one leads. The published evidence favors saturation (high attention, then reversal) above simple fade. One form of fade has some support: price continues to move but the news about the cause has stopped (Chan). The test should keep these two forms of fade apart: "theme gets fewer reports while price still trends" and "theme gets fewer reports and price is flat".

### 6. Saturation and crowding language

No text-based test was found. The crowding evidence uses prices, holdings or flows:

- **Lou and Polk (2022), *Review of Financial Studies* 35(7), "Comomentum".** When the return correlation among momentum stocks is high, momentum returns reverse strongly; when it is low, momentum is an under-reaction that continues. [RePEc](https://econpapers.repec.org/RePEc:oup:rfinst:v:35:y:2022:i:7:p:3272-3302.) **[the sentence about the high state was seen only in a secondary index page]**
- **Baltas (2019), *Financial Analysts Journal* 75(3).** Divergence premia such as momentum are more likely to do badly after crowded periods. [RePEc](https://ideas.repec.org/a/taf/ufajxx/v75y2019i3p89-104.html)
- **Man Group (June 2025), "Is This Time Different?"** Finds **no** sign of crowding in trend following: the correlation between trend returns and net flows is -0.1 (1973-2025). [article](https://www.man.com/insights/is-this-time-different)

**Reading.** Crowding as a cause of momentum reversal has support in stocks. Whether words such as "crowded trade" or "priced in" in news measure it is **not tested** in anything this survey found. The one manager source says crowding is not the problem for trend in futures.

### 7. Resolution of the cause, and narrative attention

- No paper was found that labels a news cause as "resolved" and tests the later price path.
- **Brandt and Gao (2019)** is the nearest evidence that the **type** of driver matters: macro-fundamental news predicts oil returns in the long run, and geopolitical news moves the price immediately with no later predictability. The working paper also reports that news enters the oil price without later momentum **[unverified, from a search summary]**.
- **Narrative attention papers** measure how much news each topic gets: Bybee, Kelly, Manela, Xiu (2024, *Journal of Finance* 79(5), 800,000 WSJ articles, 1984-2017) [NBER](https://www.nber.org/papers/w29344); Bybee, Kelly, Su (2023, *Review of Financial Studies* 36(12)) [RePEc](https://ideas.repec.org/a/oup/rfinst/v36y2023i12p4759-4787..html); Hirshleifer, Mai, Pukthuanthong (2025, *Review of Financial Studies* 38(2), 160 years of NYT; war discourse predicts market returns with an out-of-sample R² of 1.35%) [RePEc](https://ideas.repec.org/a/oup/rfinst/v38y2025i2p457-506..html). These show that topic attention carries information about the economy and about expected returns. None tests the end of a trend, and all are for stocks.

## Effect size after costs

- Only one source gives a figure after costs in futures: **Chi, El-Jahel, Vu (2025), *Journal of Futures Markets* 45(10)**. A weekly long-short commodity portfolio sorted on news sentiment earns approximately 8.3% per year after transaction costs, and more than 7% after controls for standard factors. [RePEc](https://ideas.repec.org/a/wly/jfutmk/v45y2025i10p1740-1756.html). This is a cross-sectional strategy, not a trend exit.
- **Heston and Sinha (2017), *Financial Analysts Journal* 73(3)**: daily news predicts stock returns for only 1 to 2 days; news aggregated during a week predicts returns for a quarter; the reaction to bad news is much slower than to good news. [FEDS version](https://www.federalreserve.gov/econres/feds/news-versus-sentiment-predicting-stock-returns-from-news-stories.htm). This supports weekly aggregation, which agrees with the plan in the map.
- No source gives an after-cost effect for a text-based exit rule against a price-only exit rule. This number does not exist in the work found. The fixed test in the map must produce it.

## Test designs that the strong papers used

1. **Overlay against the plain strategy** (Fernandez-Perez et al. 2025). The same base signal with and without the text adjustment. This is the design nearest to the map: the comparison is against the strategy, not against no rule.
2. **Drawdown as the target** (Calomiris and Mamaysky 2019). The dependent variable is the maximum drawdown during the next period, not only the mean return. This fits "give back less profit".
3. **Novel against stale split** (Tetlock 2011; Chi et al. 2024). Text similarity to earlier stories separates new facts from repeats, then each part gets its own event-time return window (1 week, 30 trading days).
4. **Tone crossed with unusualness or salience** (Glasserman and Mamaysky 2019; Fernandez-Perez et al. 2025). Interactions gave the signal; tone alone was weaker.
5. **Split by news type** (Brandt and Gao 2019). Macro and geopolitical drivers behave differently. This supports the "driver theme" layer of the map.
6. **Weekly aggregation** (Heston and Sinha 2017; both Chi et al. papers).
7. **Panel regressions with fixed effects and controls for known predictors**, plus **portfolio sorts**, plus **rolling out-of-sample forecasts** (Filippou et al.; Calomiris and Mamaysky; Calomiris et al. on oil).
8. **Conditioning on the trend state with price only** (Goulding, Harvey, Mazzoleni: "Momentum Turning Points", *Journal of Financial Economics* 149(3), 2023 [RePEc](https://econpapers.repec.org/RePEc:eee:jfinec:v:149:y:2023:i:3:p:378-406); "Breaking Bad Trends", *Financial Analysts Journal* 80(1), 2024, 43 futures markets [CFA Institute](https://rpc.cfainstitute.org/research/financial-analysts-journal/2023/breaking-bad-trends)). Disagreement between a fast and a slow trend signal marks turning points, and trend breaks are measured as the main cost to trend following. This is the price-only baseline that a text overlay must beat.
9. **Control for look-ahead in LLM labels** (Glasserman and Lin 2023, arXiv 2309.17322). An LLM can know what occurred after an article. They compare original headlines with headlines that have the names removed. [arXiv](https://arxiv.org/abs/2309.17322). This applies directly to a teacher LLM that labels old news.

## Evidence against the idea

1. **The weak decade for trend is explained without exits.** AQR ("You Can't Always Trend When You Want", *Journal of Portfolio Management*, 2020) finds that the cause was a lack of large market moves, not a decrease in the ability of trend signals to convert moves into profit. [AQR](https://www.aqr.com/Insights/Research/Journal-Article/You-Cant-Always-Trend-When-You-Want). If this is correct, a better exit recovers only a small part of the loss.
2. **News is priced faster now.** Man Group (2025) attributes the decay of fast trend signals to this, and attributes the 2025 losses to sharp policy reversals (whipsaw), which the map puts out of scope. [article](https://www.man.com/insights/is-this-time-different). No manager paper that uses text to time trend exits was found. Managers can have private work; the absence is not proof.
3. **Most news effects last days, not weeks.** Tetlock (2007), Garcia (2013), Heston and Sinha (2017, daily news). The longer effects need weekly aggregation or an interaction term.
4. **Momentum crashes are already partly forecastable from prices.** Daniel and Moskowitz (2016, *Journal of Financial Economics* 122(2)): crashes occur after market declines when volatility is high. [NBER w20439](https://www.nber.org/papers/w20439). This is cross-sectional stock momentum and a sharp event, but it shows that price and volatility data already carry much of the warning.
5. **The base effect is itself in doubt.** Huang, Li, Wang, Zhou (2020, *Journal of Financial Economics* 135(3)) find little statistical evidence of time-series momentum asset by asset. [RePEc](https://econpapers.repec.org/RePEc:eee:jfinec:v:135:y:2020:i:3:p:774-794). A test on a weak base signal has low power.
6. **In oil, news can be priced immediately.** Brandt and Gao: geopolitical news has no later predictability.
7. **Relations change through time.** Calomiris and Mamaysky report that the effect of news depends on the country type and the period. A signal fitted on one period can change sign.
8. **Most evidence is from single stocks**, and several effects are concentrated in small, illiquid stocks (Chan 2003). Liquid macro futures are more efficient.
9. **Publication bias and multiple tests.** The literature reports results that worked. Many text measures were tried. Expect smaller effects out of sample. (General caution; no specific source was checked for this survey.)

## What this means for the fixed test (suggestions, not decisions)

- Put **tone extreme in the direction of the trend** and **stale share (no new facts)** first. They have the best support at a horizon of weeks and both have futures evidence.
- Include **unusual negative news** as a risk measure with **drawdown** as a target.
- Treat **fade**, **saturation words** and **resolution** as new hypotheses with no published support. Fix their rules before the result is read. Split fade into "fewer reports while price still trends" and other cases.
- Aggregate by week. Split themes by type (macro fundamentals against geopolitical or policy events).
- Use the overlay-against-baseline design, with a fast/slow price rule in the style of Goulding, Harvey and Mazzoleni as the price-only baseline.
- Control for LLM look-ahead when the teacher labels old news.
- Expect a small effect. The prior from this survey is: possible, not shown.

## Gaps in this survey

- Full texts were not read. Exact horizons, sample sizes and effect sizes in several rows are marked unverified.
- Two PDFs (Brandt and Gao working paper; Calomiris et al. oil paper) could not be opened by the tools.
- Private manager research is not visible. Vendor white papers (for example RavenPack, MarketPsych) were not surveyed because they are not independent.
- Social-media measures (for example StockTwits disagreement) were not surveyed; the map uses news.
