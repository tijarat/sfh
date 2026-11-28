import os
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image, ImageDraw, ImageFont

output_dir = r"C:\Users\muhiuddin\OneDrive - Punjab Group of Colleges\Projects\SFH\PSX\ZAL\ZAL_261123"
os.makedirs(output_dir, exist_ok=True)

# -------------------------------------------------------------
# CHART 1: REVENUE, PAT & EPS (FY23 - FY26 & FY27E Run-Rate)
# -------------------------------------------------------------
years = ['FY23', 'FY24', 'FY25', 'FY26', 'FY27E (Run-rate)']
revenue = [159.0, 442.0, 1342.9, 2774.8, 4835.0]  # PKR Million
pat = [81.0, 293.0, 671.0, 1394.4, 2310.0]        # PKR Million
eps = [0.45, 1.45, 3.04, 5.31, 8.80]             # PKR / Share

fig, ax1 = plt.subplots(figsize=(10, 5), dpi=300)
color_rev = '#0f766e' # Teal / Emerald
color_pat = '#d97706' # Amber / Gold

width = 0.36
x = np.arange(len(years))

rects1 = ax1.bar(x - width/2, revenue, width, label='Net Revenue (PKR Million)', color=color_rev, alpha=0.9)
rects2 = ax1.bar(x + width/2, pat, width, label='Profit After Tax (PKR Million)', color=color_pat, alpha=0.9)

ax1.set_ylabel('PKR Million', fontsize=11, fontweight='bold', color=color_rev)
ax1.tick_params(axis='y', labelcolor=color_rev)
ax1.set_ylim(0, 5500)

ax2 = ax1.twinx()
rects3 = ax2.plot(x, eps, color='#2563eb', marker='o', linewidth=2.8, markersize=8, label='EPS (PKR / Share)')
ax2.set_ylabel('Earnings Per Share - EPS (PKR)', color='#2563eb', fontsize=11, fontweight='bold')
ax2.tick_params(axis='y', labelcolor='#2563eb')
ax2.set_ylim(0, 11)

ax1.set_xticks(x)
ax1.set_xticklabels(years, fontsize=10, fontweight='bold')
plt.title('Zarea Limited (PSX: ZAL) - Rapid Revenue, PAT & EPS Growth (FY23 - FY27E)', fontsize=13, fontweight='bold', pad=15)
ax1.grid(axis='y', linestyle='--', alpha=0.3)
ax1.legend(loc='upper left', frameon=True, fontsize=8.5)
ax2.legend(loc='upper right', frameon=True, fontsize=8.5)

for rect in rects1:
    h = rect.get_height()
    ax1.annotate(f'Rs.{int(h):,}M', xy=(rect.get_x() + rect.get_width()/2, h), xytext=(0, 2), textcoords="offset points", ha='center', fontsize=7.5, fontweight='bold', color='#0f766e')

for rect in rects2:
    h = rect.get_height()
    ax1.annotate(f'Rs.{int(h):,}M', xy=(rect.get_x() + rect.get_width()/2, h), xytext=(0, 2), textcoords="offset points", ha='center', fontsize=7.5, fontweight='bold', color='#b45309')

for i, txt in enumerate(eps):
    ax2.annotate(f'Rs.{txt:.2f}', (x[i], eps[i]), xytext=(0, 6), textcoords="offset points", ha='center', fontsize=8, fontweight='bold', color='#1d4ed8')

plt.tight_layout()
chart1_path = os.path.join(output_dir, "chart1_revenue_pat.png")
plt.savefig(chart1_path, dpi=300)
plt.close()
print("Saved Chart 1")

# -------------------------------------------------------------
# CHART 2: PROFIT COMPOSITION: GROSS PROFIT VS OTHER INCOME
# -------------------------------------------------------------
fy_labels = ['FY24', 'FY25', 'FY26', 'Q1 FY27']
gp_data = [145.0, 444.8, 887.2, 580.3]        # Gross Profit (PKR Million)
other_inc = [185.0, 395.0, 873.0, 85.0]       # Other Income / Treasury gains (PKR Million)
pbt_pat = [293.0, 671.0, 1394.4, 577.6]      # Net Profit (PAT)

