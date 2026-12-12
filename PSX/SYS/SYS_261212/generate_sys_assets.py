import os
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image, ImageDraw, ImageFont

output_dir = r"C:\Users\muhiuddin\OneDrive - Punjab Group of Colleges\Projects\SFH\PSX\SYS\SYS_261212"
os.makedirs(output_dir, exist_ok=True)

# 0. AI GENERATED TITLE IMAGE (.jpg, .png, .webp)
ai_src = r"C:\Users\muhiuddin\.gemini\antigravity\brain\279afc68-8721-43f9-b814-1fccf435157b\systems_limited_equity_research_cover_1797073374050.jpg"
if os.path.exists(ai_src):
    im_ai = Image.open(ai_src)
    im_ai.convert("RGB").save(os.path.join(output_dir, "systems-limited-sys-title-image.jpg"), "JPEG", quality=95)
    im_ai.save(os.path.join(output_dir, "systems-limited-sys-title-image.png"), "PNG")
    im_ai.save(os.path.join(output_dir, "systems-limited-sys-title-image.webp"), "WEBP", quality=92)
    print("Saved AI title images (.jpg, .png, .webp)")

# 1. CHART 1: CONSOLIDATED REVENUE, PAT & SPLIT-ADJ EPS (CY21 - CY26E)
years = ['CY21', 'CY22', 'CY23', 'CY24', 'CY25', 'CY26E']
revenue = [15.30, 31.76, 53.44, 67.47, 80.39, 102.00] # PKR Billion
pat = [4.38, 6.63, 8.69, 7.46, 11.04, 12.40]            # PKR Billion
eps = [3.24, 4.72, 5.97, 5.11, 7.52, 8.10]              # Split-Adj Rs. 2 FV

fig, ax1 = plt.subplots(figsize=(10, 5), dpi=300)
x = np.arange(len(years))
w_bar = 0.36
r1 = ax1.bar(x - w_bar/2, revenue, w_bar, label='Consolidated Revenue (PKR Billion)', color='#1e3a8a', alpha=0.9)
r2 = ax1.bar(x + w_bar/2, pat, w_bar, label='Profit After Tax (PKR Billion)', color='#059669', alpha=0.85)
ax1.set_ylabel('PKR Billion', fontsize=11, fontweight='bold', color='#1e3a8a')
ax1.set_ylim(0, 122)

ax2 = ax1.twinx()
ax2.plot(x, eps, color='#d97706', marker='o', linewidth=2.8, markersize=8, label='Split-Adjusted EPS (PKR / Share)')
ax2.set_ylabel('EPS - Rs. 2 Face Value (PKR)', color='#d97706', fontsize=11, fontweight='bold')
ax2.set_ylim(0, 10.5)

ax1.set_xticks(x)
ax1.set_xticklabels(years, fontsize=10, fontweight='bold')
plt.title('Systems Limited (PSX: SYS) - Revenue, Net Profit & EPS Trajectory (CY21-CY26E)', fontsize=12, fontweight='bold', pad=15)
ax1.grid(axis='y', linestyle='--', alpha=0.3)
ax1.legend(loc='upper left', frameon=True, fontsize=8.5)
ax2.legend(loc='upper right', frameon=True, fontsize=8.5)

for rect in r1:
    ax1.annotate(f'{rect.get_height():.1f}B', (rect.get_x() + rect.get_width()/2, rect.get_height()), xytext=(0, 2), textcoords="offset points", ha='center', fontsize=7.5, fontweight='bold', color='#1e3a8a')
for rect in r2:
    ax1.annotate(f'{rect.get_height():.1f}B', (rect.get_x() + rect.get_width()/2, rect.get_height()), xytext=(0, 2), textcoords="offset points", ha='center', fontsize=7.5, fontweight='bold', color='#047857')
for i, v in enumerate(eps):
    ax2.annotate(f'Rs.{v:.2f}', (x[i], v), xytext=(0, 6), textcoords="offset points", ha='center', fontsize=8, fontweight='bold', color='#b45309')

plt.tight_layout()
plt.savefig(os.path.join(output_dir, "chart1_revenue_pat.png"), dpi=300)
plt.close()

# 2. CHART 2: GEOGRAPHIC EXPORT MIX & STANDALONE MARGINS
fig, (axL, axR) = plt.subplots(1, 2, figsize=(10, 4.8), dpi=300)

