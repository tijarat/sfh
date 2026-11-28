import os
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image, ImageDraw, ImageFont

output_dir = r"C:\Users\muhiuddin\OneDrive - Punjab Group of Colleges\Projects\SFH\PSX\BAHL\BAHL_261128"
os.makedirs(output_dir, exist_ok=True)

# -------------------------------------------------------------
# CHART 1: NET MARKUP, PAT & EPS (CY2021 - CY2026E)
# -------------------------------------------------------------
years = ['CY21', 'CY22', 'CY23', 'CY24', 'CY25', 'CY26E (Run-rate)']
net_markup = [55.6, 77.3, 124.1, 156.2, 130.6, 138.0] # PKR Billion
pat = [18.7, 16.6, 35.3, 39.9, 30.6, 31.8]            # PKR Billion
eps = [16.83, 14.91, 31.78, 35.87, 27.57, 28.60]      # PKR / Share

fig, ax1 = plt.subplots(figsize=(10, 5), dpi=300)
color_rev = '#1e3a8a' # Navy Blue
color_pat = '#059669' # Emerald Green

width = 0.36
x = np.arange(len(years))

rects1 = ax1.bar(x - width/2, net_markup, width, label='Net Markup Income (PKR Billion)', color=color_rev, alpha=0.9)
rects2 = ax1.bar(x + width/2, pat, width, label='Profit After Tax (PKR Billion)', color=color_pat, alpha=0.85)

ax1.set_ylabel('PKR Billion', fontsize=11, fontweight='bold', color=color_rev)
ax1.tick_params(axis='y', labelcolor=color_rev)
ax1.set_ylim(0, 185)

ax2 = ax1.twinx()
rects3 = ax2.plot(x, eps, color='#d97706', marker='o', linewidth=2.8, markersize=8, label='EPS (PKR / Share)')
ax2.set_ylabel('Earnings Per Share - EPS (PKR)', color='#d97706', fontsize=11, fontweight='bold')
ax2.tick_params(axis='y', labelcolor='#d97706')
ax2.set_ylim(0, 45)

ax1.set_xticks(x)
ax1.set_xticklabels(years, fontsize=10, fontweight='bold')
plt.title('Bank AL Habib Limited (PSX: BAHL) - Net Markup Income, PAT & EPS Trend (CY21-CY26E)', fontsize=12, fontweight='bold', pad=15)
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
# CHART 2: DEPOSIT GROWTH, CASA MIX & BALANCE SHEET EXPANSION
# -------------------------------------------------------------
dep_years = ['CY21', 'CY22', 'CY23', 'CY24', 'CY25', 'CY26E']
deposits = [1.31, 1.57, 1.83, 2.28, 2.60, 2.85]   # PKR Trillion
casa_pct = [82.5, 83.2, 84.0, 85.5, 86.2, 86.8]  # CASA %
investments = [0.77, 0.92, 1.25, 1.55, 1.95, 2.15] # PKR Trillion
advances = [0.73, 0.81, 0.83, 0.91, 0.79, 0.88]    # PKR Trillion

fig, ax1 = plt.subplots(figsize=(10, 5), dpi=300)
x = np.arange(len(dep_years))
width = 0.28

rects_dep = ax1.bar(x - width, deposits, width, label='Total Customer Deposits (PKR Trillion)', color='#0284c7', alpha=0.9)
rects_inv = ax1.bar(x, investments, width, label='Investments in Govt Securities (PKR T)', color='#8b5cf6', alpha=0.85)
rects_adv = ax1.bar(x + width, advances, width, label='Advances / Loans (PKR Trillion)', color='#10b981', alpha=0.85)

ax1.set_ylabel('PKR Trillion', fontsize=11, fontweight='bold')
ax1.set_ylim(0, 3.4)

