import os
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image, ImageDraw, ImageFont

output_dir = r"C:\Users\muhiuddin\OneDrive - Punjab Group of Colleges\Projects\SFH\PSX\UBL\UBL_261204"
os.makedirs(output_dir, exist_ok=True)

# 0. AI GENERATED TITLE IMAGE (.jpg, .png, .webp)
ai_src = r"C:\Users\muhiuddin\.gemini\antigravity\brain\279afc68-8721-43f9-b814-1fccf435157b\ubl_equity_research_title_1796358371981.jpg"
if os.path.exists(ai_src):
    im_ai = Image.open(ai_src)
    im_ai.convert("RGB").save(os.path.join(output_dir, "united-bank-ltd-ubl-title-image.jpg"), "JPEG", quality=95)
    im_ai.save(os.path.join(output_dir, "united-bank-ltd-ubl-title-image.png"), "PNG")
    im_ai.save(os.path.join(output_dir, "united-bank-ltd-ubl-title-image.webp"), "WEBP", quality=92)
    print("Saved AI title images (.jpg, .png, .webp)")

# 1. CHART 1: NET MARKUP, PAT & EPS (CY21 - CY26E)
years = ['CY21', 'CY22', 'CY23', 'CY24', 'CY25', 'CY26E']
net_markup = [75.8, 108.4, 152.6, 198.5, 345.2, 375.0]
pat = [30.4, 31.5, 55.2, 75.2, 128.0, 152.0]
eps = [12.42, 12.88, 22.52, 30.70, 51.33, 60.70]

fig, ax1 = plt.subplots(figsize=(10, 5), dpi=300)
x = np.arange(len(years))
w_bar = 0.36
r1 = ax1.bar(x - w_bar/2, net_markup, w_bar, label='Net Interest Income (PKR Billion)', color='#1e3a8a', alpha=0.9)
r2 = ax1.bar(x + w_bar/2, pat, w_bar, label='Net Profit After Tax (PKR Billion)', color='#059669', alpha=0.85)
ax1.set_ylabel('PKR Billion', fontsize=11, fontweight='bold', color='#1e3a8a')
ax1.set_ylim(0, 440)

ax2 = ax1.twinx()
ax2.plot(x, eps, color='#d97706', marker='o', linewidth=2.8, markersize=8, label='Profit Per Share - EPS (PKR)')
ax2.set_ylabel('EPS (PKR / Share)', color='#d97706', fontsize=11, fontweight='bold')
ax2.set_ylim(0, 75)

ax1.set_xticks(x)
ax1.set_xticklabels(years, fontsize=10, fontweight='bold')
plt.title('United Bank Limited (PSX: UBL) - Income, Net Profit & EPS Growth (CY21-CY26E)', fontsize=12, fontweight='bold', pad=15)
ax1.grid(axis='y', linestyle='--', alpha=0.3)
ax1.legend(loc='upper left', frameon=True, fontsize=8.5)
ax2.legend(loc='upper right', frameon=True, fontsize=8.5)

for rect in r1:
    ax1.annotate(f'{rect.get_height():.1f}B', (rect.get_x() + rect.get_width()/2, rect.get_height()), xytext=(0, 2), textcoords="offset points", ha='center', fontsize=7.5, fontweight='bold', color='#1e3a8a')
for rect in r2:
    ax1.annotate(f'{rect.get_height():.1f}B', (rect.get_x() + rect.get_width()/2, rect.get_height()), xytext=(0, 2), textcoords="offset points", ha='center', fontsize=7.5, fontweight='bold', color='#047857')
for i, v in enumerate(eps):
    ax2.annotate(f'Rs.{v:.1f}', (x[i], v), xytext=(0, 6), textcoords="offset points", ha='center', fontsize=8, fontweight='bold', color='#b45309')

plt.tight_layout()
plt.savefig(os.path.join(output_dir, "chart1_revenue_pat.png"), dpi=300)
plt.close()

