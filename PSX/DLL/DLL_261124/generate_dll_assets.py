import os
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image, ImageDraw, ImageFont

output_dir = r"C:\Users\muhiuddin\OneDrive - Punjab Group of Colleges\Projects\SFH\PSX\DLL\DLL_261124"
os.makedirs(output_dir, exist_ok=True)

# -------------------------------------------------------------
# CHART 1: CONSOLIDATED REVENUE, PAT & EPS (2021 - 2026E)
# -------------------------------------------------------------
years = ['CY21', 'CY22', 'CY23', 'CY24', 'CY25', 'CY26E (Run-Rate)']
revenue = [3850, 4120, 5880, 4660, 5200, 6250]   # PKR Million
pat = [2151, 1840, 3920, 9208, 18500, 6120]      # PKR Million (CY25 had one-off remeasurement)
eps = [2.68, 2.30, 4.90, 11.50, 23.10, 5.75]     # PKR / Share (Split-Adjusted basis)

fig, ax1 = plt.subplots(figsize=(10, 5), dpi=300)
color_rev = '#1e3a8a' # Navy Blue
color_pat = '#059669' # Emerald Green

width = 0.36
x = np.arange(len(years))

rects1 = ax1.bar(x - width/2, [r/1000 for r in revenue], width, label='Consolidated Revenue (PKR Billion)', color=color_rev, alpha=0.9)
rects2 = ax1.bar(x + width/2, [p/1000 for p in pat], width, label='Consolidated PAT (PKR Billion)', color=color_pat, alpha=0.85)

ax1.set_ylabel('PKR Billion', fontsize=11, fontweight='bold', color=color_rev)
ax1.tick_params(axis='y', labelcolor=color_rev)
ax1.set_ylim(0, 22)

ax2 = ax1.twinx()
rects3 = ax2.plot(x, eps, color='#d97706', marker='o', linewidth=2.8, markersize=8, label='EPS - Split-Adjusted (PKR)')
ax2.set_ylabel('Earnings Per Share - EPS (PKR)', color='#d97706', fontsize=11, fontweight='bold')
ax2.tick_params(axis='y', labelcolor='#d97706')
ax2.set_ylim(0, 28)

ax1.set_xticks(x)
ax1.set_xticklabels(years, fontsize=10, fontweight='bold')
plt.title('Dawood Lawrencepur Limited (PSX: DLL) - Revenue, Net Profit & EPS Trend (2021-2026E)', fontsize=12, fontweight='bold', pad=15)
ax1.grid(axis='y', linestyle='--', alpha=0.3)
ax1.legend(loc='upper left', frameon=True, fontsize=8.5)
ax2.legend(loc='upper right', frameon=True, fontsize=8.5)

for rect in rects1:
    h = rect.get_height()
    ax1.annotate(f'{h:.1f}B', xy=(rect.get_x() + rect.get_width()/2, h), xytext=(0, 2), textcoords="offset points", ha='center', fontsize=7.5, fontweight='bold', color='#1e3a8a')

for rect in rects2:
    h = rect.get_height()
    ax1.annotate(f'{h:.1f}B', xy=(rect.get_x() + rect.get_width()/2, h), xytext=(0, 2), textcoords="offset points", ha='center', fontsize=7.5, fontweight='bold', color='#047857')

for i, txt in enumerate(eps):
    ax2.annotate(f'Rs.{txt:.1f}', (x[i], eps[i]), xytext=(0, 6), textcoords="offset points", ha='center', fontsize=8, fontweight='bold', color='#b45309')

plt.tight_layout()
chart1_path = os.path.join(output_dir, "chart1_revenue_pat.png")
plt.savefig(chart1_path, dpi=300)
plt.close()
print("Saved Chart 1")

