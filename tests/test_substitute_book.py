import numpy as np
import pandas as pd

from nlp_wayfinder import substitute_book as sb


def _book():
    # Price goes up 1 a day for 30 days, then down 1 a day for 10 days.
    # Daily vol is fixed at 1 and R covers 4 days, so 1 R is a move of 2.
    steps = [1.0] * 30 + [-1.0] * 10
    price = pd.Series(100 + np.cumsum([0.0] + steps), index=pd.bdate_range("2001-01-01", periods=41))
    vol = pd.Series(1.0, index=price.index)
    position = pd.Series(1.0, index=price.index)
    position.iloc[25:] = -1.0  # long for 25 days, then short to the end
    return sb.build_trades(price, position, "TEST", "FX", vol, r_horizon_days=4)


def test_trades_follow_the_spec_terms():
    long, short = _book()
    assert (long.side, short.side) == (1, -1)
    assert not long.open and short.open
    # Long: 25 days of +0.5 R each. It passes 1 R on day 2 and peaks on its last day.
    assert long.real and long.past_1r_index == 2
    assert long.gain[-1] == 12.5 and long.best_index == 25
    assert long.dates[0] == np.datetime64("2001-01-01")
    # Short: loses 5 days, then wins 10 days. Peak gain is 2.5 R at the end.
    assert short.gain.min() == -2.5 and short.gain[-1] == 2.5

    table = sb.trades_table([long, short])
    assert list(table.columns[:9]) == sb.TRADE_COLUMNS
    assert table["real"].tolist() == [True, True]
    assert table["open"].tolist() == [False, True]


def test_alarm_after_best_day_is_true_and_on_best_day_is_false():
    dates = pd.bdate_range("2016-01-01", periods=8).to_numpy()
    gain = np.array([0.0, 0.5, 1.0, 2.0, 3.0, 2.5, 2.0, 1.5])  # passes 1 R at 2, peaks at 4
    trade = sb.Trade("TEST", "FX", 1, dates, gain, open=False)
    assert sb.period_of(trade) == "test"

    late = sb.fixed_delay_alarm([trade], 3)  # alarm at index 5, one day after the best day
    assert (late["true"], late["median_lag"], late["mean_R_per_alarm"]) == (1, 1.0, 1.0)
    early = sb.fixed_delay_alarm([trade], 2)  # alarm on the best day
    assert (early["true"], early["false"], early["mean_R_per_alarm"]) == (0, 1, 1.5)
    none = sb.fixed_delay_alarm([trade], 10)  # trade ended before the alarm
    assert none["alarms"] == 0 and none["recall"] == 0

    stats = sb.book_stats([trade], market_years=1.0)
    assert stats["median_days_best_to_last"] == 3
    assert stats["giveback_total"] == 0.5
    random = sb.random_day_alarm([trade], draws=500)
    assert abs(random["precision"] - 0.5) < 0.08  # 3 of the 6 days from index 2 to 7 are after the peak


def test_market_list_reader(tmp_path):
    path = tmp_path / "markets.md"
    path.write_text("# note\n\n## Equity (2)\nAAA, BBB*\n\n## FX (1)\nCCC\n")
    assert sb.read_market_list(path) == {"AAA": "Equity", "BBB": "Equity", "CCC": "FX"}
