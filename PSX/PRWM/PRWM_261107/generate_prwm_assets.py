import os
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image, ImageDraw, ImageFont

output_dir = r"C:\Users\muhiuddin\OneDrive - Punjab Group of Colleges\Projects\SFH\PSX\PRWM\PRWM_261107"
os.makedirs(output_dir, exist_ok=True)

# -------------------------------------------------------------
# CHART 1: REVENUE & PROFIT AFTER TAX (FY20 - FY25 & FY26E)
# -------------------------------------------------------------
years = ['FY20', 'FY21', 'FY22', 'FY23', 'FY24', 'FY25', 'FY26E']
revenue_pkr_b = [6.02, 8.15, 12.86, 14.65, 18.75, 18.19, 19.50]
pat_pkr_m = [154.8, 641.6, 349.9, 153.1, 86.7, 91.1, 245.0]

fig, ax1 = plt.subplots(figsize=(10, 5), dpi=300)
color_rev = '#1b365d'
color_pat = '#008080'

width = 0.4
x = np.arange(len(years))

rects1 = ax1.bar(x - width/2, revenue_pkr_b, width, label='Net Sales (PKR Billion)', color=color_rev, alpha=0.9)
ax1.set_ylabel('Net Sales (PKR Billion)', color=color_rev, fontsize=11, fontweight='bold')
ax1.tick_params(axis='y', labelcolor=color_rev)
ax1.set_ylim(0, 24)

ax2 = ax1.twinx()
rects2 = ax2.plot(x + width/2, pat_pkr_m, color=color_pat, marker='o', linewidth=2.5, markersize=8, label='PAT (PKR Million)')
ax2.set_ylabel('Profit After Tax (PKR Million)', color=color_pat, fontsize=11, fontweight='bold')
ax2.tick_params(axis='y', labelcolor=color_pat)
ax2.set_ylim(0, 750)

ax1.set_xticks(x)
ax1.set_xticklabels(years, fontsize=10, fontweight='bold')
plt.title('Prosperity Weaving Mills Ltd (PSX: PRWM) - Revenue & Net Profit Trend', fontsize=13, fontweight='bold', pad=15)
ax1.grid(axis='y', linestyle='--', alpha=0.3)

# Data labels
for rect in rects1:
    height = rect.get_height()
    ax1.annotate(f'{height:.2f}B',
                xy=(rect.get_x() + rect.get_width() / 2, height),
                xytext=(0, 3), textcoords="offset points",
                ha='center', va='bottom', fontsize=8, fontweight='bold')

for i, txt in enumerate(pat_pkr_m):
    ax2.annotate(f'{txt:.1f}M', (x[i] + width/2, pat_pkr_m[i]),
                 xytext=(0, 7), textcoords="offset points",
                 ha='center', va='bottom', fontsize=8, fontweight='bold', color=color_pat)

plt.tight_layout()
chart1_path = os.path.join(output_dir, "chart1_revenue_pat.png")
plt.savefig(chart1_path, dpi=300)
plt.close()
print("Saved chart 1")

# -------------------------------------------------------------
# CHART 2: MARGINS TREND ANALYSIS
# -------------------------------------------------------------
gross_margins = [8.80, 14.34, 8.52, 7.46, 6.31, 6.52, 6.80]
ebitda_margins = [6.80, 12.10, 6.45, 5.12, 4.35, 4.58, 5.10]
net_margins = [2.57, 7.87, 2.72, 1.04, 0.46, 0.50, 1.26]

fig, ax = plt.subplots(figsize=(10, 5), dpi=300)
ax.plot(years, gross_margins, marker='s', color='#1b365d', linewidth=2.5, label='Gross Margin (%)')
ax.plot(years, ebitda_margins, marker='^', color='#d97706', linewidth=2.2, label='EBITDA Margin (%)')
ax.plot(years, net_margins, marker='o', color='#059669', linewidth=2.5, label='Net Margin (%)')

