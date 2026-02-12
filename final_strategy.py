import vectorbt as vbt

# BEST PARAMETERS (update after optimization)
LOOKBACK = 50
EXIT = 20

price = vbt.YFData.download(
    "SPY",
    start="2023-01-01",
    end="2025-12-31"
).get("Close")

rolling_high = price.rolling(LOOKBACK).max()
rolling_low = price.rolling(EXIT).min()

entries = price > rolling_high.shift(1)
exits = price < rolling_low.shift(1)

portfolio = vbt.Portfolio.from_signals(
    price,
    entries,
    exits,
    init_cash=100_000,
    fees=0.001,
    slippage=0.001,
    freq="1D"
)

print("\n=== FINAL STRATEGY PERFORMANCE ===")
print(portfolio.stats())

fig = portfolio.plot()
fig.write_html("final_report.html")

print("\nSaved final_report.html")