ax2 = ax1.twinx()
line_casa = ax2.plot(x, casa_pct, color='#dc2626', marker='s', linewidth=2.5, markersize=8, label='CASA Deposit Ratio (%)')
ax2.set_ylabel('CASA Ratio (%)', color='#dc2626', fontsize=11, fontweight='bold')
ax2.tick_params(axis='y', labelcolor='#dc2626')
ax2.set_ylim(75, 92)

ax1.set_xticks(x)
ax1.set_xticklabels(dep_years, fontsize=10, fontweight='bold')
plt.title('Bank AL Habib Limited - Massive Deposit Franchise, 86%+ CASA & Asset Deployment', fontsize=12, fontweight='bold', pad=15)
ax1.grid(axis='y', linestyle='--', alpha=0.3)
ax1.legend(loc='upper left', frameon=True, fontsize=8)
ax2.legend(loc='upper right', frameon=True, fontsize=8)

for rect in rects_dep:
    h = rect.get_height()
    ax1.annotate(f'{h:.2f}T', xy=(rect.get_x() + rect.get_width()/2, h), xytext=(0, 2), textcoords="offset points", ha='center', fontsize=7.5, fontweight='bold', color='#0369a1')

for rect in rects_inv:
    h = rect.get_height()
    ax1.annotate(f'{h:.2f}T', xy=(rect.get_x() + rect.get_width()/2, h), xytext=(0, 2), textcoords="offset points", ha='center', fontsize=7, fontweight='bold', color='#6d28d9')

for i, txt in enumerate(casa_pct):
    ax2.annotate(f'{txt:.1f}%', (x[i], casa_pct[i]), xytext=(0, 6), textcoords="offset points", ha='center', fontsize=7.5, fontweight='bold', color='#b91c1c')

plt.tight_layout()
chart2_path = os.path.join(output_dir, "chart2_deposits_casa_advances.png")
plt.savefig(chart2_path, dpi=300)
plt.close()
print("Saved Chart 2")

# -------------------------------------------------------------
# CHART 3: PEER COMPARISON (COMMERCIAL BANKING GIANTS PSX)
# -------------------------------------------------------------
peers = ['BAHL\n(Bank AL Habib)', 'MEBL\n(Meezan Bank)', 'MCB\n(MCB Bank)', 'UBL\n(United Bank)', 'HBL\n(Habib Bank)']
pe_multiples = [5.9, 6.2, 6.5, 6.8, 5.2]
pb_multiples = [1.33, 2.25, 1.45, 1.55, 0.78]
div_yields = [8.3, 10.5, 11.2, 12.0, 8.0]
roe_pct = [23.5, 42.0, 28.5, 29.0, 18.5]

x = np.arange(len(peers))
width = 0.22

fig, ax1 = plt.subplots(figsize=(10, 5), dpi=300)
rects1 = ax1.bar(x - 1.5*width, pe_multiples, width, label='P/E Multiple (x)', color='#2563eb', alpha=0.85)
rects2 = ax1.bar(x - 0.5*width, [pb * 5 for pb in pb_multiples], width, label='P/B Multiple (x5 Scaled)', color='#059669', alpha=0.85)
rects3 = ax1.bar(x + 0.5*width, div_yields, width, label='Dividend Yield (%)', color='#d97706', alpha=0.85)
rects4 = ax1.bar(x + 1.5*width, [r/2 for r in roe_pct], width, label='ROE (% divided by 2)', color='#dc2626', alpha=0.85)

ax1.set_ylabel('Ratio / Percentage Metric', fontsize=11, fontweight='bold')
ax1.set_ylim(0, 25)
ax1.set_xticks(x)
ax1.set_xticklabels(peers, fontsize=8.5, fontweight='bold')
plt.title('PSX Commercial Banking Peer Benchmarking: Valuation, Yield & Capital Returns', fontsize=12, fontweight='bold', pad=15)
ax1.grid(axis='y', linestyle='--', alpha=0.3)
ax1.legend(loc='upper right', frameon=True, fontsize=8)

