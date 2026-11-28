import os
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image, ImageDraw, ImageFont

output_dir = r"C:\Users\muhiuddin\OneDrive - Punjab Group of Colleges\Projects\SFH\PSX\POL\POL_261114"
os.makedirs(output_dir, exist_ok=True)

# -------------------------------------------------------------
# CHART 1: REVENUE, PAT & EPS (FY20 - FY25 & FY26/FY27 Run-Rate)
# -------------------------------------------------------------
years = ['FY20', 'FY21', 'FY22', 'FY23', 'FY24', 'FY25', 'FY26/27E']
net_sales = [36.54, 36.04, 51.95, 60.95, 65.29, 57.12, 68.50]  # PKR Billion
pat = [16.38, 13.38, 25.94, 36.45, 39.15, 24.18, 34.20]        # PKR Billion
eps = [57.69, 47.14, 91.37, 128.42, 137.93, 85.19, 120.48]    # PKR

fig, ax1 = plt.subplots(figsize=(10, 5), dpi=300)
color_rev = '#0f2942' # Deep Navy
color_pat = '#d97706' # Molten Gold / Amber

width = 0.38
x = np.arange(len(years))

rects1 = ax1.bar(x - width/2, net_sales, width, label='Net Sales (PKR Billion)', color=color_rev, alpha=0.9)
rects2 = ax1.bar(x + width/2, pat, width, label='Profit After Tax (PKR Billion)', color=color_pat, alpha=0.9)

ax1.set_ylabel('PKR Billion', fontsize=11, fontweight='bold', color='#0f2942')
ax1.tick_params(axis='y', labelcolor='#0f2942')
ax1.set_ylim(0, 80)

ax2 = ax1.twinx()
rects3 = ax2.plot(x, eps, color='#059669', marker='o', linewidth=2.5, markersize=8, label='EPS (PKR / Share)')
ax2.set_ylabel('Earnings Per Share - EPS (PKR)', color='#059669', fontsize=11, fontweight='bold')
ax2.tick_params(axis='y', labelcolor='#059669')
ax2.set_ylim(0, 160)

ax1.set_xticks(x)
ax1.set_xticklabels(years, fontsize=10, fontweight='bold')
plt.title('Pakistan Oilfields Limited (PSX: POL) - Revenue, Net Profit & EPS Trajectory', fontsize=13, fontweight='bold', pad=15)
ax1.grid(axis='y', linestyle='--', alpha=0.3)
ax1.legend(loc='upper left', frameon=True, fontsize=9)
ax2.legend(loc='upper right', frameon=True, fontsize=9)

for rect in rects1:
    h = rect.get_height()
    ax1.annotate(f'{h:.1f}B', xy=(rect.get_x() + rect.get_width()/2, h), xytext=(0, 2), textcoords="offset points", ha='center', fontsize=7.5, fontweight='bold')

for rect in rects2:
    h = rect.get_height()
    ax1.annotate(f'{h:.1f}B', xy=(rect.get_x() + rect.get_width()/2, h), xytext=(0, 2), textcoords="offset points", ha='center', fontsize=7.5, fontweight='bold', color='#b45309')

for i, txt in enumerate(eps):
    ax2.annotate(f'{txt:.1f}', (x[i], eps[i]), xytext=(0, 6), textcoords="offset points", ha='center', fontsize=8, fontweight='bold', color='#059669')

plt.tight_layout()
chart1_path = os.path.join(output_dir, "chart1_revenue_pat.png")
plt.savefig(chart1_path, dpi=300)
plt.close()
print("Saved Chart 1")

# -------------------------------------------------------------
# CHART 2: HYDROCARBON PRODUCTION VOLUMES
# -------------------------------------------------------------
prod_years = ['FY20', 'FY21', 'FY22', 'FY23', 'FY24', 'FY25', 'FY26/27E']
crude_oil_mbbl = [2.05, 1.98, 1.89, 1.81, 1.73, 1.62, 1.78]   # Million Barrels
gas_bcf = [26.8, 25.4, 24.1, 23.2, 22.5, 19.4, 22.8]          # Billion Cubic Feet (BCF)
lpg_tons = [54.2, 53.1, 51.8, 50.4, 48.9, 46.2, 50.5]          # Thousand Metric Tons

