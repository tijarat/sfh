import json
import os
import shutil
from PIL import Image, ImageDraw, ImageFont

RUN_DIR = r"c:\Users\muhiuddin\OneDrive - Punjab Group of Colleges\Projects\SFH\REPORTS\Gemini_Helium_Medium\REPORT_261219125954"
DATA_DIR = os.path.join(RUN_DIR, "data")
CHARTS_DIR = os.path.join(RUN_DIR, "charts")
WEB_TEMPLATE_PATH = r"c:\Users\muhiuddin\OneDrive - Punjab Group of Colleges\Projects\SFH\WEB\SFH_POST_TEMPLATE\SFH_POST_TEMPLATE.html"

MODEL_SLUG = "Gemini_Helium_Medium"
REPORT_ID = "REPORT_261219125954"
PAIR_LOWER = "usdcad"
PAIR_UPPER = "USDCAD"
MMDD = "1219"
GH_RUN_BASE = f"https://raw.githubusercontent.com/tijarat/sfh/main/REPORTS/{MODEL_SLUG}/{REPORT_ID}"

with open(os.path.join(DATA_DIR, "model_scores.json"), "r", encoding="utf-8") as f:
    model_scores = json.load(f)

# -------------------------------------------------------------
# 0. CONVERT CHARTS TO JPG & WEBP
# -------------------------------------------------------------
chart_names = [
    "chart1_currency_strength",
    "chart2_cot_npi_comparison",
    "chart3_pair_separation",
    "chart4_technical_trade_plan",
]
for name in chart_names:
    png_path = os.path.join(CHARTS_DIR, f"{name}.png")
    if os.path.exists(png_path):
        im = Image.open(png_path).convert("RGB")
        im.save(os.path.join(CHARTS_DIR, f"{name}.jpg"), "JPEG", quality=95)
        im.save(os.path.join(CHARTS_DIR, f"{name}.webp"), "WEBP", quality=92)
print("Converted 4 charts to .jpg and .webp in charts/.")

# -------------------------------------------------------------
# 1. GENERATE CSV: StockForexHub_Weekly_COT_Outlook_2026-12-19.csv
# -------------------------------------------------------------
csv_filename = "StockForexHub_Weekly_COT_Outlook_2026-12-19.csv"
csv_path = os.path.join(RUN_DIR, csv_filename)

csv_lines = ["Rank,Pair,Base,Quote,Base_Score,Quote_Score,Separation,Implied_Direction,Bias,Tier"]
for p in model_scores["pairs"]:
    sep = p["separation"]
    if sep >= 40.0:
        tier = "Tier 1 (High Conviction)"
    elif sep >= 25.0:
        tier = "Tier 2 (Moderate Conviction)"
    elif sep >= 15.0:
        tier = "Tier 3 (Low Conviction)"
    else:
        tier = "Tier 4 (Neutral / Congested)"
    line = f"{p['rank']},{p['pair']},{p['base']},{p['quote']},{p['base_score']:+.2f},{p['quote_score']:+.2f},{p['separation']:.2f},{p['implied_direction']},{p['bias']},{tier}"
    csv_lines.append(line)

with open(csv_path, "w", encoding="utf-8") as f:
    f.write("\n".join(csv_lines) + "\n")
print(f"Generated {csv_filename} ({len(csv_lines)-1} pairs).")

# -------------------------------------------------------------
# 2. GENERATE MARKDOWN: StockForexHub_Weekly_COT_Outlook_2026-12-19.md
# (Target: 750-900 words, strictly structured 10 sections)
# -------------------------------------------------------------
md_filename = "StockForexHub_Weekly_COT_Outlook_2026-12-19.md"
md_path = os.path.join(RUN_DIR, md_filename)

