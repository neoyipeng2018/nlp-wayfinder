"""Substitute trend book built from futures price history only (issue #198).

The book follows the terms of the trend-death classifier spec (issue #193):

- Trade: one market, one unbroken spell long or short.
- R: the risk the book gives the market at entry. Here R is the yearly risk
  budget of one market: a full-size position has an expected price move of
  1 R in ``R_HORIZON_DAYS`` trading days (one standard deviation, estimated
  on the day before). Positions are scaled by volatility each day, so the
  budget stays 1 R for the life of the trade.
- Real trend: a trade whose cumulative gain reached 1 R.
- Best day: the day the cumulative gain of the trade peaked.

Run (prices and outputs stay out of git):

    uv run --no-project --with "pandas<3" --with pyarrow python -m nlp_wayfinder.substitute_book \
        --prices /path/to/futures_adjusted_prices --markets markets.md \
        --out .scratch/substitute-book
"""

from __future__ import annotations

import argparse
import json
import re
from dataclasses import dataclass
from pathlib import Path

import numpy as np
import pandas as pd

R_HORIZON_DAYS = 256
VOL_SPAN = 35
START = pd.Timestamp("2000-01-01")
TEST_START = pd.Timestamp("2015-01-01")
DELAYS = (10, 21, 42, 63, 126)
LAGS = (0, 5, 10, 21, 42, 63)
EWMAC_SCALAR = {(16, 64): 3.75, (32, 128): 2.65, (64, 256): 1.87}
TRADE_COLUMNS = ["market", "side", "entry", "past_1R_day", "R", "best_day", "last", "real", "open"]

# Facts about the real book, from the spec on issue #193.
SPEC_FACTS = {
    "closed_real": 334,
    "closed_real_from_2015": 156,
    "median_days_best_to_last": 74,
    "giveback_low": 0.44,
    "giveback_high": 0.47,
    "base_rate_21d": 0.10,
    "value_true_alarm_by_lag": {0: 1.39, 5: 0.81, 10: 0.65, 21: 0.46, 42: 0.28, 63: 0.22},
}


# ---------------------------------------------------------------- prices

def load_daily(path: Path) -> pd.Series:
    """Read one back-adjusted price file and keep the last price of each business day."""
    frame = pd.read_parquet(path)
    series = frame.iloc[:, 0].astype(float)
    series.index = pd.to_datetime(series.index)
    return series.sort_index().resample("1B").last().dropna()


def daily_vol(price: pd.Series) -> pd.Series:
    """Daily standard deviation of price changes, with a floor against stale prices."""
    vol = price.diff().ewm(span=VOL_SPAN, min_periods=20).std()
    floor = vol.rolling(500, min_periods=100).quantile(0.05)
    return vol.where(~(vol < floor), floor).replace(0.0, np.nan)


# ---------------------------------------------------------------- signals
# Each signal gives the position in units of a full-size position: -2 to +2.

def _ewmac_forecast(price: pd.Series, vol: pd.Series, fast: int, slow: int) -> pd.Series:
    raw = price.ewm(span=fast, min_periods=slow).mean() - price.ewm(span=slow, min_periods=slow).mean()
    return (EWMAC_SCALAR[(fast, slow)] * raw / vol).clip(-20, 20)


def signal_tsmom_252(price: pd.Series, vol: pd.Series) -> pd.Series:
    return np.sign(price - price.shift(252))


def signal_ma_100_200(price: pd.Series, vol: pd.Series) -> pd.Series:
    return np.sign(price.rolling(100).mean() - price.rolling(200).mean())


def signal_ewmac_16_64(price: pd.Series, vol: pd.Series) -> pd.Series:
    return _ewmac_forecast(price, vol, 16, 64) / 10


def signal_ewmac_32_128(price: pd.Series, vol: pd.Series) -> pd.Series:
    return _ewmac_forecast(price, vol, 32, 128) / 10


def signal_ewmac_64_256(price: pd.Series, vol: pd.Series) -> pd.Series:
    return _ewmac_forecast(price, vol, 64, 256) / 10


def signal_ewmac_combo(price: pd.Series, vol: pd.Series) -> pd.Series:
    parts = [_ewmac_forecast(price, vol, fast, slow) for fast, slow in EWMAC_SCALAR]
    return (sum(parts) / len(parts)).clip(-20, 20) / 10


VARIANTS = {
    "tsmom_252": signal_tsmom_252,
    "ma_100_200": signal_ma_100_200,
    "ewmac_16_64": signal_ewmac_16_64,
    "ewmac_32_128": signal_ewmac_32_128,
    "ewmac_64_256": signal_ewmac_64_256,
    "ewmac_combo": signal_ewmac_combo,
}


# ---------------------------------------------------------------- trades

