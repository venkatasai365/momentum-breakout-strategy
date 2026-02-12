import vectorbt as vbt
import numpy as np
import pandas as pd

print("Downloading data...")

price = vbt.YFData.download(
    "SPY",
    start="2023-01-01",
    end="2025-12-31"
).get("Close")

price = price.asfreq("1D").ffill()

lookbacks = range(10, 60, 5)
exits = range(5, 30, 5)

results = []

print("Running optimization...")

for lb in lookbacks:
    for ex in exits:

        rolling_high = price.rolling(lb).max()
        rolling_low = price.rolling(ex).min()

        # relaxed breakout logic
        entries = price >= rolling_high.shift(1)
        exits_signal = price <= rolling_low.shift(1)

        portfolio = vbt.Portfolio.from_signals(
            price,
            entries,
            exits_signal,
            init_cash=100_000,
            freq="1D"
        )

        sharpe = portfolio.sharpe_ratio()
        trades = portfolio.trades.count()

        # keep even mediocre strategies (debug first!)
        if np.isfinite(sharpe):

            results.append({
                "lookback": lb,
                "exit": ex,
                "sharpe": float(sharpe),
                "trades": int(trades)
            })

# convert safely
results_df = pd.DataFrame(results)

if results_df.empty:
    print("\n⚠️ No valid strategies found!")
    exit()

top = results_df.sort_values("sharpe", ascending=False).head(5)

print("\n=== TOP OPTIMIZATION RESULTS ===")
print(top)

results_df.to_csv("optimization_results.csv", index=False)

print("\nSaved optimization_results.csv")
