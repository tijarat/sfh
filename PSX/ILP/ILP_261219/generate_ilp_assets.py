import os
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image, ImageDraw, ImageFont

output_dir = r"C:\Users\muhiuddin\OneDrive - Punjab Group of Colleges\Projects\SFH\PSX\ILP\ILP_261219"
os.makedirs(output_dir, exist_ok=True)

# 0. AI GENERATED TITLE IMAGE (.jpg, .png, .webp)
ai_src = r"C:\Users\muhiuddin\.gemini\antigravity\brain\279afc68-8721-43f9-b814-1fccf435157b\interloop_equity_research_cover_1797667472314.jpg"
if os.path.exists(ai_src):
    im_ai = Image.open(ai_src)
    im_ai.convert("RGB").save(os.path.join(output_dir, "interloop-ilp-title-image.jpg"), "JPEG", quality=95)
    im_ai.save(os.path.join(output_dir, "interloop-ilp-title-image.png"), "PNG")
    im_ai.save(os.path.join(output_dir, "interloop-ilp-title-image.webp"), "WEBP", quality=92)
    print("Saved AI title images (.jpg, .png, .webp)")

# 1. CHART 1: REVENUE, PAT & EPS (FY22 - FY27E)
years = ['FY22', 'FY23', 'FY24', 'FY25', 'FY26', 'FY27E']
revenue = [90.89, 119.20, 156.13, 173.38, 187.70, 212.00]
pat = [12.36, 20.17, 15.77, 5.38, 12.45, 16.00]
eps = [8.80, 14.39, 11.25, 3.96, 9.06, 11.40]

fig, ax1 = plt.subplots(figsize=(10, 5), dpi=300)
x = np.arange(len(years)); wb = 0.36
r1 = ax1.bar(x - wb/2, revenue, wb, label='Consolidated Revenue (PKR Billion)', color='#1e3a8a', alpha=0.9)
r2 = ax1.bar(x + wb/2, pat, wb, label='Profit After Tax (PKR Billion)', color='#059669', alpha=0.85)
ax1.set_ylabel('PKR Billion', fontsize=11, fontweight='bold', color='#1e3a8a'); ax1.set_ylim(0, 250)

ax2 = ax1.twinx()
ax2.plot(x, eps, color='#d97706', marker='o', linewidth=2.8, markersize=8, label='Basic EPS (PKR / Share)')
ax2.set_ylabel('EPS (PKR / Share)', color='#d97706', fontsize=11, fontweight='bold'); ax2.set_ylim(0, 18)

ax1.set_xticks(x); ax1.set_xticklabels(years, fontsize=10, fontweight='bold')
plt.title('Interloop Limited (PSX: ILP) - Consolidated Revenue, PAT & EPS (FY22-FY27E)', fontsize=12, fontweight='bold', pad=15)
ax1.grid(axis='y', linestyle='--', alpha=0.3)
ax1.legend(loc='upper left', frameon=True, fontsize=8.5)
ax2.legend(loc='upper right', frameon=True, fontsize=8.5)

for rect in r1:
    ax1.annotate(f'{rect.get_height():.1f}B', (rect.get_x()+rect.get_width()/2, rect.get_height()), xytext=(0, 2), textcoords="offset points", ha='center', fontsize=7.5, fontweight='bold', color='#1e3a8a')
for rect in r2:
    ax1.annotate(f'{rect.get_height():.1f}B', (rect.get_x()+rect.get_width()/2, rect.get_height()), xytext=(0, 2), textcoords="offset points", ha='center', fontsize=7.5, fontweight='bold', color='#047857')
for i, v in enumerate(eps):
    ax2.annotate(f'Rs.{v:.2f}', (x[i], v), xytext=(0, 6), textcoords="offset points", ha='center', fontsize=8, fontweight='bold', color='#b45309')

plt.tight_layout()
plt.savefig(os.path.join(output_dir, "chart1_revenue_pat.png"), dpi=300)
plt.close()

# 2. CHART 2: GROSS MARGIN, ROE & DIVIDEND TURNAROUND
m_years = ['FY22', 'FY23', 'FY24', 'FY25', 'FY26']
gm = [28.68, 33.45, 27.89, 20.29, 22.98]
roe = [48.99, 54.71, 29.46, 9.74, 20.38]
dps = [2.00, 4.50, 1.00, 1.00, 4.00]