# -------------------------------------------------------------
# CHART 2: CONSOLIDATED ASSET & PORTFOLIO BREAKDOWN (PKR 57.7B)
# -------------------------------------------------------------
categories = [
    'Long-Term Investments\n(Engro & Strategic Holdings)',
    'Renewable Wind Plant\n(Tenaga Generasi 49.5MW)',
    'Cash, T-Bills & Money\nMarket Placements',
    'Trade & Energy Receivables\n(CPPA-G / NTDC)',
    'Other Operating Assets\n& Properties'
]
asset_values = [33.2, 12.8, 7.5, 4.2, 2.0] # PKR Billion
colors = ['#1e3a8a', '#059669', '#d97706', '#dc2626', '#64748b']

fig, ax = plt.subplots(figsize=(10, 5), dpi=300)
bars = ax.barh(categories, asset_values, color=colors, height=0.6, alpha=0.9)

ax.set_xlabel('Asset Value (PKR Billion) — Total Balance Sheet: PKR 57.69 Billion', fontsize=11, fontweight='bold', color='#0f172a')
ax.set_xlim(0, 40)
plt.title('Dawood Lawrencepur Limited - Consolidated Asset & Investment Portfolio Architecture', fontsize=12, fontweight='bold', pad=15)
ax.grid(axis='x', linestyle='--', alpha=0.3)

for bar in bars:
    w = bar.get_width()
    pct = (w / sum(asset_values)) * 100
    ax.annotate(f'PKR {w:.1f}B ({pct:.1f}%)', xy=(w, bar.get_y() + bar.get_height()/2), xytext=(6, 0), textcoords="offset points", va='center', fontsize=8.5, fontweight='bold', color='#0f172a')

plt.tight_layout()
chart2_path = os.path.join(output_dir, "chart2_energy_portfolio.png")
plt.savefig(chart2_path, dpi=300)
plt.close()
print("Saved Chart 2")

# -------------------------------------------------------------
# CHART 3: PEER BENCHMARKING (INVESTMENT & HOLDING GIANTS PSX)
# -------------------------------------------------------------
peers = ['DLL (Dawood Law.)\nGreen Energy/Holdings', 'DAWH (Dawood Herc.)\nConglomerate HoldCo', 'ENGRO (Engro Corp)\nChemicals/Energy/Food', 'HUBC (Hub Power)\nIndependent Power', 'LUCK (Lucky Core)\nCement/Chemicals']
pe_multiples = [7.7, 8.5, 9.8, 4.2, 8.2]
pb_multiples = [0.70, 0.95, 1.45, 1.15, 1.35]
div_yields = [7.8, 6.5, 7.2, 14.5, 5.5]

x = np.arange(len(peers))
width = 0.26

fig, ax1 = plt.subplots(figsize=(10, 5), dpi=300)
rects1 = ax1.bar(x - width, pe_multiples, width, label='Trailing / Forward P/E (x)', color='#2563eb', alpha=0.85)
rects2 = ax1.bar(x, [pb * 10 for pb in pb_multiples], width, label='Price-to-Book (x10 Scaled P/B)', color='#059669', alpha=0.85)
rects3 = ax1.bar(x + width, div_yields, width, label='Cash Dividend Yield (%)', color='#d97706', alpha=0.85)

ax1.set_ylabel('Ratio (x) / Percentage (%)', fontsize=11, fontweight='bold')
ax1.set_ylim(0, 18)
ax1.set_xticks(x)
ax1.set_xticklabels(peers, fontsize=8.5, fontweight='bold')
plt.title('PSX Investment & Conglomerate Peer Benchmarking: Valuation, P/B & Dividend Yield', fontsize=12, fontweight='bold', pad=15)
ax1.grid(axis='y', linestyle='--', alpha=0.3)
ax1.legend(loc='upper right', frameon=True, fontsize=8.5)

for rect in rects1:
    h = rect.get_height()
    ax1.annotate(f'{h:.1f}x', (rect.get_x() + rect.get_width()/2, h), xytext=(0, 2), textcoords="offset points", ha='center', fontsize=8, fontweight='bold', color='#1d4ed8')