# 2. CHART 2: DEPOSITS, INVESTMENTS, ADVANCES & CASA %
dep_years = ['CY21', 'CY22', 'CY23', 'CY24', 'CY25', '9M 26']
deposits = [1.89, 2.18, 3.52, 4.35, 5.17, 6.50]
investments = [1.35, 1.85, 3.60, 6.20, 9.95, 9.53]
advances = [0.72, 0.96, 1.05, 1.22, 1.37, 1.72]
casa_pct = [74.5, 75.8, 77.2, 78.5, 79.4, 80.2]

fig, ax1 = plt.subplots(figsize=(10, 5), dpi=300)
x = np.arange(len(dep_years))
w_bar = 0.28
rd = ax1.bar(x - w_bar, deposits, w_bar, label='Customer Deposits (PKR Trillion)', color='#0284c7', alpha=0.9)
ri = ax1.bar(x, investments, w_bar, label='Govt Bond Investments (PKR Trillion)', color='#8b5cf6', alpha=0.85)
ra = ax1.bar(x + w_bar, advances, w_bar, label='Customer Loans (PKR Trillion)', color='#10b981', alpha=0.85)
ax1.set_ylabel('PKR Trillion', fontsize=11, fontweight='bold')
ax1.set_ylim(0, 11.8)

ax2 = ax1.twinx()
ax2.plot(x, casa_pct, color='#dc2626', marker='s', linewidth=2.5, markersize=8, label='Low-Cost CASA Ratio (%)')
ax2.set_ylabel('CASA Ratio (%)', color='#dc2626', fontsize=11, fontweight='bold')
ax2.set_ylim(68, 86)

ax1.set_xticks(x)
ax1.set_xticklabels(dep_years, fontsize=10, fontweight='bold')
plt.title('UBL Balance Sheet: PKR 6.50 Trillion Customer Deposits & Low-Cost Funding', fontsize=12, fontweight='bold', pad=15)
ax1.grid(axis='y', linestyle='--', alpha=0.3)
ax1.legend(loc='upper left', frameon=True, fontsize=8)
ax2.legend(loc='upper right', frameon=True, fontsize=8)

for rect in rd:
    ax1.annotate(f'{rect.get_height():.2f}T', (rect.get_x() + rect.get_width()/2, rect.get_height()), xytext=(0, 2), textcoords="offset points", ha='center', fontsize=7, fontweight='bold', color='#0369a1')
for rect in ri:
    ax1.annotate(f'{rect.get_height():.2f}T', (rect.get_x() + rect.get_width()/2, rect.get_height()), xytext=(0, 2), textcoords="offset points", ha='center', fontsize=7, fontweight='bold', color='#6d28d9')
for i, v in enumerate(casa_pct):
    ax2.annotate(f'{v:.1f}%', (x[i], v), xytext=(0, 6), textcoords="offset points", ha='center', fontsize=7.5, fontweight='bold', color='#b91c1c')

plt.tight_layout()
plt.savefig(os.path.join(output_dir, "chart2_deposits_casa_advances.png"), dpi=300)
plt.close()

# 3. CHART 3: PEER COMPARISON (LIVE DEC 4 FLOOR PRICE PKR 342.87)
peers = ['UBL\n(Floor 342.87)', 'MEBL\n(Meezan Bank)', 'MCB\n(MCB Bank)', 'BAHL\n(Bank AL Habib)', 'HBL\n(Habib Bank)']
pe_multiples = [5.94, 6.85, 6.40, 5.87, 4.90]
pb_multiples = [1.62, 2.45, 1.75, 1.33, 0.78]
div_yields = [10.2, 9.5, 11.0, 8.3, 7.6]
roe_pct = [30.0, 40.0, 28.5, 25.5, 17.5]

x = np.arange(len(peers))
width = 0.20
fig, ax1 = plt.subplots(figsize=(10, 5), dpi=300)
r1 = ax1.bar(x - 1.5*width, pe_multiples, width, label='P/E Ratio (x)', color='#2563eb', alpha=0.85)
r2 = ax1.bar(x - 0.5*width, [pb * 5 for pb in pb_multiples], width, label='P/B Ratio (x5 Scaled)', color='#059669', alpha=0.85)
r3 = ax1.bar(x + 0.5*width, div_yields, width, label='Dividend Yield (%)', color='#d97706', alpha=0.85)
r4 = ax1.bar(x + 1.5*width, [r/2 for r in roe_pct], width, label='ROE (% / 2)', color='#dc2626', alpha=0.85)