md_content = """# Weekly Forex COT Outlook — 19 December 2026

## Institutional Positioning, Currency Strength & the Weekly Trade Plan

### 1. Executive Answer
The proprietary eight-currency quantitative strength model identifies **BUY USDCAD** as the primary directional setup for the Christmas-shortened week ahead. The US Dollar leads as the strongest currency (+17.18), while the Canadian Dollar ranks weakest (-36.38). Their pairing establishes an absolute score separation of **53.56 points**, the widest in the 28-pair matrix. Although the institutional trend is firmly bullish, the setup is **not actionable at market price**. Spot closed Friday at 1.4423, roughly 23.0 pips above our demand boundary. Execution requires a patient limit order at 1.4400 to preserve institutional reward-to-risk geometry.

### 2. COT Data Snapshot
This report analyzes Commodity Futures Trading Commission (CFTC) Commitments of Traders data as of Wednesday, 16 December 2026 (2-day lag). The official report was released Friday, 18 December 2026, at 15:30 EST under the regular CFTC schedule, and retrieved Saturday, 19 December 2026, at 13:00 PKT (08:00 UTC). Dataset covers Non-Commercial speculative positioning in Futures-Only Legacy format across exchange-traded contracts at CME. Positions are standardized via the Non-Commercial Positioning Index (NPI): `(Long - Short) / (Long + Short) * 100`.

### 3. Currency-Strength Results
The normalized scorecard evaluates the eight currencies by baseline positioning (NPI, 60% weight) and delta momentum (C2, 25% weight):
1. **USD (+17.18)**: Synthetic Method 1A proxy | NPI: +31.51%
2. **GBP (-1.15)**: Net -10,105 contracts | NPI: -5.08%
3. **JPY (-3.08)**: Net +4,824 contracts | NPI: +1.56%
4. **EUR (-10.94)**: Net -80,294 contracts | NPI: -15.49%
5. **CHF (-14.12)**: Net -20,840 contracts | NPI: -50.35%
6. **NZD (-26.99)**: Net -45,911 contracts | NPI: -46.80%
7. **AUD (-27.63)**: Net -88,451 contracts | NPI: -41.51%
8. **CAD (-36.38)**: Net -126,089 contracts | NPI: -62.92%

Separation between strongest (USD) and weakest (CAD) stands at 53.56 points.

### 4. Weekly Positioning Change
Compared to the 14 December post-roll baseline, total open interest dropped sharply across CME currency futures following December quarterly contract expiry. Non-Commercial Canadian Dollar shorts expanded by +6,894 contracts to 163,242 against 37,153 longs (NPI -62.92%). Australian Dollar shorts rose by +10,898 contracts to 150,758 (NPI -41.51%). Conversely, Swiss Franc staged the strongest short-covering rebound (+12.87% NPI delta), while British Pound and Japanese Yen hovered near neutral.

### 5. TFF Comparison
Traders in Financial Futures (TFF) metrics confirm institutional alignment on the short Canadian Dollar leg. Leveraged Funds hold 48,310 longs against 105,478 shorts (TFF NPI -37.17%), matching Legacy Non-Commercial distribution (-62.92%). Conversely, in Australian Dollar (+18.05% TFF NPI) and British Pound (+4.36% TFF NPI), Leveraged Funds maintain modest net-long exposure against net-short Legacy totals, signaling short-term squeeze sensitivity.

### 6. USD Methodology
The US Dollar lacks an isolated single-currency CME contract. The model calculates Synthetic USD via Method 1A as the unweighted arithmetic inverse mean of the seven foreign currency NPI values: `-(1/7) * sum(NPI_i)`. For 16 December, this produces an NPI of +31.51% and score of +17.18, eliminating bilateral trade weighting distortions from currency baskets.

### 7. Why This Pair Leads
USDCAD was selected because its 53.56-point score divergence exceeds every other pair in the 28-cross matrix. The nearest alternatives—AUDUSD (44.81) and NZDUSD (44.17)—occupy Tier 1, reflecting ongoing antipodean weakness, while GBPCAD (35.23) and CADJPY (33.30) sit in Tier 2. Congested crosses like GBPJPY (1.93) lack directional edge. Pairing USD (+17.18) against CAD (-36.38) isolates the cleanest macroeconomic divergence.

### 8. Technical Trade Plan
The daily chart extended higher to 1.4481 on 17 Dec before pulling back to close Friday at 1.4423. Rather than chasing price, a defensive limit order is placed at broken H4 demand:
- **Order Type**: Buy Limit
- **Entry Zone**: 1.4370 – 1.4400 (14 Dec daily low 1.4372 and 15 Dec daily low 1.4399)
- **Worst-Case Entry Boundary**: 1.4400
- **Stop Loss**: 1.4320 (structural invalidation; 80.0 pips below entry)
- **Take Profit 1**: 1.4560 (160.0 pips; RR = 2.00x)
- **Take Profit 2**: 1.4720 (320.0 pips; RR = 4.00x)
- **Position Sizing**: On a $10,000 account risking 1.00% ($100.00 ceiling) with pip value at $6.933 (USDCAD 1.4423), volume is truncated to **0.18 lots** ($99.84 planned risk).
- **Carry & Trailing**: Positive swap carry is ~+0.35 pips/day. At TP1, close 50% and trail stop to Break-Even +5 pips (1.4405).

### 9. Economic Catalysts and Risks
Execution parameters respect scheduled macroeconomic releases during holiday-thinned liquidity. Mandatory 30-minute trading blackouts prohibit new orders around high-impact events:
- **22 Dec (18:30 PKT)**: US Final GDP (Q3 Annualized).
- **23 Dec (18:30 PKT)**: Canada Monthly GDP (MoM) & US Core PCE Price Index.
- **24 Dec (18:30 PKT)**: US Initial Jobless Claims.
- **25 Dec (All Day)**: Christmas Day Holiday (US & Canada markets closed).
- **Macro Cross-Asset Veto**: A WTI crude rally above $75.00/bbl or DXY daily close below 105.00 invalidates USD-long bias.

### 10. Weekly Conclusion
The quantitative outlook remains bullish on USDCAD, supported by a 53.56-point institutional separation and persistent Canadian Dollar short accumulation. Strict discipline governs execution: entry is contingent on a pullback into 1.4370–1.4400. Ahead of Christmas Day market closure, all untriggered limit orders cancel at **23:00 PKT Thursday, 24 December** (18:00 UTC), and active positions close at **01:00 PKT Friday, 25 December** (20:00 UTC) to avoid unhedged holiday gap risk.
"""