for i, pb in enumerate(pb_multiples):
    ax1.annotate(f'{pb:.2f}x', (x[i], pb * 10), xytext=(0, 2), textcoords="offset points", ha='center', fontsize=8, fontweight='bold', color='#047857')

for rect in rects3:
    h = rect.get_height()
    ax1.annotate(f'{h:.1f}%', (rect.get_x() + rect.get_width()/2, h), xytext=(0, 2), textcoords="offset points", ha='center', fontsize=8, fontweight='bold', color='#b45309')

plt.tight_layout()
chart3_path = os.path.join(output_dir, "chart3_peer_comparison.png")
plt.savefig(chart3_path, dpi=300)
plt.close()
print("Saved Chart 3")

# -------------------------------------------------------------
# CHART 4: DIVIDEND PER SHARE & SHAREHOLDER PAYOUT HISTORY
# -------------------------------------------------------------
div_years = ['CY21', 'CY22', 'CY23', 'CY24', 'CY25', 'CY26 (9M Paid)', 'CY26E (Full Year)']
dps = [1.50, 1.25, 2.00, 5.00, 3.00, 2.70, 3.50] # Split-adjusted basis (Rs/share)
payout_pct = [56, 54, 41, 43, 25, 62, 61]        # Payout ratio %

fig, ax1 = plt.subplots(figsize=(10, 5), dpi=300)
bars = ax1.bar(div_years, dps, width=0.45, color='#0284c7', alpha=0.9, label='Dividend Per Share (PKR)')
ax1.set_ylabel('Dividend Per Share (PKR) - Split Adjusted', color='#0284c7', fontsize=11, fontweight='bold')
ax1.tick_params(axis='y', labelcolor='#0284c7')
ax1.set_ylim(0, 6.5)

ax2 = ax1.twinx()
ax2.plot(div_years, payout_pct, color='#dc2626', marker='s', linewidth=2.5, markersize=8, label='Payout Ratio (% of Core Earnings)')
ax2.set_ylabel('Earnings Payout Ratio (%)', color='#dc2626', fontsize=11, fontweight='bold')
ax2.tick_params(axis='y', labelcolor='#dc2626')
ax2.set_ylim(0, 90)

plt.title('Dawood Lawrencepur Limited - Consistent Dividend Distributions & Shareholder Payouts', fontsize=12, fontweight='bold', pad=15)
ax1.grid(axis='y', linestyle='--', alpha=0.3)
ax1.legend(loc='upper left', frameon=True, fontsize=8.5)
ax2.legend(loc='upper right', frameon=True, fontsize=8.5)

for bar in bars:
    yval = bar.get_height()
    ax1.annotate(f'Rs.{yval:.2f}', xy=(bar.get_x() + bar.get_width() / 2, yval), xytext=(0, 2), textcoords="offset points", ha='center', va='bottom', fontsize=8, fontweight='bold', color='#0369a1')

for i, txt in enumerate(payout_pct):
    ax2.annotate(f'{txt}%', (div_years[i], payout_pct[i]), xytext=(0, 6), textcoords="offset points", ha='center', fontsize=8, fontweight='bold', color='#b91c1c')

plt.tight_layout()
chart4_path = os.path.join(output_dir, "chart4_cash_dividends.png")
plt.savefig(chart4_path, dpi=300)
plt.close()
print("Saved Chart 4")

# -------------------------------------------------------------
# BANNER IMAGE GENERATION VIA PILLOW (16:9 - 1200x675)
# -------------------------------------------------------------
w, h = 1200, 675
banner = Image.new("RGB", (w, h), "#0a192f")
draw = ImageDraw.Draw(banner)

# Gradient background (Deep Navy to Forest Green / Emerald)
for y in range(h):
    r = int(10 + (8 - 10) * (y / h))
    g = int(25 + (60 - 25) * (y / h))
    b = int(47 + (65 - 47) * (y / h))
    draw.line([(0, y), (w, y)], fill=(r, g, b))

