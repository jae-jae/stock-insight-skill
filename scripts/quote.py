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
                
                # Check Market State (Pre/Post/Regular)
                # Yahoo often provides 'preMarketPrice' and 'postMarketPrice'
                pre_price = info.get('preMarketPrice')
                post_price = info.get('postMarketPrice')
                reg_price = info.get('regularMarketPrice')
                
                # Determine which price to show based on availability and logic
                # Priority: Post > Pre > Regular (assuming we want the absolute latest trade)
                # But we should label it.
                
                price = reg_price
                market_state = "Regular"
                
                # If we have post-market data and it's different from regular, use it
                if post_price and post_price != reg_price:
                    price = post_price
                    market_state = "After-hours"
                elif pre_price and pre_price != reg_price and pre_price is not None:
                     # Check if pre-market is actually 'current' (sometimes it's stale from yesterday morning?)
                     # Usually yahoo clears it. Let's assume if it's there, it's relevant.
                     price = pre_price
                     market_state = "Pre-market"
                elif info.get('currentPrice') and info.get('currentPrice') != reg_price:
                     # Fallback for other markets or weird states
                     price = info.get('currentPrice')
                     # market_state = "Live" # Keep as Regular unless we know better
                
                # If we fallback to fast_info.last_price later, it might be live too.

                prev_close = info.get('regularMarketPreviousClose') or fast_info.previous_close
                
                # Check for explicit change fields in info to avoid calculation errors
                # sometimes calculation (price - prev_close) has floating point issues or mismatches
                change = info.get('regularMarketChange')
                pct_change = info.get('regularMarketChangePercent')
                
                # If we are in Pre/Post market, we must recalculate change relative to regular close
                if market_state != "Regular" and price and prev_close:
                    change = price - prev_close
                    pct_change = (change / prev_close) * 100
                
                # If explicit fields are missing, calculate
                if (change is None or pct_change is None) and price and prev_close:
                    change = price - prev_close
                    pct_change = (change / prev_close) * 100
                elif pct_change is not None and market_state == "Regular":
                     pass

                name = info.get('shortName') or info.get('longName')
                currency = info.get('currency')
                market_cap = info.get('marketCap')
                day_high = info.get('dayHigh')
                day_low = info.get('dayLow')
                year_high = info.get('fiftyTwoWeekHigh')
                year_low = info.get('fiftyTwoWeekLow')
                
            except Exception:
                # Fallback to fast_info if .info fails
                price = fast_info.last_price
                prev_close = fast_info.previous_close
                market_state = "Live" # fast_info is usually live
                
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
                "market_state": market_state,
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
