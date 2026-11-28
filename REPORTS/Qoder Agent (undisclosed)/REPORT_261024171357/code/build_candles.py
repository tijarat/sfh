"""Build H4 and FX-day candles from the Yahoo 60m series, plus structural levels.

H4 grid is anchored at 21:00 UTC (17:00 New York), the FX rollover. Daily candles
aggregate the same H4 bars into 21:00-to-21:00 UTC days. Incomplete final slots are
dropped: every returned candle is fully elapsed at the 2026-10-23 21:00 UTC close.

Writes data/price_data.json (candles = H4), data/candles_analysis.json (diagnostics).
"""
import datetime as dt
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
RUN = os.path.dirname(HERE)
DATA = os.path.join(RUN, "data")
ANCHOR_HOUR = 21  # FX rollover, UTC


def from_ts(t):
    return dt.datetime.fromtimestamp(t, dt.timezone.utc)


def to_iso(d):
    return d.strftime("%Y-%m-%dT%H:%M:%S")


def main():
    with open(os.path.join(DATA, "price_data.json"), encoding="utf-8") as fh:
        price = json.load(fh)
    hourly = [b for b in price["hourly"] if b["h"] is not None]
    anchor = dt.datetime(1970, 1, 1, ANCHOR_HOUR, tzinfo=dt.timezone.utc)
    slots = {}
    for b in hourly:
        t = from_ts(b["t"])
        index = int((t - anchor).total_seconds() // (4 * 3600))
        slots.setdefault(index, []).append(b)

    h4 = []
    for index in sorted(slots):
        bars = slots[index]
        if len(bars) < 4:
            continue  # incomplete H4 slot (partial session edge)
        start = anchor + dt.timedelta(hours=4 * index)
        h4.append({"t": to_iso(start), "o": bars[0]["o"],
                   "h": max(x["h"] for x in bars), "l": min(x["l"] for x in bars),
                   "c": bars[-1]["c"], "bars": len(bars)})

    days = {}
    for b in h4:
        d = dt.datetime.fromisoformat(b["t"])
        day = (d - dt.timedelta(hours=ANCHOR_HOUR)).date()
        days.setdefault(day.isoformat(), []).append(b)
    daily = []
    for day in sorted(days):
        bars = days[day]
        if len(bars) < 6:
            continue  # a full FX day has six H4 bars
        daily.append({"date": day, "o": bars[0]["o"],
                      "h": max(x["h"] for x in bars),
                      "l": min(x["l"] for x in bars), "c": bars[-1]["c"]})

    swing_h = []
    swing_l = []
    for i in range(2, len(h4) - 2):
        w = h4[i - 2:i + 3]
        if h4[i]["h"] == max(x["h"] for x in w):
            swing_h.append({"t": h4[i]["t"], "price": h4[i]["h"]})
        if h4[i]["l"] == min(x["l"] for x in w):
            swing_l.append({"t": h4[i]["t"], "price": h4[i]["l"]})

    price["candles"] = h4
    price["daily_fx"] = daily
    price["h4_note"] = ("H4 aggregated from Yahoo 60m bars anchored at 21:00 UTC; "
                        "incomplete slots dropped")
    with open(os.path.join(DATA, "price_data.json"), "w", encoding="utf-8") as fh:
        json.dump(price, fh, indent=2)

    analysis = {"h4_count": len(h4), "daily_count": len(daily),
                "swing_highs": swing_h[-12:], "swing_lows": swing_l[-12:],
                "last_h4": h4[-6:], "last_daily": daily[-10:]}
    with open(os.path.join(DATA, "candles_analysis.json"), "w", encoding="utf-8") as fh:
        json.dump(analysis, fh, indent=2)

    print("H4 bars:", len(h4), h4[0]["t"], "->", h4[-1]["t"])
    print("FX days:", len(daily), daily[0]["date"], "->", daily[-1]["date"])
    print("\nlast 10 FX days:")
    for b in daily[-10:]:
        print(" ", b["date"], f"{b['o']:.3f} {b['h']:.3f} {b['l']:.3f} {b['c']:.3f}")
    print("\nlast 12 H4:")
    for b in h4[-12:]:
        print(" ", b["t"], f"{b['o']:.3f} {b['h']:.3f} {b['l']:.3f} {b['c']:.3f}")
    print("\nrecent H4 swing highs:")
    for s in swing_h[-6:]:
        print(" ", s["t"], f"{s['price']:.3f}")
    print("recent H4 swing lows:")
    for s in swing_l[-6:]:
        print(" ", s["t"], f"{s['price']:.3f}")


if __name__ == "__main__":
    main()
