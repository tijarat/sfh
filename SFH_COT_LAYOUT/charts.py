"""Step B: the four report charts, drawn only from this run's verified data.

  python charts.py --data <run>/data --out <run>/charts

Output is exactly 1500 x 420 px and is rendered at the size it occupies on the page
(150 x 42 mm), so a 7 pt label in the image is 7 pt on paper.
"""
import argparse
import datetime as dt
import json
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Rectangle  # noqa: E402

W_MM, H_MM = 150.0, 42.0
DPI = 254
FIGSIZE = (W_MM / 25.4, H_MM / 25.4)

NAVY = "#122E59"
BUY = "#16a34a"
SELL = "#dc2626"
PREV = "#93b4d8"
GRAY = "#64748b"
PALE = "#dbeafe"
PALE_RED = "#fee2e2"

NAMES = ["chart1_currency_strength.png", "chart2_cot_npi_comparison.png",
         "chart3_pair_separation.png", "chart4_technical_trade_plan.png"]

plt.rcParams.update({
    "font.family": "Arial",
    "font.size": 7,
    "axes.edgecolor": NAVY,
    "axes.labelcolor": NAVY,
    "xtick.color": NAVY,
    "ytick.color": NAVY,
    "axes.linewidth": 0.6,
    "xtick.major.width": 0.5,
    "ytick.major.width": 0.5,
})


def load(data_dir, name, required=True):
    path = os.path.join(data_dir, name)
    if not os.path.exists(path):
        if required:
            raise SystemExit(f"charts: missing {name} in {data_dir}")
        return None
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def canvas(left=0.075, top=0.70):
    fig = plt.figure(figsize=FIGSIZE)
    ax = fig.add_axes([left, 0.20, 0.985 - left, top])
    return fig, ax


def finish(fig, path):
    fig.savefig(path, dpi=DPI, facecolor="white")
    plt.close(fig)
    from PIL import Image
    with Image.open(path) as im:
        if im.size != (1500, 420):
            im.resize((1500, 420), Image.LANCZOS).save(path)
    print("  ", os.path.basename(path), "1500x420")


def short_date(iso):
    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
              "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    d = dt.date.fromisoformat(iso[:10])
    return f"{d.day} {months[d.month - 1]}"


def chart1(scores, out):
    rows = sorted(scores["scorecard"], key=lambda r: -r["final_score"])
    labels = [("USD*" if r.get("synthetic") else r["currency"]) for r in rows]
    vals = [r["final_score"] for r in rows]
    fig, ax = canvas()
    y = range(len(rows))
    ax.barh(list(y), vals, height=0.62,
            color=[BUY if v >= 0 else SELL for v in vals])
    ax.axvline(0, color=NAVY, linewidth=0.7)
    ax.set_yticks(list(y))
    ax.set_yticklabels(labels, fontsize=6.8)
    ax.invert_yaxis()
    ax.tick_params(axis="x", labelsize=6.5)
    ax.set_xlabel("Final Currency Score", fontsize=7)
    span = max(abs(min(vals)), abs(max(vals))) or 1
    ax.set_xlim(min(vals + [0]) - span * 0.16, max(vals + [0]) + span * 0.16)
    for yi, v in zip(y, vals):
        ax.text(v + (span * 0.012 if v >= 0 else -span * 0.012), yi, f"{v:+.2f}",
                va="center", ha="left" if v >= 0 else "right", fontsize=6.5,
                color=NAVY)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    ax.grid(axis="x", color="#e2e8f0", linewidth=0.5)
    ax.set_axisbelow(True)
    fig.text(0.008, 0.02, "* Synthetic USD", fontsize=5.6, color=GRAY)
    finish(fig, os.path.join(out, NAMES[0]))