ax1.set_ylabel('Ratio / Percentage', fontsize=11, fontweight='bold')
ax1.set_ylim(0, 24)
ax1.set_xticks(x)
ax1.set_xticklabels(peers, fontsize=8.5, fontweight='bold')
plt.title('UBL vs. Top Pakistani Banks: Price, Dividend Yield & Profitability (Dec 4, 2026)', fontsize=12, fontweight='bold', pad=15)
ax1.grid(axis='y', linestyle='--', alpha=0.3)
ax1.legend(loc='upper right', frameon=True, fontsize=8)

for rect in r1:
    ax1.annotate(f'{rect.get_height():.1f}x', (rect.get_x() + rect.get_width()/2, rect.get_height()), xytext=(0, 2), textcoords="offset points", ha='center', fontsize=7.5, fontweight='bold', color='#1d4ed8')
for i, pb in enumerate(pb_multiples):
    ax1.annotate(f'{pb:.2f}x', (x[i] - 0.5*width, pb * 5), xytext=(0, 2), textcoords="offset points", ha='center', fontsize=7.5, fontweight='bold', color='#047857')
for rect in r3:
    ax1.annotate(f'{rect.get_height():.1f}%', (rect.get_x() + rect.get_width()/2, rect.get_height()), xytext=(0, 2), textcoords="offset points", ha='center', fontsize=7.5, fontweight='bold', color='#b45309')
for i, r in enumerate(roe_pct):
    ax1.annotate(f'{r:.0f}%', (x[i] + 1.5*width, r/2), xytext=(0, 2), textcoords="offset points", ha='center', fontsize=7.5, fontweight='bold', color='#b91c1c')

plt.tight_layout()
plt.savefig(os.path.join(output_dir, "chart3_peer_comparison.png"), dpi=300)
plt.close()

# 4. CHART 4: DIVIDEND HISTORY & CAPITAL SAFETY
div_years = ['CY21', 'CY22', 'CY23', 'CY24', 'CY25', 'CY26E']
dps = [9.00, 9.00, 22.00, 22.00, 29.50, 35.00]
car_pct = [18.2, 17.5, 18.8, 19.8, 19.5, 19.4]
npl_ratio = [10.2, 9.5, 8.8, 7.6, 6.8, 6.5]

fig, ax1 = plt.subplots(figsize=(10, 5), dpi=300)
bars = ax1.bar(div_years, dps, width=0.45, color='#0284c7', alpha=0.9, label='Cash Dividend Per Share (PKR)')
ax1.set_ylabel('Dividend Per Share (PKR)', color='#0284c7', fontsize=11, fontweight='bold')
ax1.set_ylim(0, 44)

ax2 = ax1.twinx()
ax2.plot(div_years, car_pct, color='#059669', marker='o', linewidth=2.5, markersize=8, label='Capital Safety Buffer - CAR (%)')
ax2.plot(div_years, npl_ratio, color='#dc2626', marker='^', linewidth=2.2, markersize=7, linestyle='--', label='Bad Loans Ratio - NPL (%)')
ax2.set_ylabel('CAR & NPL Ratio (%)', color='#059669', fontsize=11, fontweight='bold')
ax2.set_ylim(0, 26)

plt.title('UBL Cash Dividends vs. Bank Safety Buffer (19.4% CAR) & Falling Bad Loans', fontsize=12, fontweight='bold', pad=15)
ax1.grid(axis='y', linestyle='--', alpha=0.3)
ax1.legend(loc='upper left', frameon=True, fontsize=8.5)
ax2.legend(loc='upper right', frameon=True, fontsize=8.5)

for bar in bars:
    ax1.annotate(f'Rs.{bar.get_height():.1f}', (bar.get_x() + bar.get_width()/2, bar.get_height()), xytext=(0, 2), textcoords="offset points", ha='center', fontsize=8, fontweight='bold', color='#0369a1')
