import os
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image, ImageDraw, ImageFont

output_dir = r"C:\Users\muhiuddin\OneDrive - Punjab Group of Colleges\Projects\SFH\PSX\APL\APL_261121"
os.makedirs(output_dir, exist_ok=True)

# -------------------------------------------------------------
# CHART 1: REVENUE, PAT & EPS (FY21 - FY25 & FY26/FY27E)
# -------------------------------------------------------------
years = ['FY21', 'FY22', 'FY23', 'FY24', 'FY25', 'FY26/27E']
net_sales = [188.65, 370.07, 473.94, 526.32, 474.10, 580.00]  # PKR Billion
pat = [4.92, 18.54, 12.46, 13.82, 10.39, 18.50]               # PKR Billion
eps = [39.54, 149.00, 100.15, 111.09, 83.53, 148.70]          # PKR / Share

fig, ax1 = plt.subplots(figsize=(10, 5), dpi=300)
color_rev = '#1e3a8a' # Navy Blue
color_pat = '#d97706' # Molten Gold

width = 0.38
x = np.arange(len(years))

rects1 = ax1.bar(x - width/2, net_sales, width, label='Net Sales (PKR Billion)', color=color_rev, alpha=0.9)
rects2 = ax1.bar(x + width/2, [p * 15 for p in pat], width, label='PAT (x15 Scaled PKR B)', color=color_pat, alpha=0.9)

ax1.set_ylabel('Net Sales (PKR Billion)', fontsize=11, fontweight='bold', color=color_rev)
ax1.tick_params(axis='y', labelcolor=color_rev)
ax1.set_ylim(0, 680)

ax2 = ax1.twinx()
rects3 = ax2.plot(x, eps, color='#059669', marker='o', linewidth=2.5, markersize=8, label='EPS (PKR / Share)')
ax2.set_ylabel('Earnings Per Share - EPS (PKR)', color='#059669', fontsize=11, fontweight='bold')
ax2.tick_params(axis='y', labelcolor='#059669')
ax2.set_ylim(0, 180)

ax1.set_xticks(x)
ax1.set_xticklabels(years, fontsize=10, fontweight='bold')
plt.title('Attock Petroleum Limited (PSX: APL) - Revenue, Profit & EPS Growth Trajectory', fontsize=13, fontweight='bold', pad=15)
ax1.grid(axis='y', linestyle='--', alpha=0.3)
ax1.legend(loc='upper left', frameon=True, fontsize=8.5)
ax2.legend(loc='upper right', frameon=True, fontsize=8.5)

for rect in rects1:
    h = rect.get_height()
    ax1.annotate(f'{h:.1f}B', xy=(rect.get_x() + rect.get_width()/2, h), xytext=(0, 2), textcoords="offset points", ha='center', fontsize=7.5, fontweight='bold')

for i, txt in enumerate(pat):
    ax1.annotate(f'{txt:.1f}B', xy=(x[i] + width/2, txt * 15), xytext=(0, 2), textcoords="offset points", ha='center', fontsize=7.5, fontweight='bold', color='#b45309')

for i, txt in enumerate(eps):
    ax2.annotate(f'{txt:.1f}', (x[i], eps[i]), xytext=(0, 6), textcoords="offset points", ha='center', fontsize=8, fontweight='bold', color='#059669')

plt.tight_layout()
chart1_path = os.path.join(output_dir, "chart1_revenue_pat.png")
plt.savefig(chart1_path, dpi=300)
plt.close()
print("Saved Chart 1")

# -------------------------------------------------------------
# CHART 2: SALES VOLUMES & RETAIL OUTLET NETWORK
# -------------------------------------------------------------
vol_years = ['FY20', 'FY21', 'FY22', 'FY23', 'FY24', 'FY25', 'FY26E']
sales_vol = [1.65, 1.91, 2.32, 1.74, 1.61, 1.55, 1.65] # Million Metric Tons
retail_outlets = [690, 715, 735, 755, 785, 805, 825]   # Operational Outlets

fig, ax1 = plt.subplots(figsize=(10, 5), dpi=300)
x = np.arange(len(vol_years))
width = 0.4

rects_vol = ax1.bar(x, sales_vol, width, label='Petroleum Sales Volume (Million MT)', color='#0284c7', alpha=0.85)
ax1.set_ylabel('Sales Volume (Million Metric Tons)', color='#0284c7', fontsize=11, fontweight='bold')
ax1.tick_params(axis='y', labelcolor='#0284c7')
ax1.set_ylim(0, 3.0)

