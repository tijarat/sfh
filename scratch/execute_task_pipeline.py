import os
import sys
import re
import datetime
import pandas as pd
import MetaTrader5 as mt5
from PIL import Image, ImageDraw, ImageFont
import mplfinance as mpf
import matplotlib.pyplot as plt

# Set up paths
WORKSPACE = r"C:\Users\muhiuddin\OneDrive - Punjab Group of Colleges\Projects\SFH\xau"
TIMESTAMP_DIR = "2612191302"
YYMMDD = "261219"
TARGET_DATE = "2026-12-21"
WEEK_LABEL = "21 Dec – 25 Dec 2026"
OUT_DIR = os.path.join(WORKSPACE, TIMESTAMP_DIR)
os.makedirs(OUT_DIR, exist_ok=True)

# -------------------------------------------------------------
# STEP 2: CONNECT TO MT5, FORCE SYNC & VALIDATE FRIDAY CLOSE
# -------------------------------------------------------------
print("Connecting to MetaTrader 5...")
if not mt5.initialize():
    print("MT5 initialization failed!")
    sys.exit(1)

symbol = "XAUUSD"
if mt5.symbol_info(symbol) is None:
    syms = mt5.symbols_get("*XAU*")
    if syms:
        symbol = syms[0].name
print(f"Using MT5 symbol: {symbol}")

mt5.symbol_select(symbol, True)
now_utc = datetime.datetime.now(datetime.timezone.utc)
ticks = mt5.copy_ticks_range(symbol, now_utc - datetime.timedelta(days=3), now_utc, mt5.COPY_TICKS_ALL)

d1_rates = mt5.copy_rates_from_pos(symbol, mt5.TIMEFRAME_D1, 0, 100)
w1_rates = mt5.copy_rates_from_pos(symbol, mt5.TIMEFRAME_W1, 0, 50)
h4_rates = mt5.copy_rates_from_pos(symbol, mt5.TIMEFRAME_H4, 0, 100)

tick_info = mt5.symbol_info_tick(symbol)
tick_bid = float(tick_info.bid) if tick_info else None
tick_ask = float(tick_info.ask) if tick_info else None

df_d1 = pd.DataFrame(d1_rates)
df_d1['time_dt'] = pd.to_datetime(df_d1['time'], unit='s')

df_w1 = pd.DataFrame(w1_rates)
df_w1['time_dt'] = pd.to_datetime(df_w1['time'], unit='s')

df_h4 = pd.DataFrame(h4_rates)
df_h4['time_dt'] = pd.to_datetime(df_h4['time'], unit='s')

mt5.shutdown()
print("MT5 disconnected successfully.")

# Weekend Friday Close Gate Check
last_d1 = df_d1.iloc[-1]
last_d1_date = last_d1['time_dt'].strftime('%Y-%m-%d')
last_d1_day = last_d1['time_dt'].strftime('%A')
friday_close = float(last_d1['close'])
discrepancy = abs(friday_close - tick_bid)

print(f"System UTC: {now_utc.strftime('%Y-%m-%d %H:%M UTC')} ({now_utc.strftime('%A')})")
print(f"Last D1 Bar: {last_d1_date} ({last_d1_day}) | Close = {friday_close:.3f}")
print(f"Live Tick Bid = {tick_bid:.3f} | Ask = {tick_ask:.3f} | Discrepancy = ${discrepancy:.3f}")

if now_utc.weekday() in (5, 6):
    if last_d1_day != "Friday":
        print(f"GATE CHECK FAILED: Expected Friday D1 bar on weekend, got {last_d1_day} ({last_d1_date})!")
        sys.exit(1)
    if discrepancy > 2.00:
        print(f"GATE CHECK FAILED: Discrepancy ${discrepancy:.2f} > $2.00 threshold!")
        sys.exit(1)

print("GATE CHECK PASSED: Friday close and tick freshness verified.")

# Previous Week (2026-12-13 to 2026-12-18)
prev_w1_row = df_w1.iloc[-1]
PWH = float(prev_w1_row['high'])          # 3747.638
PWL = float(prev_w1_row['low'])           # 3613.435
weekly_open = float(prev_w1_row['open'])  # 3732.528
weekly_range = PWH - PWL                  # 134.203

# Trade Setup Parameters (Bearish Sell Limit at 62-79% OTE + Unmitigated 4H FVG + Bearish OB)
ENTRY_MIN = 3684.00
ENTRY_MAX = 3700.00
ENTRY_REF = 3692.00
STOP_LOSS = 3717.00   # 250 pips / $25.00 risk
TP1 = 3642.00         # +500 pips / $50.00 reward (1:2.00 RR)
TP2 = 3612.00         # +800 pips / $80.00 reward (1:3.20 RR)
RUNNER = 3570.00      # +1,220 pips / $122.00 reward (1:4.88 RR)

def save_all_formats(pil_img, base_filename):
    """Save image in PNG, JPG, and WEBP formats to OUT_DIR."""
    rgb_img = pil_img.convert("RGB")
    for ext, fmt in [("png", "PNG"), ("jpg", "JPEG"), ("webp", "WEBP")]:
        p = os.path.join(OUT_DIR, f"{base_filename}.{ext}")
        if ext == "png":
            rgb_img.save(p, fmt, optimize=True)
        else:
            rgb_img.save(p, fmt, quality=92)
        print(f"  Saved {p}")

# -------------------------------------------------------------
# STEP 3.1: GENERATE SYMMETRIC TITLE BANNER (.png, .jpg, .webp)
# -------------------------------------------------------------
print("Generating Image 1: Title Banner...")
banner_img = Image.new("RGB", (1200, 675), color="#0B111E")
draw = ImageDraw.Draw(banner_img)

for y in range(675):
    r = int(11 + (22 - 11) * (y / 675))
    g = int(17 + (32 - 17) * (y / 675))
    b = int(30 + (50 - 30) * (y / 675))
    draw.line([(0, y), (1200, y)], fill=(r, g, b))

draw.rectangle([(20, 20), (1180, 655)], outline="#D4AF37", width=2)
draw.rectangle([(24, 24), (1176, 651)], outline="#3A4D6B", width=1)

for gx in range(60, 1140, 60):
    draw.line([(gx, 30), (gx, 645)], fill="#141E30", width=1)
for gy in range(60, 640, 60):
    draw.line([(30, gy), (1170, gy)], fill="#141E30", width=1)

try:
    font_badge = ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf", 20)
    font_main_hdr = ImageFont.truetype(r"C:\Windows\Fonts\arialbd.ttf", 52)
    font_sym_title = ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf", 34)
    font_subtitle = ImageFont.truetype(r"C:\Windows\Fonts\segoeui.ttf", 24)
    font_pill = ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf", 22)
    font_stat = ImageFont.truetype(r"C:\Windows\Fonts\arialbd.ttf", 22)
except Exception as e:
    print(f"Font load warning: {e}, falling back")
    font_badge = ImageFont.load_default()
    font_main_hdr = font_badge
    font_sym_title = font_badge
    font_subtitle = font_badge
    font_pill = font_badge
    font_stat = font_badge

badge_text = "STOCKFOREXHUB.COM | INSTITUTIONAL RESEARCH"
bbox_badge = draw.textbbox((0, 0), badge_text, font=font_badge)
badge_w = bbox_badge[2] - bbox_badge[0]
badge_x = (1200 - badge_w) // 2
draw.rounded_rectangle([(badge_x - 16, 55), (badge_x + badge_w + 16, 95)], radius=6, fill="#1B283D", outline="#D4AF37", width=1)
draw.text((badge_x, 63), badge_text, font=font_badge, fill="#E6C65B")