@dataclass
class Trade:
    market: str
    sector: str
    side: int
    dates: np.ndarray  # dates[0] is the entry day; the gain there is 0
    gain: np.ndarray  # cumulative gain in R, same length as dates
    open: bool

    @property
    def best_index(self) -> int:
        return int(np.argmax(self.gain))

    @property
    def past_1r_index(self) -> int | None:
        hit = np.nonzero(self.gain >= 1.0)[0]
        return int(hit[0]) if len(hit) else None

    @property
    def real(self) -> bool:
        return self.past_1r_index is not None

    def row(self) -> dict:
        first = self.past_1r_index
        return {
            "market": self.market,
            "side": self.side,
            "entry": self.dates[0],
            "past_1R_day": self.dates[first] if first is not None else pd.NaT,
            "R": 1.0,
            "best_day": self.dates[self.best_index],
            "last": self.dates[-1],
            "real": self.real,
            "open": self.open,
            "sector": self.sector,
            "gain_best_R": float(self.gain.max()),
            "gain_last_R": float(self.gain[-1]),
        }


def build_trades(
    price: pd.Series,
    position: pd.Series,
    market: str,
    sector: str = "",
    vol: pd.Series | None = None,
    r_horizon_days: int = R_HORIZON_DAYS,
) -> list[Trade]:
    """Cut a position series into trades and measure each trade in R.

    The position decided at the close of day t-1 earns the price change of day t.
    The gain of day t in R is position * price change / (daily vol * sqrt(horizon)).
    """
    vol = daily_vol(price) if vol is None else vol
    held = position.shift(1)
    day_gain = (held * price.diff() / (vol.shift(1) * np.sqrt(r_horizon_days))).fillna(0.0)
    side = np.sign(held).fillna(0.0).to_numpy()
    dates = price.index.to_numpy()
    gains = day_gain.to_numpy()

    trades: list[Trade] = []
    start = None
    for i in range(1, len(side) + 1):
        current = side[i] if i < len(side) else 0.0
        if start is not None and current != side[start]:
            path = np.concatenate([[0.0], np.cumsum(gains[start:i])])
            trades.append(
                Trade(market, sector, int(side[start]), dates[start - 1 : i], path, open=i == len(side))
            )
            start = None
        if start is None and current != 0.0:
            start = i
    return trades


def trades_table(trades: list[Trade]) -> pd.DataFrame:
    extra = ["sector", "gain_best_R", "gain_last_R"]
    return pd.DataFrame([t.row() for t in trades], columns=TRADE_COLUMNS + extra)


def scored(trades: list[Trade]) -> list[Trade]:
    """Closed real trends that entered from 2000: the rows the spec scores."""
    return [t for t in trades if t.real and not t.open and pd.Timestamp(t.dates[0]) >= START]


def period_of(trade: Trade) -> str:
    """Split by the day the trade passed 1 R: train 2000-2014, test 2015-2026."""
    return "test" if pd.Timestamp(trade.dates[trade.past_1r_index]) >= TEST_START else "train"


# ---------------------------------------------------------------- statistics

def book_stats(trades: list[Trade], market_years: float) -> dict:
    """Aggregate facts to compare with the spec's facts about the real book."""
    closed = [t for t in trades if not t.open and pd.Timestamp(t.dates[0]) >= START]
    real = scored(trades)
    if not real:
        return {"closed_trades": len(closed), "closed_real": 0}
    peak = np.array([t.gain.max() for t in real])
    final = np.array([t.gain[-1] for t in real])
    tail = np.array([len(t.gain) - 1 - t.best_index for t in real])
    live = np.array([len(t.gain) - t.past_1r_index for t in real])
    stats = {
        "closed_trades": len(closed),
        "closed_real": len(real),
        "closed_real_from_2015": sum(period_of(t) == "test" for t in real),
        "market_years": round(market_years, 1),
        "real_per_market_year": len(real) / market_years,
        "median_days_best_to_last": float(np.median(tail)),
        "giveback_total": float((peak - final).sum() / peak.sum()),
        "giveback_median": float(np.median((peak - final) / peak)),
        "base_rate_21d": float(np.minimum(tail, 21).sum() / live.sum()),
        "mean_peak_R": float(peak.mean()),
        "mean_final_R": float(final.mean()),
        "median_days_past_1R_to_last": float(np.median(live)),
    }
    for lag in LAGS:
        values = [t.gain[t.best_index + lag] - t.gain[-1] for t in real if t.best_index + lag < len(t.gain)]
        stats[f"value_true_alarm_lag_{lag}"] = float(np.mean(values)) if values else float("nan")
    return stats


def _alarm_summary(real: list[Trade], alarm_index: list[int | None]) -> dict:
    """Score one alarm per trade. An index is a position in the trade's path, or None."""
    lags, values, true = [], [], 0
    alarms = timely = 0
    for trade, index in zip(real, alarm_index):
        if index is None:
            continue
        alarms += 1
        values.append(trade.gain[index] - trade.gain[-1])
        if index > trade.best_index:
            true += 1
            lags.append(index - trade.best_index)
            timely += index - trade.best_index <= 21
    return {
        "real_trends": len(real),
        "alarms": alarms,
        "true": true,
        "false": alarms - true,
        "precision": true / alarms if alarms else float("nan"),
        "recall": true / len(real) if real else float("nan"),
        "median_lag": float(np.median(lags)) if lags else float("nan"),
        "share_true_within_21": timely / alarms if alarms else float("nan"),
        "mean_R_per_alarm": float(np.mean(values)) if values else float("nan"),
    }