for i, v in enumerate(car_pct):
    ax2.annotate(f'{v:.1f}%', (div_years[i], v), xytext=(0, 6), textcoords="offset points", ha='center', fontsize=7.5, fontweight='bold', color='#047857')
for i, v in enumerate(npl_ratio):
    ax2.annotate(f'{v:.1f}%', (div_years[i], v), xytext=(0, 6), textcoords="offset points", ha='center', fontsize=7.5, fontweight='bold', color='#b91c1c')

plt.tight_layout()
plt.savefig(os.path.join(output_dir, "chart4_dividends_npl_coverage.png"), dpi=300)
plt.close()

# 5. BANNER IMAGE (1200x675)
w, h = 1200, 675
banner = Image.new("RGB", (w, h), "#0a192f")
draw = ImageDraw.Draw(banner)

for y in range(h):
    r = int(10 + (12 - 10) * (y / h))
    g = int(25 + (52 - 25) * (y / h))
    b = int(47 + (84 - 47) * (y / h))
    draw.line([(0, y), (w, y)], fill=(r, g, b))

draw.polygon([(0, 0), (490, 0), (350, h), (0, h)], fill=(12, 34, 56))
draw.line([(490, 0), (350, h)], fill=(5, 150, 105), width=3)
draw.ellipse([w - 360, -90, w + 160, 430], fill=(16, 52, 75))

try:
    font_badge = ImageFont.truetype("arialbd.ttf", 17)
    font_main = ImageFont.truetype("arialbd.ttf", 46)
    font_sub = ImageFont.truetype("arial.ttf", 21)
    font_metrics = ImageFont.truetype("arialbd.ttf", 14)
    font_val = ImageFont.truetype("arialbd.ttf", 20)
except:
    font_badge = font_main = font_sub = font_metrics = font_val = ImageFont.load_default()

draw.rectangle([(60, 45), (290, 85)], fill=(5, 150, 105))
draw.text((75, 53), "AAA VIS CREDIT RATING", fill="white", font=font_badge)

draw.rectangle([(310, 45), (595, 85)], fill=(2, 132, 199))
draw.text((325, 53), "PETER LYNCH SCORE: 84/100", fill="white", font=font_badge)

draw.rectangle([(615, 45), (920, 85)], fill=(217, 119, 6))
draw.text((630, 53), "WARREN BUFFETT SCORE: 86/100", fill="white", font=font_badge)

draw.text((60, 125), "UNITED BANK LIMITED", fill="white", font=font_main)
draw.text((60, 185), "(PSX: UBL)", fill=(52, 211, 153), font=font_main)
draw.text((60, 260), "Institutional Equity Research, Digital Moat & Forensic Valuation Dossier", fill=(226, 232, 240), font=font_sub)
draw.text((60, 298), "PKR 6.5T+ Deposits | 2,100+ Branches | 9M 2026 PAT PKR 116.6B | 30% ROE | 10.2% Yield", fill=(148, 163, 184), font=font_sub)

metrics_cards = [
    ("MARKET PRICE", "PKR 342.87 (Floor)", "#38bdf8"),
    ("TRAILING P/E", "5.94x (30% ROE)", "#4ade80"),
    ("DIVIDEND YIELD", "10.2% (9M Paid Rs. 24)", "#f59e0b"),
    ("MARKET CAPITALIZATION", "PKR 858.5 Billion", "#a855f7")
]

for i, (label, val, col) in enumerate(metrics_cards):
    x_pos = 60 + i * 275
    draw.rectangle([(x_pos, 510), (x_pos + 250, 610)], fill=(15, 34, 52), outline=col, width=2)
    draw.text((x_pos + 16, 528), label, fill=(148, 163, 184), font=font_metrics)
    draw.text((x_pos + 16, 560), val, fill="white", font=font_val)

banner.save(os.path.join(output_dir, "united-bank-ltd-ubl-title-banner.jpg"), "JPEG", quality=95)
banner.save(os.path.join(output_dir, "united-bank-ltd-ubl-title-banner.png"), "PNG")
banner.save(os.path.join(output_dir, "united-bank-ltd-ubl-title-banner.webp"), "WEBP", quality=92)
print("All UBL assets generated cleanly.")