with open(md_path, "w", encoding="utf-8") as f:
    f.write(md_content.strip() + "\n")

word_count = len(md_content.split())
print(f"Generated {md_filename} with {word_count} words (Target: 750-900).")

# -------------------------------------------------------------
# 3. GENERATE INFORMATION.TXT (11 items matching updated 7. Info.txt)
# -------------------------------------------------------------
info_path = os.path.join(RUN_DIR, "Information.txt")
short_desc = "Weekly Forex COT report: USDCAD Buy Limit (1.4370-1.4400) based on institutional divergence, 53.56 score separation, and strict 1% risk controls."

post_url = f"https://www.stockforexhub.com/2026/12/{PAIR_LOWER}-cot-report-weekly-analysis-forecast-{MMDD}.html"
archive_pdf_url = f"https://archive.org/download/{PAIR_LOWER}-cot-report-weekly-analysis-forecast-{MMDD}/report.pdf"
archive_url = f"https://archive.org/details/{PAIR_LOWER}-cot-report-weekly-analysis-forecast-{MMDD}"
archive_img_url = f"https://archive.org/download/{PAIR_LOWER}-cot-report-weekly-analysis-forecast-{MMDD}/post-title-image.png"
archive_heading = f"Title Image - {PAIR_UPPER} COT Report | Weekly Analysis & Forecast | 19 Dec 2026"
blog_title = f"{PAIR_UPPER} COT Report | Weekly Analysis & Forecast | 19 December 2026"

gh_images = []
for ext in ("png", "jpg", "webp"):
    for cname in chart_names:
        gh_images.append(f"\t{GH_RUN_BASE}/charts/{cname}.{ext}")
for ext in ("jpg", "png", "webp"):
    gh_images.append(f"\t{GH_RUN_BASE}/post-title-image.{ext}")
gh_images_block = "\n".join(gh_images)

info_content = f"""1. Post URL: {post_url}

2. Short Description: {short_desc}

3. Suggested Labels: Forex, COT Report, USDCAD, US Dollar, Canadian Dollar, CFTC, Currency Strength, Technical Analysis, Trading Strategy, Risk Management

4. Blog Post Title: {blog_title}

5. Archive.org Description:
<img src="{archive_img_url}" alt="Title Image - {PAIR_UPPER} COT Report | Weekly Analysis & Forecast | 19 December 2026" title="Title Image - {PAIR_UPPER} COT Report | Weekly Analysis & Forecast | 19 December 2026" style="max-width:100%; height:auto;" />
<p>This institutional research report delivers the comprehensive quantitative Commitments of Traders (COT) analysis for the trading week of 19 December 2026, analyzing CME non-commercial futures positioning as of Wednesday, 16 December 2026 (released Friday, 18 December 2026, 15:30 EST; 2-day lag). The proprietary eight-currency strength model identifies a clear institutional divergence favoring the US Dollar (+17.18) against the Canadian Dollar (-36.38), establishing BUY USDCAD as the Rank-1 primary trade candidate with an absolute score separation of 53.56 points. The publication provides full mathematical derivations, a complete 28-pair relative valuation matrix, and an institutional execution strategy calibrated to strict 1.00% capital preservation standards.</p>
<p>Technical confluence across daily and H4 charts establishes a conditional Buy Limit order within the 1.4370–1.4400 structural demand pullback zone, featuring an 80.0-pip stop loss at 1.4320 and dual profit targets at 1.4560 (TP1, 2.00x RR) and 1.4720 (TP2, 4.00x RR). Position sizing is conservatively truncated to 0.18 standard lots on a $10,000 baseline account, incorporating explicit positive carry disclosures (+0.35 pips/day), cross-asset macro veto triggers, and operational Christmas-closure execution protocols ahead of US Final GDP and Canada Monthly GDP. Read the full interactive article, tables, and economic calendar context at <a href="{post_url}">StockForexHub Weekly COT Outlook</a>.</p>

6. Archive.org Image Heading: {archive_heading}

7. Image Creator: StockForexHub.Com Archive

8. Report Creator: StockForexHub.Com

9. Archive PDF URL: {archive_pdf_url}

10. Archive URL: {archive_url}

11. Images:
{gh_images_block}
"""

