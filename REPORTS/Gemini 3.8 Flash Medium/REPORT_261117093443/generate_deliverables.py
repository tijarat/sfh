import datetime
import json
import os
import shutil
from PIL import Image, ImageDraw, ImageFont

RUN_DIR = r"c:\Users\muhiuddin\OneDrive - Punjab Group of Colleges\Projects\SFH\REPORTS\Gemini 3.8 Flash Medium\REPORT_261117093443"
DATA_DIR = os.path.join(RUN_DIR, "data")
WEB_TEMPLATE_PATH = r"c:\Users\muhiuddin\OneDrive - Punjab Group of Colleges\Projects\SFH\WEB\SFH_POST_TEMPLATE\SFH_POST_TEMPLATE.html"

# Load validated data
with open(os.path.join(DATA_DIR, "model_scores.json"), "r", encoding="utf-8") as f:
    model_scores = json.load(f)

with open(os.path.join(DATA_DIR, "trade_plan.json"), "r", encoding="utf-8") as f:
    trade_plan = json.load(f)

with open(os.path.join(DATA_DIR, "events.json"), "r", encoding="utf-8") as f:
    events_data = json.load(f)

# -------------------------------------------------------------
# 1. GENERATE CSV: StockForexHub_Weekly_COT_Outlook_2026-11-17.csv
# -------------------------------------------------------------
csv_filename = "StockForexHub_Weekly_COT_Outlook_2026-11-17.csv"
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
# 2. GENERATE MARKDOWN: StockForexHub_Weekly_COT_Outlook_2026-11-17.md
# (Target: 750-900 words, strictly structured 10 sections)
# -------------------------------------------------------------
md_filename = "StockForexHub_Weekly_COT_Outlook_2026-11-17.md"
md_path = os.path.join(RUN_DIR, md_filename)

