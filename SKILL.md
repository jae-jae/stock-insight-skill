---
name: stock-insight
description: Use when the user asks for real-time stock quotes, price checks, market data, or financial summaries for specific companies or tickers.
---

# Stock Insight

## Overview

This skill provides real-time stock market data using the `yfinance` Python library. It can fetch prices, changes, and basic fundamentals for stocks in US, HK, CN, and other markets supported by Yahoo Finance.

## Usage

### Fetching Quotes

Use the `scripts/quote.py` script to fetch data for one or more tickers.

```bash
python3 /Users/j/.openclaw/skills/stock-insight/scripts/quote.py TICKER [TICKER ...]
```

### Ticker Suffixes

*   **US Markets**: No suffix (e.g., `AAPL`, `NVDA`, `TSLA`)
*   **Hong Kong**: `.HK` (e.g., `0700.HK` for Tencent, `06809.HK` for Montage Tech)
*   **Shanghai (A-Share)**: `.SS` (e.g., `600519.SS` for Moutai, `688008.SS` for Montage Tech A)
*   **Shenzhen (A-Share)**: `.SZ` (e.g., `000001.SZ`)

### Example Output

```json
{
  "06809.HK": {
    "symbol": "06809.HK",
    "name": "MONTAGE TECH",
    "price": 106.89,
    "currency": "HKD",
    "change": -5.5,
    "pct_change": -4.89,
    "status": "success"
  }
}
```

## Common Mistakes

*   **Wrong Suffix**: Forgetting `.HK` or `.SS` will often fail or return a different US OTC stock. Always check if the user implies a specific market (e.g., "A-share" -> .SS/.SZ, "Hong Kong" -> .HK).
*   **Delay**: Data may be delayed by 15-20 minutes depending on the exchange.