def fixed_delay_alarm(real: list[Trade], delay: int) -> dict:
    """Alarm `delay` trading days after the day the trade passed 1 R, if the trade still runs."""
    index = [
        t.past_1r_index + delay if t.past_1r_index + delay < len(t.gain) else None for t in real
    ]
    return _alarm_summary(real, index)


def random_day_alarm(real: list[Trade], draws: int = 2000, seed: int = 0) -> dict:
    """Alarm on one random day, uniform from past_1R_day to last. Mean over many draws."""
    rng = np.random.default_rng(seed)
    runs = []
    for _ in range(draws):
        index = [int(rng.integers(t.past_1r_index, len(t.gain))) for t in real]
        runs.append(_alarm_summary(real, index))
    frame = pd.DataFrame(runs)
    out = frame.mean().to_dict()
    out["real_trends"] = len(real)
    return out


def naive_alarm_table(trades: list[Trade]) -> pd.DataFrame:
    rows = []
    real = scored(trades)
    for period in ("train", "test"):
        part = [t for t in real if period_of(t) == period]
        if not part:
            continue
        rows.append({"period": period, "alarm": "random day", **random_day_alarm(part)})
        for delay in DELAYS:
            rows.append({"period": period, "alarm": f"delay {delay}", **fixed_delay_alarm(part, delay)})
    return pd.DataFrame(rows)


# ---------------------------------------------------------------- run

def read_market_list(path: Path) -> dict[str, str]:
    """Read a market list: '## Sector (n)' headings, then comma-separated codes."""
    sector = ""
    markets: dict[str, str] = {}
    for line in path.read_text().splitlines():
        line = line.strip()
        if line.startswith("##"):
            sector = re.sub(r"\s*\(\d+\)\s*$", "", line.lstrip("# ")).strip()
        elif line and not line.startswith("#"):
            for code in line.split(","):
                code = code.strip().rstrip("*")
                if code:
                    markets[code] = sector
    return markets


def market_years_of(price: pd.Series, vol: pd.Series) -> float:
    usable = price.index[(price.index >= START) & vol.notna().to_numpy()]
    return len(usable) / 256 if len(usable) else 0.0


def run(prices_dir: Path, markets: dict[str, str], out_dir: Path) -> dict:
    out_dir.mkdir(parents=True, exist_ok=True)
    loaded, missing = {}, []
    for code, sector in markets.items():
        path = prices_dir / f"{code}.parquet"
        if path.exists():
            price = load_daily(path)
            loaded[code] = (sector, price, daily_vol(price))
        else:
            missing.append(code)

    coverage = pd.DataFrame(
        [
            {"market": code, "sector": sector, "first": price.index[0].date(), "last": price.index[-1].date(),
             "days": len(price)}
            for code, (sector, price, _) in loaded.items()
        ]
    )
    coverage.to_csv(out_dir / "coverage.csv", index=False)
    market_years = sum(market_years_of(price, vol) for _, price, vol in loaded.values())

    summary: dict = {
        "markets_asked": len(markets),
        "markets_with_data": len(loaded),
        "missing": missing,
        "variants": {},
        "alarms": {},
        "by_sector": {},
    }
    for name, signal in VARIANTS.items():
        trades: list[Trade] = []
        for code, (sector, price, vol) in loaded.items():
            trades += build_trades(price, signal(price, vol), code, sector, vol)
        trades = [t for t in trades if pd.Timestamp(t.dates[0]) >= START]
        table = trades_table(trades)
        table["trade"] = range(len(table))  # key into paths.parquet
        variant_dir = out_dir / name
        variant_dir.mkdir(exist_ok=True)
        table.to_csv(variant_dir / "trades.csv", index=False)
        paths = pd.DataFrame(
            {
                "trade": np.concatenate([np.full(len(t.gain), i) for i, t in enumerate(trades)]),
                "date": np.concatenate([t.dates for t in trades]),
                "gain_R": np.concatenate([t.gain for t in trades]),
            }
        )
        paths.to_parquet(variant_dir / "paths.parquet", index=False)
        summary["variants"][name] = book_stats(trades, market_years)
        summary["alarms"][name] = naive_alarm_table(trades).to_dict(orient="records")
        summary["by_sector"][name] = {
            sector: book_stats([t for t in trades if t.sector == sector], 1.0)
            for sector in sorted(set(markets.values()))
        }
    (out_dir / "summary.json").write_text(json.dumps(summary, indent=1, default=str))
    return summary


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--prices", type=Path, required=True)
    parser.add_argument("--markets", type=Path, required=True)
    parser.add_argument("--out", type=Path, default=Path(".scratch/substitute-book"))
    args = parser.parse_args()
    summary = run(args.prices, read_market_list(args.markets), args.out)
    print(f"markets with data: {summary['markets_with_data']} of {summary['markets_asked']}")
    print(pd.DataFrame(summary["variants"]).T.round(2).to_string())


if __name__ == "__main__":
    main()