fig, ax1 = plt.subplots(figsize=(10, 5), dpi=300)
x = np.arange(len(prod_years))
width = 0.35

ax1.bar(x - width/2, crude_oil_mbbl, width, label='Crude Oil Production (Million Bbls)', color='#1e3a8a', alpha=0.85)
ax1.set_ylabel('Crude Oil (Million Barrels)', color='#1e3a8a', fontsize=11, fontweight='bold')
ax1.tick_params(axis='y', labelcolor='#1e3a8a')
ax1.set_ylim(0, 2.6)

ax2 = ax1.twinx()
ax2.plot(x + width/2, gas_bcf, color='#dc2626', marker='s', linewidth=2.5, markersize=7, label='Natural Gas (Billion Cu. Ft)')
ax2.plot(x + width/2, [t/2 for t in lpg_tons], color='#059669', marker='^', linewidth=2.2, linestyle='--', markersize=7, label='LPG (x20k Metric Tons)')
ax2.set_ylabel('Gas (BCF) / LPG Scaled', color='#dc2626', fontsize=11, fontweight='bold')
ax2.tick_params(axis='y', labelcolor='#dc2626')
ax2.set_ylim(0, 32)

ax1.set_xticks(x)
ax1.set_xticklabels(prod_years, fontsize=10, fontweight='bold')
plt.title('Pakistan Oilfields Limited - Hydrocarbon Production Mix & Razgir-1 Rebound', fontsize=13, fontweight='bold', pad=15)
ax1.grid(axis='y', linestyle='--', alpha=0.3)
ax1.legend(loc='upper left', frameon=True, fontsize=8.5)
ax2.legend(loc='upper right', frameon=True, fontsize=8.5)

for i in range(len(prod_years)):
    ax1.annotate(f'{crude_oil_mbbl[i]:.2f}M', (x[i] - width/2, crude_oil_mbbl[i]), xytext=(0, 2), textcoords="offset points", ha='center', fontsize=7.5, fontweight='bold')
    ax2.annotate(f'{gas_bcf[i]:.1f}', (x[i] + width/2, gas_bcf[i]), xytext=(0, 4), textcoords="offset points", ha='center', fontsize=7.5, fontweight='bold', color='#dc2626')

plt.tight_layout()
chart2_path = os.path.join(output_dir, "chart2_production_mix.png")
plt.savefig(chart2_path, dpi=300)
plt.close()
print("Saved Chart 2")

# -------------------------------------------------------------
# CHART 3: PEER COMPARISON (POL vs OGDC vs PPL vs MARI)
# -------------------------------------------------------------
peers = ['POL\n(Pakistan Oilfields)', 'OGDC\n(Oil & Gas Dev)', 'PPL\n(Pak Petroleum)', 'MARI\n(Mari Energies)']
pe_multiples = [5.6, 3.8, 3.9, 7.2]
div_yields = [12.8, 8.5, 9.2, 5.8]
circular_debt_exposure = [12.0, 48.0, 52.0, 18.0] # % of total assets tied in unrecovered gas circular debt

x = np.arange(len(peers))
width = 0.28

fig, ax1 = plt.subplots(figsize=(10, 5), dpi=300)
rects1 = ax1.bar(x - width, pe_multiples, width, label='P/E Multiple (x)', color='#2563eb', alpha=0.85)
rects2 = ax1.bar(x, div_yields, width, label='Dividend Yield (%)', color='#059669', alpha=0.85)
rects3 = ax1.bar(x + width, circular_debt_exposure, width, label='Circular Debt Exposure (% Assets)', color='#dc2626', alpha=0.85)

ax1.set_ylabel('Multiple (x) / Percentage (%)', fontsize=11, fontweight='bold')
ax1.set_ylim(0, 60)
ax1.set_xticks(x)
ax1.set_xticklabels(peers, fontsize=9.5, fontweight='bold')
plt.title('PSX E&P Peer Benchmarking: Valuation, Dividend Yield & Circular Debt Risk', fontsize=13, fontweight='bold', pad=15)
ax1.grid(axis='y', linestyle='--', alpha=0.3)
ax1.legend(loc='upper right', frameon=True, fontsize=9)

for rect in rects1:
    h = rect.get_height()
    ax1.annotate(f'{h:.1f}x', (rect.get_x() + rect.get_width()/2, h), xytext=(0, 2), textcoords="offset points", ha='center', fontsize=8, fontweight='bold', color='#1d4ed8')

