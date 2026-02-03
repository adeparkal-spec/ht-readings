import pandas as pd


def summarize_results(df: pd.DataFrame) -> dict[str, str]:
    total_return = (df["equity"].iloc[-1] / df["equity"].iloc[0]) - 1
    win_rate = (df["returns"] > 0).mean()
    max_drawdown = _max_drawdown(df["equity"])

    return {
        "Total Return": f"{total_return:.2%}",
        "Win Rate (per bar)": f"{win_rate:.2%}",
        "Max Drawdown": f"{max_drawdown:.2%}",
        "Final Equity": f"{df['equity'].iloc[-1]:.2f}",
    }


def _max_drawdown(equity: pd.Series) -> float:
    running_max = equity.cummax()
    drawdown = (equity - running_max) / running_max
    return drawdown.min()