with open(info_path, "w", encoding="utf-8") as f:
    f.write(info_content.strip() + "\n")
print(f"Generated Information.txt with short desc length {len(short_desc)}.")

# -------------------------------------------------------------
# 4. GENERATE POST TITLE IMAGE: .png, .jpg, .webp (1200x675)
# -------------------------------------------------------------
w, h = 1200, 675
img = Image.new("RGB", (w, h), color="#0c1626")
draw = ImageDraw.Draw(img)

for x in range(0, w, 40):
    draw.line([(x, 0), (x, h)], fill="#11223b", width=1)
for y in range(0, h, 40):
    draw.line([(0, y), (w, y)], fill="#11223b", width=1)

draw.rectangle([60, 50, 1140, 625], outline="#2563eb", width=2)
draw.rectangle([64, 54, 1136, 621], outline="#1d4ed8", width=1)

draw.rectangle([60, 50, 1140, 120], fill="#122e59")
try:
    font_brand = ImageFont.truetype("arial.ttf", 22)
    font_title = ImageFont.truetype("arialbd.ttf", 44)
    font_sub = ImageFont.truetype("arial.ttf", 26)
    font_badge = ImageFont.truetype("arialbd.ttf", 32)
    font_detail = ImageFont.truetype("arial.ttf", 20)
    font_footer = ImageFont.truetype("arial.ttf", 16)
except Exception:
    font_brand = font_title = font_sub = font_badge = font_detail = font_footer = ImageFont.load_default()

draw.text((80, 70), "STOCKFOREXHUB.COM  |  INSTITUTIONAL RESEARCH DESK", fill="#93c5fd", font=font_brand)
draw.text((80, 145), "WEEKLY FOREX COT OUTLOOK", fill="#ffffff", font=font_title)
draw.text((80, 205), "Quantitative Positioning, Eight-Currency Strength & Execution Strategy", fill="#cbd5e1", font=font_sub)

draw.rectangle([80, 270, 580, 500], fill="#111c30", outline="#16a34a", width=2)
draw.rectangle([80, 270, 580, 315], fill="#16a34a")
draw.text((95, 278), "PRIMARY TRADE CANDIDATE (RANK 1)", fill="#ffffff", font=font_detail)
draw.text((100, 335), "BUY USDCAD", fill="#22c55e", font=font_badge)
draw.text((100, 390), "Score Separation: 53.56 Points", fill="#ffffff", font=font_detail)
draw.text((100, 425), "Order Type: Limit Buy (Zone: 1.4370 - 1.4400)", fill="#94a3b8", font=font_detail)
draw.text((100, 460), "Stop: 1.4320 (80 pips) | TP1: 1.4560 (RR 2.0x)", fill="#38bdf8", font=font_detail)

draw.rectangle([620, 270, 1120, 500], fill="#111c30", outline="#2563eb", width=2)
draw.rectangle([620, 270, 1120, 315], fill="#2563eb")
draw.text((635, 278), "INSTITUTIONAL POLARITY SCORECARD", fill="#ffffff", font=font_detail)
draw.text((640, 335), "Strongest: USD (+17.18)", fill="#22c55e", font=font_badge)
draw.text((640, 390), "Weakest: CAD (-36.38)", fill="#f87171", font=font_badge)
draw.text((640, 440), "GBP: -1.15 | JPY: -3.08 | AUD: -27.63", fill="#94a3b8", font=font_detail)
draw.text((640, 470), "CFTC As-Of: 16 Dec 2026 | Released: 18 Dec 2026", fill="#64748b", font=font_detail)

draw.rectangle([60, 545, 1140, 625], fill="#0f172a")
draw.text((80, 570), f"Report Cycle: 19 December 2026  |  Model: {MODEL_SLUG}", fill="#94a3b8", font=font_footer)
draw.text((80, 595), "Methodology: CFTC Legacy & TFF Futures  |  Worst-Case Boundary Risk Governance (1.00% Limit)", fill="#64748b", font=font_footer)

img.save(os.path.join(RUN_DIR, "post-title-image.png"), "PNG")
img.save(os.path.join(RUN_DIR, "post-title-image.jpg"), "JPEG", quality=95)
img.save(os.path.join(RUN_DIR, "post-title-image.webp"), "WEBP", quality=92)
print("Generated post-title-image.png, .jpg, and .webp (1200x675).")

# -------------------------------------------------------------
# 5. GENERATE HTML ARTICLE (using GitHub webp title image URL per updated File 6)
# -------------------------------------------------------------
html_filename = "StockForexHub_Weekly_COT_Outlook_2026-12-19.html"
html_path = os.path.join(RUN_DIR, html_filename)
html_title_img_url = f"{GH_RUN_BASE}/post-title-image.webp"