fig, (axL, axR) = plt.subplots(1, 2, figsize=(10, 4.8), dpi=300)
axL.plot(m_years, gm, marker='o', linewidth=2.5, color='#1e3a8a', label='Gross Margin (%)')
axL.plot(m_years, roe, marker='s', linewidth=2.5, color='#059669', label='ROE (%)')
axL.set_title('Gross Margin & ROE Recovery', fontsize=11, fontweight='bold')
axL.set_ylim(0, 62); axL.grid(axis='y', linestyle='--', alpha=0.3); axL.legend(loc='upper right', fontsize=8)
for i, v in enumerate(gm):
    axL.annotate(f'{v:.1f}%', (m_years[i], v), xytext=(0, 5), textcoords="offset points", ha='center', fontsize=7.5, fontweight='bold', color='#1e3a8a')
for i, v in enumerate(roe):
    axL.annotate(f'{v:.1f}%', (m_years[i], v), xytext=(0, 5), textcoords="offset points", ha='center', fontsize=7.5, fontweight='bold', color='#047857')

bars = axR.bar(m_years, dps, width=0.5, color='#d97706', alpha=0.9)
axR.set_title('Annual Cash Dividend (PKR / Share)', fontsize=11, fontweight='bold')
axR.set_ylim(0, 5.5); axR.grid(axis='y', linestyle='--', alpha=0.3)
for bar in bars:
    axR.annotate(f'Rs.{bar.get_height():.2f}', (bar.get_x()+bar.get_width()/2, bar.get_height()), xytext=(0, 3), textcoords="offset points", ha='center', fontsize=8, fontweight='bold', color='#b45309')

plt.tight_layout()
plt.savefig(os.path.join(output_dir, "chart2_segments_capacity.png"), dpi=300)
plt.close()

# 3. CHART 3: PSX TEXTILE PEER COMPARISON
peers = ['ILP\n(Interloop)', 'NML\n(Nishat Mills)', 'GATM\n(Gul Ahmed)', 'FML\n(Feroze1888)', 'NCL\n(Nishat Chun.)']
pe_vals = [9.93, 2.85, 17.5, 19.5, 7.0]
roe_vals = [20.4, 8.6, 1.8, 2.4, 7.0]
div_vals = [4.0, 1.6, 0.0, 0.0, 8.85]

x = np.arange(len(peers)); width = 0.25
fig, ax1 = plt.subplots(figsize=(10, 5), dpi=300)
r1 = ax1.bar(x - width, pe_vals, width, label='P/E Ratio (x)', color='#2563eb', alpha=0.85)
r2 = ax1.bar(x, roe_vals, width, label='ROE (%)', color='#059669', alpha=0.85)
r3 = ax1.bar(x + width, div_vals, width, label='Dividend Yield (%)', color='#d97706', alpha=0.85)

ax1.set_ylabel('Multiple / Percentage', fontsize=11, fontweight='bold'); ax1.set_ylim(0, 26)
ax1.set_xticks(x); ax1.set_xticklabels(peers, fontsize=9, fontweight='bold')
plt.title('PSX Textile Composite Peers: Valuation, ROE & Dividend Yield (Dec 19, 2026)', fontsize=12, fontweight='bold', pad=15)
ax1.grid(axis='y', linestyle='--', alpha=0.3); ax1.legend(loc='upper right', frameon=True, fontsize=8.5)

for rect in r1:
    ax1.annotate(f'{rect.get_height():.1f}x', (rect.get_x()+rect.get_width()/2, rect.get_height()), xytext=(0, 2), textcoords="offset points", ha='center', fontsize=7.5, fontweight='bold', color='#1d4ed8')
for rect in r2:
    ax1.annotate(f'{rect.get_height():.1f}%', (rect.get_x()+rect.get_width()/2, rect.get_height()), xytext=(0, 2), textcoords="offset points", ha='center', fontsize=7.5, fontweight='bold', color='#047857')
for rect in r3:
    ax1.annotate(f'{rect.get_height():.1f}%', (rect.get_x()+rect.get_width()/2, rect.get_height()), xytext=(0, 2), textcoords="offset points", ha='center', fontsize=7.5, fontweight='bold', color='#b45309')