ax.set_ylabel('Percentage (%)', fontsize=11, fontweight='bold')
ax.set_title('Prosperity Weaving Mills Ltd - Margin Squeeze & Recovery Trajectory', fontsize=13, fontweight='bold', pad=15)
ax.set_ylim(-0.5, 16)
ax.grid(True, linestyle='--', alpha=0.4)
ax.legend(loc='upper right', frameon=True, fontsize=10)

for i in range(len(years)):
    ax.annotate(f'{gross_margins[i]:.1f}%', (years[i], gross_margins[i]), xytext=(0, 5), textcoords="offset points", ha='center', fontsize=8, fontweight='bold')
    ax.annotate(f'{net_margins[i]:.2f}%', (years[i], net_margins[i]), xytext=(0, -12), textcoords="offset points", ha='center', fontsize=8, fontweight='bold', color='#059669')

plt.tight_layout()
chart2_path = os.path.join(output_dir, "chart2_margins.png")
plt.savefig(chart2_path, dpi=300)
plt.close()
print("Saved chart 2")

# -------------------------------------------------------------
# CHART 3: PEER COMPARISON & VALUATION (P/B vs ROE)
# -------------------------------------------------------------
peers = ['PRWM\n(Prosperity)', 'NML\n(Nishat)', 'KML\n(Kohinoor)', 'SFL\n(Sapphire)', 'ELCM\n(Ellcot)']
pb_ratios = [0.38, 0.45, 0.52, 0.65, 0.41]
pe_ratios = [10.5, 6.2, 5.8, 7.1, 8.4]
roe_pct = [3.6, 7.4, 9.2, 10.5, 5.1]

x = np.arange(len(peers))
width = 0.35

fig, ax1 = plt.subplots(figsize=(10, 5), dpi=300)
rects1 = ax1.bar(x - width/2, pb_ratios, width, label='Price-to-Book (P/B)', color='#2563eb', alpha=0.85)
ax1.set_ylabel('Price-to-Book Ratio (x)', color='#2563eb', fontsize=11, fontweight='bold')
ax1.tick_params(axis='y', labelcolor='#2563eb')
ax1.set_ylim(0, 1.0)

ax2 = ax1.twinx()
rects2 = ax2.plot(x + width/2, roe_pct, color='#dc2626', marker='D', linewidth=2.5, markersize=8, label='Return on Equity (ROE %)')
ax2.set_ylabel('ROE (%)', color='#dc2626', fontsize=11, fontweight='bold')
ax2.tick_params(axis='y', labelcolor='#dc2626')
ax2.set_ylim(0, 15)

ax1.set_xticks(x)
ax1.set_xticklabels(peers, fontsize=9, fontweight='bold')
plt.title('Textile Weaving & Composite Peers: Valuation (P/B) vs Return on Equity (ROE)', fontsize=13, fontweight='bold', pad=15)
ax1.grid(axis='y', linestyle='--', alpha=0.3)

for rect in rects1:
    h = rect.get_height()
    ax1.annotate(f'{h:.2f}x', (rect.get_x() + rect.get_width()/2, h), xytext=(0, 3), textcoords="offset points", ha='center', fontsize=8, fontweight='bold')

for i, txt in enumerate(roe_pct):
    ax2.annotate(f'{txt:.1f}%', (x[i] + width/2, roe_pct[i]), xytext=(0, 6), textcoords="offset points", ha='center', fontsize=8, fontweight='bold', color='#dc2626')

plt.tight_layout()
chart3_path = os.path.join(output_dir, "chart3_peer_comparison.png")
plt.savefig(chart3_path, dpi=300)
plt.close()
print("Saved chart 3")

# -------------------------------------------------------------
# CHART 4: CAPITAL STRUCTURE & DEBT TREND
# -------------------------------------------------------------
total_borrowings = [2450, 2810, 3340, 3510, 3167, 2978, 2750] # PKR Million
total_equity = [1720, 2240, 2480, 2550, 2610, 2680, 2850] # PKR Million
gearing_ratio = [borrowing / equity for borrowing, equity in zip(total_borrowings, total_equity)]