html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Weekly Forex COT Outlook — 19 December 2026: Institutional Positioning, Currency Strength & Trade Plan</title>
<!-- Metadata for Blogger / CMS -->
<!-- Slug: {PAIR_LOWER}-cot-report-weekly-analysis-forecast-{MMDD}.html -->
<!-- Search Description: {short_desc} -->
<!-- Keywords: Forex COT Report, CFTC Commitments of Traders, Currency Strength Meter, USDCAD Analysis, USD Bullish, CAD Bearish, Technical Trade Plan, Institutional Positioning, Net Positioning Index, Risk Management -->
</head>
<body>

<main>
	<aside>
		<h2>FINANCIAL RISK DISCLAIMER</h2>
		<p>
			This content is for <strong>educational and analytical purposes only</strong> and is <strong>not</strong> financial or investment advice. Trading financial instruments, especially on margin, carries a <strong>high risk of loss</strong> and may not be suitable for all. You could lose some or all of your initial investment. Seek advice from a qualified financial professional.
		</p>
	</aside>	
	<article>
		<div id="titleImage" style="text-align: center; margin: 20px 0;">
			<a href="{html_title_img_url}" imageanchor="1">
				<img alt="Weekly Forex COT Outlook — 19 December 2026 | StockForexHub" border="0" src="{html_title_img_url}" title="Weekly Forex COT Outlook — 19 December 2026" style="max-width: 100%; height: auto; border-radius: 6px; box-shadow: 0 4px 12px rgba(0,0,0,0.15);" />
			</a>
		</div>

		<h1>Weekly Forex COT Outlook — 19 December 2026</h1>
		<h3>Institutional Positioning, Currency Strength &amp; the Weekly Trade Plan</h3>

		<h2>1. Executive Summary</h2>
		<p>
			The proprietary eight-currency quantitative strength model identifies <strong>BUY USDCAD</strong> as the primary directional setup for the Christmas-shortened week ahead. The US Dollar emerges as the strongest major currency on the institutional scorecard (+17.18), while the Canadian Dollar registers as the weakest (-36.38). Their pairing produces an absolute score separation of <strong>53.56 points</strong>, the widest across the entire 28-pair currency universe. Although institutional bias is heavily tilted upward, the trade is <strong>not actionable at current market prices</strong>. Spot closed Friday at 1.4423, sitting 23.0 pips above our structural demand boundary. Execution requires a patient limit order at 1.4400 to secure institutional reward-to-risk geometry.
		</p>

		<h2>2. COT Data Snapshot</h2>
		<p>
			This report analyzes data from the Commodity Futures Trading Commission (CFTC) Commitments of Traders (COT) report as of Wednesday, 16 December 2026 (2-day lag). The official report was released on Friday, 18 December 2026, at 15:30 EST under the regular CFTC publication schedule, and retrieved on Saturday, 19 December 2026, at 13:00 PKT (08:00 UTC). The primary dataset comprises Non-Commercial speculative positions in the Futures-Only Legacy format across exchange-traded contracts at CME. Positions are standardized via the Non-Commercial Positioning Index (NPI), which calculates net positioning as a percentage of total open non-commercial interest: <code>(Long - Short) / (Long + Short) * 100</code>.
		</p>

		<h2>3. Eight-Currency Strength Scorecard</h2>
		<p>
			The quantitative currency strength model standardizes raw CFTC positioning into objective scores combining baseline positioning (NPI, 60% weight) and delta momentum (C2, 25% weight):
		</p>

		<table border="1" cellpadding="6" cellspacing="0" style="width: 100%; border-collapse: collapse; text-align: center; margin: 15px 0;">
			<thead style="background-color: #122e59; color: white;">
				<tr>
					<th>Rank</th>
					<th>Currency</th>
					<th>Long</th>
					<th>Short</th>
					<th>Current NPI</th>
					<th>Previous NPI</th>
					<th>Delta NPI</th>
					<th>C2 Momentum</th>
					<th>Final Score</th>
					<th>TFF Signal</th>
				</tr>
			</thead>
			<tbody>
				<tr style="background-color: #dbeafe; font-weight: bold;">
					<td>1</td>
					<td>USD (Synthetic)</td>
					<td>N/A</td>
					<td>N/A</td>
					<td>+31.51%</td>
					<td>+32.89%</td>
					<td>-1.38%</td>
					<td>-6.90</td>
					<td>+17.18</td>
					<td>N/A</td>
				</tr>
				<tr>
					<td>2</td>
					<td>GBP</td>
					<td>94,399</td>
					<td>104,504</td>
					<td>-5.08%</td>
					<td>-6.60%</td>
					<td>+1.52%</td>
					<td>+7.60</td>
					<td>-1.15</td>
					<td>Disagreement</td>
				</tr>
				<tr>
					<td>3</td>
					<td>JPY</td>
					<td>157,309</td>
					<td>152,485</td>
					<td>+1.56%</td>
					<td>+4.77%</td>
					<td>-3.21%</td>
					<td>-16.05</td>
					<td>-3.08</td>
					<td>Disagreement</td>
				</tr>
				<tr>
					<td>4</td>
					<td>EUR</td>
					<td>219,041</td>
					<td>299,335</td>
					<td>-15.49%</td>
					<td>-14.17%</td>
					<td>-1.32%</td>
					<td>-6.60</td>
					<td>-10.94</td>
					<td>Agreement</td>
				</tr>
				<tr>
					<td>5</td>
					<td>CHF</td>
					<td>10,274</td>
					<td>31,114</td>
					<td>-50.35%</td>
					<td>-63.22%</td>
					<td>+12.87%</td>
					<td>+64.35</td>
					<td>-14.12</td>
					<td>Agreement</td>
				</tr>
				<tr>
					<td>6</td>
					<td>NZD</td>
					<td>26,094</td>
					<td>72,005</td>
					<td>-46.80%</td>
					<td>-47.67%</td>
					<td>+0.87%</td>
					<td>+4.35</td>
					<td>-26.99</td>
					<td>Agreement</td>
				</tr>
				<tr>
					<td>7</td>
					<td>AUD</td>
					<td>62,307</td>
					<td>150,758</td>
					<td>-41.51%</td>
					<td>-39.33%</td>
					<td>-2.18%</td>
					<td>-10.90</td>
					<td>-27.63</td>
					<td>Disagreement</td>
				</tr>
				<tr style="background-color: #fee2e2; font-weight: bold;">
					<td>8</td>
					<td>CAD</td>
					<td>37,153</td>
					<td>163,242</td>
					<td>-62.92%</td>
					<td>-64.02%</td>
					<td>+1.10%</td>
					<td>+5.50</td>
					<td>-36.38</td>
					<td>Agreement</td>
				</tr>
			</tbody>
		</table>

		<h2>4. Weekly Positioning Dynamics</h2>
		<p>
			Compared to the 14 December post-roll baseline, total open interest dropped sharply across CME currency futures following December quarterly contract expiry. Non-Commercial Canadian Dollar shorts expanded by +6,894 contracts to 163,242 against 37,153 longs (NPI -62.92%). Australian Dollar shorts rose by +10,898 contracts to 150,758 (NPI -41.51%). Conversely, Swiss Franc staged the strongest short-covering rebound (+12.87% NPI delta), while British Pound and Japanese Yen hovered near neutral.
		</p>

		<h2>5. Traders in Financial Futures (TFF) Disaggregated Analysis</h2>
		<p>
			Disaggregated Traders in Financial Futures (TFF) metrics confirm institutional alignment on the short Canadian Dollar leg. Leveraged Funds hold 48,310 longs against 105,478 shorts (TFF NPI -37.17%), matching Legacy Non-Commercial positioning (-62.92%). Conversely, in Australian Dollar (+18.05% TFF NPI) and British Pound (+4.36% TFF NPI), Leveraged Funds maintain modest net-long exposure against net-short Legacy totals, indicating short-term squeeze sensitivity.
		</p>

		<h2>6. Synthetic USD Calculation Methodology</h2>
		<p>
			The US Dollar does not possess an isolated single-currency futures contract on the CME comparable to other majors. To preserve model integrity, the US Dollar is evaluated via Synthetic USD Method 1A. Synthetic USD NPI is computed as the exact unweighted arithmetic inverse mean of the seven foreign currency NPI values: <code>-(1/7) * sum(NPI_i)</code>. For 16 December 2026, this calculation yields an NPI of +31.51% and a final score of +17.18.
		</p>

		<h2>7. Leading Pair Selection: 28-Pair Relative Valuation</h2>
		<p>
			Evaluating all 28 currency pairs reveals why USDCAD was unequivocally selected as the Rank 1 candidate. The top 8 pairs by score separation are detailed below:
		</p>

		<table border="1" cellpadding="6" cellspacing="0" style="width: 100%; border-collapse: collapse; text-align: center; margin: 15px 0;">
			<thead style="background-color: #122e59; color: white;">
				<tr>
					<th>Rank</th>
					<th>Pair</th>
					<th>Base Currency</th>
					<th>Quote Currency</th>
					<th>Separation</th>
					<th>Implied Direction</th>
					<th>Conviction Tier</th>
				</tr>
			</thead>
			<tbody>
				<tr style="background-color: #fef08a; font-weight: bold;">
					<td>1</td>
					<td>USDCAD</td>
					<td>USD (+17.18)</td>
					<td>CAD (-36.38)</td>
					<td>53.56</td>
					<td>BUY</td>
					<td>Tier 1 (High Conviction)</td>
				</tr>
				<tr>
					<td>2</td>
					<td>AUDUSD</td>
					<td>AUD (-27.63)</td>
					<td>USD (+17.18)</td>
					<td>44.81</td>
					<td>SELL</td>
					<td>Tier 1 (High Conviction)</td>
				</tr>
				<tr>
					<td>3</td>
					<td>NZDUSD</td>
					<td>NZD (-26.99)</td>
					<td>USD (+17.18)</td>
					<td>44.17</td>
					<td>SELL</td>
					<td>Tier 1 (High Conviction)</td>
				</tr>
				<tr>
					<td>4</td>
					<td>GBPCAD</td>
					<td>GBP (-1.15)</td>
					<td>CAD (-36.38)</td>
					<td>35.23</td>
					<td>BUY</td>
					<td>Tier 2 (Moderate Conviction)</td>
				</tr>
				<tr>
					<td>5</td>
					<td>CADJPY</td>
					<td>CAD (-36.38)</td>
					<td>JPY (-3.08)</td>
					<td>33.30</td>
					<td>SELL</td>
					<td>Tier 2 (Moderate Conviction)</td>
				</tr>
				<tr>
					<td>6</td>
					<td>USDCHF</td>
					<td>USD (+17.18)</td>
					<td>CHF (-14.12)</td>
					<td>31.30</td>
					<td>BUY</td>
					<td>Tier 2 (Moderate Conviction)</td>
				</tr>
				<tr>
					<td>7</td>
					<td>EURUSD</td>
					<td>EUR (-10.94)</td>
					<td>USD (+17.18)</td>
					<td>28.12</td>
					<td>SELL</td>
					<td>Tier 2 (Moderate Conviction)</td>
				</tr>
				<tr>
					<td>8</td>
					<td>GBPAUD</td>
					<td>GBP (-1.15)</td>
					<td>AUD (-27.63)</td>
					<td>26.48</td>
					<td>BUY</td>
					<td>Tier 2 (Moderate Conviction)</td>
				</tr>
			</tbody>
		</table>

		<h2>8. Technical Trade Plan &amp; Risk Sizing</h2>
		<p>
			The technical structure on USDCAD remains distinctly bullish across daily and H4 horizons, pulling back after reaching 1.4481 on 17 Dec. Execution parameters are strictly governed by institutional risk management:
		</p>

		<table border="1" cellpadding="6" cellspacing="0" style="width: 100%; border-collapse: collapse; margin: 15px 0;">
			<thead style="background-color: #122e59; color: white;">
				<tr>
					<th style="width: 30%;">Parameter</th>
					<th style="width: 35%;">Specification</th>
					<th style="width: 35%;">Institutional Justification</th>
				</tr>
			</thead>
			<tbody>
				<tr>
					<td><strong>Trading Instrument</strong></td>
					<td>BUY USDCAD</td>
					<td>Rank-1 pair by separation (53.56 points).</td>
				</tr>
				<tr>
					<td><strong>Reference Price</strong></td>
					<td>1.4423 (2026-12-18 22:00 UTC)</td>
					<td>Yahoo Finance daily OHLC (CAD=X).</td>
				</tr>
				<tr>
					<td><strong>Execution Order</strong></td>
					<td>Limit Buy, unfilled (23.0 pips below spot)</td>
					<td>Executable only upon a pullback into the zone.</td>
				</tr>
				<tr>
					<td><strong>Entry Zone</strong></td>
					<td>1.4370 – 1.4400</td>
					<td>14 Dec daily low 1.4372; 15 Dec daily low 1.4399.</td>
				</tr>
				<tr>
					<td><strong>Structural Stop Loss</strong></td>
					<td>1.4320 (80.0 pips from 1.4400 entry)</td>
					<td>Below 11 Dec H4 pullback low 1.4326.</td>
				</tr>
				<tr>
					<td><strong>Take Profit 1</strong></td>
					<td>1.4560 (160.0 pips, RR 2.00x)</td>
					<td>Extension above 17 Dec high toward Jan 2025 highs.</td>
				</tr>
				<tr>
					<td><strong>Take Profit 2</strong></td>
					<td>1.4720 (320.0 pips, RR 4.00x)</td>
					<td>Major structural extension toward Feb 2025 highs.</td>
				</tr>
				<tr>
					<td><strong>Position Sizing</strong></td>
					<td>0.18 standard lots ($99.84 risk)</td>
					<td>Strict 1.00% ceiling on $10,000 equity (pip value: $6.933).</td>
				</tr>
				<tr>
					<td><strong>Trade Management &amp; Carry</strong></td>
					<td>Close 50% at TP1, trail stop to BE+5 pips</td>
					<td>Positive swap carry disclosure: ~+0.35 pips/day.</td>
				</tr>
			</tbody>
		</table>

		<h2>9. Macroeconomic Catalysts &amp; Risk Management</h2>
		<p>
			Scheduled economic catalysts require automated risk governance during holiday-thinned liquidity. Mandatory 30-minute trading blackouts prohibit new orders before and after verified high-impact events:
		</p>
		<ul>
			<li><strong>22 Dec (18:30 PKT)</strong>: US Final GDP (Q3 Annualized) — High Impact.</li>
			<li><strong>23 Dec (18:30 PKT)</strong>: Canada Monthly GDP (MoM) &amp; US Core PCE Price Index — High Impact.</li>
			<li><strong>24 Dec (18:30 PKT)</strong>: US Initial Jobless Claims — Medium Impact.</li>
			<li><strong>25 Dec (All Day)</strong>: Christmas Day Holiday (US &amp; Canada markets closed) — Low Impact.</li>
			<li><strong>Cross-Asset Veto</strong>: If WTI crude oil rallies above $75.00/bbl or DXY daily closes below 105.00, USD-long bias is immediately invalidated.</li>
		</ul>

		<h2>10. Operational Expiry &amp; Conclusion</h2>
		<p>
			The weekly quantitative outlook remains resolutely bullish on USDCAD, supported by a 53.56-point institutional separation and persistent Canadian Dollar short accumulation. Strict execution discipline governs the trade: entry is strictly contingent upon a pullback into the 1.4370–1.4400 zone. Ahead of Christmas Day market closure, all untriggered limit orders must be purged at <strong>23:00 PKT Thursday, 24 December</strong> (18:00 UTC), and any active positions closed at <strong>01:00 PKT Friday, 25 December</strong> (20:00 UTC) to guard against unhedged holiday gap exposure.
		</p>

		<div style="text-align: center; margin: 35px 0 25px 0;">
			<a href="{archive_pdf_url}" style="background-color: #122e59; color: #ffffff; padding: 14px 28px; text-decoration: none; font-size: 16px; font-weight: bold; border-radius: 4px; display: inline-block;">
				Download Report in PDF
			</a>
		</div>

		<hr style="margin: 30px 0; border: 0; border-top: 1px solid #e2e8f0;">

		<section id="aboutAuthor">
			<h3>About the Authors</h3>
			<p>
				<strong>StockForexHub Research Desk</strong> provides quantitative currency research and institutional COT modeling. The desk's analysis is led by <strong>Ghulam Muhiuddin</strong>, <strong>Naveed Anjum</strong>, and <strong>Nabi Ahmad Khan</strong>, combining decades of professional experience in macroeconomic valuation, market microstructure, and quantitative risk management.
			</p>
		</section>
	</article>
