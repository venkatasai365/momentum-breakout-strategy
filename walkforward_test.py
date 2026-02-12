import vectorbt as vbt

price = vbt.YFData.download(
    "SPY",
    start="2023-01-01",
    end="2025-12-31"
).get("Close")

train = price["2023":"2024"]
test = price["2025"]

entries_train = train > train.rolling(50).max().shift(1)
exits_train = train < train.rolling(20).min().shift(1)

pf_train = vbt.Portfolio.from_signals(train, entries_train, exits_train)

entries_test = test > test.rolling(50).max().shift(1)
exits_test = test < test.rolling(20).min().shift(1)

pf_test = vbt.Portfolio.from_signals(test, entries_test, exits_test)

print("\nTRAIN PERFORMANCE")
print(pf_train.stats())

print("\nTEST PERFORMANCE")
print(pf_test.stats())