fig, ax1 = plt.subplots(figsize=(10, 5), dpi=300)
x = np.arange(len(fy_labels))
width = 0.28

rects_gp = ax1.bar(x - width, gp_data, width, label='Gross Operating Profit (PKR M)', color='#0284c7', alpha=0.9)
rects_oi = ax1.bar(x, other_inc, width, label='Other Income / Treasury Gains (PKR M)', color='#8b5cf6', alpha=0.9)
rects_pat = ax1.bar(x + width, pbt_pat, width, label='Reported Net Profit / PAT (PKR M)', color='#10b981', alpha=0.9)

ax1.set_ylabel('PKR Million', fontsize=11, fontweight='bold')
ax1.set_ylim(0, 1600)
ax1.set_xticks(x)
ax1.set_xticklabels(fy_labels, fontsize=10, fontweight='bold')
plt.title('Zarea Limited - Forensic Profit Composition: Core Trading vs Treasury Other Income', fontsize=12, fontweight='bold', pad=15)
ax1.grid(axis='y', linestyle='--', alpha=0.3)
ax1.legend(loc='upper left', frameon=True, fontsize=9)

for rect in rects_gp:
    h = rect.get_height()
    ax1.annotate(f'{int(h)}M', xy=(rect.get_x() + rect.get_width()/2, h), xytext=(0, 2), textcoords="offset points", ha='center', fontsize=7.5, fontweight='bold', color='#0369a1')

for rect in rects_oi:
    h = rect.get_height()
    ax1.annotate(f'{int(h)}M', xy=(rect.get_x() + rect.get_width()/2, h), xytext=(0, 2), textcoords="offset points", ha='center', fontsize=7.5, fontweight='bold', color='#6d28d9')

for rect in rects_pat:
    h = rect.get_height()
    ax1.annotate(f'{int(h)}M', xy=(rect.get_x() + rect.get_width()/2, h), xytext=(0, 2), textcoords="offset points", ha='center', fontsize=7.5, fontweight='bold', color='#047857')

plt.tight_layout()
chart2_path = os.path.join(output_dir, "chart2_revenue_breakdown_margins.png")
plt.savefig(chart2_path, dpi=300)
plt.close()
print("Saved Chart 2")

# -------------------------------------------------------------
# CHART 3: PEER COMPARISON (TECH & PLATFORM SECTOR PSX)
# -------------------------------------------------------------
peers = ['Zarea (ZAL)\nB2B Marketplace', 'Systems (SYS)\nIT Services', 'Avanceon (AVN)\nAutomation/SCADA', 'Octopus (OCTOPUS)\nIndustrial Cloud', 'Air Link (AIRLINK)\nTech Distribution']
pe_multiples = [5.8, 14.5, 9.2, 16.8, 6.2]
roe_pct = [41.0, 28.5, 18.2, 19.5, 29.8]
profit_growth_pct = [107.8, 22.4, 15.0, 28.0, 65.0]

x = np.arange(len(peers))
width = 0.26

fig, ax1 = plt.subplots(figsize=(10, 5), dpi=300)
rects1 = ax1.bar(x - width, pe_multiples, width, label='Trailing P/E Ratio (x)', color='#2563eb', alpha=0.85)
rects2 = ax1.bar(x, roe_pct, width, label='Return on Equity - ROE (%)', color='#059669', alpha=0.85)
rects3 = ax1.bar(x + width, [min(g, 100) for g in profit_growth_pct], width, label='YoY Earnings Growth (Capped at 100%)', color='#d97706', alpha=0.85)

ax1.set_ylabel('Ratio (x) / Percentage (%)', fontsize=11, fontweight='bold')
ax1.set_ylim(0, 115)
ax1.set_xticks(x)
ax1.set_xticklabels(peers, fontsize=8.5, fontweight='bold')
plt.title('PSX Technology & Platform Sector Benchmarking: Valuation vs Growth & Return', fontsize=12, fontweight='bold', pad=15)
ax1.grid(axis='y', linestyle='--', alpha=0.3)
ax1.legend(loc='upper right', frameon=True, fontsize=8.5)