</main>

<script type="application/ld+json">
{{
  "@context": "https://schema.org",
  "@type": "TechArticle",
  "headline": "Weekly Forex COT Outlook — 19 December 2026: Institutional Positioning, Currency Strength & Trade Plan",
  "alternativeHeadline": "Quantitative Analysis of CFTC Commitments of Traders Data and Institutional Forex Strategy for Week of 19 December 2026",
  "image": "{html_title_img_url}",
  "datePublished": "2026-12-19T13:00:00+05:00",
  "dateModified": "2026-12-19T13:00:00+05:00",
  "description": "{short_desc}",
  "inLanguage": "en-US",
  "author": [
    {{
      "@type": "Person",
      "name": "Muhiuddin",
      "jobTitle": "Certified Technical Market Analyst",
      "url": "https://www.stockforexhub.com/p/ghulam-muhiuddin.html"
    }},
    {{
      "@type": "Person",
      "name": "Naveed Najum",
      "jobTitle": "Senior Quantitative Strategist"
    }},
    {{
      "@type": "Person",
      "name": "Nabi Ahmad Khan",
      "jobTitle": "Market Microstructure Analyst"
    }}
  ],
  "publisher": {{
    "@type": "Organization",
    "name": "StockForexHub",
    "url": "https://www.stockforexhub.com"
  }},
  "mainEntityOfPage": {{
    "@type": "WebPage",
    "@id": "{post_url}"
  }}
}}
</script>
</body>
</html>
"""

with open(html_path, "w", encoding="utf-8") as f:
    f.write(html_content.strip() + "\n")
print(f"Generated {html_filename}.")

os.makedirs(os.path.dirname(WEB_TEMPLATE_PATH), exist_ok=True)
shutil.copyfile(html_path, WEB_TEMPLATE_PATH)
print(f"Copied HTML article to {WEB_TEMPLATE_PATH}.")