# Wind turbine & renewable grid motifs
for i in range(0, w, 30):
    draw.line([(i, 0), (i + 45, h)], fill=(16, 75, 70, 35), width=1)
for j in range(0, h, 35):
    draw.line([(0, j), (w, j - 12)], fill=(16, 75, 70, 35), width=1)

# Left tech polygon
draw.polygon([(0, 0), (490, 0), (350, h), (0, h)], fill=(12, 32, 54))
draw.line([(490, 0), (350, h)], fill=(5, 150, 105), width=3)

# Glowing circle / clean energy orb
draw.ellipse([w - 360, -90, w + 160, 430], fill=(16, 55, 70))
draw.line([(w - 400, 0), (w, 400)], fill=(14, 165, 233), width=2)

try:
    font_badge = ImageFont.truetype("arialbd.ttf", 18)
    font_main = ImageFont.truetype("arialbd.ttf", 46)
    font_sub = ImageFont.truetype("arial.ttf", 22)
    font_metrics = ImageFont.truetype("arialbd.ttf", 15)
    font_val = ImageFont.truetype("arialbd.ttf", 22)
except:
    font_badge = ImageFont.load_default()
    font_main = font_badge
    font_sub = font_badge
    font_metrics = font_badge
    font_val = font_badge

# Top Header Badges
draw.rectangle([(60, 45), (380, 85)], fill=(5, 150, 105))
draw.text((75, 52), "DAWOOD HERCULES GROUP", fill="white", font=font_badge)

draw.rectangle([(400, 45), (560, 85)], fill=(2, 132, 199))
draw.text((415, 52), "PSX: DLL", fill="white", font=font_badge)

draw.rectangle([(580, 45), (820, 85)], fill=(217, 119, 6))
draw.text((595, 52), "TENAGA 49.5MW WIND IPP", fill="white", font=font_badge)

# Main Title
draw.text((60, 125), "DAWOOD LAWRENCEPUR", fill="white", font=font_main)
draw.text((60, 185), "LIMITED (PSX: DLL)", fill=(52, 211, 153), font=font_main)

# Subtitle
draw.text((60, 260), "Institutional Equity Research, NAV Assessment & Forensic Valuation Dossier", fill=(226, 232, 240), font=font_sub)
draw.text((60, 298), "30% Discount to NAV (Book Value Rs.63.87) | 9M 2026 PAT PKR 4.59B | 7.8% Dividend Yield", fill=(148, 163, 184), font=font_sub)

# Metric Badges Container (Bottom cards)
metrics_cards = [
    ("MARKET PRICE", "PKR 44.50", "#38bdf8"),
    ("BOOK VALUE / NAV", "PKR 63.87 (0.70x P/B)", "#4ade80"),
    ("9M 2026 PAT", "PKR 4.59 Billion", "#f59e0b"),
    ("2026 DIVIDENDS PAID", "Rs. 2.70 (7.8% Yield)", "#a855f7")
]

card_w = 250
card_h = 100
start_x = 60
start_y = 510
gap = 25

for i, (label, val, col) in enumerate(metrics_cards):
    x_pos = start_x + i * (card_w + gap)
    draw.rectangle([(x_pos, start_y), (x_pos + card_w, start_y + card_h)], fill=(15, 34, 52), outline=col, width=2)
    draw.text((x_pos + 16, start_y + 18), label, fill=(148, 163, 184), font=font_metrics)
    draw.text((x_pos + 16, start_y + 50), val, fill="white", font=font_val)

banner_jpg = os.path.join(output_dir, "dawood-lawrencepur-dll-title-banner.jpg")
banner_webp = os.path.join(output_dir, "dawood-lawrencepur-dll-title-banner.webp")

banner.save(banner_jpg, "JPEG", quality=95)
banner.save(banner_webp, "WEBP", quality=95)
print("Saved Banner JPG and WEBP")