plt.tight_layout()
plt.savefig(os.path.join(output_dir, "chart3_peer_comparison.png"), dpi=300)
plt.close()

# 4. CHART 4: VALUATION SCENARIOS & ENTRY PRICE GUIDE
scenarios = ['Bear Case\n(Energy/Tariffs)', 'Current Price\n(Dec 19, 2026)', 'Base Fair Value\n(12M Target)', 'Bull Case\n(Full Ramp)']
vals = [78.0, 100.5, 119.0, 140.0]
bar_cols = ['#dc2626', '#0284c7', '#059669', '#7c3aed']

fig, ax = plt.subplots(figsize=(10, 4.8), dpi=300)
bars = ax.bar(scenarios, vals, width=0.45, color=bar_cols, alpha=0.9)
ax.axhline(112.0, color='#d97706', linestyle='--', linewidth=1.8, label='Max Buy-Up-To Rate (PKR 112.00)')
ax.axhline(89.0, color='#059669', linestyle=':', linewidth=1.8, label='Best Buy / Deep Bargain Below PKR 89.00')
ax.set_ylabel('Share Price (PKR)', fontsize=11, fontweight='bold'); ax.set_ylim(0, 165)
plt.title('Interloop Limited (PSX: ILP) - Valuation Scenarios & Buy-Zone Ladder', fontsize=12, fontweight='bold', pad=15)
ax.grid(axis='y', linestyle='--', alpha=0.3); ax.legend(loc='upper left', fontsize=8.5)

for bar in bars:
    h = bar.get_height()
    ax.annotate(f'PKR {h:.2f}', (bar.get_x()+bar.get_width()/2, h), xytext=(0, 4), textcoords="offset points", ha='center', fontsize=9, fontweight='bold', color='#0f172a')

plt.tight_layout()
plt.savefig(os.path.join(output_dir, "chart4_valuation_dividends.png"), dpi=300)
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

draw.rectangle([(60, 45), (325, 85)], fill=(5, 150, 105))
draw.text((75, 53), "ESG LEADER | NIKE COUNCIL", fill="white", font=font_badge)

draw.rectangle([(345, 45), (630, 85)], fill=(2, 132, 199))
draw.text((360, 53), "PETER LYNCH SCORE: 85/100", fill="white", font=font_badge)

draw.rectangle([(650, 45), (955, 85)], fill=(217, 119, 6))
draw.text((665, 53), "WARREN BUFFETT SCORE: 82/100", fill="white", font=font_badge)

draw.text((60, 125), "INTERLOOP LIMITED", fill="white", font=font_main)
draw.text((60, 185), "(PSX: ILP)", fill=(52, 211, 153), font=font_main)
draw.text((60, 260), "Institutional Equity Research, ESG Export Moat & Forensic Valuation Dossier", fill=(226, 232, 240), font=font_sub)
draw.text((60, 298), "FY26 Rev PKR 187.7B | PAT +120% | Q1 FY27 EPS Rs 3.04 (+54%) | 20.4% ROE | 15.5% Discount", fill=(148, 163, 184), font=font_sub)

metrics_cards = [
    ("MARKET PRICE", "PKR 100.50", "#38bdf8"),
    ("TRAILING P/E", "9.93x (20.4% ROE)", "#4ade80"),
    ("DIVIDEND YIELD", "4.0% (FY26 Rs. 4.00)", "#f59e0b"),
    ("MARKET CAPITALIZATION", "PKR 140.9 Billion", "#a855f7")
]

for i, (label, val, col) in enumerate(metrics_cards):
    x_pos = 60 + i * 275
    draw.rectangle([(x_pos, 510), (x_pos + 250, 610)], fill=(15, 34, 52), outline=col, width=2)
    draw.text((x_pos + 16, 528), label, fill=(148, 163, 184), font=font_metrics)
    draw.text((x_pos + 16, 560), val, fill="white", font=font_val)

banner.save(os.path.join(output_dir, "interloop-ilp-title-banner.jpg"), "JPEG", quality=95)
banner.save(os.path.join(output_dir, "interloop-ilp-title-banner.png"), "PNG")
banner.save(os.path.join(output_dir, "interloop-ilp-title-banner.webp"), "WEBP", quality=92)
print("All ILP assets generated cleanly.")