for rect in rects1:
    h = rect.get_height()
    ax1.annotate(f'{h:.1f}x', (rect.get_x() + rect.get_width()/2, h), xytext=(0, 2), textcoords="offset points", ha='center', fontsize=7.5, fontweight='bold', color='#1d4ed8')

for i, pb in enumerate(pb_multiples):
    ax1.annotate(f'{pb:.2f}x', (x[i] - 0.5*width, pb * 5), xytext=(0, 2), textcoords="offset points", ha='center', fontsize=7.5, fontweight='bold', color='#047857')

for rect in rects3:
    h = rect.get_height()
    ax1.annotate(f'{h:.1f}%', (rect.get_x() + rect.get_width()/2, h), xytext=(0, 2), textcoords="offset points", ha='center', fontsize=7.5, fontweight='bold', color='#b45309')

for i, r in enumerate(roe_pct):
    ax1.annotate(f'{r:.0f}%', (x[i] + 1.5*width, r/2), xytext=(0, 2), textcoords="offset points", ha='center', fontsize=7.5, fontweight='bold', color='#b91c1c')

plt.tight_layout()
chart3_path = os.path.join(output_dir, "chart3_peer_comparison.png")
plt.savefig(chart3_path, dpi=300)
plt.close()
print("Saved Chart 3")

# -------------------------------------------------------------
# CHART 4: DIVIDEND TRACK RECORD & PRUDENT ASSET QUALITY
# -------------------------------------------------------------
div_years = ['CY21', 'CY22', 'CY23', 'CY24', 'CY25', 'CY26E']
dps = [7.00, 7.00, 14.00, 15.00, 14.00, 14.00]         # Cash Dividend Per Share
coverage_pct = [165, 170, 178, 182, 175, 174]          # NPL Provisioning Coverage %
npl_ratio = [1.2, 1.4, 1.8, 2.5, 4.3, 4.2]             # NPL Infection Ratio %

fig, ax1 = plt.subplots(figsize=(10, 5), dpi=300)
bars = ax1.bar(div_years, dps, width=0.45, color='#0284c7', alpha=0.9, label='Dividend Per Share (PKR)')
ax1.set_ylabel('Dividend Per Share (PKR)', color='#0284c7', fontsize=11, fontweight='bold')
ax1.tick_params(axis='y', labelcolor='#0284c7')
ax1.set_ylim(0, 20)

ax2 = ax1.twinx()
ax2.plot(div_years, coverage_pct, color='#059669', marker='o', linewidth=2.5, markersize=8, label='Provisioning Coverage Ratio (%)')
ax2.plot(div_years, [n * 25 for n in npl_ratio], color='#dc2626', marker='^', linewidth=2.2, markersize=7, linestyle='--', label='Infection Ratio (x25 Scaled %)')
ax2.set_ylabel('Coverage Ratio (%)', color='#059669', fontsize=11, fontweight='bold')
ax2.tick_params(axis='y', labelcolor='#059669')
ax2.set_ylim(80, 210)

plt.title('Bank AL Habib Limited - Dividend Payouts vs Unshakable NPL Coverage (>170%)', fontsize=12, fontweight='bold', pad=15)
ax1.grid(axis='y', linestyle='--', alpha=0.3)
ax1.legend(loc='upper left', frameon=True, fontsize=8.5)
ax2.legend(loc='upper right', frameon=True, fontsize=8.5)

for bar in bars:
    yval = bar.get_height()
    ax1.annotate(f'Rs.{yval:.1f}', xy=(bar.get_x() + bar.get_width() / 2, yval), xytext=(0, 2), textcoords="offset points", ha='center', va='bottom', fontsize=8, fontweight='bold', color='#0369a1')

for i, txt in enumerate(coverage_pct):
    ax2.annotate(f'{txt}%', (div_years[i], coverage_pct[i]), xytext=(0, 6), textcoords="offset points", ha='center', fontsize=7.5, fontweight='bold', color='#047857')

