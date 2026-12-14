"""Delayed intraday prices for the page.

Runs every ~5 minutes during Indian market hours (see .github/workflows/quotes.yml)
and writes docs/quotes.json. The page reads that file about once a minute.
Prices come from Yahoo Finance and are DELAYED: expect a lag of several minutes
(Yahoo's own delay plus the schedule gap). They are not tick-by-tick live prices.
"""
import datetime as dt
import json
import os
import sys
from pathlib import Path

HERE = Path(__file__).parent
IST = dt.timezone(dt.timedelta(hours=5, minutes=30))


def market_open_now(now=None):
    """Mon-Fri, 09:10 to 15:45 IST (a little wider than the 09:15-15:30 session)."""
    now = now or dt.datetime.now(IST)
    if now.weekday() >= 5:
        return False
    minutes = now.hour * 60 + now.minute
    return 9 * 60 + 10 <= minutes <= 15 * 60 + 45


def load_universe_prices(path=HERE / "docs" / "data.json"):
    data = json.loads(Path(path).read_text())
    return {r["symbol"]: r["price"] for r in data["short"]}  # last daily close per stock


def make_quotes(last_prices, prev_close, now=None, last_bar=None):
    """last_prices: {symbol: latest price}. Returns the dict that is saved as quotes.json."""
    now = now or dt.datetime.now(IST)
    prices = {}
    for s, p in last_prices.items():
        prev = prev_close.get(s)
        if p and p > 0 and prev:
            prices[s] = {"p": round(float(p), 2), "c": round(float(p) / prev - 1, 4)}
    return {
        "as_of": now.isoformat(timespec="seconds"),
        "last_bar": last_bar,
        "prices": prices,
    }


def fetch_latest(symbols, chunk=100):
    import yfinance as yf

    out, last_bar = {}, None
    for i in range(0, len(symbols), chunk):
        part = symbols[i : i + chunk]
        try:
            data = yf.download(
                [s + ".NS" for s in part],
                period="1d",
                interval="1m",
                group_by="ticker",
                progress=False,
                threads=True,
                auto_adjust=True,
            )
        except Exception:
            continue
        for s in part:
            try:
                col = data[s + ".NS"]["Close"].dropna()
            except KeyError:
                continue
            if len(col):
                out[s] = float(col.iloc[-1])
                ts = col.index[-1].isoformat()
                if last_bar is None or ts > last_bar:
                    last_bar = ts
    return out, last_bar


def main():
    if os.environ.get("FORCE") != "1" and not market_open_now():
        print("Market is closed - nothing to do.")
        return
    prev = load_universe_prices()
    latest, last_bar = fetch_latest(sorted(prev))
    if len(latest) < 10:
        sys.exit(f"Only {len(latest)} prices came back - keeping the old quotes file.")
    quotes = make_quotes(latest, prev, last_bar=last_bar)
    (HERE / "docs" / "quotes.json").write_text(json.dumps(quotes, separators=(",", ":")))
    print(f"Saved {len(quotes['prices'])} prices at {quotes['as_of']}")


if __name__ == "__main__":
    main()