for rect in rects1:
    h = rect.get_height()
    ax1.annotate(f'{h:.1f}x', (rect.get_x() + rect.get_width()/2, h), xytext=(0, 2), textcoords="offset points", ha='center', fontsize=8, fontweight='bold', color='#1d4ed8')

for rect in rects2:
    h = rect.get_height()
    ax1.annotate(f'{h:.1f}%', (rect.get_x() + rect.get_width()/2, h), xytext=(0, 2), textcoords="offset points", ha='center', fontsize=8, fontweight='bold', color='#047857')

for i, g in enumerate(profit_growth_pct):
    h = min(g, 100)
    ax1.annotate(f'{g:.0f}%', (x[i] + width, h), xytext=(0, 2), textcoords="offset points", ha='center', fontsize=8, fontweight='bold', color='#b45309')

plt.tight_layout()
chart3_path = os.path.join(output_dir, "chart3_peer_comparison.png")
plt.savefig(chart3_path, dpi=300)
plt.close()
print("Saved Chart 3")

# -------------------------------------------------------------
# CHART 4: BALANCE SHEET EXPANSION & EQUITY CAPITALIZATION
# -------------------------------------------------------------
bs_periods = ['FY23', 'FY24', 'FY25', 'FY26', 'Post-Right (Est)']
total_assets = [350, 1150, 2410, 4792, 7800]    # PKR Million
total_equity = [210, 750, 1850, 3405, 6405]     # PKR Million
bvps_pkr = [0.80, 2.85, 7.05, 12.97, 16.75]     # PKR per share

fig, ax1 = plt.subplots(figsize=(10, 5), dpi=300)
color_bar = '#0284c7'

width = 0.35
x = np.arange(len(bs_periods))

rects_a = ax1.bar(x - width/2, total_assets, width, label='Total Assets (PKR Million)', color='#475569', alpha=0.85)
rects_e = ax1.bar(x + width/2, total_equity, width, label='Shareholders Equity (PKR Million)', color='#059669', alpha=0.9)

ax1.set_ylabel('PKR Million', color='#0f172a', fontsize=11, fontweight='bold')
ax1.tick_params(axis='y', labelcolor='#0f172a')
ax1.set_ylim(0, 9000)

ax2 = ax1.twinx()
ax2.plot(x, bvps_pkr, color='#dc2626', marker='D', linewidth=2.5, markersize=8, label='Book Value Per Share (PKR)')
ax2.set_ylabel('Book Value Per Share (PKR)', color='#dc2626', fontsize=11, fontweight='bold')
ax2.tick_params(axis='y', labelcolor='#dc2626')
ax2.set_ylim(0, 22)

ax1.set_xticks(x)
ax1.set_xticklabels(bs_periods, fontsize=9.5, fontweight='bold')
plt.title('Zarea Limited - Balance Sheet Scaling & Right Issue Capital Infusion', fontsize=13, fontweight='bold', pad=15)
ax1.grid(axis='y', linestyle='--', alpha=0.3)
ax1.legend(loc='upper left', frameon=True, fontsize=8.5)
ax2.legend(loc='upper right', frameon=True, fontsize=8.5)

for rect in rects_a:
    h = rect.get_height()
    ax1.annotate(f'Rs.{int(h):,}M', xy=(rect.get_x() + rect.get_width()/2, h), xytext=(0, 2), textcoords="offset points", ha='center', fontsize=7.5, fontweight='bold', color='#334155')

for rect in rects_e:
    h = rect.get_height()
    ax1.annotate(f'Rs.{int(h):,}M', xy=(rect.get_x() + rect.get_width()/2, h), xytext=(0, 2), textcoords="offset points", ha='center', fontsize=7.5, fontweight='bold', color='#047857')