ax2 = ax1.twinx()
line_outlets = ax2.plot(x, retail_outlets, color='#dc2626', marker='s', linewidth=2.5, markersize=8, label='Retail Network (Operational Outlets)')
ax2.set_ylabel('Number of Retail Outlets', color='#dc2626', fontsize=11, fontweight='bold')
ax2.tick_params(axis='y', labelcolor='#dc2626')
ax2.set_ylim(600, 900)

ax1.set_xticks(x)
ax1.set_xticklabels(vol_years, fontsize=10, fontweight='bold')
plt.title('Attock Petroleum Limited - Retail Footprint Expansion & Petroleum Sales Volume', fontsize=13, fontweight='bold', pad=15)
ax1.grid(axis='y', linestyle='--', alpha=0.3)
ax1.legend(loc='upper left', frameon=True, fontsize=8.5)
ax2.legend(loc='upper right', frameon=True, fontsize=8.5)

for rect in rects_vol:
    h = rect.get_height()
    ax1.annotate(f'{h:.2f}M', xy=(rect.get_x() + rect.get_width()/2, h), xytext=(0, 2), textcoords="offset points", ha='center', fontsize=7.5, fontweight='bold')

for i, txt in enumerate(retail_outlets):
    ax2.annotate(f'{txt}', (x[i], retail_outlets[i]), xytext=(0, 6), textcoords="offset points", ha='center', fontsize=8, fontweight='bold', color='#dc2626')

plt.tight_layout()
chart2_path = os.path.join(output_dir, "chart2_sales_volumes.png")
plt.savefig(chart2_path, dpi=300)
plt.close()
print("Saved Chart 2")

# -------------------------------------------------------------
# CHART 3: OMC PEER COMPARISON (APL vs PSO vs SHEL vs HASCOL)
# -------------------------------------------------------------
peers = ['APL\n(Attock Petro)', 'PSO\n(Pakistan State Oil)', 'SHEL\n(Shell/Wafi)', 'HASCOL\n(Hascol Petro)']
pe_multiples = [4.5, 4.2, 7.8, 0.0]
div_yields = [6.8, 4.5, 3.2, 0.0]
circular_debt_pct = [8.5, 68.0, 14.5, 82.0]

x = np.arange(len(peers))
width = 0.28

fig, ax1 = plt.subplots(figsize=(10, 5), dpi=300)
rects1 = ax1.bar(x - width, pe_multiples, width, label='Forward P/E Multiple (x)', color='#2563eb', alpha=0.85)
rects2 = ax1.bar(x, div_yields, width, label='Dividend Yield (%)', color='#059669', alpha=0.85)
rects3 = ax1.bar(x + width, circular_debt_pct, width, label='Circular Debt / Receivables (% Assets)', color='#dc2626', alpha=0.85)

ax1.set_ylabel('Ratio (x) / Percentage (%)', fontsize=11, fontweight='bold')
ax1.set_ylim(0, 95)
ax1.set_xticks(x)
ax1.set_xticklabels(peers, fontsize=9.5, fontweight='bold')
plt.title('OMC Sector Peer Benchmarking: Valuation, Yield & Balance Sheet Exposure', fontsize=13, fontweight='bold', pad=15)
ax1.grid(axis='y', linestyle='--', alpha=0.3)
ax1.legend(loc='upper right', frameon=True, fontsize=9)

for rect in rects1:
    h = rect.get_height()
    if h > 0:
        ax1.annotate(f'{h:.1f}x', (rect.get_x() + rect.get_width()/2, h), xytext=(0, 2), textcoords="offset points", ha='center', fontsize=8, fontweight='bold', color='#1d4ed8')

for rect in rects2:
    h = rect.get_height()
    if h > 0:
        ax1.annotate(f'{h:.1f}%', (rect.get_x() + rect.get_width()/2, h), xytext=(0, 2), textcoords="offset points", ha='center', fontsize=8, fontweight='bold', color='#047857')

for rect in rects3:
    h = rect.get_height()
    ax1.annotate(f'{h:.1f}%', (rect.get_x() + rect.get_width()/2, h), xytext=(0, 2), textcoords="offset points", ha='center', fontsize=8, fontweight='bold', color='#b91c1c')