fig, ax1 = plt.subplots(figsize=(10, 5), dpi=300)
x = np.arange(len(years))
width = 0.35

ax1.bar(x - width/2, total_borrowings, width, label='Total Borrowings (PKR M)', color='#dc2626', alpha=0.8)
ax1.bar(x + width/2, total_equity, width, label='Shareholders Equity (PKR M)', color='#1e3a8a', alpha=0.85)
ax1.set_ylabel('PKR Million', fontsize=11, fontweight='bold')
ax1.set_ylim(0, 4200)

ax2 = ax1.twinx()
ax2.plot(x, gearing_ratio, color='#059669', marker='o', linewidth=2.5, markersize=7, label='Debt-to-Equity Ratio (x)')
ax2.set_ylabel('Debt-to-Equity (x)', color='#059669', fontsize=11, fontweight='bold')
ax2.tick_params(axis='y', labelcolor='#059669')
ax2.set_ylim(0.5, 2.0)

ax1.set_xticks(x)
ax1.set_xticklabels(years, fontsize=10, fontweight='bold')
plt.title('Prosperity Weaving Mills Ltd - Deleveraging & Capital Structure Evolution', fontsize=13, fontweight='bold', pad=15)
ax1.grid(axis='y', linestyle='--', alpha=0.3)
ax1.legend(loc='upper left', frameon=True, fontsize=9)
ax2.legend(loc='upper right', frameon=True, fontsize=9)

for i, g in enumerate(gearing_ratio):
    ax2.annotate(f'{g:.2f}x', (x[i], g), xytext=(0, 6), textcoords="offset points", ha='center', fontsize=8, fontweight='bold', color='#059669')

plt.tight_layout()
chart4_path = os.path.join(output_dir, "chart4_debt_equity.png")
plt.savefig(chart4_path, dpi=300)
plt.close()
print("Saved chart 4")

# -------------------------------------------------------------
# BANNER IMAGE GENERATION VIA PILLOW (16:9 - 1200x675)
# -------------------------------------------------------------
w, h = 1200, 675
banner = Image.new("RGB", (w, h), "#0a192f")
draw = ImageDraw.Draw(banner)

# Gradient background simulation
for y in range(h):
    r = int(10 + (25 - 10) * (y / h))
    g = int(25 + (50 - 25) * (y / h))
    b = int(47 + (90 - 47) * (y / h))
    draw.line([(0, y), (w, y)], fill=(r, g, b))

# Weave pattern overlay (subtle grid)
for i in range(0, w, 30):
    draw.line([(i, 0), (i, h)], fill=(20, 60, 95, 30), width=1)
for j in range(0, h, 30):
    draw.line([(0, j), (w, j)], fill=(20, 60, 95, 30), width=1)

# Diagonal accents
draw.polygon([(0, 0), (450, 0), (320, h), (0, h)], fill=(13, 37, 63))
draw.line([(450, 0), (320, h)], fill=(0, 180, 216), width=3)

# Glowing accent shapes
draw.ellipse([w - 350, -100, w + 150, 400], fill=(16, 52, 89))
draw.line([(w - 400, 0), (w, 400)], fill=(16, 185, 129), width=2)

# Load fonts
try:
    font_badge = ImageFont.truetype("arialbd.ttf", 18)
    font_ticker = ImageFont.truetype("arialbd.ttf", 26)
    font_main = ImageFont.truetype("arialbd.ttf", 46)
    font_sub = ImageFont.truetype("arial.ttf", 24)
    font_metrics = ImageFont.truetype("arialbd.ttf", 16)
    font_val = ImageFont.truetype("arialbd.ttf", 22)
except:
    font_badge = ImageFont.load_default()
    font_ticker = font_badge
    font_main = font_badge
    font_sub = font_badge
    font_metrics = font_badge
    font_val = font_badge