regions = ['MEA & North America\n(Core Export Engines)', 'Europe & APAC\n(Expansion Markets)', 'Pakistan Domestic\n(Strategic Cap <15%)']
shares = [77, 11, 12]
colors = ['#0284c7', '#10b981', '#64748b']
axL.pie(shares, labels=regions, autopct='%1.0f%%', startangle=140, colors=colors, textprops={'fontsize': 8.5, 'fontweight': 'bold'})
axL.set_title('Geographic Revenue Mix (~88% Exports)', fontsize=11, fontweight='bold')

m_years = ['CY21', 'CY22', 'CY23', 'CY24', 'CY25']
gm = [33.84, 33.02, 30.36, 25.13, 26.77]
om = [23.66, 23.60, 22.15, 14.85, 17.30]
axR.plot(m_years, gm, marker='o', linewidth=2.5, color='#1e3a8a', label='Gross Margin (%)')
axR.plot(m_years, om, marker='s', linewidth=2.5, color='#d97706', label='Operating Margin (%)')
axR.set_title('Standalone Margin Compression & Recovery', fontsize=11, fontweight='bold')
axR.set_ylim(10, 40)
axR.grid(axis='y', linestyle='--', alpha=0.3)
axR.legend(loc='upper right', fontsize=8)
for i, v in enumerate(gm):
    axR.annotate(f'{v:.1f}%', (m_years[i], v), xytext=(0, 5), textcoords="offset points", ha='center', fontsize=7.5, fontweight='bold', color='#1e3a8a')
for i, v in enumerate(om):
    axR.annotate(f'{v:.1f}%', (m_years[i], v), xytext=(0, -12), textcoords="offset points", ha='center', fontsize=7.5, fontweight='bold', color='#b45309')

plt.tight_layout()
plt.savefig(os.path.join(output_dir, "chart2_segments_geography.png"), dpi=300)
plt.close()

# 3. CHART 3: PSX IT PEER COMPARISON
peers = ['SYS\n(Systems Ltd)', 'NETSOL\n(NetSol Tech)', 'SYM\n(Symmetry)', 'OCTOPUS\n(Octopus Dig.)']
pe_vals = [14.7, 7.2, 15.0, 46.0]
roe_vals = [22.0, 17.0, 13.0, 2.0]
mcap_scaled = [180.7 / 10, 10.4 / 10, 2.9 / 10, 4.0 / 10] # Scaled in PKR 10B units

x = np.arange(len(peers))
width = 0.25
fig, ax1 = plt.subplots(figsize=(10, 5), dpi=300)
r1 = ax1.bar(x - width, pe_vals, width, label='Trailing P/E (x)', color='#2563eb', alpha=0.85)
r2 = ax1.bar(x, roe_vals, width, label='Return on Equity - ROE (%)', color='#059669', alpha=0.85)
r3 = ax1.bar(x + width, mcap_scaled, width, label='Market Cap (PKR 10B Units)', color='#d97706', alpha=0.85)

ax1.set_ylabel('Multiple / Percentage / Scale', fontsize=11, fontweight='bold')
ax1.set_ylim(0, 54)
ax1.set_xticks(x)
ax1.set_xticklabels(peers, fontsize=9, fontweight='bold')
plt.title('PSX Technology Sector Peer Comparison: Scale, ROE & Valuation (Dec 12, 2026)', fontsize=12, fontweight='bold', pad=15)
ax1.grid(axis='y', linestyle='--', alpha=0.3)
ax1.legend(loc='upper left', frameon=True, fontsize=8.5)

for rect in r1:
    ax1.annotate(f'{rect.get_height():.1f}x', (rect.get_x() + rect.get_width()/2, rect.get_height()), xytext=(0, 2), textcoords="offset points", ha='center', fontsize=8, fontweight='bold', color='#1d4ed8')
for rect in r2:
    ax1.annotate(f'{rect.get_height():.0f}%', (rect.get_x() + rect.get_width()/2, rect.get_height()), xytext=(0, 2), textcoords="offset points", ha='center', fontsize=8, fontweight='bold', color='#047857')
for rect in r3:
    ax1.annotate(f'{rect.get_height()*10:.1f}B', (rect.get_x() + rect.get_width()/2, rect.get_height()), xytext=(0, 2), textcoords="offset points", ha='center', fontsize=8, fontweight='bold', color='#b45309')

