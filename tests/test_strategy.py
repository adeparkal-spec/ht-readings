import pandas as pd
import pytest

from xauusd_robot.strategy import StrategyConfig, run_strategy


def _sample_df() -> pd.DataFrame:
    return pd.DataFrame(
        {
            "timestamp": pd.date_range("2024-01-01", periods=5, freq="H"),
            "open": [100, 101, 102, 103, 104],
            "high": [101, 102, 103, 104, 105],
            "low": [99, 100, 101, 102, 103],
            "close": [100, 101, 102, 103, 104],
            "volume": [1000, 1100, 900, 1200, 1300],
        }
    )


def test_run_strategy_adds_expected_columns() -> None:
    df = _sample_df()
    config = StrategyConfig(
        initial_cash=10_000,
        fast_window=2,
        slow_window=3,
        risk_per_trade=0.1,
        stop_loss_pct=0.01,
        take_profit_pct=0.02,
        transaction_cost_bps=1.0,
    )
    result = run_strategy(df, config)
    assert {"equity", "returns", "position"}.issubset(result.columns)


def test_invalid_config_raises() -> None:
    df = _sample_df()
    config = StrategyConfig(
        initial_cash=10_000,
        fast_window=5,
        slow_window=3,
        risk_per_trade=0.1,
        stop_loss_pct=0.01,
        take_profit_pct=0.02,
        transaction_cost_bps=1.0,
    )
    with pytest.raises(ValueError, match="fast_window"):
        run_strategy(df, config)
