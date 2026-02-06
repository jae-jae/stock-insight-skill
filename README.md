# Stock Insight Skill for OpenClaw

This is a skill for [OpenClaw](https://github.com/openclaw/openclaw) that allows agents to fetch real-time stock market data using the `yfinance` Python library.

## Features

- **Real-time Quotes**: Fetch live prices for US, HK, CN, TW and other global markets.
- **Multi-Market Support**: Automatically handles suffix logic (e.g., `.HK`, `.SS`, `.TW`).
- **Detailed Metrics**: Returns price, change, percentage change, market cap, and day/year range.
- **Resilient Fetching**: Fallback logic to handle Yahoo Finance's data inconsistencies (e.g., pre-market vs. regular close).

## Installation

1. Clone this repository into your OpenClaw skills directory:
   ```bash
   cd ~/.openclaw/skills
   git clone https://github.com/jae-jae/stock-insight-skill.git stock-insight
   ```

2. Install the required Python dependencies:
   ```bash
   pip3 install -r requirements.txt
   ```

## Usage

**In OpenClaw**:
The agent will automatically detect the skill when you ask for stock prices.
> "What's the price of NVDA?"
> "Check 0700.HK and Moutai."

**Manual Execution**:
```bash
python3 scripts/quote.py AAPL MSFT 0700.HK
```

## Structure

```
.
├── SKILL.md            # The instruction file for OpenClaw agents
├── scripts/
│   └── quote.py        # Python script that fetches data via yfinance
├── requirements.txt    # Python dependencies
└── README.md
```

## License

MIT