plt.tight_layout()
plt.savefig(os.path.join(output_dir, "chart3_peer_comparison.png"), dpi=300)
plt.close()

# 4. CHART 4: VALUATION SCENARIOS & BUY-ZONE LADDER
scenarios = ['Bear Case\n(Margin Squeeze)', 'Current Price\n(Dec 12, 2026)', 'Base Fair Value\n(12M Target)', 'Bull Case\n(Margin Recovery)']
vals = [98.0, 118.0, 144.0, 172.0]
bar_cols = ['#dc2626', '#0284c7', '#059669', '#7c3aed']

fig, ax = plt.subplots(figsize=(10, 4.8), dpi=300)
bars = ax.bar(scenarios, vals, width=0.45, color=bar_cols, alpha=0.9)
ax.axhline(136.0, color='#d97706', linestyle='--', linewidth=1.8, label='Max Buy-Up-To Rate (PKR 136.00)')
ax.axhline(108.0, color='#059669', linestyle=':', linewidth=1.8, label='Best Buy / Deep Bargain Below PKR 108.00')
ax.set_ylabel('Share Price (PKR)', fontsize=11, fontweight='bold')
ax.set_ylim(0, 200)
plt.title('Systems Limited (PSX: SYS) - Valuation Scenarios & Entry Price Guide', fontsize=12, fontweight='bold', pad=15)
ax.grid(axis='y', linestyle='--', alpha=0.3)
ax.legend(loc='upper left', fontsize=8.5)

for bar in bars:
    h = bar.get_height()
    ax.annotate(f'PKR {h:.2f}', (bar.get_x() + bar.get_width()/2, h), xytext=(0, 4), textcoords="offset points", ha='center', fontsize=9, fontweight='bold', color='#0f172a')

plt.tight_layout()
plt.savefig(os.path.join(output_dir, "chart4_cashflow_dividends.png"), dpi=300)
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

draw.rectangle([(60, 45), (305, 85)], fill=(5, 150, 105))
draw.text((75, 53), "TIER-1 IT EXPORTER (88%+)", fill="white", font=font_badge)

draw.rectangle([(325, 45), (610, 85)], fill=(2, 132, 199))
draw.text((340, 53), "PETER LYNCH SCORE: 86/100", fill="white", font=font_badge)

draw.rectangle([(630, 45), (935, 85)], fill=(217, 119, 6))
draw.text((645, 53), "WARREN BUFFETT SCORE: 83/100", fill="white", font=font_badge)

draw.text((60, 125), "SYSTEMS LIMITED", fill="white", font=font_main)
draw.text((60, 185), "(PSX: SYS)", fill=(52, 211, 153), font=font_main)
draw.text((60, 260), "Institutional Equity Research, Digital Export Moat & Forensic Valuation Dossier", fill=(226, 232, 240), font=font_sub)
draw.text((60, 298), "9M 2026 Rev PKR 76.5B (+33%) | PAT PKR 9.09B | 22% ROE | 90%+ FX Revenue | 18.1% Discount", fill=(148, 163, 184), font=font_sub)

metrics_cards = [
    ("MARKET PRICE", "PKR 118.00", "#38bdf8"),
    ("TRAILING P/E", "14.70x (22% ROE)", "#4ade80"),
    ("DIVIDEND YIELD", "1.7% (Growth Reinvest)", "#f59e0b"),
    ("MARKET CAPITALIZATION", "PKR 180.7 Billion", "#a855f7")
]

for i, (label, val, col) in enumerate(metrics_cards):
    x_pos = 60 + i * 275
    draw.rectangle([(x_pos, 510), (x_pos + 250, 610)], fill=(15, 34, 52), outline=col, width=2)
    draw.text((x_pos + 16, 528), label, fill=(148, 163, 184), font=font_metrics)
    draw.text((x_pos + 16, 560), val, fill="white", font=font_val)

banner.save(os.path.join(output_dir, "systems-limited-sys-title-banner.jpg"), "JPEG", quality=95)
banner.save(os.path.join(output_dir, "systems-limited-sys-title-banner.png"), "PNG")
banner.save(os.path.join(output_dir, "systems-limited-sys-title-banner.webp"), "WEBP", quality=92)
print("All SYS assets generated cleanly.")
