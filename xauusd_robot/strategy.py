from dataclasses import dataclass

import pandas as pd


@dataclass(frozen=True)
class StrategyConfig:
    initial_cash: float
    fast_window: int
    slow_window: int
    risk_per_trade: float
    stop_loss_pct: float
    take_profit_pct: float
    transaction_cost_bps: float


def _validate_columns(df: pd.DataFrame) -> None:
    required = {"timestamp", "open", "high", "low", "close", "volume"}
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {', '.join(sorted(missing))}")


def _validate_config(config: StrategyConfig) -> None:
    if config.initial_cash <= 0:
        raise ValueError("initial_cash must be positive.")
    if config.fast_window <= 0 or config.slow_window <= 0:
        raise ValueError("fast_window and slow_window must be positive.")
    if config.fast_window >= config.slow_window:
        raise ValueError("fast_window must be smaller than slow_window.")
    if not 0 < config.risk_per_trade <= 1:
        raise ValueError("risk_per_trade must be between 0 and 1.")
    if config.stop_loss_pct <= 0 or config.take_profit_pct <= 0:
        raise ValueError("stop_loss_pct and take_profit_pct must be positive.")
    if config.transaction_cost_bps < 0:
        raise ValueError("transaction_cost_bps cannot be negative.")


def _compute_signals(df: pd.DataFrame, fast_window: int, slow_window: int) -> pd.DataFrame:
    df = df.copy()
    df["fast_ma"] = df["close"].rolling(window=fast_window).mean()
    df["slow_ma"] = df["close"].rolling(window=slow_window).mean()
    df["signal"] = 0
    df.loc[df["fast_ma"] > df["slow_ma"], "signal"] = 1
    df.loc[df["fast_ma"] < df["slow_ma"], "signal"] = -1
    return df


def run_strategy(df: pd.DataFrame, config: StrategyConfig) -> pd.DataFrame:
    _validate_columns(df)
    _validate_config(config)
    df = df.sort_values("timestamp").reset_index(drop=True)
    df = _compute_signals(df, config.fast_window, config.slow_window)

    cash = config.initial_cash
    position = 0.0
    entry_price = None
    equity_curve = []
    positions = []

    for _, row in df.iterrows():
        price = row["close"]
        signal = row["signal"]

        if position > 0 and entry_price is not None:
            stop_price = entry_price * (1 - config.stop_loss_pct)
            take_price = entry_price * (1 + config.take_profit_pct)
            if price <= stop_price or price >= take_price:
                cash += position * price
                cash -= _transaction_cost(position, price, config.transaction_cost_bps)
                position = 0.0
                entry_price = None

        if signal == 1 and position <= 0:
            risk_amount = cash * config.risk_per_trade
            size = risk_amount / price
            cash -= size * price
            cash -= _transaction_cost(size, price, config.transaction_cost_bps)
            position = size
            entry_price = price
        elif signal == -1 and position > 0:
            cash += position * price
            cash -= _transaction_cost(position, price, config.transaction_cost_bps)
            position = 0.0
            entry_price = None

        equity = cash + position * price
        equity_curve.append(equity)
        positions.append(position)

    df["equity"] = equity_curve
    df["returns"] = df["equity"].pct_change().fillna(0)
    df["position"] = positions
    return df


def _transaction_cost(size: float, price: float, cost_bps: float) -> float:
    return size * price * (cost_bps / 10_000)