for i, txt in enumerate(npl_ratio):
    ax2.annotate(f'{txt:.1f}%', (div_years[i], txt * 25), xytext=(0, -12), textcoords="offset points", ha='center', fontsize=7.5, fontweight='bold', color='#b91c1c')

plt.tight_layout()
chart4_path = os.path.join(output_dir, "chart4_dividends_npl_coverage.png")
plt.savefig(chart4_path, dpi=300)
plt.close()
print("Saved Chart 4")

# -------------------------------------------------------------
# BANNER IMAGE GENERATION VIA PILLOW (16:9 - 1200x675)
# -------------------------------------------------------------
w, h = 1200, 675
banner = Image.new("RGB", (w, h), "#0a192f")
draw = ImageDraw.Draw(banner)

# Gradient background (Deep Banking Navy to Emerald Slate)
for y in range(h):
    r = int(10 + (8 - 10) * (y / h))
    g = int(25 + (55 - 25) * (y / h))
    b = int(47 + (68 - 47) * (y / h))
    draw.line([(0, y), (w, y)], fill=(r, g, b))

# Architectural & Trade network motifs
for i in range(0, w, 28):
    draw.line([(i, 0), (i + 40, h)], fill=(16, 70, 85, 30), width=1)
for j in range(0, h, 32):
    draw.line([(0, j), (w, j - 10)], fill=(16, 70, 85, 30), width=1)

# Diagonal framing & corporate badge polygon
draw.polygon([(0, 0), (490, 0), (350, h), (0, h)], fill=(12, 34, 56))
draw.line([(490, 0), (350, h)], fill=(5, 150, 105), width=3)

# Glowing corporate orb
draw.ellipse([w - 360, -90, w + 160, 430], fill=(16, 52, 75))
draw.line([(w - 400, 0), (w, 400)], fill=(217, 119, 6), width=2)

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
draw.rectangle([(60, 45), (390, 85)], fill=(5, 150, 105))
draw.text((75, 52), "TRADE FINANCE LEADER (~20%)", fill="white", font=font_badge)

draw.rectangle([(410, 45), (580, 85)], fill=(2, 132, 199))
draw.text((425, 52), "PSX: BAHL", fill="white", font=font_badge)

draw.rectangle([(600, 45), (830, 85)], fill=(217, 119, 6))
draw.text((615, 52), "AAA PACRA RATING", fill="white", font=font_badge)

# Main Title
draw.text((60, 125), "BANK AL HABIB", fill="white", font=font_main)
draw.text((60, 185), "LIMITED (PSX: BAHL)", fill=(52, 211, 153), font=font_main)

# Subtitle
draw.text((60, 260), "Institutional Equity Research, Trade Moat & Forensic Valuation Dossier", fill=(226, 232, 240), font=font_sub)
draw.text((60, 298), "PKR 2.6T+ Deposits | 1,353 Branches | 86% CASA | 9M 2026 PAT PKR 24.2B | 8.3% Yield", fill=(148, 163, 184), font=font_sub)

# Metric Badges Container (Bottom cards)
metrics_cards = [
    ("MARKET PRICE", "PKR 168.00", "#38bdf8"),
    ("TRAILING P/E", "5.9x (EPS Rs. 28.60)", "#4ade80"),
    ("DEPOSIT BASE", "PKR 2.60 Trillion (86% CASA)", "#f59e0b"),
    ("DIVIDEND YIELD", "8.3% (9M Paid Rs. 10.50)", "#a855f7")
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

banner_jpg = os.path.join(output_dir, "bank-al-habib-bahl-title-banner.jpg")
banner_webp = os.path.join(output_dir, "bank-al-habib-bahl-title-banner.webp")

banner.save(banner_jpg, "JPEG", quality=95)
banner.save(banner_webp, "WEBP", quality=95)
print("Saved Banner JPG and WEBP")
