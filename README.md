# Trading Simulator and Analyzer

Read historical closing prices from a CSV and calculate two indicators in C++: a **20-day moving average (DMA)** and a **14-period relative strength index (RSI)**. The Python helper downloads market data. This version prints indicator values for inspection.

## Run it

From the repository root, using the included `market_data.csv`:

```bash
c++ -std=c++17 simulator.cpp -o /tmp/trading-indicators
/tmp/trading-indicators
```

A verified run loaded **250 trading days** and printed:

```text
Date: 2023-02-01 | Price: $142.88 | DMA: $134.398 | RSI: 80.5164
```

## Read the code

- [simulator.cpp](simulator.cpp) loads the CSV and computes DMA and RSI.
- [data_fetcher.py](data_fetcher.py) downloads the price data.

The moving average updates a running sum as its window advances. RSI compares smoothed average gains and losses. The checked version ends at indicator calculation. Strategy rules, simulated trades, and performance reporting would be separate additions.
