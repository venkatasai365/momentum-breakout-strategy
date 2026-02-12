print("SCRIPT STARTED")

import vectorbt as vbt
import pandas as pd
import numpy as np

try:
    print("Downloading data...")

    price = vbt.YFData.download(
        "SPY",
        start="2023-01-01",
        end="2025-12-31"
    ).get("Close")

    print("Data downloaded:")
    print(price.tail())

    print("Building breakout strategy...")

    lookback = 50
    exit_lookback = 20

    rolling_high = price.rolling(lookback).max()
    rolling_low = price.rolling(exit_lookback).min()

    entries = price > rolling_high.shift(1)
    exits = price < rolling_low.shift(1)

    print("Running portfolio simulation...")

    portfolio = vbt.Portfolio.from_signals(
        price,
        entries,
        exits,
        init_cash=100_000
    )

    print("Portfolio created successfully")

    print("\n===== PERFORMANCE METRICS =====")

    stats = portfolio.stats()
    print(stats)

    print("\nSaving HTML report...")

    fig = portfolio.plot()
    fig.write_html("momentum_report.html")

    print("Report saved as momentum_report.html")

except Exception as e:
    print("\nERROR OCCURRED:")
    print(e)
