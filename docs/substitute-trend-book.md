# Substitute trend book from futures prices

Issue #198. Parent map: #193. Date: 2026-12-10.

This file holds aggregate numbers only. It holds no price data, no trade rows and no market list.

## Answer

- The kept variant is **EWMAC 32/128** with volatility-scaled positions.
- Its trend shape is close to the real book. Its trend count is about two times the real book.
- A random alarm day gets a precision of 0.55 to 0.63, but its median lag is 41 to 43 days. No naive alarm meets the pass mark.

## Data

- Source: back-adjusted daily futures prices in `/Users/nyp/pysystemtrade-data/parquet/futures_adjusted_prices` (read only). These are pysystemtrade price files.
- Universe: the market list from the user (147 codes, a local file, not in git). 124 codes have a price file. 23 codes have no price file (11 equity, 5 bond and rates, 7 commodities and crypto).
- Markets with data: 50 equity, 24 bond and rates, 19 FX, 31 commodities and crypto.
- First date: 44 markets start before 2000, 21 start in 2000-2009, 38 start in 2010-2019, 21 start in 2020 or later.
- Last date: 40 markets end in September 2026. 84 markets end on 2024-03-28. Thus the years 2024-2026 are thin.
- Market-years from 2000: 1971 (the sum of each market's years with a usable signal).

## Method

- Prices: the last price of each business day.
- Volatility: exponential standard deviation of daily price changes, span 35 days, with a floor at its 5% low of the last 500 days.
- Position: decided at the close, held the next day. Full size is 1. The range is -2 to +2.
- Trade: one market, one unbroken spell with the same position sign.
- **R**: the yearly risk budget of one market. A full-size position has an expected move of 1 R in 256 trading days (one standard deviation, estimated the day before). The position is scaled again each day, so the budget stays 1 R. The gain of a day in R is: position × price change ÷ (daily volatility × 16).
- Real trend: the cumulative gain reached 1 R. Best day: the day of the peak cumulative gain.
- Scored trades: real, closed, entry from 2000-01-01.
- Split: by `past_1R_day`. Train is 2000-2014. Test is 2015-2026.
- No trading costs. No position buffer. No portfolio limits.

The six variants were listed before the run:

1. `tsmom_252`: sign of the 252-day price change.
2. `ma_100_200`: sign of the 100-day average minus the 200-day average.
3. `ewmac_16_64`, 4. `ewmac_32_128`, 5. `ewmac_64_256`: fast average minus slow average, divided by volatility, with the usual scalars (3.75, 2.65, 1.87) and a cap of ±20.
6. `ewmac_combo`: the mean of the three EWMAC forecasts.

## Variants against the real book

| Variant | Closed real trends | From 2015 | Per market-year | Median days, best day to exit | Gain given back | Days within 21 days after peak |
|---|---|---|---|---|---|---|
| Real book (spec) | 334 | 156 | not known | 74 | 44-47% | 10% |
| tsmom_252 | 695 | 332 | 0.35 | 89 | 40% | 7% |
| ma_100_200 | 695 | 341 | 0.35 | 102 | 39% | 8% |
| ewmac_16_64 | 957 | 446 | 0.49 | 40 | 38% | 20% |
| **ewmac_32_128** | 689 | 319 | 0.35 | 84 | 43% | 10% |
| ewmac_64_256 | 448 | 210 | 0.23 | 159.5 | 47% | 5% |
| ewmac_combo | 624 | 286 | 0.32 | 88 | 43% | 9% |

"Gain given back" is the sum of (peak gain minus final gain) divided by the sum of peak gain. The median per trade is higher: 54% for `ewmac_32_128`.

Rule to keep a variant: the smallest mean relative error on the three shape facts (74 days, 44-47%, 10%). `ewmac_32_128` has 0.07. `ewmac_combo` has 0.10. The other variants have 0.21 or more.

### How close is the kept variant

Close:

- Days from best day to exit: 84 against 74.
- Gain given back: 43% against 44-47%.
- Days within 21 days after the peak: 10% against 10%.
- Share of real trends from 2015: 46% against 47%.

Value of a true alarm in R (mean gain at the alarm minus gain at the exit):

| Lag in days | 0 | 5 | 10 | 21 | 42 | 63 |
|---|---|---|---|---|---|---|
| Real book (spec) | 1.39 | 0.81 | 0.65 | 0.46 | 0.28 | 0.22 |
| ewmac_32_128 | 1.14 | 0.72 | 0.55 | 0.39 | 0.27 | 0.28 |

Different:

- **Count**: 689 real trends against 334. This is 2.1 times the real book, with only 124 of the 147 markets. If the real book traded the same market-years, its rate is 0.17 per market-year against 0.35 here.
- A larger R does not repair this. With R two times larger the count is 364, but the gain given back falls to 33% and the lag-0 value falls to 0.62 R.
- Possible causes, not verified: the real book started each market later than its price history; the real book uses a different R; the real book has costs, buffers or more than one rule.
- The mean peak gain of a real trend is 2.65 R. The mean final gain is 1.51 R.

By sector (`ewmac_32_128`):

| Sector | Closed real trends | From 2015 | Median days, best day to exit | Gain given back |
|---|---|---|---|---|
| Equity | 177 | 111 | 89 | 52% |
| Bond and rates | 149 | 77 | 84 | 37% |
| FX | 119 | 46 | 78 | 41% |
| Commodities and crypto | 244 | 85 | 83 | 44% |

Real trends that passed 1 R from 2021: 131.

## Naive alarms on the kept variant

Rules: real closed trends only. One alarm for each trade. The alarm days start at `past_1R_day`. A true alarm is after the best day and not after `last`. The random day is uniform from `past_1R_day` to `last`, mean of 2000 draws. A fixed-delay alarm does not occur if the trade ended before it.

"True in 21 days" is the share of alarms that are true with a lag of 21 days or less. "R per alarm" is the gain at the alarm minus the gain at the book's own exit (plus is good). The book stays out after the alarm.

Train 2000-2014 (370 real trends):

| Alarm | Alarms | True | False | Precision | Recall | Median lag | True in 21 days | R per alarm |
|---|---|---|---|---|---|---|---|---|
| Random day | 370 | 205 | 165 | 0.55 | 0.55 | 41 | 0.15 | 0.00 |
| Delay 10 | 370 | 58 | 312 | 0.16 | 0.16 | 9 | 0.16 | -0.52 |
| Delay 21 | 370 | 92 | 278 | 0.25 | 0.25 | 15 | 0.25 | -0.46 |
| Delay 42 | 363 | 134 | 229 | 0.37 | 0.36 | 28 | 0.13 | -0.37 |
| Delay 63 | 346 | 149 | 197 | 0.43 | 0.40 | 41 | 0.09 | -0.35 |
| Delay 126 | 255 | 132 | 123 | 0.52 | 0.36 | 68.5 | 0.08 | -0.37 |

Test 2015-2026 (319 real trends):

| Alarm | Alarms | True | False | Precision | Recall | Median lag | True in 21 days | R per alarm |
|---|---|---|---|---|---|---|---|---|
| Random day | 319 | 200 | 119 | 0.63 | 0.63 | 43 | 0.16 | +0.16 |
| Delay 10 | 319 | 66 | 253 | 0.21 | 0.21 | 7 | 0.21 | -0.19 |
| Delay 21 | 319 | 105 | 214 | 0.33 | 0.33 | 16 | 0.33 | -0.12 |
| Delay 42 | 312 | 143 | 169 | 0.46 | 0.45 | 29 | 0.14 | -0.08 |
| Delay 63 | 284 | 144 | 140 | 0.51 | 0.45 | 43 | 0.10 | 0.00 |
| Delay 126 | 210 | 132 | 78 | 0.63 | 0.41 | 74.5 | 0.07 | +0.08 |

### What the chance level says

- Pass mark: precision ≥ 0.70, median lag ≤ 21 days, recall ≥ 0.25.
- No naive alarm meets the mark. The best precision is 0.63, with a median lag of 43 days or more.
- Precision alone is easy. More than half of the days after `past_1R_day` are after the best day, because the book exits slowly.
- Recall alone is easy too. All naive alarms except "delay 10" in train reach 0.25.
- The hard part is precision and lag together. A naive alarm is true with a lag of 21 days or less in 7% to 33% of cases.
- A model must raise precision from about 0.6 to 0.70 and cut the median lag from about 43 days to 21 days at the same time.
- The test period is easier than the train period on this book (random-day precision 0.63 against 0.55). Compare a model with the chance level of the same period.

## Limits

- The count of real trends is about two times the real book. The alarm rates above are for the substitute, not for the real book.
- 84 of 124 markets have no prices after 2024-03-28. Their last trades are open and are not scored.
- 23 markets of the list have no price file.
- The R of the real book is not known to this work. The R here is one clear definition.
- The run did not read the positions or the capital of the real book.

## Files and how to run

- Code: `nlp_wayfinder/substitute_book.py`. Test: `tests/test_substitute_book.py`.
- Local output (not in git): `.scratch/substitute-book/real-list/`.
  - `<variant>/trades.csv`: one row for each trade, with the spec columns `market, side, entry, past_1R_day, R, best_day, last, real, open`, then `sector, gain_best_R, gain_last_R, trade`.
  - `<variant>/paths.parquet`: the cumulative gain in R for each day of each trade (`trade, date, gain_R`).
  - `coverage.csv`: first and last date of each market. `summary.json`: all aggregate numbers.

```
uv run --no-project --with "pandas<3" --with pyarrow python -m nlp_wayfinder.substitute_book \
  --prices /Users/nyp/pysystemtrade-data/parquet/futures_adjusted_prices \
  --markets <market list file> --out .scratch/substitute-book/real-list

PYTHONPATH=. uv run --no-project --with "pandas<3" --with pyarrow --with pytest python -m pytest tests/test_substitute_book.py
```

The run takes about one minute.