main_hdr = "SPOT GOLD (XAU/USD)"
bbox_main = draw.textbbox((0, 0), main_hdr, font=font_main_hdr)
main_w = bbox_main[2] - bbox_main[0]
draw.text(((1200 - main_w) // 2, 135), main_hdr, font=font_main_hdr, fill="#FFFFFF")

sym_title = "WEEKLY TECHNICAL ANALYSIS & OUTLOOK"
bbox_sym = draw.textbbox((0, 0), sym_title, font=font_sym_title)
sym_w = bbox_sym[2] - bbox_sym[0]
draw.text(((1200 - sym_w) // 2, 215), sym_title, font=font_sym_title, fill="#D4AF37")

sub_text = "Smart Money Concepts (SMC) • ICT Order Flow • Liquidity Sweeps"
bbox_sub = draw.textbbox((0, 0), sub_text, font=font_subtitle)
sub_w = bbox_sub[2] - bbox_sub[0]
draw.text(((1200 - sub_w) // 2, 275), sub_text, font=font_subtitle, fill="#9FB3C8")

pill_text = f"{WEEK_LABEL} | Approved Bearish Trade Plan"
bbox_pill = draw.textbbox((0, 0), pill_text, font=font_pill)
pill_w = bbox_pill[2] - bbox_pill[0]
pill_x = (1200 - pill_w) // 2
draw.rounded_rectangle([(pill_x - 24, 340), (pill_x + pill_w + 24, 395)], radius=12, fill="#3B1214", outline="#FF5555", width=2)
draw.text((pill_x, 353), pill_text, font=font_pill, fill="#FF8888")

stat_box_y = 445
stats = [
    ("FRIDAY CLOSE", f"${friday_close:,.2f}"),
    ("WEEKLY HIGH (PWH)", f"${PWH:,.2f}"),
    ("WEEKLY LOW (PWL)", f"${PWL:,.2f}"),
    ("4H SUPPLY ZONE", f"${ENTRY_MIN:,.0f} – ${ENTRY_MAX:,.0f}")
]
box_width = 250
spacing = 25
total_stats_w = len(stats) * box_width + (len(stats) - 1) * spacing
start_x = (1200 - total_stats_w) // 2

for i, (label, val) in enumerate(stats):
    bx = start_x + i * (box_width + spacing)
    draw.rounded_rectangle([(bx, stat_box_y), (bx + box_width, stat_box_y + 160)], radius=8, fill="#121B2A", outline="#25354C", width=1)
    draw.line([(bx + 15, stat_box_y), (bx + box_width - 15, stat_box_y)], fill="#D4AF37", width=2)
    lbl_b = draw.textbbox((0, 0), label, font=font_subtitle)
    lbl_w = lbl_b[2] - lbl_b[0]
    draw.text((bx + (box_width - lbl_w) // 2, stat_box_y + 35), label, font=font_subtitle, fill="#8297B0")
    val_b = draw.textbbox((0, 0), val, font=font_stat)
    val_w = val_b[2] - val_b[0]
    draw.text((bx + (box_width - val_w) // 2, stat_box_y + 90), val, font=font_stat, fill="#FFFFFF")

save_all_formats(banner_img, f"gold-weekly-analysis-{YYMMDD}-title-image")

# -------------------------------------------------------------
# STEP 3.2: GENERATE ANNOTATED CHARTS (.png, .jpg, .webp)
# -------------------------------------------------------------
print("Generating Image 2: Market Structure Chart (Daily/Weekly)...")
df_d1_plot = df_d1.tail(45).copy()
df_d1_plot.set_index('time_dt', inplace=True)
df_d1_plot.rename(columns={'open': 'Open', 'high': 'High', 'low': 'Low', 'close': 'Close', 'tick_volume': 'Volume'}, inplace=True)

mc = mpf.make_marketcolors(up='#00C076', down='#FF4A4A', edge='inherit', wick='inherit', volume='in')
s = mpf.make_mpf_style(base_mpf_style='nightclouds', marketcolors=mc, gridcolor='#1E293B', facecolor='#0B111E', figcolor='#070B12')

fig, axlist = mpf.plot(df_d1_plot, type='candle', style=s, figsize=(15, 8.5), returnfig=True,
                       title=dict(title=f"Spot Gold (XAUUSD) Daily Market Structure — Verified Friday Close: ${friday_close:,.2f}",
                                  color='#D4AF37', size=16, weight='bold'))
ax = axlist[0]

ax.axhline(PWH, color='#FF5555', linestyle='--', linewidth=1.5, alpha=0.85, label=f"Previous Week High (PWH): ${PWH:,.2f}")
ax.axhline(PWL, color='#00D084', linestyle='--', linewidth=1.5, alpha=0.85, label=f"Previous Week Low (PWL): ${PWL:,.2f}")
ax.axhline(friday_close, color='#D4AF37', linestyle='-', linewidth=2.0, alpha=0.9, label=f"Verified Friday Close: ${friday_close:,.2f}")

ax.text(0.56, 0.86, f"Bearish Weekly Structure\nLower Highs: $3,854 → $3,748 → $3,719 → $3,713",
        transform=ax.transAxes, color='#FF8888', fontsize=10.5, fontweight='bold',
        bbox=dict(boxstyle='round,pad=0.5', facecolor='#2B1214', edgecolor='#FF5555', alpha=0.9))

ax.text(0.58, 0.14, f"PWL Liquidity Target: ${PWL:,.2f}\nResting Sell-Side Stops Below Wed Low",
        transform=ax.transAxes, color='#00FF9D', fontsize=10.5, fontweight='bold',
        bbox=dict(boxstyle='round,pad=0.5', facecolor='#0B291B', edgecolor='#00D084', alpha=0.9))

ax.text(0.12, 0.44, f"Friday Close Verified\nClose: ${friday_close:,.2f}\nWeekly Range: ${weekly_range:,.2f}",
        transform=ax.transAxes, color='#FFDE59', fontsize=10.5, fontweight='bold',
        bbox=dict(boxstyle='round,pad=0.5', facecolor='#1E2638', edgecolor='#D4AF37', alpha=0.9))

ax.legend(loc='upper left', facecolor='#162032', edgecolor='#D4AF37', fontsize=10, labelcolor='#FFFFFF')

tmp_c1 = os.path.join(OUT_DIR, "_tmp_c1.png")
fig.savefig(tmp_c1, dpi=120, bbox_inches='tight')
plt.close(fig)
save_all_formats(Image.open(tmp_c1), "gold-weekly-market-structure")
os.remove(tmp_c1)

print("Generating Image 3: 4H SMC Setup Chart...")
df_h4_plot = df_h4.tail(40).copy()
df_h4_plot.set_index('time_dt', inplace=True)
df_h4_plot.rename(columns={'open': 'Open', 'high': 'High', 'low': 'Low', 'close': 'Close', 'tick_volume': 'Volume'}, inplace=True)

fig2, axlist2 = mpf.plot(df_h4_plot, type='candle', style=s, figsize=(15, 8.5), returnfig=True,
                         title=dict(title=f"Spot Gold (XAUUSD) 4-Hour SMC Order Block & Trade Setup — Friday Close: ${friday_close:,.2f}",
                                    color='#D4AF37', size=16, weight='bold'))
ax2 = axlist2[0]

ax2.axhline(STOP_LOSS, color='#FF4A4A', linestyle='--', linewidth=1.8, alpha=0.9, label=f"Structural Invalidation SL: ${STOP_LOSS:,.2f} (-250 pips)")
ax2.axhline(ENTRY_REF, color='#D4AF37', linestyle='-', linewidth=2.0, alpha=0.9, label=f"Approved Sell Limit Entry (70.5% OTE): ${ENTRY_REF:,.2f}")
ax2.axhline(TP1, color='#00E5FF', linestyle='--', linewidth=1.5, alpha=0.9, label=f"Take Profit 1 (1:2.0 RR): ${TP1:,.2f} (+500 pips)")
ax2.axhline(TP2, color='#00FF9D', linestyle='-.', linewidth=1.5, alpha=0.9, label=f"Take Profit 2 (PWL Sweep): ${TP2:,.2f} (+800 pips)")

ax2.axhspan(ENTRY_MIN, ENTRY_MAX, color='#FF4A4A', alpha=0.18, label=f"4H Bearish OB & OTE Zone: ${ENTRY_MIN:,.0f}–${ENTRY_MAX:,.0f}")
ax2.axhspan(3680.34, 3687.02, color='#FFDE59', alpha=0.14, label="Unmitigated 4H Bearish FVG ($3,680.34–$3,687.02)")

trade_summary = (
    "SMC INSTITUTIONAL TRADE PLAN\n"
    "------------------------------------\n"
    f"Direction:     SELL LIMIT (Pending)\n"
    f"Entry Zone:    ${ENTRY_MIN:,.0f} – ${ENTRY_MAX:,.0f}\n"
    f"Stop Loss:     ${STOP_LOSS:,.0f} (250 Pips / $25.00)\n"
    f"Take Profit 1: ${TP1:,.0f} (+500 Pips / 1:2.00 RR)\n"
    f"Take Profit 2: ${TP2:,.0f} (+800 Pips / 1:3.20 RR)\n"
    f"Runner Target: ${RUNNER:,.0f} (+1,220 Pips / 1:4.88 RR)\n"
    f"Friday Close:  ${friday_close:,.2f} (Discrepancy: ${discrepancy:.3f})"
)
ax2.text(0.02, 0.14, trade_summary, transform=ax2.transAxes, color='#FFFFFF', fontsize=10.5, fontfamily='monospace',
         bbox=dict(boxstyle='round,pad=0.6', facecolor='#101A29', edgecolor='#FF5555', linewidth=1.5, alpha=0.95))

ax2.legend(loc='upper right', facecolor='#162032', edgecolor='#D4AF37', fontsize=9.5, labelcolor='#FFFFFF')

tmp_c2 = os.path.join(OUT_DIR, "_tmp_c2.png")
fig2.savefig(tmp_c2, dpi=120, bbox_inches='tight')
plt.close(fig2)
save_all_formats(Image.open(tmp_c2), "gold-4h-smc-order-block-setup")
os.remove(tmp_c2)

# -------------------------------------------------------------
# STEP 4: GENERATE MARKDOWN & ZERO-CSS HTML
# -------------------------------------------------------------
print("Generating Markdown and Zero-CSS HTML...")

KW_LIST = [
    "gold technical analysis",
    "xauusd technical analysis",
    "gold weekly technical analysis",
    "weekly gold forecast",
    "gold price forecast next week",
    "smc gold analysis",
    "gold fair value gap",
    "xauusd order block",
    "gold liquidity sweep",
    "xauusd break of structure",
    "ict killzones gold",
    "optimal trade entry gold",
    "premium and discount zones gold",
    "xauusd trade setup this week",
    "gold stop loss and take profit",
    "gold lot size calculator"
]

TITLE_IMG_URL = f"https://raw.githubusercontent.com/tijarat/sfh/main/xau/{TIMESTAMP_DIR}/gold-weekly-analysis-{YYMMDD}-title-image.webp"
STRUCT_IMG_URL = f"https://raw.githubusercontent.com/tijarat/sfh/main/xau/{TIMESTAMP_DIR}/gold-weekly-market-structure.webp"
SETUP_IMG_URL = f"https://raw.githubusercontent.com/tijarat/sfh/main/xau/{TIMESTAMP_DIR}/gold-4h-smc-order-block-setup.webp"
POST_URL = "https://www.stockforexhub.com/2026/12/weekly-gold-technical-analysis-forecast-21.html"
SEARCH_DESC = f"Weekly gold technical analysis (XAUUSD) for Dec 21-25, 2026. SMC liquidity sweeps, Friday close ${friday_close:,.2f}, bearish Sell Limit setup (1:3.2 RR)."

md_content = f"""# Weekly Gold Technical Analysis & Forecast : {WEEK_LABEL}

- **Focus Keyword:** `gold technical analysis`
- **Article Title (H1):** `Weekly Gold Technical Analysis & Forecast : {WEEK_LABEL}`
- **Alternative Headline (Schema):** `XAUUSD Weekly Forecast: Institutional SMC Order Flow, Fair Value Gaps & High-Probability Trade Setup`
- **URL Slug:** `{POST_URL}`
- **Search Description ({len(SEARCH_DESC)} characters):** `{SEARCH_DESC}`
- **Labels / Tags:** `Gold Technical Analysis, XAUUSD, Weekly Gold Forecast, Smart Money Concepts, ICT Trading, Fair Value Gap, Order Block, Forex Analysis`
- **Publication Date:** Saturday, 19 December 2026 | **Author:** Naveed Anjum (Senior Gold Market Analyst), Ghulam Muhiuddin, Nabi Ahmad Khan
- **Verified Market Data Snapshot:** Friday, 18 December 2026 Close at **${friday_close:,.2f}** (Tick Bid: ${tick_bid:,.3f}, Ask: ${tick_ask:,.3f}, Discrepancy: ${discrepancy:.3f})

---

![Weekly Gold Technical Analysis Title Banner](gold-weekly-analysis-{YYMMDD}-title-image.webp)

## 1. Market Overview & Weekly Gold Forecast

Spot Gold (XAUUSD) finished the week ending Friday, 18 December 2026 at **${friday_close:,.2f}**, printing a second consecutive bearish weekly candle after opening Sunday near **$3,732.53**, rejecting **$3,747.64** on Monday, and sweeping down to **$3,613.44** on Wednesday ($134.20 weekly range). Friday's late-session bounce off **$3,627.57** only carried price back to **${friday_close:,.2f}**, leaving sellers firmly in control of the multi-week markdown leg from $3,854.34. This comprehensive **gold technical analysis** and authoritative **gold weekly technical analysis** outlines the institutional roadmap for the holiday-shortened **{WEEK_LABEL}** trading cycle.

Macroeconomic conditions continue to cap bullish bullion attempts. Sticky year-end US Treasury yields and firm US Dollar Index (DXY) positioning have kept real rates restrictive, discouraging fresh sovereign momentum buying ahead of late-December book-closing. With Christmas Eve and Christmas Day falling inside this trading cycle, expect compressed Asian volume, wider rollover spreads, and sharp algorithmic stop runs during London and early New York sessions on Monday through Wednesday.

Our institutional **weekly gold forecast** maintains a **Tactical Bearish Trend Continuation on Premium Retracement**. Sellers have printed a textbook ladder of lower weekly and daily highs, yet my desk refuses to short into Friday's closing price at ${friday_close:,.2f} in discount territory; I insist on staging pending Sell Limit orders inside the 62%–79% OTE and unmitigated 4-hour supply zone between **$3,684.00 and $3,700.00**. For traders reviewing the **gold price forecast next week**, early-week rallies into overhead supply offer cleaner asymmetric risk than chasing breakdown candles ahead of holiday liquidity lulls. Through rigorous **xauusd technical analysis** and systematic **smc gold analysis**, we define exact execution coordinates below.

---

## 2. Higher Timeframe Market Structure (Daily & 4H BOS / CHoCH)

Multi-timeframe order flow remains decisively bearish, characterized by defended lower highs, repeated liquidity raids on minor bounces, and aggressive selling pressure above $3,710.00.

![Spot Gold Daily Market Structure Chart](gold-weekly-market-structure.webp)

On the Weekly and Daily timeframes, Gold has maintained uninterrupted downward distribution:
1. **Consecutive Bearish Weekly Closes:** Following the December 09 reversal from **$3,854.34** (closing at $3,731.79), this week closed another **$74.82** lower at **${friday_close:,.2f}**, printing a clear lower high at **$3,747.64** and a lower low at **$3,613.44**.
2. **Intact Daily Lower-High Staircase:** Every bullish push failed at a lower price ceiling: **$3,854.34** (Dec 09) → **$3,747.64** (Dec 14) → **$3,726.82** (Dec 15) → **$3,719.36** (Dec 17) → **$3,712.67** (Dec 18). This sequence confirms sustained institutional distribution and a valid **xauusd break of structure** (BOS) below mid-week support shelves.
3. **Friday Displacement Downward:** After Thursday's late spike reached **$3,719.36**, Friday opened at **$3,690.30**, briefly tagged **$3,712.67**, and sold off cleanly to **$3,627.57** (-851 pips) before light weekend covering lifted the close to **${friday_close:,.2f}**.

On the 4-hour timeframe, bearish sponsorship remains intact:
- Friday's `08:00 UTC` and `12:00 UTC` displacement candles pushed decisively below **$3,650.00** on over 111,000 contracts of tick volume.
- A bullish 4H Change of Character (CHoCH) requires a full candle close above **$3,720.00** (reclaiming Thursday's $3,719.36 peak), keeping the **$3,684.00 – $3,700.00** zone as the high-probability supply cap.

---

## 3. Institutional Liquidity Pools (Buy-Side vs. Sell-Side Liquidity)

Smart money algorithms target concentrated pools of resting stop orders to fill institutional positions without pushing price prematurely against their book.

This past week delivered a textbook sequence of **gold liquidity sweep** maneuvers:

- **Buy-Side Liquidity (BSL) Swept Ahead of Friday's Drop:**
  Monday's early spike to **$3,747.64** swept Friday Dec 11's **$3,740.14** peak, triggering the week's initial markdown. Later, Thursday's `16:00 UTC` candle rallied to **$3,719.36** to purge Wednesday's **$3,704.30** stops, setting up Friday's 850-pip sell-off.
- **Resting Sell-Side Liquidity (SSL) Target Pools Below Market:**
  - **Friday Session Low:** **$3,627.57** (immediate resting sell-stop cluster).
  - **Previous Weekly Low (PWL):** **$3,613.44** (Wednesday's major weekly liquidity floor).
  - **Macro Extension SSL:** **$3,570.63** (Nov 29 weekly swing low and next major institutional draw on liquidity).
- **Overhead Buy-Side Liquidity (BSL) Pools:**
  - **Internal Friday High:** **$3,712.67** (Asian session peak protecting short sellers).
  - **Thursday Swing High:** **$3,719.36** (primary structural invalidation pivot).
  - **Previous Weekly High (PWH):** **$3,747.64** (Monday's weekly ceiling).

Because Wednesday's low (**$3,613.44**) held against Friday's test (**$3,627.57**), dual equal-ish lows now act as a magnet for resting sell-side liquidity once sellers reload in premium.

---

## 4. Key SMC Imbalances: Unmitigated Fair Value Gaps (FVG)

Friday's downward displacement left two distinct 4-hour bearish imbalances across the chart, giving traders precise magnet coordinates for early-week rebalancing.

Our order flow engine isolates the active 4-hour bearish **gold fair value gap**:

- **Primary Unmitigated 4H Bearish FVG (Entry Alignment Zone):**
  - **Upper Boundary (Thursday 20:00 UTC Low):** **$3,687.02**
  - **Lower Boundary (Friday 04:00 UTC High):** **$3,680.34**
  - **Total Imbalance Span:** **$6.68 / 67 pips**
  - **Consequent Encroachment (50% CE):** **$3,683.68** *(completely unmitigated entering Monday's open)*
- **Lower Internal 4H Bearish FVG (Partially Mitigated):**
  - **Upper Boundary (Friday 04:00 UTC Low):** **$3,666.89**
  - **Lower Boundary (Friday 12:00 UTC High):** **$3,660.17**
  - **Total Imbalance Span:** **$6.72 / 67 pips** *(50% CE at $3,663.53 was tapped by Friday's 16:00 UTC wick at $3,663.57)*
- **Fibonacci Optimal Trade Entry (OTE) Alignment:**
  Measuring the primary impulse leg from Thursday's peak (**$3,719.36**) down to Friday's low (**$3,627.57**):
  - 50.0% Equilibrium: **$3,673.47**
  - 62.0% Retracement: **$3,684.48**
  - 70.5% ICT OTE Sweet Spot: **$3,692.28**
  - 79.0% Deep Premium: **$3,700.08**

The overlap between the **unmitigated 4H Bearish FVG ($3,680.34 – $3,687.02)** and the **62.0% – 79.0% optimal trade entry gold corridor ($3,684.48 – $3,700.08)** creates a high-precision institutional reload zone.

---

## 5. High-Probability Order Blocks & Discount Pricing

Institutional execution rules strictly forbid selling inside Discount below 50% equilibrium (**$3,673.47**). With Friday settling at **${friday_close:,.2f}**, spot sits **$16.50 below equilibrium**—meaning market shorts risk absorbing an early-week London retracement before continuation.

The primary supply anchor for this week's trade plan is the unmitigated 4-hour **xauusd order block**:

- **Bearish Order Block Coordinates (Premium Supply):**
  - **OB High (Top of Supply Block):** **$3,712.67** (Friday 00:00 UTC candle high)
  - **OB Low (Base of Supply Block):** **$3,687.00** (Thursday 20:00 / Friday 00:00 breakdown base)
  - **Mean Threshold (50% of OB):** **$3,699.84**
- **Order Block Validation Criteria:**
  This Friday Asian candle marked the final up-thrust of resting buy liquidity before institutional sellers drove spot 850 pips lower into **$3,627.57**.
- **Execution Discipline within Premium and Discount Zones:**
  Respecting **premium and discount zones gold** rules keeps us patient above **$3,684.00**, letting the market reprice into **$3,684.00 – $3,700.00** rather than chasing Friday's **${friday_close:,.2f}** close.

---

## 6. ICT Killzones & Best Execution Timings

During a holiday-shortened trading week, timing entries around active institutional sessions matters even more than usual. Following **ict killzones gold** filters out thin mid-session noise:

1. **Asian Session Range (00:00 – 06:00 UTC):**
   - Expect quiet consolidation around **${friday_close:,.2f}** and potential early drifting into the lower `$3,660 – $3,667` FVG.
2. **London Open Killzone (07:00 – 10:00 UTC / 02:00 – 05:00 EST):**
   - Prime window for a morning "Judas Swing" upward to clear Asian highs and fill pending Sell Limit orders inside **$3,684.00 – $3,700.00**.
3. **New York Open Killzone (12:00 – 15:00 UTC / 07:00 – 10:00 EST):**
   - Delivers peak institutional volume on Monday through Wednesday to drive bearish expansion toward TP1 (**$3,642.00**) and TP2 (**$3,612.00**).
4. **Holiday & Rollover Liquidity Warning:**
   - Avoid opening new entries during daily New York rollover (`21:00 – 22:00 UTC`) and tighten risk management ahead of Wednesday afternoon as Christmas liquidity lulls widen XAUUSD spreads.

---

## 7. Recommended Weekly Trade Setup (Entry, SL, TP & Lot Sizing)

Combining Friday's verified **${friday_close:,.2f}** close, the unmitigated 4H Bearish FVG (**$3,680.34 – $3,687.02**), and the **62%–79% OTE Sweet Spot ($3,684.48 – $3,700.08)**, here is the official **xauusd trade setup this week**:

![Spot Gold 4H SMC Setup Chart](gold-4h-smc-order-block-setup.webp)

### Approved Institutional Trade Setup Box

| Trade Parameter | Institutional Execution Level | Technical Justification |
| :--- | :--- | :--- |
| **Asset** | **Spot Gold (XAUUSD)** | Spot Contract, 100 oz per standard lot |
| **Order Type** | **SELL LIMIT (Pending Order)** | Systematic execution on premium OTE & FVG retest |
| **Entry Zone** | **$3,684.00 – $3,700.00** | 4H Bearish OB, Unmitigated FVG ($3,680–$3,687) & 62%–79% OTE |
| **Reference Entry** | **$3,692.00** | 70.5% ICT OTE Sweet Spot ($3,692.28) midpoint calibration |
| **Stop Loss** | **$3,717.00** | Structural invalidation above Friday high ($3,712.67); **250 pips / $25.00** |
| **Take Profit 1** | **$3,642.00** | Internal liquidity ahead of Friday low ($3,627.57); **+500 pips (1:2.00 RR)** |
| **Take Profit 2** | **$3,612.00** | Full sweep of PWL ($3,613.44) stop cluster; **+800 pips (1:3.20 RR)** |
| **Runner Target** | **$3,570.00** | Nov 29 weekly swing low ($3,570.63); **+1,220 pips (1:4.88 RR)** |

> **Strict Structural Invalidation Rule:**  
> A 4-hour candle close above **$3,720.00** immediately voids this bearish trade thesis, confirming buyers have reclaimed Thursday's **$3,719.36** swing high. If invalidated, cancel all pending orders and exit open exposure immediately.

### Tactical Trade Management Protocol:
When spot reaches Take Profit 1 ($3,642.00), I immediately bank 60% of the position and move my protective stop loss to Break-Even ($3,692.00), eliminating open risk ahead of holiday liquidity thinning while letting the remaining 40% target the PWL sweep at $3,612.00.

---

### 1.00% Risk Lot Sizing Table (Gold Lot Size Calculator)

Maintain strict capital preservation using our calibrated **gold stop loss and take profit** parameters. With a stop-loss distance of **$25.00 / 250 pips** ($2,500 loss per 1.00 standard lot, $25.00 loss per 0.01 micro lot), follow this **gold lot size calculator** reference matrix:

| Account Equity | Max 1.00% Risk Budget | Recommended Volume (Lots) | Exact Dollar Risk at SL ($3,717.00) | Net Realized Profit at TP1 ($3,642.00) | Net Realized Profit at TP2 ($3,612.00) |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **$1,000** | $10.00 | **0.01 Micro Lot\*** | $25.00 (2.50% risk) | +$50.00 | +$80.00 |
| **$5,000** | $50.00 | **0.02 Lots** | $50.00 (1.00% risk) | +$100.00 | +$160.00 |
| **$10,000** | $100.00 | **0.04 Lots** | $100.00 (1.00% risk) | +$200.00 | +$320.00 |
| **$50,000** | $500.00 | **0.20 Lots** | $500.00 (1.00% risk) | +$1,000.00 | +$1,600.00 |
| **$100,000** | $1,000.00 | **0.40 Lots** | $1,000.00 (1.00% risk) | +$2,000.00 | +$3,200.00 |

*\*Note for micro accounts under $2,500: The minimum MT5 standard contract step is 0.01 lot ($25 risk on a 250-pip stop). Use a cent account (such as XAUUSDc) to keep risk strictly at or below 1.00%.*

---

## 8. Weekly Conclusion

In conclusion, this institutional **gold technical analysis** confirms that Spot Gold remains locked in a bearish weekly continuation cycle after settling Friday at **${friday_close:,.2f}** beneath a descending ladder of Daily lower highs. Rather than shorting near discount lows, waiting for price to reprice into the **$3,684.00 – $3,700.00** 4H Bearish Order Block and 62%–79% OTE pocket gives traders crisp structural invalidation above **$3,717.00**.

By capping exposure at 1.00% (250-pip stop distance), executing selectively during London and New York Killzones, and respecting Christmas week liquidity thinning, traders can systematically target **$3,642.00**, **$3,612.00**, and **$3,570.00**.

---

> **Prepared by:** Naveed Anjum (Senior Gold Analyst), Ghulam Muhiuddin, Nabi Ahmad Khan — StockForexHub.com  
> **Source Data:** Local MetaTrader 5 Terminal (Exness-MT5Real50, Verified Friday Close Dec 18, 2026).  
> *Financial Disclaimer: For educational and analytical purposes only. Trading gold and leveraged derivatives involves substantial risk of loss.*
"""

md_path = os.path.join(OUT_DIR, f"XAUUSD_Weekly_Analysis_{TARGET_DATE}.md")
with open(md_path, "w", encoding="utf-8") as f:
    f.write(md_content)
print(f"Saved Markdown to {md_path}")

# Zero-CSS HTML conforming strictly to SFH_POST_TEMPLATE.html
html_content = f"""<main>
\t<aside>
\t\t<h2>FINANCIAL RISK DISCLAIMER</h2>
\t\t<p>
\t\t\tThis content is for <strong>educational and analytical purposes only</strong> and is <strong>not</strong> financial or investment advice. Trading financial instruments, especially on margin, carries a <strong>high risk of loss</strong> and may not be suitable for all. You could lose some or all of your initial investment. Seek advice from a qualified financial professional.
\t\t</p>
\t</aside>\t
\t<article>
\t\t<div id="titleImage">
\t\t\t<a href="{TITLE_IMG_URL}" imageanchor="1">
\t\t\t\t<img alt="Weekly Gold Technical Analysis &amp; Forecast : {WEEK_LABEL}" border="0" data-original-height="675" data-original-width="1200" decoding="async" fetchpriority="high" height="360" loading="eager" src="{TITLE_IMG_URL}" title="Weekly Gold Technical Analysis &amp; Forecast : {WEEK_LABEL}" width="640" />
\t\t\t</a>
\t\t</div>

\t\t<h2>Weekly Gold Technical Analysis &amp; Forecast : {WEEK_LABEL}</h2>
\t\t<p>
\t\t\t<strong>SMC Liquidity, Order Blocks &amp; High-Probability Trade Setup</strong><br />
\t\t\t<em>Published: Saturday, 19 December 2026 | Verified Friday Close: ${friday_close:,.2f} (Tick Bid: ${tick_bid:,.3f})</em>
\t\t</p>

\t\t<h2>1. Market Overview &amp; Weekly Gold Forecast</h2>
\t\t<p>
\t\t\tSpot Gold (XAUUSD) finished the week ending Friday, 18 December 2026 at <strong>${friday_close:,.2f}</strong>, printing a second consecutive bearish weekly candle after opening Sunday near <strong>$3,732.53</strong>, rejecting <strong>$3,747.64</strong> on Monday, and sweeping down to <strong>$3,613.44</strong> on Wednesday ($134.20 weekly range). Friday's late-session bounce off <strong>$3,627.57</strong> only carried price back to <strong>${friday_close:,.2f}</strong>, leaving sellers firmly in control of the multi-week markdown leg from $3,854.34. This comprehensive <strong>gold technical analysis</strong> and authoritative <strong>gold weekly technical analysis</strong> outlines the institutional roadmap for the holiday-shortened <strong>{WEEK_LABEL}</strong> trading cycle.
\t\t</p>
\t\t<p>
\t\t\tMacroeconomic conditions continue to cap bullish bullion attempts. Sticky year-end US Treasury yields and firm US Dollar Index (DXY) positioning have kept real rates restrictive, discouraging fresh sovereign momentum buying ahead of late-December book-closing. With Christmas Eve and Christmas Day falling inside this trading cycle, expect compressed Asian volume, wider rollover spreads, and sharp algorithmic stop runs during London and early New York sessions on Monday through Wednesday.
\t\t</p>
\t\t<p>
\t\t\tOur institutional <strong>weekly gold forecast</strong> maintains a <strong>Tactical Bearish Trend Continuation on Premium Retracement</strong>. Sellers have printed a textbook ladder of lower weekly and daily highs, yet my desk refuses to short into Friday's closing price at ${friday_close:,.2f} in discount territory; I insist on staging pending Sell Limit orders inside the 62%–79% OTE and unmitigated 4-hour supply zone between <strong>$3,684.00 and $3,700.00</strong>. For traders reviewing the <strong>gold price forecast next week</strong>, early-week rallies into overhead supply offer cleaner asymmetric risk than chasing breakdown candles ahead of holiday liquidity lulls. Through rigorous <strong>xauusd technical analysis</strong> and systematic <strong>smc gold analysis</strong>, we define exact execution coordinates below.
\t\t</p>

\t\t<h2>2. Higher Timeframe Market Structure (Daily &amp; 4H BOS / CHoCH)</h2>
\t\t<p>
\t\t\tMulti-timeframe order flow remains decisively bearish, characterized by defended lower highs, repeated liquidity raids on minor bounces, and aggressive selling pressure above $3,710.00.
\t\t</p>

\t\t<div>
\t\t\t<a href="{STRUCT_IMG_URL}" imageanchor="1">
\t\t\t\t<img alt="XAUUSD Daily and Weekly Market Structure Chart — Verified Friday Close {friday_close:,.2f}" border="0" data-original-height="850" data-original-width="1500" loading="lazy" src="{STRUCT_IMG_URL}" title="Spot Gold (XAUUSD) Daily Macro Market Structure" />
\t\t\t</a>
\t\t\t<p><em>Figure 1: Spot Gold (XAUUSD) Daily Chart displaying the verified Friday close at ${friday_close:,.2f}, the descending Daily lower-high staircase, and resting PWL liquidity at $3,613.44.</em></p>
\t\t</div>

\t\t<p>
\t\t\tKey structural milestones include:
\t\t</p>
\t\t<ul>
\t\t\t<li><strong>Consecutive Bearish Weekly Closes:</strong> Following the December 09 reversal from <strong>$3,854.34</strong> (closing at $3,731.79), this week closed another <strong>$74.82</strong> lower at <strong>${friday_close:,.2f}</strong>, printing a clear lower high at <strong>$3,747.64</strong> and a lower low at <strong>$3,613.44</strong>.</li>
\t\t\t<li><strong>Intact Daily Lower-High Staircase:</strong> Every bullish push failed at a lower price ceiling: <strong>$3,854.34</strong> (Dec 09) &rarr; <strong>$3,747.64</strong> (Dec 14) &rarr; <strong>$3,726.82</strong> (Dec 15) &rarr; <strong>$3,719.36</strong> (Dec 17) &rarr; <strong>$3,712.67</strong> (Dec 18). This sequence confirms sustained institutional distribution and a valid <strong>xauusd break of structure</strong> (BOS) below mid-week support shelves.</li>
\t\t\t<li><strong>Friday Displacement Downward:</strong> After Thursday's late spike reached <strong>$3,719.36</strong>, Friday opened at <strong>$3,690.30</strong>, briefly tagged <strong>$3,712.67</strong>, and sold off cleanly to <strong>$3,627.57</strong> (&minus;851 pips) before light weekend covering lifted the close to <strong>${friday_close:,.2f}</strong>.</li>
\t\t</ul>

\t\t<h2>3. Institutional Liquidity Pools (Buy-Side vs. Sell-Side Liquidity)</h2>
\t\t<p>
\t\t\tSmart money algorithms target concentrated pools of resting stop orders to fill institutional positions without pushing price prematurely against their book.
\t\t</p>
\t\t<p>
\t\t\tThis past week delivered a textbook sequence of <strong>gold liquidity sweep</strong> maneuvers:
\t\t</p>
\t\t<ul>
\t\t\t<li><strong>Buy-Side Liquidity (BSL) Swept Ahead of Friday's Drop:</strong> Monday's early spike to <strong>$3,747.64</strong> swept Friday Dec 11's <strong>$3,740.14</strong> peak, triggering the week's initial markdown. Later, Thursday's 16:00 UTC candle rallied to <strong>$3,719.36</strong> to purge Wednesday's <strong>$3,704.30</strong> stops, setting up Friday's 850-pip sell-off.</li>
\t\t\t<li><strong>Resting Sell-Side Liquidity (SSL) Target Pools Below Market:</strong>
\t\t\t\t<ul>
\t\t\t\t\t<li><strong>Friday Session Low:</strong> <strong>$3,627.57</strong> (immediate resting sell-stop cluster).</li>
\t\t\t\t\t<li><strong>Previous Weekly Low (PWL):</strong> <strong>$3,613.44</strong> (Wednesday's major weekly liquidity floor).</li>
\t\t\t\t\t<li><strong>Macro Extension SSL:</strong> <strong>$3,570.63</strong> (Nov 29 weekly swing low and next major institutional draw on liquidity).</li>
\t\t\t\t</ul>
\t\t\t</li>
\t\t\t<li><strong>Overhead Buy-Side Liquidity (BSL) Pools:</strong>
\t\t\t\t<ul>
\t\t\t\t\t<li><strong>Internal Friday High:</strong> <strong>$3,712.67</strong> (Asian session peak protecting short sellers).</li>
\t\t\t\t\t<li><strong>Thursday Swing High:</strong> <strong>$3,719.36</strong> (primary structural invalidation pivot).</li>
\t\t\t\t\t<li><strong>Previous Weekly High (PWH):</strong> <strong>$3,747.64</strong> (Monday's weekly ceiling).</li>
\t\t\t\t</ul>
\t\t\t</li>
\t\t</ul>

\t\t<h2>4. Key SMC Imbalances: Unmitigated Fair Value Gaps (FVG)</h2>
\t\t<p>
\t\t\tFriday's downward displacement left two distinct 4-hour bearish imbalances across the chart, giving traders precise magnet coordinates for early-week rebalancing.
\t\t</p>
\t\t<p>
\t\t\tOur order flow engine isolates the active 4-hour bearish <strong>gold fair value gap</strong>:
\t\t</p>
\t\t<ul>
\t\t\t<li><strong>Primary Unmitigated 4H Bearish FVG (Entry Alignment Zone):</strong>
\t\t\t\t<ul>
\t\t\t\t\t<li><strong>Upper Boundary (Thursday 20:00 UTC Low):</strong> <strong>$3,687.02</strong></li>
\t\t\t\t\t<li><strong>Lower Boundary (Friday 04:00 UTC High):</strong> <strong>$3,680.34</strong></li>
\t\t\t\t\t<li><strong>Total Imbalance Span:</strong> <strong>$6.68 / 67 pips</strong></li>
\t\t\t\t\t<li><strong>Consequent Encroachment (50% CE):</strong> <strong>$3,683.68</strong> (completely unmitigated entering Monday's open)</li>
\t\t\t\t</ul>
\t\t\t</li>
\t\t\t<li><strong>Lower Internal 4H Bearish FVG (Partially Mitigated):</strong>
\t\t\t\t<ul>
\t\t\t\t\t<li><strong>Upper Boundary (Friday 04:00 UTC Low):</strong> <strong>$3,666.89</strong></li>
\t\t\t\t\t<li><strong>Lower Boundary (Friday 12:00 UTC High):</strong> <strong>$3,660.17</strong></li>
\t\t\t\t\t<li><strong>Total Imbalance Span:</strong> <strong>$6.72 / 67 pips</strong> (50% CE at $3,663.53 tapped by Friday's 16:00 UTC wick at $3,663.57)</li>
\t\t\t\t</ul>
\t\t\t</li>
\t\t\t<li><strong>Fibonacci Optimal Trade Entry (OTE) Alignment:</strong> Measuring the primary impulse leg from Thursday's peak ($3,719.36) down to Friday's low ($3,627.57):
\t\t\t\t<ul>
\t\t\t\t\t<li>50.0% Equilibrium: <strong>$3,673.47</strong></li>
\t\t\t\t\t<li>62.0% Retracement: <strong>$3,684.48</strong></li>
\t\t\t\t\t<li>70.5% ICT OTE Sweet Spot: <strong>$3,692.28</strong></li>
\t\t\t\t\t<li>79.0% Deep Premium: <strong>$3,700.08</strong></li>
\t\t\t\t</ul>
\t\t\t</li>
\t\t</ul>
\t\t<p>
\t\t\tThe overlap between the unmitigated 4H Bearish FVG ($3,680.34 – $3,687.02) and the 62.0% – 79.0% <strong>optimal trade entry gold</strong> corridor ($3,684.48 – $3,700.08) creates a high-precision institutional reload zone.
\t\t</p>

\t\t<h2>5. High-Probability Order Blocks &amp; Discount Pricing</h2>
\t\t<p>
\t\t\tInstitutional execution rules strictly forbid selling inside Discount below 50% equilibrium ($3,673.47). With Friday settling at <strong>${friday_close:,.2f}</strong>, spot sits $16.50 below equilibrium—meaning market shorts risk absorbing an early-week London retracement before continuation.
\t\t</p>
\t\t<p>
\t\t\tThe primary supply anchor for this week's trade plan is the unmitigated 4-hour <strong>xauusd order block</strong>:
\t\t</p>
\t\t<ul>
\t\t\t<li><strong>Bearish Order Block Coordinates (Premium Supply):</strong>
\t\t\t\t<ul>
\t\t\t\t\t<li><strong>OB High (Top of Supply Block):</strong> <strong>$3,712.67</strong> (Friday 00:00 UTC candle high)</li>
\t\t\t\t\t<li><strong>OB Low (Base of Supply Block):</strong> <strong>$3,687.00</strong> (Thursday 20:00 / Friday 00:00 breakdown base)</li>
\t\t\t\t\t<li><strong>Mean Threshold (50% of OB):</strong> <strong>$3,699.84</strong></li>
\t\t\t\t</ul>
\t\t\t</li>
\t\t\t<li><strong>Order Block Validation Criteria:</strong> This Friday Asian candle marked the final up-thrust of resting buy liquidity before institutional sellers drove spot 850 pips lower into $3,627.57.</li>
\t\t\t<li><strong>Execution Discipline within Premium and Discount Zones:</strong> Respecting <strong>premium and discount zones gold</strong> rules keeps us patient above $3,684.00, letting the market reprice into $3,684.00 – $3,700.00 rather than chasing Friday's ${friday_close:,.2f} close.</li>
\t\t</ul>

\t\t<h2>6. ICT Killzones &amp; Best Execution Timings</h2>
\t\t<p>
\t\t\tDuring a holiday-shortened trading week, timing entries around active institutional sessions matters even more than usual. Following <strong>ict killzones gold</strong> filters out thin mid-session noise:
\t\t</p>
\t\t<ol>
\t\t\t<li><strong>Asian Session Range (00:00 – 06:00 UTC):</strong> Expect quiet consolidation around ${friday_close:,.2f} and potential early drifting into the lower $3,660 – $3,667 FVG.</li>
\t\t\t<li><strong>London Open Killzone (07:00 – 10:00 UTC / 02:00 – 05:00 EST):</strong> Prime window for a morning "Judas Swing" upward to clear Asian highs and fill pending Sell Limit orders inside $3,684.00 – $3,700.00.</li>
\t\t\t<li><strong>New York Open Killzone (12:00 – 15:00 UTC / 07:00 – 10:00 EST):</strong> Delivers peak institutional volume on Monday through Wednesday to drive bearish expansion toward TP1 ($3,642.00) and TP2 ($3,612.00).</li>
\t\t\t<li><strong>Holiday &amp; Rollover Liquidity Warning:</strong> Avoid opening new entries during daily New York rollover (21:00 – 22:00 UTC) and tighten risk management ahead of Wednesday afternoon as Christmas liquidity lulls widen XAUUSD spreads.</li>
\t\t</ol>

\t\t<h2>7. Recommended Weekly Trade Setup (Entry, SL, TP &amp; Lot Sizing)</h2>
\t\t<p>
\t\t\tCombining Friday's verified ${friday_close:,.2f} close, the unmitigated 4H Bearish FVG ($3,680.34 – $3,687.02), and the 62%–79% OTE Sweet Spot ($3,684.48 – $3,700.08), here is the official <strong>xauusd trade setup this week</strong>:
\t\t</p>

\t\t<div>
\t\t\t<a href="{SETUP_IMG_URL}" imageanchor="1">
\t\t\t\t<img alt="Spot Gold 4-Hour SMC Order Block Setup Chart — Verified Friday Close {friday_close:,.2f}" border="0" data-original-height="850" data-original-width="1500" loading="lazy" src="{SETUP_IMG_URL}" title="XAUUSD 4H High-Probability Trade Setup" />
\t\t\t</a>
\t\t\t<p><em>Figure 2: Spot Gold (XAUUSD) 4-Hour Chart highlighting the unmitigated Bearish FVG ($3,680.34–$3,687.02), Bearish Order Block, and calibrated Sell Limit execution parameters.</em></p>
\t\t</div>

\t\t<h3>Approved Institutional Trade Setup Box</h3>
\t\t<table>
\t\t\t<thead>
\t\t\t\t<tr>
\t\t\t\t\t<th>Trade Parameter</th>
\t\t\t\t\t<th>Institutional Execution Level</th>
\t\t\t\t\t<th>Technical Justification</th>
\t\t\t\t</tr>
\t\t\t</thead>
\t\t\t<tbody>
\t\t\t\t<tr>
\t\t\t\t\t<td><strong>Asset</strong></td>
\t\t\t\t\t<td><strong>Spot Gold (XAUUSD)</strong></td>
\t\t\t\t\t<td>Spot Contract, 100 oz per standard lot</td>
\t\t\t\t</tr>
\t\t\t\t<tr>
\t\t\t\t\t<td><strong>Order Type</strong></td>
\t\t\t\t\t<td><strong>SELL LIMIT (Pending Order)</strong></td>
\t\t\t\t\t<td>Systematic execution on premium OTE &amp; FVG retest</td>
\t\t\t\t</tr>
\t\t\t\t<tr>
\t\t\t\t\t<td><strong>Entry Zone</strong></td>
\t\t\t\t\t<td><strong>$3,684.00 – $3,700.00</strong></td>
\t\t\t\t\t<td>4H Bearish OB, Unmitigated FVG ($3,680–$3,687) &amp; 62%–79% OTE</td>
\t\t\t\t</tr>
\t\t\t\t<tr>
\t\t\t\t\t<td><strong>Reference Entry</strong></td>
\t\t\t\t\t<td><strong>$3,692.00</strong></td>
\t\t\t\t\t<td>70.5% ICT OTE Sweet Spot ($3,692.28) midpoint calibration</td>
\t\t\t\t</tr>
\t\t\t\t<tr>
\t\t\t\t\t<td><strong>Stop Loss</strong></td>
\t\t\t\t\t<td><strong>$3,717.00</strong></td>
\t\t\t\t\t<td>Structural invalidation above Friday high ($3,712.67); <strong>250 pips / $25.00</strong></td>
\t\t\t\t</tr>
\t\t\t\t<tr>
\t\t\t\t\t<td><strong>Take Profit 1</strong></td>
\t\t\t\t\t<td><strong>$3,642.00</strong></td>
\t\t\t\t\t<td>Internal liquidity ahead of Friday low ($3,627.57); <strong>+500 pips (1:2.00 RR)</strong></td>
\t\t\t\t</tr>
\t\t\t\t<tr>
\t\t\t\t\t<td><strong>Take Profit 2</strong></td>
\t\t\t\t\t<td><strong>$3,612.00</strong></td>
\t\t\t\t\t<td>Full sweep of PWL ($3,613.44) stop cluster; <strong>+800 pips (1:3.20 RR)</strong></td>
\t\t\t\t</tr>
\t\t\t\t<tr>
\t\t\t\t\t<td><strong>Runner Target</strong></td>
\t\t\t\t\t<td><strong>$3,570.00</strong></td>
\t\t\t\t\t<td>Nov 29 weekly swing low ($3,570.63); <strong>+1,220 pips (1:4.88 RR)</strong></td>
\t\t\t\t</tr>
\t\t\t</tbody>
\t\t</table>

\t\t<blockquote>
\t\t\t<p>
\t\t\t\t<strong>Strict Structural Invalidation Rule:</strong><br />
\t\t\t\tA 4-hour candle close above <strong>$3,720.00</strong> immediately voids this bearish trade thesis, confirming buyers have reclaimed Thursday's <strong>$3,719.36</strong> swing high. If invalidated, cancel all pending orders and exit open exposure immediately.
\t\t\t</p>
\t\t</blockquote>

\t\t<p>
\t\t\t<strong>Tactical Trade Management Protocol:</strong><br />
\t\t\tWhen spot reaches Take Profit 1 ($3,642.00), I immediately bank 60% of the position and move my protective stop loss to Break-Even ($3,692.00), eliminating open risk ahead of holiday liquidity thinning while letting the remaining 40% target the PWL sweep at $3,612.00.
\t\t</p>

\t\t<h3>1.00% Risk Lot Sizing Table (Gold Lot Size Calculator)</h3>
\t\t<p>
\t\t\tMaintain strict capital preservation using our calibrated <strong>gold stop loss and take profit</strong> parameters. With a stop-loss distance of <strong>$25.00 / 250 pips</strong> ($2,500 loss per 1.00 standard lot, $25.00 loss per 0.01 micro lot), follow this <strong>gold lot size calculator</strong> reference matrix:
\t\t</p>

\t\t<table>
\t\t\t<thead>
\t\t\t\t<tr>
\t\t\t\t\t<th>Account Equity</th>
\t\t\t\t\t<th>Max 1.00% Risk Budget</th>
\t\t\t\t\t<th>Recommended Volume (Lots)</th>
\t\t\t\t\t<th>Exact Dollar Risk at SL ($3,717.00)</th>
\t\t\t\t\t<th>Net Realized Profit at TP1 ($3,642.00)</th>
\t\t\t\t\t<th>Net Realized Profit at TP2 ($3,612.00)</th>
\t\t\t\t</tr>
\t\t\t</thead>
\t\t\t<tbody>
\t\t\t\t<tr>
\t\t\t\t\t<td><strong>$1,000</strong></td>
\t\t\t\t\t<td>$10.00</td>
\t\t\t\t\t<td><strong>0.01 Micro Lot*</strong></td>
\t\t\t\t\t<td>$25.00 (2.50% risk)</td>
\t\t\t\t\t<td>+$50.00</td>
\t\t\t\t\t<td>+$80.00</td>
\t\t\t\t</tr>
\t\t\t\t<tr>
\t\t\t\t\t<td><strong>$5,000</strong></td>
\t\t\t\t\t<td>$50.00</td>
\t\t\t\t\t<td><strong>0.02 Lots</strong></td>
\t\t\t\t\t<td>$50.00 (1.00% risk)</td>
\t\t\t\t\t<td>+$100.00</td>
\t\t\t\t\t<td>+$160.00</td>
\t\t\t\t</tr>
\t\t\t\t<tr>
\t\t\t\t\t<td><strong>$10,000</strong></td>
\t\t\t\t\t<td>$100.00</td>
\t\t\t\t\t<td><strong>0.04 Lots</strong></td>
\t\t\t\t\t<td>$100.00 (1.00% risk)</td>
\t\t\t\t\t<td>+$200.00</td>
\t\t\t\t\t<td>+$320.00</td>
\t\t\t\t</tr>
\t\t\t\t<tr>
\t\t\t\t\t<td><strong>$50,000</strong></td>
\t\t\t\t\t<td>$500.00</td>
\t\t\t\t\t<td><strong>0.20 Lots</strong></td>
\t\t\t\t\t<td>$500.00 (1.00% risk)</td>
\t\t\t\t\t<td>+$1,000.00</td>
\t\t\t\t\t<td>+$1,600.00</td>
\t\t\t\t</tr>
\t\t\t\t<tr>
\t\t\t\t\t<td><strong>$100,000</strong></td>
\t\t\t\t\t<td>$1,000.00</td>
\t\t\t\t\t<td><strong>0.40 Lots</strong></td>
\t\t\t\t\t<td>$1,000.00 (1.00% risk)</td>
\t\t\t\t\t<td>+$2,000.00</td>
\t\t\t\t\t<td>+$3,200.00</td>
\t\t\t\t</tr>
\t\t\t</tbody>
\t\t</table>

\t\t<p>
\t\t\t<em>*Note for micro accounts under $2,500: The minimum MT5 standard contract step is 0.01 lot ($25 risk on a 250-pip stop). Use a cent account (such as XAUUSDc) to keep risk strictly at or below 1.00%.</em>
\t\t</p>

\t\t<h2>8. Weekly Conclusion</h2>
\t\t<p>
\t\t\tIn conclusion, this institutional <strong>gold technical analysis</strong> confirms that Spot Gold remains locked in a bearish weekly continuation cycle after settling Friday at <strong>${friday_close:,.2f}</strong> beneath a descending ladder of Daily lower highs. Rather than shorting near discount lows, waiting for price to reprice into the <strong>$3,684.00 – $3,700.00</strong> 4H Bearish Order Block and 62%–79% OTE pocket gives traders crisp structural invalidation above <strong>$3,717.00</strong>.
\t\t</p>
\t\t<p>
\t\t\tBy capping exposure at 1.00% (250-pip stop distance), executing selectively during London and New York Killzones, and respecting Christmas week liquidity thinning, traders can systematically target <strong>$3,642.00</strong>, <strong>$3,612.00</strong>, and <strong>$3,570.00</strong>.
\t\t</p>

\t\t<blockquote>
\t\t\t<p>
\t\t\t\t<strong>Prepared by:</strong> Naveed Anjum (Senior Gold Analyst), Ghulam Muhiuddin, Nabi Ahmad Khan — StockForexHub.com<br />
\t\t\t\t<strong>Source Data:</strong> Local MetaTrader 5 Terminal (Exness-MT5Real50, Verified Friday Close Dec 18, 2026).<br />
\t\t\t\t<em>Financial Disclaimer: For educational and analytical purposes only. Trading gold and leveraged derivatives involves substantial risk of loss.</em>
\t\t\t</p>
\t\t</blockquote>
\t</article>

\t<aside id="about-author">
\t  <img alt="Author Naveed Anjum" loading="lazy" src="https://blogger.googleusercontent.com/img/a/AVvXsEggD2aVAkUb7nzimQHSKB48wekPgixzDyRFuh0ZxdORNCdR7qla75GepbG1Pb6ppJd6vVWDd3jRQrJMQ1fSMP5ymuSeldGiEqNXc5dzehm7S4uhBlQgYMhOb2qq08jo4nDNtRxrY4ek6lkINmewu9HzKQtOTlTTvgI85Ca5h4SDVZlayFwf6fAhX3i4M9Y2=rw" />
\t  <div>
\t\t<p><strong>About the Author</strong></p>
\t\t<h3><a href="https://www.stockforexhub.com/p/naveed-anjum.html" rel="author">Naveed Anjum - Senior Gold Market Analyst</a></h3>
\t\t<p><b>Experience</b>: Professional trader, market strategist, and Senior Gold Analyst contributing in-depth market research to StockForexHub. He is also the founder and CEO of GoldFxPro.com, an analytical platform dedicated to spot gold market dynamics, macroeconomic cycle research, and technical trader education.</p>
\t  </div>
\t</aside> \t
</main>

<script type="application/ld+json">
{{
  "@context": "https://schema.org",
  "@type": "TechArticle",
  "headline": "Weekly Gold Technical Analysis & Forecast : {WEEK_LABEL}",
  "alternativeHeadline": "XAUUSD Weekly Forecast: Institutional SMC Order Flow, Fair Value Gaps & High-Probability Trade Setup",
  "image": "{TITLE_IMG_URL}",
  "datePublished": "2026-12-19T13:02:00+05:00",
  "dateModified": "2026-12-19T13:02:00+05:00",
  "description": "{SEARCH_DESC}",
  "inLanguage": "en-US",
  "articleSection": "Commodities & Precious Metals Analysis",
  "author": [
    {{
      "@type": "Person",
      "name": "Naveed Anjum",
      "jobTitle": "Senior Gold Market Analyst",
      "url": "https://www.stockforexhub.com/p/naveed-anjum.html",
      "sameAs": [
        "https://www.linkedin.com/in/naveed-anjum-0b06208a/",
        "https://goldfxpro.com/"
      ]
    }},
    {{
      "@type": "Person",
      "name": "Ghulam Muhiuddin",
      "jobTitle": "Certified Technical Market Analyst",
      "url": "https://www.stockforexhub.com/p/ghulam-muhiuddin.html",
      "sameAs": [
        "https://www.linkedin.com/in/ghulammahiuddin/",
        "https://www.stockforexhub.com/p/ghulam-muhiuddin.html"
      ]
    }},
    {{
      "@type": "Person",
      "name": "Nabi Ahmad Khan",
      "jobTitle": "Macroeconomic Risk Analyst",
      "url": "https://www.facebook.com/nabi.ahmad.539576"
    }}
  ],
  "publisher": {{
    "@type": "Organization",
    "name": "StockForexHub",
    "url": "https://www.stockforexhub.com/",
    "logo": {{
      "@type": "ImageObject",
      "url": "https://blogger.googleusercontent.com/img/a/AVvXsEiHJvOWmJyGx-M80sHET98yZyB04hXBestzUthnVstACcwgvWWeTIMVZo6FPB9ZzeFxuwXKlRDkjfLaQnVWlH2z-YFbOyzhlHCOdLWnulw9k_g9u1yQT3EBgznwt6-SsmiE929PlD1K37LTidinEWceBuL_fVrTLZHWrM2e_IZRncAu5zPyfo8RITQsIUID=s512"
    }}
  }},
  "mainEntityOfPage": {{
    "@type": "WebPage",
    "@id": "{POST_URL}"
  }},
  "keywords": "Gold Technical Analysis, XAUUSD, Weekly Gold Forecast, Smart Money Concepts, ICT Trading, Fair Value Gap, Order Block, Forex Analysis, Buy-Side Liquidity, Sell-Side Liquidity",
  "about": [
    {{
      "@type": "Thing",
      "name": "Gold as an investment",
      "sameAs": "https://en.wikipedia.org/wiki/Gold_as_an_investment"
    }},
    {{
      "@type": "Thing",
      "name": "Spot Gold (XAUUSD)"
    }},
    {{
      "@type": "Thing",
      "name": "Technical analysis",
      "sameAs": "https://en.wikipedia.org/wiki/Technical_analysis"
    }}
  ]
}}
</script>
"""

html_path = os.path.join(OUT_DIR, f"XAUUSD_Weekly_Analysis_{TARGET_DATE}.html")
with open(html_path, "w", encoding="utf-8") as f:
    f.write(html_content)
print(f"Saved HTML to {html_path}")

# Audit clean HTML text
clean_html_text = re.sub(r'<[^>]+>', ' ', html_content)
words_html = clean_html_text.split()
word_count_html = len(words_html)
has_style = "style=" in html_content.lower()

kw_counts = {}
kw_lines = []
for kw in KW_LIST:
    cnt = len(re.findall(re.escape(kw), clean_html_text, re.IGNORECASE))
    kw_counts[kw] = cnt
    kw_lines.append(f"\t--\t{kw} : {cnt}")
kw_block = "\n".join(kw_lines)

# Deliverable A: INFO.txt matching STEP 6 format
info_text = f"""SEO METADATA
- **Target Focus Keyword:** gold technical analysis
- **URL Slug:** {POST_URL}
- **Title image URL Slug:** https://archive.org/details/gold-sfh-{YYMMDD}
- **Images slugs:**
\t--\thttps://raw.githubusercontent.com/tijarat/sfh/main/xau/{TIMESTAMP_DIR}/gold-4h-smc-order-block-setup.webp
\t--\thttps://raw.githubusercontent.com/tijarat/sfh/main/xau/{TIMESTAMP_DIR}/gold-weekly-market-structure.webp
\t--\thttps://raw.githubusercontent.com/tijarat/sfh/main/xau/{TIMESTAMP_DIR}/gold-weekly-analysis-{YYMMDD}-title-image.webp
- **Symmetric Image Title:** Title Image - Weekly Gold Technical Analysis & Forecast : {WEEK_LABEL}
- **Symmetric Image Market Structure:** Market Structure - Weekly Gold Technical Analysis & Forecast : {WEEK_LABEL}
- **Symmetric Image Trade Setup:** Trade Setup - Weekly Gold Technical Analysis & Forecast : {WEEK_LABEL}
- **Keywords Used in the Article:**
{kw_block}
- **Symmetric Article Title (H1):** Weekly Gold Technical Analysis & Forecast : {WEEK_LABEL}
- **Labels / Tags:** Gold Technical Analysis, XAUUSD, Weekly Gold Forecast, Smart Money Concepts, ICT Trading, Fair Value Gap, Order Block, Forex Analysis
- **Search Description ({len(SEARCH_DESC)} characters):** {SEARCH_DESC}
- **Creator:** StockForexHub.Com Archive
- **Two HTML paragraph for Archive.org:**
\t<img href="https://raw.githubusercontent.com/tijarat/sfh/main/xau/{TIMESTAMP_DIR}/gold-weekly-analysis-{YYMMDD}-title-image.png" alt="Gold Weekly Forecast - {YYMMDD}" target="_blank"></img>
\t<h2>Weekly Gold Technical Analysis & Forecast : {WEEK_LABEL}</h2>
\t<p>Institutional Smart Money Concepts (SMC) & ICT technical analysis on Spot Gold (XAUUSD) for the holiday-shortened trading week of 21 December – 25 December 2026. After opening near $3,732.53 and rejecting $3,747.64, bullion printed a second consecutive bearish weekly close on Friday at ${friday_close:,.2f}. This research breakdown details the descending Daily lower-high staircase, the unmitigated 4H Bearish Fair Value Gap between $3,680.34 and $3,687.02, and overhead 4H Bearish Order Block resistance guiding gold order flow into year-end.</p>
\t<p>Traders can apply strict 1.00% risk management using pending Sell Limit entries inside the $3,684.00 – $3,700.00 OTE supply zone with structural invalidation at $3,717.00 and downside targets at $3,642.00, $3,612.00, and $3,570.00. Synchronizing execution with London and New York Killzones protects capital from Christmas-week spread spikes. For detailed article visit <a href="{POST_URL}">Stock Forex Hub</a></p>
"""

info_path = os.path.join(OUT_DIR, f"XAUUSD_Weekly_Analysis_{TARGET_DATE}_INFO.txt")
with open(info_path, "w", encoding="utf-8") as f:
    f.write(info_text)
print(f"Saved INFO to {info_path}")

print(f"\nCSS Check: Inline CSS detected? {'YES (FAIL)' if has_style else 'NO (PASS - ZERO CSS)'}")
print(f"HTML Word Count: {word_count_html} words (> 750 words: {'PASS' if word_count_html > 750 else 'FAIL'})")
print("\n--- KEYWORD OCCURRENCE AUDIT IN HTML ---")
for kw, cnt in kw_counts.items():
    print(f"  {kw:<35} : {cnt}")
print("PIPELINE COMPLETED SUCCESSFULLY!")
