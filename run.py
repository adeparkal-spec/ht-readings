import argparse
from pathlib import Path

import pandas as pd

from xauusd_robot.reporting import summarize_results
from xauusd_robot.strategy import StrategyConfig, run_strategy


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Educational XAUUSD strategy runner.")
    parser.add_argument("--data", required=True, help="Path to CSV file with OHLCV data.")
    parser.add_argument("--initial-cash", type=float, default=10_000.0)
    parser.add_argument("--fast-window", type=int, default=10)
    parser.add_argument("--slow-window", type=int, default=30)
    parser.add_argument("--risk-per-trade", type=float, default=0.01)
    parser.add_argument("--stop-loss-pct", type=float, default=0.01)
    parser.add_argument("--take-profit-pct", type=float, default=0.02)
    parser.add_argument("--transaction-cost-bps", type=float, default=1.0)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    data_path = Path(args.data)
    if not data_path.exists():
        raise SystemExit(f"Data file not found: {data_path}")

    df = pd.read_csv(data_path)
    config = StrategyConfig(
        initial_cash=args.initial_cash,
        fast_window=args.fast_window,
        slow_window=args.slow_window,
        risk_per_trade=args.risk_per_trade,
        stop_loss_pct=args.stop_loss_pct,
        take_profit_pct=args.take_profit_pct,
        transaction_cost_bps=args.transaction_cost_bps,
    )
    results = run_strategy(df, config)
    summary = summarize_results(results)

    print("\n=== Strategy Summary ===")
    for key, value in summary.items():
        print(f"{key}: {value}")


if __name__ == "__main__":
    main()