def chart2(scores, out):
    rows = sorted(scores["scorecard"], key=lambda r: r["currency"])
    labels = [("USD\n(Synthetic)" if r.get("synthetic") else r["currency"])
              for r in rows]
    prev = [r["previous_npi"] for r in rows]
    cur = [r["current_npi"] for r in rows]
    fig, ax = canvas()
    x = list(range(len(rows)))
    w = 0.38
    b1 = ax.bar([i - w / 2 for i in x], prev, width=w, color=PREV,
                label=f"{short_date(scores['previous_as_of_date'])} (previous)")
    b2 = ax.bar([i + w / 2 for i in x], cur, width=w, color=NAVY,
                label=f"{short_date(scores['as_of_date'])} (current)")
    ax.axhline(0, color=NAVY, linewidth=0.7)
    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=6.5)
    ax.tick_params(axis="y", labelsize=6.5)
    ax.set_ylabel("NPI (%)", fontsize=7)
    ax.axhline(0, color=NAVY, linewidth=0.7)
    lo = min(prev + cur + [0])
    hi = max(prev + cur + [0])
    pad = (hi - lo) * 0.10 or 1
    ax.set_ylim(lo - pad, hi + pad)
    ax.legend(loc="upper right", fontsize=5.8, frameon=False, ncol=2,
              handlelength=1.2, columnspacing=1.0)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    ax.grid(axis="y", color="#e2e8f0", linewidth=0.5)
    ax.set_axisbelow(True)
    finish(fig, os.path.join(out, NAMES[1]))


def chart3(scores, out):
    rows = sorted(scores["pairs"], key=lambda p: -p["separation"])[:8]
    labels = [p["pair"] for p in rows]
    vals = [p["separation"] for p in rows]
    dirs = [p["implied_direction"] for p in rows]
    fig, ax = canvas(left=0.105)
    y = list(range(len(rows)))
    ax.barh(y, vals, height=0.62,
            color=[BUY if d == "BUY" else SELL for d in dirs])
    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=6.8)
    ax.invert_yaxis()
    ax.tick_params(axis="x", labelsize=6.5)
    ax.set_xlabel("Score Separation (absolute difference in final currency scores)",
                  fontsize=6.5)
    span = max(vals) or 1
    ax.set_xlim(0, span * 1.22)
    for yi, v, d in zip(y, vals, dirs):
        ax.text(v + span * 0.015, yi, f"{v:.2f}  {d}", va="center", ha="left",
                fontsize=6.5, color=NAVY, fontweight="bold")
    ax.set_xticks([])
    for side in ("top", "right", "bottom"):
        ax.spines[side].set_visible(False)
    finish(fig, os.path.join(out, NAMES[2]))


def as_candles(price):
    raw = (price.get("candles") or price.get("daily") or price.get("rows")
           or price.get("data") or [])
    out = []
    for r in raw:
        if isinstance(r, dict):
            t = r.get("t") or r.get("time") or r.get("date") or r.get("datetime")
            o = r.get("o", r.get("open"))
            h = r.get("h", r.get("high"))
            l = r.get("l", r.get("low"))
            c = r.get("c", r.get("close"))
        else:
            t, o, h, l, c = r[:5]
        if None in (t, o, h, l, c):
            continue
        try:
            ts = dt.datetime.fromisoformat(str(t).replace("Z", "+00:00"))
        except ValueError:
            ts = None
        out.append((ts, float(o), float(h), float(l), float(c)))
    return out[-60:]