plt.tight_layout()
chart3_path = os.path.join(output_dir, "chart3_peer_comparison.png")
plt.savefig(chart3_path, dpi=300)
plt.close()
print("Saved Chart 3")

# -------------------------------------------------------------
# CHART 4: CASH & T-BILLS PER SHARE VS 10-YEAR DPS HISTORY
# -------------------------------------------------------------
div_years = ['FY17', 'FY18', 'FY19', 'FY20', 'FY21', 'FY22', 'FY23', 'FY24', 'FY25', 'FY26E']
dps_pkr = [28.3, 30.0, 16.0, 7.2, 21.6, 36.0, 27.5, 27.5, 25.5, 40.0]
cash_per_share = [115, 135, 160, 175, 195, 220, 250, 318, 234, 270] # Cash & T-Bills per share

fig, ax1 = plt.subplots(figsize=(10, 5), dpi=300)
color_bar = '#0284c7'

bars = ax1.bar(div_years, dps_pkr, width=0.55, color=color_bar, alpha=0.9, label='Dividend Per Share (PKR)')
ax1.set_ylabel('Dividend Per Share (PKR)', color=color_bar, fontsize=11, fontweight='bold')
ax1.tick_params(axis='y', labelcolor=color_bar)
ax1.set_ylim(0, 55)

ax2 = ax1.twinx()
ax2.plot(div_years, cash_per_share, color='#e11d48', marker='D', linewidth=2.5, markersize=7, label='Liquid Cash & T-Bills / Share (PKR)')
ax2.set_ylabel('Liquid Cash / Share (PKR)', color='#e11d48', fontsize=11, fontweight='bold')
ax2.tick_params(axis='y', labelcolor='#e11d48')
ax2.set_ylim(80, 360)

plt.title('Attock Petroleum Limited - 10-Year Dividend Payouts & Substantial Cash Reserves', fontsize=13, fontweight='bold', pad=15)
ax1.grid(axis='y', linestyle='--', alpha=0.3)
ax1.legend(loc='upper left', frameon=True, fontsize=9)
ax2.legend(loc='upper right', frameon=True, fontsize=9)

for bar in bars:
    yval = bar.get_height()
    ax1.annotate(f'Rs.{yval:.1f}', xy=(bar.get_x() + bar.get_width() / 2, yval), xytext=(0, 2), textcoords="offset points", ha='center', va='bottom', fontsize=7.5, fontweight='bold', color='#0369a1')

for i, txt in enumerate(cash_per_share):
    ax2.annotate(f'Rs.{txt}', (div_years[i], cash_per_share[i]), xytext=(0, 6), textcoords="offset points", ha='center', fontsize=7.5, fontweight='bold', color='#be123c')

plt.tight_layout()
chart4_path = os.path.join(output_dir, "chart4_cash_dividends.png")
plt.savefig(chart4_path, dpi=300)
plt.close()
print("Saved Chart 4")

# -------------------------------------------------------------
# BANNER IMAGE GENERATION VIA PILLOW (16:9 - 1200x675)
# -------------------------------------------------------------
w, h = 1200, 675
banner = Image.new("RGB", (w, h), "#081a2e")
draw = ImageDraw.Draw(banner)

# Gradient background (Petrol Blue to Dark Slate)
for y in range(h):
    r = int(8 + (18 - 8) * (y / h))
    g = int(26 + (48 - 26) * (y / h))
    b = int(46 + (80 - 46) * (y / h))
    draw.line([(0, y), (w, y)], fill=(r, g, b))

# Subtle grid/storage tank overlay
for i in range(0, w, 28):
    draw.line([(i, 0), (i + 60, h)], fill=(16, 50, 85, 35), width=1)
for j in range(0, h, 35):
    draw.line([(0, j), (w, j - 15)], fill=(16, 50, 85, 35), width=1)

# Diagonal framing
draw.polygon([(0, 0), (470, 0), (330, h), (0, h)], fill=(12, 34, 58))
draw.line([(470, 0), (330, h)], fill=(217, 119, 6), width=3)

# Circular energy glow
draw.ellipse([w - 380, -120, w + 160, 420], fill=(18, 48, 78))
draw.line([(w - 420, 0), (w, 420)], fill=(16, 185, 129), width=2)

try:
    font_badge = ImageFont.truetype("arialbd.ttf", 18)
    font_main = ImageFont.truetype("arialbd.ttf", 46)
    font_sub = ImageFont.truetype("arial.ttf", 23)
    font_metrics = ImageFont.truetype("arialbd.ttf", 15)
    font_val = ImageFont.truetype("arialbd.ttf", 22)
