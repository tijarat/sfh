"""Select the candle series that chart 4 plots.

The build caption names the interval as daily candles, so chart 4 must receive the
completed 21:00-to-21:00 UTC daily sessions. The H4 bars stay in price_data.json
under "candles_h4" because the trade-plan levels were measured on them.

  python chart_input.py --data data/price_data.json
"""
import argparse
import json


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True)
    args = ap.parse_args()

    with open(args.data, encoding="utf-8") as fh:
        price = json.load(fh)

    if "candles_h4" not in price:
        price["candles_h4"] = price["candles"]

    price["candles"] = [
        {"t": r["date"], "o": r["o"], "h": r["h"], "l": r["l"], "c": r["c"]}
        for r in price["daily_fx"]
    ]
    price["chart_interval"] = "daily (21:00-21:00 UTC sessions, completed only)"

    with open(args.data, "w", encoding="utf-8") as fh:
        json.dump(price, fh)

    print("chart candles:", len(price["candles"]), "daily sessions,",
          price["candles"][0]["t"], "to", price["candles"][-1]["t"])
    print("H4 bars kept:", len(price["candles_h4"]))


if __name__ == "__main__":
    main()
