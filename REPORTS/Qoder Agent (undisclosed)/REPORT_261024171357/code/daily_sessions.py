"""Build the daily candle series that chart 4 plots, from the verified H4 bars.

A trading day runs 21:00 UTC D-1 to 21:00 UTC D, so a bar at 21:00 D belongs to the
day starting D-1. Grouping by (t - 21h).date() therefore labels each session with
its start date; the chart label is the trading day (start + 1 day).

The first session of each week has no Sunday 21:00 bar in the vendor feed and holds
five H4 bars instead of six, so five is the minimum. A session without its 17:00
bar is still forming and is dropped.

  python daily_sessions.py --data data/price_data.json
"""
import argparse
import datetime as dt
import json

ANCHOR_HOUR = 21


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True)
    args = ap.parse_args()

    with open(args.data, encoding="utf-8") as fh:
        price = json.load(fh)

    h4 = [dict(r) for r in price.get("candles_h4") or price["candles"]]

    tick = price["hourly"][-1]
    when = dt.datetime.fromtimestamp(tick["t"], dt.timezone.utc)
    if (when.hour == ANCHOR_HOUR and tick["o"] == tick["h"] == tick["l"] == tick["c"]
            and h4 and h4[-1]["t"][:13] == (when - dt.timedelta(hours=4)).strftime("%Y-%m-%dT%H")):
        last = h4[-1]
        last["c"] = tick["c"]
        last["h"] = max(last["h"], tick["c"])
        last["l"] = min(last["l"], tick["c"])
        last["close_merged"] = when.isoformat()

    sessions = {}
    for bar in h4:
        t = dt.datetime.fromisoformat(bar["t"]).replace(tzinfo=dt.timezone.utc)
        key = (t - dt.timedelta(hours=ANCHOR_HOUR)).date()
        sessions.setdefault(key, []).append((t, bar))

    candles = []
    for key in sorted(sessions):
        bars = sessions[key]
        has_close = any(t.hour == 17 for t, _ in bars)
        if len(bars) < 5 or not has_close:
            continue
        candles.append({
            "t": (key + dt.timedelta(days=1)).isoformat(),
            "o": bars[0][1]["o"],
            "h": max(b["h"] for _, b in bars),
            "l": min(b["l"] for _, b in bars),
            "c": bars[-1][1]["c"],
        })

    price["candles"] = candles
    price["chart_interval"] = "daily (21:00-21:00 UTC sessions, completed only)"
    with open(args.data, "w", encoding="utf-8") as fh:
        json.dump(price, fh)

    print("daily sessions:", len(candles), candles[0]["t"], "to", candles[-1]["t"])
    print("last sessions:", [(c["t"], round(c["c"], 3)) for c in candles[-3:]])


if __name__ == "__main__":
    main()