for i, txt in enumerate(bvps_pkr):
    ax2.annotate(f'Rs.{txt:.2f}', (x[i], bvps_pkr[i]), xytext=(0, 6), textcoords="offset points", ha='center', fontsize=8, fontweight='bold', color='#b91c1c')

plt.tight_layout()
chart4_path = os.path.join(output_dir, "chart4_balance_sheet_equity.png")
plt.savefig(chart4_path, dpi=300)
plt.close()
print("Saved Chart 4")

# -------------------------------------------------------------
# BANNER IMAGE GENERATION VIA PILLOW (16:9 - 1200x675)
# -------------------------------------------------------------
w, h = 1200, 675
banner = Image.new("RGB", (w, h), "#081b29")
draw = ImageDraw.Draw(banner)

# Gradient background (Deep Navy to Tech Emerald Blue)
for y in range(h):
    r = int(8 + (12 - 8) * (y / h))
    g = int(27 + (55 - 27) * (y / h))
    b = int(41 + (65 - 41) * (y / h))
    draw.line([(0, y), (w, y)], fill=(r, g, b))

# Subtle grid/matrix pattern overlay
for i in range(0, w, 32):
    draw.line([(i, 0), (i + 50, h)], fill=(16, 65, 80, 40), width=1)
for j in range(0, h, 35):
    draw.line([(0, j), (w, j - 10)], fill=(16, 65, 80, 40), width=1)

# Diagonal framing & tech polygon
draw.polygon([(0, 0), (480, 0), (340, h), (0, h)], fill=(10, 38, 55))
draw.line([(480, 0), (340, h)], fill=(16, 185, 129), width=3)

# Glowing circle / platform network nodes
draw.ellipse([w - 380, -100, w + 160, 440], fill=(15, 52, 72))
draw.line([(w - 420, 0), (w, 420)], fill=(14, 165, 233), width=2)

try:
    font_badge = ImageFont.truetype("arialbd.ttf", 18)
    font_main = ImageFont.truetype("arialbd.ttf", 48)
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
draw.rectangle([(60, 45), (370, 85)], fill=(16, 185, 129))
draw.text((75, 52), "B2B E-COMMERCE & COMMODITY", fill="white", font=font_badge)

draw.rectangle([(390, 45), (550, 85)], fill=(14, 165, 233))
draw.text((405, 52), "PSX: ZAL", fill="white", font=font_badge)

draw.rectangle([(570, 45), (780, 85)], fill=(217, 119, 6))
draw.text((585, 52), "10-YR STZA TAX EXEMPTION", fill="white", font=font_badge)

# Main Title
draw.text((60, 125), "ZAREA LIMITED", fill="white", font=font_main)
draw.text((60, 185), "(PSX: ZAL)", fill=(52, 211, 153), font=font_main)

# Subtitle
draw.text((60, 260), "Comprehensive Equity Research & Forensic Valuation Dossier", fill=(226, 232, 240), font=font_sub)
draw.text((60, 298), "FY26 PAT PKR 1.39B (+108%) | Q1 FY27 Revenue PKR 1.21B (+54%) | PKR 3.0B Right Issue", fill=(148, 163, 184), font=font_sub)

# Metric Badges Container (Bottom cards)
metrics_cards = [
    ("MARKET PRICE", "PKR 31.10", "#38bdf8"),
    ("TRAILING P/E (FY26)", "5.86x (EPS Rs.5.31)", "#4ade80"),
    ("Q1 FY27 EPS", "PKR 2.20 (Rs.8.80 Run-Rate)", "#f59e0b"),
    ("RIGHT ISSUE", "120M Shares @ Rs.25 (Rs.3B)", "#a855f7")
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

banner_jpg = os.path.join(output_dir, "zarea-limited-zal-title-banner.jpg")
banner_webp = os.path.join(output_dir, "zarea-limited-zal-title-banner.webp")

banner.save(banner_jpg, "JPEG", quality=95)
banner.save(banner_webp, "WEBP", quality=95)
print("Saved Banner JPG and WEBP")
