# XAUUSD Robot (Educational Starter)

This repository provides an **educational starter** for building a systematic XAUUSD strategy.
It does **not** promise profits or any level of accuracy, and it does **not** place live trades.
You must validate, backtest, and comply with your broker's rules before using any automation.

## What it does
- Reads XAUUSD OHLCV data from a CSV you supply.
- Computes a simple moving-average crossover signal.
- Generates a trade plan and a simulated P&L report.

## What it does **not** do
- It does **not** fetch live market data.
- It does **not** connect to a broker.
- It does **not** guarantee profitable trading.

## Getting started

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

python run.py --data data/xauusd_sample.csv --initial-cash 10000
```

Optional strategy knobs:
- `--stop-loss-pct` (default 0.01)
- `--take-profit-pct` (default 0.02)
- `--transaction-cost-bps` (default 1.0)

## CSV format
The CSV must include the following columns:
- `timestamp` (ISO8601 or any pandas-parseable time)
- `open`, `high`, `low`, `close` (float)
- `volume` (float/int)

## Files
- `run.py` - CLI entry point.
- `xauusd_robot/strategy.py` - signal generation and trade simulation.
- `xauusd_robot/reporting.py` - summary metrics.
- `data/xauusd_sample.csv` - tiny sample dataset for smoke testing.

## Disclaimer
Trading involves significant risk. This code is for educational purposes only and is **not**
financial advice. Past performance is not indicative of future results.
