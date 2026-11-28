"""Retrieve NZDJPY OHLC from Yahoo Finance (fallback after Kraken DNS failure).

Saves data/raw/yahoo_<interval>.json for each interval and data/price_data.json
with completed candles, the current quote, and the source description.
"""
import json
import os
import urllib.request
import datetime as dt

HERE = os.path.dirname(os.path.abspath(__file__))
RUN = os.path.dirname(HERE)
DATA = os.path.join(RUN, "data")
RAW = os.path.join(DATA, "raw")
SYMBOL = "NZDJPY=X"
INTERVALS = [("1d", "2y"), ("1wk", "2y"), ("60m", "730d")]


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=90) as r:
        return json.loads(r.read().decode())


def load(sym, interval, rng):
    url = (f"https://query1.finance.yahoo.com/v8/finance/chart/{sym}"
           f"?range={rng}&interval={interval}")
    payload = fetch(url)
    path = os.path.join(RAW, f"yahoo_{interval}.json")
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(payload, fh)
    res = payload["chart"]["result"][0]
    stamps = res["timestamp"]
    q = res["indicators"]["quote"][0]
    bars = []
    for i, t in enumerate(stamps):
        o, h, l, c = q["open"][i], q["high"][i], q["low"][i], q["close"][i]
        if None in (o, h, l, c):
            continue
        bars.append({"t": t, "o": o, "h": h, "l": l, "c": c})
    return res["meta"], bars


def main():
    meta, daily = load(SYMBOL, "1d", "2y")
    _, weekly = load(SYMBOL, "1wk", "2y")
    _, hourly = load(SYMBOL, "60m", "730d")
    ymeta, _ = load("JPY=X", "1d", "5d")  # USDJPY for pip value
    usdjpy = ymeta["regularMarketPrice"]

    last_ts = meta["regularMarketTime"]
    def iso(ts):
        return dt.datetime.fromtimestamp(ts, dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    print("symbol", meta["symbol"], "tz", meta["exchangeTimezoneName"])
    print("quote", meta["regularMarketPrice"], "at", iso(last_ts), last_ts)
    print("USDJPY", usdjpy)
    print("daily", len(daily), iso(daily[0]["t"]), "->", iso(daily[-1]["t"]))
    print("weekly", len(weekly), iso(weekly[0]["t"]), "->", iso(weekly[-1]["t"]))
    print("hourly", len(hourly), iso(hourly[0]["t"]), "->", iso(hourly[-1]["t"]))
    print("last daily", daily[-1])
    print("last weekly", weekly[-1])
    print("last hourly", hourly[-3:])

    price = {
        "symbol": SYMBOL,
        "venue": ("Yahoo Finance NZDJPY=X composite quote (JPY per NZD); "
                  "not a broker quote"),
        "timezone": "UTC timestamps as returned by Yahoo (exchange tz "
                    f"{meta['exchangeTimezoneName']})",
        "latest_price": meta["regularMarketPrice"],
        "latest_price_time_utc": dt.datetime.fromtimestamp(
            last_ts, dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "usd_jpy": usdjpy,
        "daily": daily,
        "weekly": weekly,
        "hourly": hourly,
        "kraken_attempt": {
            "endpoint": "https://api.kraken.com/0/public/AssetPairs",
            "attempts": 2,
            "result": "DNS resolution failed (getaddrinfo / curl rc=6) on 2026-10-24",
            "conclusion": "Kraken unreachable; Yahoo used as the documented fallback",
        },
    }
    path = os.path.join(DATA, "price_data.json")
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(price, fh, indent=2)
    print("wrote", path)


if __name__ == "__main__":
    main()