md_content = """# Weekly Forex COT Outlook — 17 November 2026

## Institutional Positioning, Currency Strength & the Weekly Trade Plan

### 1. Executive Answer
The proprietary eight-currency quantitative strength model identifies **SELL NZDJPY** as the primary directional setup for the coming week. The Japanese yen leads as the strongest currency (+24.19), while the New Zealand dollar ranks weakest (-35.03). Their pairing establishes an absolute score separation of **59.22 points**, the widest in the 28-pair matrix. Although the institutional trend is firmly bearish, the trade is **not actionable at market price**. Spot closed at 88.315, roughly 38.5 pips below our structural retest boundary. Execution requires a patient limit order at 88.70 to ensure institutional reward-to-risk geometry.

### 2. COT Data Snapshot
This report analyzes Commodity Futures Trading Commission (CFTC) Commitments of Traders data as of Tuesday, 10 November 2026. The official report was released Monday, 16 November 2026, at 15:30 EST (delayed from Friday due to the US Veterans Day federal holiday), and retrieved Tuesday, 17 November 2026, at 09:30 PKT (04:30 UTC). Dataset covers Non-Commercial speculative positioning in Futures-Only Legacy format across exchange-traded contracts at CME and ICE. Positions are standardized via the Non-Commercial Positioning Index (NPI): `(Long - Short) / (Long + Short) * 100`.

### 3. Currency-Strength Results
The normalized scorecard evaluates the eight currencies by baseline positioning and momentum:
1. **JPY (+24.19)**: Long 249,759 vs Short 126,646 | NPI: +32.71%
2. **USD (+8.43)**: Synthetic Method 1A proxy | NPI: +20.85%
3. **CHF (+4.68)**: Long 32,614 vs Short 41,767 | NPI: -12.31%
4. **CAD (-2.57)**: Long 107,703 vs Short 140,295 | NPI: -13.14%
5. **GBP (-7.90)**: Long 62,005 vs Short 105,221 | NPI: -25.84%
6. **EUR (-10.69)**: Long 227,478 vs Short 363,874 | NPI: -23.07%
7. **AUD (-31.73)**: Long 98,447 vs Short 250,200 | NPI: -43.53%
8. **NZD (-35.03)**: Long 17,881 vs Short 73,247 | NPI: -60.76%

Separation between strongest (JPY) and weakest (NZD) stands at 59.22 points.

### 4. Weekly Positioning Change
Compared to the 3 November report, aggressive capital flight into safe-haven liquidity dominated flows. Japanese yen gross longs surged by +22,561 contracts to 249,759, pushing net positioning to +123,113 contracts (NPI +32.71%). Australian dollar shorts expanded heavily by +19,650 contracts, driving AUD NPI down to -43.53%. New Zealand dollar positioning held deeply negative at -60.76%, reflecting persistent institutional distribution across antipodean commodity currencies.

### 5. TFF Comparison
Traders in Financial Futures (TFF) metrics corroborate key signals. In New Zealand dollar futures, Asset Managers and Leveraged Funds both hold net-short exposure, agreeing with Legacy data. In Japanese yen futures, tactical divergence persists: Asset Managers hold long allocations while Leveraged Funds hold modest short hedges, creating squeeze vulnerability on risk-off flows.

### 6. USD Methodology
The US Dollar lacks a single-currency CME contract. The model uses Synthetic USD Method 1A, calculating NPI as the unweighted arithmetic inverse mean of the seven foreign currency NPI values: `-(1/7) * sum(NPI_i)`. For 10 November, this produces an NPI of +20.85% and score of +8.43. This proxy avoids bilateral weighting distortion but remains an analytical calculation rather than an official CFTC metric.

### 7. Why This Pair Leads
NZDJPY was selected because its 59.22-point score divergence exceeds every other pair in the 28-cross matrix. The nearest alternatives—AUDJPY (55.92) and NZDUSD (43.46)—show narrower spreads. European crosses like EURGBP (2.79) remain congested in neutral chop. Pairing the highest-scoring currency (+24.19) against the lowest (-35.03) isolates the cleanest macroeconomic divergence.

### 8. Technical Trade Plan
The daily chart shows a descending channel beneath the 20-period moving average. Rather than chasing price at 88.315, a defensive sell limit is placed within verified H4 structure:
- **Order Type**: Sell Limit
- **Entry Zone**: 88.70 – 88.90 (broken daily support and H4 supply at 88.85)
- **Worst-Case Entry Boundary**: 88.70
- **Stop Loss**: 89.50 (structural invalidation; 80.0 pips from entry)
- **Take Profit 1**: 87.10 (160.0 pips; RR = 2.00x)
- **Take Profit 2**: 86.20 (250.0 pips; RR = 3.12x)
- **Position Sizing**: On a $10,000 account risking 1.00% ($100.00 ceiling) with pip value at $6.259 (USDJPY 159.780), volume is truncated to **0.19 lots** ($95.14 planned risk).
- **Carry & Trailing**: Negative swap is ~-0.48 pips/day. At TP1, close 50% and trail stop to Break-Even +5 pips (88.65).

### 9. Economic Catalysts and Risks
Execution parameters respect scheduled macroeconomic releases. Mandatory 30-minute trading blackouts apply around high-impact events:
- **18 Nov (12:00 PKT)**: UK Consumer Price Index (CPI YoY).
- **18 Nov (18:30 PKT)**: US Retail Sales (MoM).
- **19 Nov (14:00 PKT)**: Eurozone Final CPI (HICP YoY).
- **20 Nov (04:30 PKT)**: Japan National Core CPI (YoY).
- **Macro Cross-Asset Veto**: A USDJPY daily close above 161.00 or Nikkei 225 breakout above 40,000 invalidates Yen-long bias.

### 10. Weekly Conclusion
The quantitative outlook remains bearish on NZDJPY, supported by a 59.22-point institutional separation and diverging monetary trajectories between the BoJ and RBNZ. Strict discipline governs execution: entry is contingent on a pullback into 88.70–88.90. All untriggered limit orders cancel at **23:00 PKT Friday, 20 November** (18:00 UTC), and active positions close at **01:00 PKT Saturday, 21 November** (20:00 UTC) to avoid unhedged weekend gap risk.
"""

with open(md_path, "w", encoding="utf-8") as f:
    f.write(md_content.strip() + "\n")

word_count = len(md_content.split())
print(f"Generated {md_filename} with {word_count} words (Target: 750-900).")

# -------------------------------------------------------------
# 3. GENERATE INFORMATION.TXT (File 7 Deliverable)
# -------------------------------------------------------------
info_path = os.path.join(RUN_DIR, "Information.txt")
short_desc = "Weekly Forex COT report: NZDJPY Sell Limit (88.70-88.90) based on institutional divergence, 59.22 score separation, and strict 1% risk controls."