def chart4(plan, price, out):
    path = os.path.join(out, NAMES[3])
    candles = as_candles(price) if price else []
    if not candles:
        fig = plt.figure(figsize=FIGSIZE)
        fig.text(0.5, 0.5, "Technical chart unavailable - verified OHLC data not obtained",
                 ha="center", va="center", fontsize=10, color=SELL)
        finish(fig, path)
        print("     WARNING: chart 4 is the unavailable note, not a price chart")
        return

    lv = plan["levels"]
    entry_lo, entry_hi = plan["entry_zone"]
    touch = lv["entry_zone_h4_double_touch"]["price"]
    stop = lv["stop_shelf_h4"]
    tp1 = lv["tp1_h4"]
    tp2 = lv.get("tp2_h4")
    direction = plan["direction"]
    stop_price = stop["price"] if isinstance(stop, dict) else stop
    tp1_price = tp1["price"] if isinstance(tp1, dict) else tp1
    tp2_price = (tp2.get("price") if isinstance(tp2, dict) else tp2) if tp2 else None

    fig, ax = canvas(top=0.66)
    ax.set_position([0.105, 0.20, 0.860, 0.66])
    bw = 0.62
    for i, (ts, o, h, l, c) in enumerate(candles):
        colour = BUY if c >= o else SELL
        ax.vlines(i, l, h, color=colour, linewidth=0.6)
        body_lo, body_hi = sorted((o, c))
        if body_hi - body_lo < (max(h - l for _, o2, h, l, c2 in candles) * 0.002):
            body_hi = body_lo + (h - l) * 0.01
        ax.add_patch(Rectangle((i - bw / 2, body_lo), bw, body_hi - body_lo,
                               facecolor=colour, edgecolor=colour, linewidth=0.4))

    pfmt = ".2f" if plan["pair"].endswith("JPY") else ".4f"
    ax.axhspan(entry_lo, entry_hi, color=PALE, zorder=0,
               label=f"Entry zone {entry_lo:{pfmt}}-{entry_hi:{pfmt}}")
    ax.hlines(touch, 0, len(candles) - 1, color=NAVY,
              linewidth=0.9, linestyles=(0, (4, 2)), label=f"H4 double touch {touch:{pfmt}}")
    ax.hlines(stop_price, 0, len(candles) - 1, color=SELL, linewidth=0.9,
              linestyles=(0, (2, 2)), label=f"Stop {stop_price:{pfmt}}")
    ax.hlines(tp1_price, 0, len(candles) - 1, color=BUY, linewidth=0.9,
              linestyles=(0, (5, 2)), label=f"TP1 {tp1_price:{pfmt}}")
    if tp2_price is not None:
        ax.hlines(tp2_price, 0, len(candles) - 1, color=BUY, linewidth=0.9,
                  linestyles=(0, (1, 2)), label=f"TP2 {tp2_price:{pfmt}}")

    levels = [entry_lo, entry_hi, touch, stop_price, tp1_price]
    if tp2_price is not None:
        levels.append(tp2_price)
    lows = [l for _, _, _, l, _ in candles] + levels
    highs = [h for _, _, h, _, _ in candles] + levels
    lo, hi = min(lows), max(highs)
    pad = (hi - lo) * 0.06
    ax.set_ylim(lo - pad, hi + pad)

    ticks = list(range(0, len(candles), max(1, len(candles) // 6)))
    if candles[-1][0] is not None:
        ax.set_xticks(ticks)
        ax.set_xticklabels([candles[i][0].strftime("%d %b") for i in ticks],
                           fontsize=6.2)
    else:
        ax.set_xticks([])
    ax.set_xlim(-1, len(candles))
    ax.tick_params(axis="y", labelsize=6.2)
    ax.set_ylabel(f"{plan['pair']} ({direction})", fontsize=6.8)
    ax.legend(loc="lower center", bbox_to_anchor=(0.5, 1.01), ncol=5,
              fontsize=5.2, frameon=False, handlelength=1.5, columnspacing=1.1,
              borderaxespad=0.0)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    ax.grid(axis="y", color="#e2e8f0", linewidth=0.5)
    ax.set_axisbelow(True)
    finish(fig, path)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True, help="this run's data folder")
    ap.add_argument("--out", required=True, help="this run's charts folder")
    args = ap.parse_args()

    data = os.path.abspath(args.data)
    out = os.path.abspath(args.out)
    if not os.path.isdir(data):
        raise SystemExit(f"data folder not found: {data}")
    os.makedirs(out, exist_ok=True)

    scores = load(data, "model_scores.json")
    plan = load(data, "trade_plan.json")
    price = load(data, "price_data.json", required=False)

    chart1(scores, out)
    chart2(scores, out)
    chart3(scores, out)
    chart4(plan, price, out)


if __name__ == "__main__":
    main()