for rect in rects2:
    h = rect.get_height()
    ax1.annotate(f'{h:.1f}%', (rect.get_x() + rect.get_width()/2, h), xytext=(0, 2), textcoords="offset points", ha='center', fontsize=8, fontweight='bold', color='#047857')

for rect in rects3:
    h = rect.get_height()
    ax1.annotate(f'{h:.0f}%', (rect.get_x() + rect.get_width()/2, h), xytext=(0, 2), textcoords="offset points", ha='center', fontsize=8, fontweight='bold', color='#b91c1c')

plt.tight_layout()
chart3_path = os.path.join(output_dir, "chart3_peer_comparison.png")
plt.savefig(chart3_path, dpi=300)
plt.close()
print("Saved Chart 3")

# -------------------------------------------------------------
# CHART 4: CASH & LIQUID INVESTMENTS VS 10-YEAR DPS HISTORY
# -------------------------------------------------------------
div_years = ['FY16', 'FY17', 'FY18', 'FY19', 'FY20', 'FY21', 'FY22', 'FY23', 'FY24', 'FY25', 'FY26E']
dps_pkr = [35.0, 33.3, 39.6, 50.0, 50.0, 50.0, 70.0, 80.0, 95.0, 75.0, 90.0]

fig, ax1 = plt.subplots(figsize=(10, 5), dpi=300)
color_bar = '#0284c7'

bars = ax1.bar(div_years, dps_pkr, width=0.55, color=color_bar, alpha=0.9, label='Dividend Per Share (PKR)')
ax1.set_ylabel('Dividend Per Share (PKR)', color=color_bar, fontsize=11, fontweight='bold')
ax1.tick_params(axis='y', labelcolor=color_bar)
ax1.set_ylim(0, 115)

# Add liquid cash backing indicator line
ax2 = ax1.twinx()
cash_per_share = [120, 145, 170, 210, 235, 260, 295, 330, 375, 386, 410] # PKR per share
ax2.plot(div_years, cash_per_share, color='#e11d48', marker='D', linewidth=2.5, markersize=7, label='Liquid Cash & T-Bills / Share (PKR)')
ax2.set_ylabel('Liquid Cash / Share (PKR)', color='#e11d48', fontsize=11, fontweight='bold')
ax2.tick_params(axis='y', labelcolor='#e11d48')
ax2.set_ylim(0, 480)

plt.title('Pakistan Oilfields Limited - 10-Year Dividend Track Record & Expanding Cash Cushion', fontsize=13, fontweight='bold', pad=15)
ax1.grid(axis='y', linestyle='--', alpha=0.3)
ax1.legend(loc='upper left', frameon=True, fontsize=9)
ax2.legend(loc='upper right', frameon=True, fontsize=9)

for bar in bars:
    yval = bar.get_height()
    ax1.annotate(f'Rs.{yval:.0f}',
                xy=(bar.get_x() + bar.get_width() / 2, yval),
                xytext=(0, 3), textcoords="offset points",
                ha='center', va='bottom', fontsize=8, fontweight='bold', color='#0369a1')

for i, txt in enumerate(cash_per_share):
    ax2.annotate(f'Rs.{txt:.0f}', (div_years[i], cash_per_share[i]), xytext=(0, 6), textcoords="offset points", ha='center', fontsize=7.5, fontweight='bold', color='#be123c')

plt.tight_layout()
chart4_path = os.path.join(output_dir, "chart4_cash_dividends.png")
plt.savefig(chart4_path, dpi=300)
plt.close()
print("Saved Chart 4")

# -------------------------------------------------------------
# BANNER IMAGE GENERATION VIA PILLOW (16:9 - 1200x675)
# -------------------------------------------------------------
w, h = 1200, 675
banner = Image.new("RGB", (w, h), "#081b29")
draw = ImageDraw.Draw(banner)

# Gradient background (Petrol Blue to Dark Obsidian)
for y in range(h):
    r = int(8 + (15 - 8) * (y / h))
    g = int(27 + (45 - 27) * (y / h))
    b = int(41 + (70 - 41) * (y / h))
    draw.line([(0, y), (w, y)], fill=(r, g, b))

# Subtle geological contour / seismic line overlay
for i in range(0, w, 25):
    draw.line([(i, 0), (i + 100, h)], fill=(15, 45, 75, 40), width=1)