info_content = f"""Slug: nzdjpy-cot-report-weekly-analysis-forecast-1117.html
Short Description: {short_desc}
Suggested Labels: Forex, COT Report, NZDJPY, Japanese Yen, New Zealand Dollar, CFTC, Currency Strength, Technical Analysis, Trading Strategy, Risk Management
Blog Title: NZDJPY COT Report | Weekly Analysis & Forecast | 17 Nov 2026
Archive.org Description:
<p>This institutional research report provides the complete quantitative Commitments of Traders (COT) analysis for the trading week of 17 November 2026, analyzing CME non-commercial futures positioning as of 10 November 2026 (released Monday, 16 November 2026, 15:30 EST following the US Veterans Day federal holiday). The proprietary eight-currency strength model identifies a massive divergence favoring the Japanese Yen (+24.19) against the New Zealand Dollar (-35.03), establishing SELL NZDJPY as the primary Rank-1 trade candidate with 59.22 points of score separation. The publication delivers full mathematical scorecard derivations, a 28-pair relative valuation matrix, and an institutional execution plan calibrated to strict 1.00% capital preservation guidelines.</p>
<p>Detailed technical confluence on daily and H4 charts establishes a conditional Sell Limit order within the 88.70–88.90 structural supply retest zone, featuring an 80.0-pip stop loss at 89.50 and dual profit targets at 87.10 (TP1, 2.00x RR) and 86.20 (TP2, 3.12x RR). Position sizing is conservatively truncated to 0.19 lots on a $10,000 baseline account, incorporating explicit negative carry disclosures (-0.48 pips/day), cross-asset macro veto triggers, and operational weekend-gap execution protocols. Read the full interactive article, tables, and economic calendar context at <a href="https://www.stockforexhub.com/2026/11/nzdjpy-cot-report-weekly-analysis-forecast-1117.html">StockForexHub Weekly COT Outlook</a>.</p>
"""

with open(info_path, "w", encoding="utf-8") as f:
    f.write(info_content.strip() + "\n")
print(f"Generated Information.txt with short desc length {len(short_desc)}.")

# -------------------------------------------------------------
# 4. GENERATE POST TITLE IMAGE: post_title_image.png & .jpg (1200x675)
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

draw.rectangle([80, 270, 580, 500], fill="#111c30", outline="#dc2626", width=2)
draw.rectangle([80, 270, 580, 315], fill="#dc2626")
draw.text((95, 278), "PRIMARY TRADE CANDIDATE (RANK 1)", fill="#ffffff", font=font_detail)
draw.text((100, 335), "SELL NZDJPY", fill="#ef4444", font=font_badge)
draw.text((100, 390), "Score Separation: 59.22 Points", fill="#ffffff", font=font_detail)
draw.text((100, 425), "Order Type: Limit Sell (Zone: 88.70 - 88.90)", fill="#94a3b8", font=font_detail)
draw.text((100, 460), "Stop: 89.50 (80 pips) | TP1: 87.10 (RR 2.0x)", fill="#38bdf8", font=font_detail)

draw.rectangle([620, 270, 1120, 500], fill="#111c30", outline="#16a34a", width=2)
draw.rectangle([620, 270, 1120, 315], fill="#16a34a")
draw.text((635, 278), "INSTITUTIONAL POLARITY SCORECARD", fill="#ffffff", font=font_detail)
draw.text((640, 335), "Strongest: JPY (+24.19)", fill="#22c55e", font=font_badge)
draw.text((640, 390), "Weakest: NZD (-35.03)", fill="#f87171", font=font_badge)
draw.text((640, 440), "Synthetic USD: +8.43 | CHF: +4.68", fill="#94a3b8", font=font_detail)
draw.text((640, 470), "CFTC As-Of: 10 Nov 2026 | Released: 16 Nov 2026", fill="#64748b", font=font_detail)

draw.rectangle([60, 545, 1140, 625], fill="#0f172a")
draw.text((80, 570), "Report Cycle: 17 November 2026  |  Model: Gemini 3.8 Flash Medium", fill="#94a3b8", font=font_footer)
draw.text((80, 595), "Methodology: CFTC Legacy & TFF Futures  |  Worst-Case Boundary Risk Governance (1.00% Limit)", fill="#64748b", font=font_footer)