except:
    font_badge = ImageFont.load_default()
    font_main = font_badge
    font_sub = font_badge
    font_metrics = font_badge
    font_val = font_badge

# Top Header Badges
draw.rectangle([(60, 45), (310, 85)], fill=(217, 119, 6))
draw.text((75, 52), "ATTOCK GROUP | OMC LEADER", fill="white", font=font_badge)

draw.rectangle([(330, 45), (490, 85)], fill=(2, 132, 199))
draw.text((345, 52), "PSX: APL", fill="white", font=font_badge)

draw.rectangle([(510, 45), (710, 85)], fill=(16, 185, 129))
draw.text((525, 52), "817+ RETAIL STATIONS", fill="white", font=font_badge)

# Main Title
draw.text((60, 125), "ATTOCK PETROLEUM", fill="white", font=font_main)
draw.text((60, 185), "LIMITED", fill=(245, 158, 11), font=font_main)

# Subtitle
draw.text((60, 260), "Comprehensive Equity Research & Deep Forensic Valuation Dossier", fill=(226, 232, 240), font=font_sub)
draw.text((60, 298), "Zero Debt | PKR 29.1B Liquid Cash & T-Bills | Q1 FY27 EPS PKR 53.36 (+74%)", fill=(148, 163, 184), font=font_sub)

# Metric Badges Container (Bottom cards)
metrics_cards = [
    ("MARKET PRICE", "PKR 575.00", "#38bdf8"),
    ("CASH & T-BILLS / SH", "PKR 234.00 (41% Cap)", "#4ade80"),
    ("Q1 FY27 EPS", "PKR 53.36 (+74% YoY)", "#f59e0b"),
    ("FORWARD P/E", "2.7x Run-Rate / 4.5x", "#a855f7")
]

card_w = 255
card_h = 100
start_x = 60
start_y = 390

for i, (m_title, m_val, val_col) in enumerate(metrics_cards):
    cx = start_x + (i % 2) * 275
    cy = start_y + (i // 2) * 115
    draw.rectangle([(cx, cy), (cx + card_w, cy + card_h)], fill=(15, 23, 42), outline=(51, 65, 85), width=2)
    draw.text((cx + 15, cy + 15), m_title, fill=(148, 163, 184), font=font_metrics)
    draw.text((cx + 15, cy + 45), m_val, fill=val_col, font=font_val)

# Decorative Right Side Graphic / Growth Pillars
pillar_x = 760
pillar_y_base = 560
bar_data = [
    ("FY21", 70, (2, 132, 199)),
    ("FY22", 180, (16, 185, 129)),
    ("FY23", 130, (2, 132, 199)),
    ("FY24", 145, (2, 132, 199)),
    ("FY25", 115, (245, 158, 11)),
    ("FY26E", 170, (16, 185, 129))
]

draw.line([(pillar_x - 30, pillar_y_base), (w - 60, pillar_y_base)], fill=(100, 116, 139), width=2)
for idx, (lbl, h_val, b_col) in enumerate(bar_data):
    bx = pillar_x + idx * 55
    by = pillar_y_base - h_val
    draw.rectangle([(bx, by), (bx + 35, pillar_y_base)], fill=b_col)
    draw.text((bx + 2, pillar_y_base + 10), lbl, fill=(203, 213, 225), font=font_metrics)

draw.text((pillar_x, pillar_y_base - 220), "UNPARALLELED DOWNSTREAM QUALITY & CASH FLOW", fill=(245, 158, 11), font=font_metrics)

# Footer bar
draw.rectangle([(0, h - 35), (w, h)], fill=(15, 23, 42))
draw.text((60, h - 26), "STOCKFOREXHUB.COM RESEARCH DESK | INDEPENDENT VALUATION", fill=(148, 163, 184), font=font_metrics)
draw.text((w - 280, h - 26), "NOVEMBER 21, 2026", fill=(148, 163, 184), font=font_metrics)

# Save images
banner_jpg = os.path.join(output_dir, "attock-petroleum-apl-title-banner.jpg")
banner_webp = os.path.join(output_dir, "attock-petroleum-apl-title-banner.webp")
banner.save(banner_jpg, format="JPEG", quality=95)
banner.save(banner_webp, format="WEBP", quality=95)
print("Saved Banner JPG and WEBP")