for j in range(0, h, 35):
    draw.line([(0, j), (w, j - 20)], fill=(15, 45, 75, 40), width=1)

# Diagonal geometric framing
draw.polygon([(0, 0), (480, 0), (340, h), (0, h)], fill=(11, 32, 54))
draw.line([(480, 0), (340, h)], fill=(217, 119, 6), width=3)

# Circular energy motif
draw.ellipse([w - 380, -120, w + 160, 420], fill=(16, 42, 68))
draw.line([(w - 420, 0), (w, 420)], fill=(16, 185, 129), width=2)

# Load fonts
try:
    font_badge = ImageFont.truetype("arialbd.ttf", 18)
    font_main = ImageFont.truetype("arialbd.ttf", 46)
    font_sub = ImageFont.truetype("arial.ttf", 24)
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
draw.text((75, 52), "ATTOCK GROUP | E&P GIANT", fill="white", font=font_badge)

draw.rectangle([(330, 45), (490, 85)], fill=(2, 132, 199))
draw.text((345, 52), "PSX: POL", fill="white", font=font_badge)

draw.rectangle([(510, 45), (710, 85)], fill=(16, 185, 129))
draw.text((525, 52), "DIVIDEND KING: 13% YIELD", fill="white", font=font_badge)

# Main Title
draw.text((60, 125), "PAKISTAN OILFIELDS", fill="white", font=font_main)
draw.text((60, 185), "LIMITED", fill=(245, 158, 11), font=font_main)

# Subtitle
draw.text((60, 260), "Comprehensive Equity Research & Deep Forensic Valuation Dossier", fill=(226, 232, 240), font=font_sub)
draw.text((60, 298), "Zero Debt | PKR 109.5B Cash & T-Bills | Razgir-1 Growth Catalyst", fill=(148, 163, 184), font=font_sub)

# Metric Badges Container (Bottom cards)
metrics_cards = [
    ("MARKET PRICE", "PKR 674.00", "#38bdf8"),
    ("CASH & T-BILLS / SH", "PKR 385.70 (57% Cap)", "#4ade80"),
    ("DIVIDEND YIELD", "12.8% (FY25/26E)", "#f59e0b"),
    ("Q1 FY27 EPS", "PKR 30.10 (+45% YoY)", "#a855f7")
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

# Decorative Right Side Graphic / Production Pillars
pillar_x = 760
pillar_y_base = 560
bar_data = [
    ("FY20", 85, (2, 132, 199)),
    ("FY21", 70, (2, 132, 199)),
    ("FY22", 130, (2, 132, 199)),
    ("FY23", 180, (245, 158, 11)),
    ("FY24", 200, (16, 185, 129)),
    ("FY25", 135, (2, 132, 199)),
    ("FY26E", 175, (245, 158, 11))
]

draw.line([(pillar_x - 30, pillar_y_base), (w - 60, pillar_y_base)], fill=(100, 116, 139), width=2)
for idx, (lbl, h_val, b_col) in enumerate(bar_data):
    bx = pillar_x + idx * 55
    by = pillar_y_base - h_val
    draw.rectangle([(bx, by), (bx + 35, pillar_y_base)], fill=b_col)
    draw.text((bx + 2, pillar_y_base + 10), lbl, fill=(203, 213, 225), font=font_metrics)

draw.text((pillar_x, pillar_y_base - 220), "UNPARALLELED CASH FLOW & EARNINGS POWER", fill=(245, 158, 11), font=font_metrics)

# Footer bar
draw.rectangle([(0, h - 35), (w, h)], fill=(15, 23, 42))
draw.text((60, h - 26), "STOCKFOREXHUB.COM RESEARCH DESK | INDEPENDENT VALUATION", fill=(148, 163, 184), font=font_metrics)
draw.text((w - 280, h - 26), "NOVEMBER 14, 2026", fill=(148, 163, 184), font=font_metrics)

# Save images
banner_jpg = os.path.join(output_dir, "pakistan-oilfields-pol-title-banner.jpg")
banner_webp = os.path.join(output_dir, "pakistan-oilfields-pol-title-banner.webp")
banner.save(banner_jpg, format="JPEG", quality=95)
banner.save(banner_webp, format="WEBP", quality=95)
print("Saved Banner JPG and WEBP")
