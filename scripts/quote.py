import sys
import json
import yfinance as yf
import argparse

def get_quote(tickers):
    data = {}
    
    for ticker in tickers:
        try:
            stock = yf.Ticker(ticker)
            
            # fast_info is fast but sometimes has delayed last_price during pre-market
            fast_info = stock.fast_info
            
            # Try to get detailed info first for accuracy (price, name, etc.)
            try:
                info = stock.info
                # currentPrice handles pre-market/live better than fast_info.last_price in some cases
                # regularMarketPrice is the most reliable "last traded price" during regular hours
                price = info.get('regularMarketPrice') or info.get('currentPrice') or fast_info.last_price
                prev_close = info.get('regularMarketPreviousClose') or fast_info.previous_close
                
                # Try to get explicit change fields first
                change = info.get('regularMarketChange')
                pct_change = info.get('regularMarketChangePercent')
                
                # If explicit change is missing, calculate it
                if (change is None or pct_change is None) and price is not None and prev_close is not None and prev_close != 0:
                    change = price - prev_close
                    pct_change = (change / prev_close) * 100
                
                name = info.get('shortName') or info.get('longName')
                currency = info.get('currency')
                market_cap = info.get('marketCap')
                day_high = info.get('dayHigh')
                day_low = info.get('dayLow')
                year_high = info.get('fiftyTwoWeekHigh')
                year_low = info.get('fiftyTwoWeekLow')
            except:
                # Fallback if .info fails
                price = fast_info.last_price
                prev_close = fast_info.previous_close
                
                change = 0
                pct_change = 0
                if price is not None and prev_close is not None and prev_close != 0:
                    change = price - prev_close
                    pct_change = (change / prev_close) * 100
                
                name = ticker
                currency = getattr(fast_info, 'currency', 'USD')
                market_cap = getattr(fast_info, 'market_cap', None)
                day_high = getattr(fast_info, 'day_high', None)
                day_low = getattr(fast_info, 'day_low', None)
                year_high = getattr(fast_info, 'year_high', None)
                year_low = getattr(fast_info, 'year_low', None)

            data[ticker] = {
                "symbol": ticker,
                "name": name,
                "price": price,
                "currency": currency,
                "change": change,
                "pct_change": pct_change,
                "market_cap": market_cap,
                "day_high": day_high,
                "day_low": day_low,
                "year_high": year_high,
                "year_low": year_low,
                "status": "success"
            }
        except Exception as e:
            data[ticker] = {
                "symbol": ticker,
                "status": "error",
                "error": str(e)
            }
    return data

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Fetch stock quotes.')
    parser.add_argument('tickers', metavar='T', type=str, nargs='+', help='Ticker symbols (e.g., AAPL 0700.HK 600519.SS)')
    args = parser.parse_args()

    quotes = get_quote(args.tickers)
    print(json.dumps(quotes, indent=2))