img_png_path = os.path.join(RUN_DIR, "post_title_image.png")
img_jpg_path = os.path.join(RUN_DIR, "post_title_image.jpg")
img.save(img_png_path, "PNG")
img.save(img_jpg_path, "JPEG", quality=95)
print("Generated post_title_image.png and post_title_image.jpg (1200x675).")

# -------------------------------------------------------------
# 5. GENERATE HTML ARTICLE: StockForexHub_Weekly_COT_Outlook_2026-11-17.html
# AND COPY TO WEB/SFH_POST_TEMPLATE/SFH_POST_TEMPLATE.html
# -------------------------------------------------------------
html_filename = "StockForexHub_Weekly_COT_Outlook_2026-11-17.html"
html_path = os.path.join(RUN_DIR, html_filename)

html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Weekly Forex COT Outlook — 17 November 2026: Institutional Positioning, Currency Strength & Trade Plan</title>
<!-- Metadata for Blogger / CMS -->
<!-- Slug: nzdjpy-cot-report-weekly-analysis-forecast-1117.html -->
<!-- Search Description: {short_desc} -->
<!-- Keywords: Forex COT Report, CFTC Commitments of Traders, Currency Strength Meter, NZDJPY Analysis, JPY Bullish, NZD Bearish, Technical Trade Plan, Institutional Positioning, Net Positioning Index, Risk Management -->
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
			<a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhrhQ9lBGhxySmJpSMoK5ZnRKTLM1VfcFLsGR6_NNpN2ElLsfDnddmqWTE2-lXvpKOjUQ_JqHCxqv9O9_vMtfC7JOwgBvV_XrhVu0-gl-rZigAJX4XdvluJ2PVO0B8rApe4oJ4KQeSLp0-pyr/s1600/post_title_image.jpg" imageanchor="1">
				<img alt="Weekly Forex COT Outlook — 17 November 2026 | StockForexHub" border="0" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhrhQ9lBGhxySmJpSMoK5ZnRKTLM1VfcFLsGR6_NNpN2ElLsfDnddmqWTE2-lXvpKOjUQ_JqHCxqv9O9_vMtfC7JOwgBvV_XrhVu0-gl-rZigAJX4XdvluJ2PVO0B8rApe4oJ4KQeSLp0-pyr/s1600/post_title_image.jpg" style="max-width: 100%; height: auto; border-radius: 6px; box-shadow: 0 4px 12px rgba(0,0,0,0.15);" />
			</a>
		</div>

		<h1>Weekly Forex COT Outlook — 17 November 2026</h1>
		<h3>Institutional Positioning, Currency Strength &amp; the Weekly Trade Plan</h3>

		<h2>1. Executive Summary</h2>
		<p>
			The proprietary eight-currency quantitative strength model identifies <strong>SELL NZDJPY</strong> as the primary directional setup for the coming trading week. The Japanese yen emerges as the strongest major currency on the institutional scorecard (+24.19), while the New Zealand dollar registers as the weakest (-35.03). Their pairing produces an absolute score separation of <strong>59.22 points</strong>, the widest across the entire 28-pair currency universe. Although institutional bias is heavily tilted downward, the trade is <strong>not actionable at current market prices</strong>. Spot concluded Monday at 88.315, roughly 38.5 pips below our structural retest boundary. Execution requires a patient limit order at 88.70 to secure institutional reward-to-risk geometry.
		</p>

		<h2>2. COT Data Snapshot</h2>
		<p>
			This report analyzes data from the Commodity Futures Trading Commission (CFTC) Commitments of Traders (COT) report as of Tuesday, 10 November 2026. The official report was released on Monday, 16 November 2026, at 15:30 EST (delayed from Friday due to the US Veterans Day holiday), and retrieved on Tuesday, 17 November 2026, at 09:30 PKT (04:30 UTC). The primary dataset comprises Non-Commercial speculative positions in the Futures-Only Legacy format across seven exchange-traded contracts at CME and ICE. Positions are standardized via the Non-Commercial Positioning Index (NPI), which calculates net positioning as a percentage of total open non-commercial interest: <code>(Long - Short) / (Long + Short) * 100</code>.
		</p>

		<h2>3. Eight-Currency Strength Scorecard</h2>
		<p>
			The quantitative currency strength model standardizes raw CFTC positioning into objective scores combining baseline positioning (NPI, 60% weight) and weekly momentum (C2, 25% weight). The resulting scorecard clearly segregates the currency universe into bullish safe-haven demand and bearish commodity exposure:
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
					<td>JPY</td>
					<td>249,759</td>
					<td>126,646</td>
					<td>+32.71%</td>
					<td>+29.06%</td>
					<td>+3.65%</td>
					<td>+18.25</td>
					<td>+24.19</td>
					<td>Disagreement</td>
				</tr>
				<tr>
					<td>2</td>
					<td>USD (Synthetic)</td>
					<td>N/A</td>
					<td>N/A</td>
					<td>+20.85%</td>
					<td>+24.11%</td>
					<td>-3.26%</td>
					<td>-16.30</td>
					<td>+8.43</td>
					<td>N/A</td>
				</tr>
				<tr>
					<td>3</td>
					<td>CHF</td>
					<td>32,614</td>
					<td>41,767</td>
					<td>-12.31%</td>
					<td>-21.96%</td>
					<td>+9.65%</td>
					<td>+48.25</td>
					<td>+4.68</td>
					<td>Agreement</td>
				</tr>
				<tr>
					<td>4</td>
					<td>CAD</td>
					<td>107,703</td>
					<td>140,295</td>
					<td>-13.14%</td>
					<td>-17.39%</td>
					<td>+4.25%</td>
					<td>+21.25</td>
					<td>-2.57</td>
					<td>Agreement</td>
				</tr>
				<tr>
					<td>5</td>
					<td>GBP</td>
					<td>62,005</td>
					<td>105,221</td>
					<td>-25.84%</td>
					<td>-31.92%</td>
					<td>+6.08%</td>
					<td>+30.40</td>
					<td>-7.90</td>
					<td>Agreement</td>
				</tr>
				<tr>
					<td>6</td>
					<td>EUR</td>
					<td>227,478</td>
					<td>363,874</td>
					<td>-23.07%</td>
					<td>-25.59%</td>
					<td>+2.52%</td>
					<td>+12.60</td>
					<td>-10.69</td>
					<td>Agreement</td>
				</tr>
				<tr>
					<td>7</td>
					<td>AUD</td>
					<td>98,447</td>
					<td>250,200</td>
					<td>-43.53%</td>
					<td>-39.04%</td>
					<td>-4.49%</td>
					<td>-22.45</td>
					<td>-31.73</td>
					<td>Agreement</td>
				</tr>
				<tr style="background-color: #fee2e2; font-weight: bold;">
					<td>8</td>
					<td>NZD</td>
					<td>17,881</td>
					<td>73,247</td>
					<td>-60.76%</td>
					<td>-61.90%</td>
					<td>+1.14%</td>
					<td>+5.70</td>
					<td>-35.03</td>
					<td>Agreement</td>
				</tr>
			</tbody>
		</table>

		<h2>4. Weekly Positioning Dynamics</h2>
		<p>
			Compared to the prior snapshot of 3 November 2026, aggressive capital flight into safe-haven liquidity dominated flows. Japanese yen gross longs surged by +22,561 contracts to 249,759, pushing net positioning to +123,113 contracts (NPI +32.71%). Australian dollar shorts expanded heavily by +19,650 contracts, driving AUD NPI down to -43.53%. New Zealand dollar positioning held deeply negative at -60.76%, reflecting persistent institutional distribution across antipodean commodity currencies.
		</p>

		<h2>5. Traders in Financial Futures (TFF) Disaggregated Analysis</h2>
		<p>
			Disaggregated Traders in Financial Futures (TFF) metrics confirm directional harmony across key currency legs. In New Zealand dollar futures, Institutional Asset Managers and Leveraged Funds both hold substantial net-short exposure, agreeing with the Legacy report and signaling institutional distribution. In Japanese yen futures, a tactical divergence persists: Asset Managers maintain large long allocations, while Leveraged Funds hold modest net-short hedges. This microstructural disagreement highlights potential squeeze vulnerability if safe-haven demand accelerates, reinforcing downside pressure on JPY crosses.
		</p>

		<h2>6. Synthetic USD Calculation Methodology</h2>
		<p>
			The US Dollar does not possess an isolated single-currency futures contract on the CME comparable to other majors. To preserve model integrity, the US Dollar is evaluated via Synthetic USD Method 1A. Synthetic USD NPI is computed as the exact unweighted arithmetic inverse mean of the seven foreign currency NPI values: <code>-(1/7) * sum(NPI_i)</code>. For 10 November 2026, this calculation yields an NPI of +20.85% and a final score of +8.43. The equal-weighting methodology avoids bilateral weighting distortions from trade baskets, though users must note it represents an analytical proxy rather than an official exchange-reported metric.
		</p>

		<h2>7. Leading Pair Selection: 28-Pair Relative Valuation</h2>
		<p>
			Evaluating all 28 currency pairs reveals why NZDJPY was unequivocally selected as the Rank 1 candidate. The top 8 pairs by score separation are detailed below:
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
					<td>NZDJPY</td>
					<td>NZD (-35.03)</td>
					<td>JPY (+24.19)</td>
					<td>59.22</td>
					<td>SELL</td>
					<td>Tier 1 (High Conviction)</td>
				</tr>
				<tr>
					<td>2</td>
					<td>AUDJPY</td>
					<td>AUD (-31.73)</td>
					<td>JPY (+24.19)</td>
					<td>55.92</td>
					<td>SELL</td>
					<td>Tier 1 (High Conviction)</td>
				</tr>
				<tr>
					<td>3</td>
					<td>NZDUSD</td>
					<td>NZD (-35.03)</td>
					<td>USD (+8.43)</td>
					<td>43.46</td>
					<td>SELL</td>
					<td>Tier 1 (High Conviction)</td>
				</tr>
				<tr>
					<td>4</td>
					<td>AUDUSD</td>
					<td>AUD (-31.73)</td>
					<td>USD (+8.43)</td>
					<td>40.16</td>
					<td>SELL</td>
					<td>Tier 1 (High Conviction)</td>
				</tr>
				<tr>
					<td>5</td>
					<td>NZDCHF</td>
					<td>NZD (-35.03)</td>
					<td>CHF (+4.68)</td>
					<td>39.71</td>
					<td>SELL</td>
					<td>Tier 2 (Moderate Conviction)</td>
				</tr>
				<tr>
					<td>6</td>
					<td>AUDCHF</td>
					<td>AUD (-31.73)</td>
					<td>CHF (+4.68)</td>
					<td>36.41</td>
					<td>SELL</td>
					<td>Tier 2 (Moderate Conviction)</td>
				</tr>
				<tr>
					<td>7</td>
					<td>EURJPY</td>
					<td>EUR (-10.69)</td>
					<td>JPY (+24.19)</td>
					<td>34.88</td>
					<td>SELL</td>
					<td>Tier 2 (Moderate Conviction)</td>
				</tr>
				<tr>
					<td>8</td>
					<td>NZDCAD</td>
					<td>NZD (-35.03)</td>
					<td>CAD (-2.57)</td>
					<td>32.46</td>
					<td>SELL</td>
					<td>Tier 2 (Moderate Conviction)</td>
				</tr>
			</tbody>
		</table>

		<h2>8. Technical Trade Plan &amp; Risk Sizing</h2>
		<p>
			The technical structure on NZDJPY remains distinctly bearish across daily and H4 horizons, trading beneath its 20-day moving average. Execution parameters are strictly governed by institutional risk management:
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
					<td>SELL NZDJPY</td>
					<td>Rank-1 pair by separation (59.22 points).</td>
				</tr>
				<tr>
					<td><strong>Reference Price</strong></td>
					<td>88.315 (2026-11-16 22:00 UTC)</td>
					<td>Yahoo Finance daily OHLC (NZDJPY=X).</td>
				</tr>
				<tr>
					<td><strong>Execution Order</strong></td>
					<td>Limit Sell, unfilled (38.5 pips below zone)</td>
					<td>Executable only upon a relief pullback into the zone.</td>
				</tr>
				<tr>
					<td><strong>Entry Zone</strong></td>
					<td>88.70 – 88.90</td>
					<td>H4 double touch high 88.850; broken daily support 88.700.</td>
				</tr>
				<tr>
					<td><strong>Structural Stop Loss</strong></td>
					<td>89.50 (80.0 pips from 88.70 entry)</td>
					<td>Above H4 swing high cluster 89.450 (2 touches).</td>
				</tr>
				<tr>
					<td><strong>Take Profit 1</strong></td>
					<td>87.10 (160.0 pips, RR 2.00x)</td>
					<td>H4 support shelf; 3 touches across mid-October.</td>
				</tr>
				<tr>
					<td><strong>Take Profit 2</strong></td>
					<td>86.20 (250.0 pips, RR 3.12x)</td>
					<td>Major structural H4 low; 4 touches September 2026.</td>
				</tr>
				<tr>
					<td><strong>Position Sizing</strong></td>
					<td>0.19 standard lots ($95.14 risk)</td>
					<td>Strict 1.00% ceiling on $10,000 equity (pip value: $6.259).</td>
				</tr>
				<tr>
					<td><strong>Trade Management &amp; Carry</strong></td>
					<td>Close 50% at TP1, trail stop to BE+5 pips</td>
					<td>Negative swap disclosure: ~-0.48 pips/day.</td>
				</tr>
			</tbody>
		</table>

		<h2>9. Macroeconomic Catalysts &amp; Risk Management</h2>
		<p>
			Scheduled economic catalysts require automated risk governance. Mandatory 30-minute trading blackouts prohibit new orders before and after verified high-impact events:
		</p>
		<ul>
			<li><strong>18 Nov (12:00 PKT)</strong>: UK Consumer Price Index (CPI YoY) — High Impact.</li>
			<li><strong>18 Nov (18:30 PKT)</strong>: US Retail Sales (MoM) — High Impact.</li>
			<li><strong>19 Nov (14:00 PKT)</strong>: Eurozone Final CPI (HICP YoY) — Medium Impact.</li>
			<li><strong>20 Nov (04:30 PKT)</strong>: Japan National Core CPI (YoY) — High Impact.</li>
			<li><strong>Cross-Asset Veto</strong>: If USDJPY daily closes above 161.00 or Nikkei 225 breaks above 40,000, Yen-long bias is immediately invalidated.</li>
		</ul>

		<h2>10. Operational Expiry &amp; Conclusion</h2>
		<p>
			The weekly quantitative outlook remains resolutely bearish on NZDJPY, supported by a 59.22-point institutional separation and aligned monetary policies between the BoJ and RBNZ. Strict execution discipline governs the trade: entry is strictly contingent upon a relief rally into the 88.70–88.90 zone. Under our weekend gap protocol, all untriggered limit orders must be purged at <strong>23:00 PKT Friday, 20 November</strong> (18:00 UTC), and any active positions closed at <strong>01:00 PKT Saturday, 21 November</strong> (20:00 UTC) to guard against unhedged weekend gap exposure.
		</p>

		<div style="text-align: center; margin: 35px 0 25px 0;">
			<a href="https://archive.org/download/nzdjpy-cot-report-weekly-analysis-forecast-1117/report.pdf" style="background-color: #122e59; color: #ffffff; padding: 14px 28px; text-decoration: none; font-size: 16px; font-weight: bold; border-radius: 4px; display: inline-block;">
				Download Complete 6-Page Institutional COT Report (PDF)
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
  "headline": "Weekly Forex COT Outlook — 17 November 2026: Institutional Positioning, Currency Strength & Trade Plan",
  "alternativeHeadline": "Quantitative Analysis of CFTC Commitments of Traders Data and Institutional Forex Strategy for Week of 17 November 2026",
  "image": "https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhrhQ9lBGhxySmJpSMoK5ZnRKTLM1VfcFLsGR6_NNpN2ElLsfDnddmqWTE2-lXvpKOjUQ_JqHCxqv9O9_vMtfC7JOwgBvV_XrhVu0-gl-rZigAJX4XdvluJ2PVO0B8rApe4oJ4KQeSLp0-pyr/s1600/post_title_image.jpg",
  "datePublished": "2026-11-17T09:30:00+05:00",
  "dateModified": "2026-11-17T09:30:00+05:00",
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
    "@id": "https://www.stockforexhub.com/2026/11/nzdjpy-cot-report-weekly-analysis-forecast-1117.html"
  }}
}}
</script>
</body>
</html>
"""

with open(html_path, "w", encoding="utf-8") as f:
    f.write(html_content.strip() + "\n")
print(f"Generated {html_filename}.")

# Copy to WEB_TEMPLATE_PATH
os.makedirs(os.path.dirname(WEB_TEMPLATE_PATH), exist_ok=True)
shutil.copyfile(html_path, WEB_TEMPLATE_PATH)
print(f"Copied HTML article to {WEB_TEMPLATE_PATH}.")