# Top Header / Tags
draw.rectangle([(60, 45), (320, 85)], fill=(16, 185, 129))
draw.text((75, 52), "NAGINA GROUP | PACRA A-", fill="white", font=font_badge)

draw.rectangle([(340, 45), (520, 85)], fill=(2, 132, 199))
draw.text((355, 52), "PSX: PRWM", fill="white", font=font_badge)

# Main Title
draw.text((60, 125), "PROSPERITY WEAVING", fill="white", font=font_main)
draw.text((60, 185), "MILLS LIMITED", fill=(56, 189, 248), font=font_main)

# Subtitle
draw.text((60, 260), "Comprehensive Equity Research & Deep Fundamental Analysis", fill=(226, 232, 240), font=font_sub)
draw.text((60, 298), "382 Air-Jet Looms | 8.2 MW Solar | Low PB Deep Value Play", fill=(148, 163, 184), font=font_sub)

# Metric Badges Container (Bottom cards)
metrics_cards = [
    ("MARKET PRICE", "PKR 51.50", "#38bdf8"),
    ("BOOK VALUE / SH", "PKR 140.06", "#4ade80"),
    ("P/B DISCOUNT", "63.2% (0.37x)", "#f59e0b"),
    ("Q1 FY26 EPS", "PKR 3.41 (+36%)", "#a855f7")
]

card_w = 250
card_h = 100
start_x = 60
start_y = 390

for i, (m_title, m_val, val_col) in enumerate(metrics_cards):
    cx = start_x + (i % 2) * 270
    cy = start_y + (i // 2) * 115
    draw.rectangle([(cx, cy), (cx + card_w, cy + card_h)], fill=(15, 23, 42), outline=(51, 65, 85), width=2)
    draw.text((cx + 15, cy + 15), m_title, fill=(148, 163, 184), font=font_metrics)
    draw.text((cx + 15, cy + 45), m_val, fill=val_col, font=font_val)

# Decorative Right Side Graphic / Data Pillars
pillar_x = 750
pillar_y_base = 560
bar_data = [
    ("FY20", 70, (2, 132, 199)),
    ("FY21", 170, (16, 185, 129)),
    ("FY22", 130, (2, 132, 199)),
    ("FY23", 110, (2, 132, 199)),
    ("FY24", 100, (245, 158, 11)),
    ("FY25", 105, (2, 132, 199)),
    ("FY26E", 145, (16, 185, 129))
]

draw.line([(pillar_x - 30, pillar_y_base), (w - 60, pillar_y_base)], fill=(100, 116, 139), width=2)
for idx, (lbl, h_val, b_col) in enumerate(bar_data):
    bx = pillar_x + idx * 55
    by = pillar_y_base - h_val
    draw.rectangle([(bx, by), (bx + 35, pillar_y_base)], fill=b_col)
    draw.text((bx + 2, pillar_y_base + 10), lbl, fill=(203, 213, 225), font=font_metrics)

draw.text((pillar_x, pillar_y_base - 200), "OPERATIONAL RESILIENCE & MARGIN REBOUND", fill=(56, 189, 248), font=font_metrics)

# Footer bar
draw.rectangle([(0, h - 35), (w, h)], fill=(15, 23, 42))
draw.text((60, h - 26), "STOCKFOREXHUB.COM RESEARCH DESK | INDEPENDENT VALUATION", fill=(148, 163, 184), font=font_metrics)
draw.text((w - 280, h - 26), "NOVEMBER 07, 2026", fill=(148, 163, 184), font=font_metrics)

# Save images
banner_jpg = os.path.join(output_dir, "prosperity-weaving-prwm-title-banner.jpg")
banner_webp = os.path.join(output_dir, "prosperity-weaving-prwm-title-banner.webp")
banner.save(banner_jpg, format="JPEG", quality=95)
banner.save(banner_webp, format="WEBP", quality=95)
print("Saved banner JPG and WEBP")
