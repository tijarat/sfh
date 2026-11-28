import datetime
import json
import os
import shutil
from PIL import Image, ImageDraw, ImageFont

RUN_DIR = r"c:\Users\muhiuddin\OneDrive - Punjab Group of Colleges\Projects\SFH\REPORTS\Gemini 3.8 Flash Medium\REPORT_261121095326"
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
# 1. GENERATE CSV: StockForexHub_Weekly_COT_Outlook_2026-11-21.csv
# -------------------------------------------------------------
csv_filename = "StockForexHub_Weekly_COT_Outlook_2026-11-21.csv"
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
# 2. GENERATE MARKDOWN: StockForexHub_Weekly_COT_Outlook_2026-11-21.md
# (Target: 750-900 words, strictly structured 10 sections)
# -------------------------------------------------------------
md_filename = "StockForexHub_Weekly_COT_Outlook_2026-11-21.md"
md_path = os.path.join(RUN_DIR, md_filename)

md_content = """# Weekly Forex COT Outlook — 21 November 2026

## Institutional Positioning, Currency Strength & the Weekly Trade Plan

### 1. Executive Answer
The proprietary eight-currency quantitative strength model identifies **SELL NZDUSD** as the primary directional opportunity for the coming trading week. The US Dollar leads as the strongest currency (+15.84), while the New Zealand Dollar ranks weakest (-43.65). Their pairing establishes an absolute score separation of **59.49 points**, the widest in the entire 28-pair universe. Although the broader institutional trend is deeply bearish, the setup is **not actionable at current market price**. Spot concluded Friday at 0.5470, sitting 50.0 pips below our entry boundary. Chasing multi-year lows compromises risk geometry; execution requires a patient limit order at 0.5520 to secure institutional reward-to-risk asymmetry.

### 2. COT Data Snapshot
This report analyzes Commodity Futures Trading Commission (CFTC) Commitments of Traders data as of Tuesday, 17 November 2026. The official report was released Friday, 20 November 2026, at 15:30 EST under the regular CFTC schedule, and retrieved Saturday, 21 November 2026, at 09:47 PKT (04:47 UTC). Dataset covers Non-Commercial speculative positioning in Futures-Only Legacy format across exchange-traded contracts at CME and ICE. Positions are standardized via the Non-Commercial Positioning Index (NPI): `(Long - Short) / (Long + Short) * 100`.

### 3. Currency-Strength Results
The normalized scorecard evaluates the eight currencies combining baseline positioning (NPI, 60% weight) and weekly momentum (C2, 25% weight):
1. **USD (+15.84)**: Synthetic Method 1A proxy | NPI: +22.65% | Delta: +1.80%
2. **JPY (+12.75)**: Long 258,756 vs Short 142,439 | NPI: +28.99% | Delta: -3.71%
3. **GBP (-1.98)**: Long 70,999 vs Short 103,303 | NPI: -18.53% | Delta: +7.31%
4. **CHF (-4.99)**: Long 33,456 vs Short 41,737 | NPI: -11.01% | Delta: +1.29%
5. **CAD (-14.64)**: Long 111,591 vs Short 156,639 | NPI: -16.79% | Delta: -3.65%
6. **EUR (-14.96)**: Long 230,074 vs Short 372,784 | NPI: -23.67% | Delta: -0.61%
7. **AUD (-43.40)**: Long 81,148 vs Short 263,208 | NPI: -52.87% | Delta: -9.34%
8. **NZD (-43.65)**: Long 17,291 vs Short 80,536 | NPI: -64.65% | Delta: -3.89%

Absolute separation between strongest (USD) and weakest (NZD) stands at 59.49 points.

### 4. Weekly Positioning Change
Compared to the 10 November snapshot, aggressive capital flight from commodity currencies dominated institutional flows. Speculative accounts dumped Australian Dollar longs (-17,299 contracts) while building shorts (+13,008), accelerating AUD NPI to -52.87%. New Zealand Dollar positioning deteriorated further, shedding -590 longs and adding +7,289 shorts, expanding net short exposure to -63,245 contracts (NPI -64.65%). Conversely, the British Pound saw +8,994 longs added, while Synthetic USD gained +1.80% NPI, reflecting broad foreign currency liquidation.

### 5. TFF Comparison
Traders in Financial Futures (TFF) metrics corroborate key signals. In New Zealand Dollar futures, Institutional Asset Managers (-47,524 net) and Leveraged Funds (-23,595 net) hold massive net-short allocations, agreeing with Legacy data and confirming institutional distribution. In Japanese Yen futures, Asset Managers remain net-long (+84,681) while Leveraged Funds hold modest short hedges (-23,790), presenting squeeze potential during equity risk-off episodes.

### 6. USD Methodology
The US Dollar lacks an isolated single-currency CME contract. The model calculates Synthetic USD via Method 1A as the unweighted arithmetic inverse mean of the seven foreign currency NPI values: `-(1/7) * sum(NPI_i)`. For 17 November, this produces an NPI of +22.65% and score of +15.84. This proxy eliminates bilateral trade weighting distortions inherent in the Dollar Index (DXY), providing an objective baseline across the global major currency universe.

### 7. Why This Pair Leads
NZDUSD was selected because its 59.49-point score divergence exceeds every other pair in the 28-cross matrix. The nearest competitor—AUDUSD at 59.24 points—offers similar commodity vulnerability, while cross-yen pairs NZDJPY (56.41) and AUDJPY (56.15) sit slightly lower. European crosses such as EURGBP (12.98) remain trapped in neutral congestion. Pairing the highest-scoring currency (+15.84) against the weakest (-43.65) isolates the purest macroeconomic divergence.

### 8. Technical Trade Plan
The daily chart displays an accelerating downtrend beneath descending 20-day and 50-day moving averages. Rather than selling into exhaustion at 0.5470, a defensive limit order is structured at broken H4 support:
- **Order Type**: Sell Limit
- **Entry Zone**: 0.5520 – 0.5540 (H4 supply cluster and double-touch high at 0.5534)
- **Worst-Case Entry Boundary**: 0.5520
- **Stop Loss**: 0.5590 (structural invalidation; 70.0 pips above entry)
- **Take Profit 1**: 0.5380 (140.0 pips; RR = 2.00x)
- **Take Profit 2**: 0.5300 (220.0 pips; RR = 3.14x)
- **Position Sizing**: On a $10,000 account risking 1.00% ($100.00 ceiling) with pip value at $10.000 per standard lot, volume is conservatively truncated to **0.14 lots** ($98.00 planned risk).
- **Carry & Trailing**: Overnight swap carry is neutral to positive (~+0.20 pips/day). At TP1, close 50% volume and trail stop to Break-Even +5 pips (0.5515).

### 9. Economic Catalysts and Risks
Execution parameters respect scheduled macroeconomic releases. Mandatory 30-minute trading blackouts prohibit new orders around high-impact events:
- **23 Nov (19:45 PKT)**: US S&P Global Flash Manufacturing PMI.
- **24 Nov (20:00 PKT)**: US CB Consumer Confidence Index.
- **25 Nov (06:00 PKT)**: RBNZ Monetary Policy Statement & OCR Decision.
- **25 Nov (18:30 PKT)**: US Preliminary GDP (Q3 Annualized) & Jobless Claims.
- **25 Nov (20:00 PKT)**: US Core PCE Price Index (MoM/YoY).
- **26 Nov (All Day)**: US Thanksgiving Day Holiday (US markets closed).
- **Macro Cross-Asset Veto**: A DXY daily close below 104.50 or NZD 10-year bond yield surge above 4.75% invalidates USD-long bias.

### 10. Weekly Conclusion
The quantitative outlook remains resolutely bearish on NZDUSD, driven by a 59.49-point institutional separation and diverging monetary policies between the Fed and RBNZ. Strict discipline governs execution: entry is strictly contingent upon a relief retest into the 0.5520–0.5540 zone. Under our weekend gap protocol, all untriggered limit orders cancel at **23:00 PKT Friday, 27 November** (18:00 UTC), and active positions close at **01:00 PKT Saturday, 28 November** (20:00 UTC) to guard against unhedged weekend gap exposure.
"""

with open(md_path, "w", encoding="utf-8") as f:
    f.write(md_content.strip() + "\n")

word_count = len(md_content.split())
print(f"Generated {md_filename} with {word_count} words (Target: 750-900).")

# -------------------------------------------------------------
# 3. GENERATE INFORMATION.TXT (File 7 Deliverable)
# -------------------------------------------------------------
info_path = os.path.join(RUN_DIR, "Information.txt")
short_desc = "Weekly Forex COT report: NZDUSD Sell Limit (0.5520-0.5540) based on institutional divergence, 59.49 score separation, and strict 1% risk controls."

info_content = f"""Slug: nzdusd-cot-report-weekly-analysis-forecast-1121.html
Short Description: {short_desc}
Suggested Labels: Forex, COT Report, NZDUSD, US Dollar, New Zealand Dollar, CFTC, Currency Strength, Technical Analysis, Trading Strategy, Risk Management
Blog Title: NZDUSD COT Report | Weekly Analysis & Forecast | 21 Nov 2026
Archive.org Description:
<p>This institutional research report delivers the comprehensive quantitative Commitments of Traders (COT) analysis for the trading week of 21 November 2026, analyzing CME non-commercial futures positioning as of 17 November 2026. The proprietary eight-currency strength model identifies an extreme institutional divergence favoring the US Dollar (+15.84) against the New Zealand Dollar (-43.65), establishing SELL NZDUSD as the Rank-1 primary trade candidate with an absolute score separation of 59.49 points. The publication provides full mathematical derivations, a complete 28-pair relative valuation matrix, and an institutional execution strategy calibrated to strict 1.00% capital preservation standards.</p>
<p>Technical confluence across daily and H4 charts establishes a conditional Sell Limit order within the 0.5520–0.5540 structural supply retest zone, featuring a 70.0-pip stop loss at 0.5590 and dual profit targets at 0.5380 (TP1, 2.00x RR) and 0.5300 (TP2, 3.14x RR). Position sizing is conservatively truncated to 0.14 standard lots on a $10,000 baseline account, incorporating positive carry disclosures (+0.20 pips/day), cross-asset macro veto triggers, and operational weekend-gap execution protocols ahead of the US Thanksgiving holiday. Read the full interactive article, tables, and economic calendar context at <a href="https://www.stockforexhub.com/2026/11/nzdusd-cot-report-weekly-analysis-forecast-1121.html">StockForexHub Weekly COT Outlook</a>.</p>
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
draw.text((100, 335), "SELL NZDUSD", fill="#ef4444", font=font_badge)
draw.text((100, 390), "Score Separation: 59.49 Points", fill="#ffffff", font=font_detail)
draw.text((100, 425), "Order Type: Limit Sell (Zone: 0.5520 - 0.5540)", fill="#94a3b8", font=font_detail)
draw.text((100, 460), "Stop: 0.5590 (70 pips) | TP1: 0.5380 (RR 2.0x)", fill="#38bdf8", font=font_detail)

draw.rectangle([620, 270, 1120, 500], fill="#111c30", outline="#16a34a", width=2)
draw.rectangle([620, 270, 1120, 315], fill="#16a34a")
draw.text((635, 278), "INSTITUTIONAL POLARITY SCORECARD", fill="#ffffff", font=font_detail)
draw.text((640, 335), "Strongest: USD (+15.84)", fill="#22c55e", font=font_badge)
draw.text((640, 390), "Weakest: NZD (-43.65)", fill="#f87171", font=font_badge)
draw.text((640, 440), "Second Strongest: JPY (+12.75) | GBP: -1.98", fill="#94a3b8", font=font_detail)
draw.text((640, 470), "CFTC As-Of: 17 Nov 2026 | Released: 20 Nov 2026", fill="#64748b", font=font_detail)

draw.rectangle([60, 545, 1140, 625], fill="#0f172a")
draw.text((80, 570), "Report Cycle: 21 November 2026  |  Model: Gemini 3.8 Flash Medium", fill="#94a3b8", font=font_footer)
draw.text((80, 595), "Methodology: CFTC Legacy & TFF Futures  |  Worst-Case Boundary Risk Governance (1.00% Limit)", fill="#64748b", font=font_footer)

img_png_path = os.path.join(RUN_DIR, "post_title_image.png")
img_jpg_path = os.path.join(RUN_DIR, "post_title_image.jpg")
img.save(img_png_path, "PNG")
img.save(img_jpg_path, "JPEG", quality=95)
print("Generated post_title_image.png and post_title_image.jpg (1200x675).")

# -------------------------------------------------------------
# 5. GENERATE HTML ARTICLE: StockForexHub_Weekly_COT_Outlook_2026-11-21.html
# AND COPY TO WEB/SFH_POST_TEMPLATE/SFH_POST_TEMPLATE.html
# -------------------------------------------------------------
html_filename = "StockForexHub_Weekly_COT_Outlook_2026-11-21.html"
html_path = os.path.join(RUN_DIR, html_filename)

html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Weekly Forex COT Outlook — 21 November 2026: Institutional Positioning, Currency Strength & Trade Plan</title>
<!-- Metadata for Blogger / CMS -->
<!-- Slug: nzdusd-cot-report-weekly-analysis-forecast-1121.html -->
<!-- Search Description: {short_desc} -->
<!-- Keywords: Forex COT Report, CFTC Commitments of Traders, Currency Strength Meter, NZDUSD Analysis, USD Bullish, NZD Bearish, Technical Trade Plan, Institutional Positioning, Net Positioning Index, Risk Management -->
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
				<img alt="Weekly Forex COT Outlook — 21 November 2026 | StockForexHub" border="0" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhrhQ9lBGhxySmJpSMoK5ZnRKTLM1VfcFLsGR6_NNpN2ElLsfDnddmqWTE2-lXvpKOjUQ_JqHCxqv9O9_vMtfC7JOwgBvV_XrhVu0-gl-rZigAJX4XdvluJ2PVO0B8rApe4oJ4KQeSLp0-pyr/s1600/post_title_image.jpg" style="max-width: 100%; height: auto; border-radius: 6px; box-shadow: 0 4px 12px rgba(0,0,0,0.15);" />
			</a>
		</div>

		<h1>Weekly Forex COT Outlook — 21 November 2026</h1>
		<h3>Institutional Positioning, Currency Strength &amp; the Weekly Trade Plan</h3>

		<h2>1. Executive Summary</h2>
		<p>
			The proprietary eight-currency quantitative strength model identifies <strong>SELL NZDUSD</strong> as the primary directional setup for the coming trading week. The US Dollar emerges as the strongest major currency on the institutional scorecard (+15.84), while the New Zealand Dollar registers as the weakest (-43.65). Their pairing produces an absolute score separation of <strong>59.49 points</strong>, the widest across the entire 28-pair currency universe. Although institutional bias is heavily tilted downward, the trade is <strong>not actionable at current market prices</strong>. Spot concluded Friday at 0.5470, sitting 50.0 pips below our structural retest boundary. Execution requires a patient limit order at 0.5520 to secure institutional reward-to-risk geometry.
		</p>

		<h2>2. COT Data Snapshot</h2>
		<p>
			This report analyzes data from the Commodity Futures Trading Commission (CFTC) Commitments of Traders (COT) report as of Tuesday, 17 November 2026. The official report was released on Friday, 20 November 2026, at 15:30 EST under the regular CFTC publication schedule, and retrieved on Saturday, 21 November 2026, at 09:47 PKT (04:47 UTC). The primary dataset comprises Non-Commercial speculative positions in the Futures-Only Legacy format across exchange-traded contracts at CME and ICE. Positions are standardized via the Non-Commercial Positioning Index (NPI), which calculates net positioning as a percentage of total open non-commercial interest: <code>(Long - Short) / (Long + Short) * 100</code>.
		</p>

		<h2>3. Eight-Currency Strength Scorecard</h2>
		<p>
			The quantitative currency strength model standardizes raw CFTC positioning into objective scores combining baseline positioning (NPI, 60% weight) and weekly momentum (C2, 25% weight). The resulting scorecard clearly segregates the currency universe into bullish dollar demand and bearish commodity exposure:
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
					<td>+22.65%</td>
					<td>+20.85%</td>
					<td>+1.80%</td>
					<td>+9.01</td>
					<td>+15.84</td>
					<td>N/A</td>
				</tr>
				<tr>
					<td>2</td>
					<td>JPY</td>
					<td>258,756</td>
					<td>142,439</td>
					<td>+28.99%</td>
					<td>+32.71%</td>
					<td>-3.71%</td>
					<td>-18.57</td>
					<td>+12.75</td>
					<td>Disagreement</td>
				</tr>
				<tr>
					<td>3</td>
					<td>GBP</td>
					<td>70,999</td>
					<td>103,303</td>
					<td>-18.53%</td>
					<td>-25.84%</td>
					<td>+7.31%</td>
					<td>+36.55</td>
					<td>-1.98</td>
					<td>Disagreement</td>
				</tr>
				<tr>
					<td>4</td>
					<td>CHF</td>
					<td>33,456</td>
					<td>41,737</td>
					<td>-11.01%</td>
					<td>-12.31%</td>
					<td>+1.29%</td>
					<td>+6.46</td>
					<td>-4.99</td>
					<td>Agreement</td>
				</tr>
				<tr>
					<td>5</td>
					<td>CAD</td>
					<td>111,591</td>
					<td>156,639</td>
					<td>-16.79%</td>
					<td>-13.14%</td>
					<td>-3.65%</td>
					<td>-18.26</td>
					<td>-14.64</td>
					<td>Agreement</td>
				</tr>
				<tr>
					<td>6</td>
					<td>EUR</td>
					<td>230,074</td>
					<td>372,784</td>
					<td>-23.67%</td>
					<td>-23.07%</td>
					<td>-0.61%</td>
					<td>-3.04</td>
					<td>-14.96</td>
					<td>Agreement</td>
				</tr>
				<tr>
					<td>7</td>
					<td>AUD</td>
					<td>81,148</td>
					<td>263,208</td>
					<td>-52.87%</td>
					<td>-43.53%</td>
					<td>-9.34%</td>
					<td>-46.72</td>
					<td>-43.40</td>
					<td>Disagreement</td>
				</tr>
				<tr style="background-color: #fee2e2; font-weight: bold;">
					<td>8</td>
					<td>NZD</td>
					<td>17,291</td>
					<td>80,536</td>
					<td>-64.65%</td>
					<td>-60.76%</td>
					<td>-3.89%</td>
					<td>-19.47</td>
					<td>-43.65</td>
					<td>Agreement</td>
				</tr>
			</tbody>
		</table>

		<h2>4. Weekly Positioning Dynamics</h2>
		<p>
			Compared to the prior snapshot of 10 November 2026, aggressive capital flight from commodity currencies dominated institutional flows. Speculative accounts dumped Australian Dollar longs (-17,299 contracts) while building shorts (+13,008), accelerating AUD NPI down to -52.87%. New Zealand Dollar positioning deteriorated further, shedding -590 longs and adding +7,289 shorts to reach 80,536 total short contracts, expanding net short exposure to -63,245 contracts (NPI -64.65%).
		</p>

		<h2>5. Traders in Financial Futures (TFF) Disaggregated Analysis</h2>
		<p>
			Disaggregated Traders in Financial Futures (TFF) metrics confirm directional harmony across key currency legs. In New Zealand dollar futures, Institutional Asset Managers (-47,524 net) and Leveraged Funds (-23,595 net) hold massive net-short allocations, agreeing with the Legacy report and signaling unified institutional distribution. In Japanese yen futures, tactical divergence persists: Asset Managers maintain large long allocations (+84,681), while Leveraged Funds hold modest net-short hedges (-23,790). This microstructural disagreement highlights potential squeeze vulnerability during broader market risk-off episodes.
		</p>

		<h2>6. Synthetic USD Calculation Methodology</h2>
		<p>
			The US Dollar does not possess an isolated single-currency futures contract on the CME comparable to other majors. To preserve model integrity, the US Dollar is evaluated via Synthetic USD Method 1A. Synthetic USD NPI is computed as the exact unweighted arithmetic inverse mean of the seven foreign currency NPI values: <code>-(1/7) * sum(NPI_i)</code>. For 17 November 2026, this calculation yields an NPI of +22.65% and a final score of +15.84. The equal-weighting methodology avoids bilateral weighting distortions from trade baskets, though users must note it represents an analytical proxy rather than an official exchange-reported metric.
		</p>

		<h2>7. Leading Pair Selection: 28-Pair Relative Valuation</h2>
		<p>
			Evaluating all 28 currency pairs reveals why NZDUSD was unequivocally selected as the Rank 1 candidate. The top 8 pairs by score separation are detailed below:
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
					<td>NZDUSD</td>
					<td>NZD (-43.65)</td>
					<td>USD (+15.84)</td>
					<td>59.49</td>
					<td>SELL</td>
					<td>Tier 1 (High Conviction)</td>
				</tr>
				<tr>
					<td>2</td>
					<td>AUDUSD</td>
					<td>AUD (-43.40)</td>
					<td>USD (+15.84)</td>
					<td>59.24</td>
					<td>SELL</td>
					<td>Tier 1 (High Conviction)</td>
				</tr>
				<tr>
					<td>3</td>
					<td>NZDJPY</td>
					<td>NZD (-43.65)</td>
					<td>JPY (+12.75)</td>
					<td>56.41</td>
					<td>SELL</td>
					<td>Tier 1 (High Conviction)</td>
				</tr>
				<tr>
					<td>4</td>
					<td>AUDJPY</td>
					<td>AUD (-43.40)</td>
					<td>JPY (+12.75)</td>
					<td>56.15</td>
					<td>SELL</td>
					<td>Tier 1 (High Conviction)</td>
				</tr>
				<tr>
					<td>5</td>
					<td>GBPNZD</td>
					<td>GBP (-1.98)</td>
					<td>NZD (-43.65)</td>
					<td>41.67</td>
					<td>BUY</td>
					<td>Tier 1 (High Conviction)</td>
				</tr>
				<tr>
					<td>6</td>
					<td>GBPAUD</td>
					<td>GBP (-1.98)</td>
					<td>AUD (-43.40)</td>
					<td>41.42</td>
					<td>BUY</td>
					<td>Tier 1 (High Conviction)</td>
				</tr>
				<tr>
					<td>7</td>
					<td>NZDCHF</td>
					<td>NZD (-43.65)</td>
					<td>CHF (-4.99)</td>
					<td>38.66</td>
					<td>SELL</td>
					<td>Tier 2 (Moderate Conviction)</td>
				</tr>
				<tr>
					<td>8</td>
					<td>AUDCHF</td>
					<td>AUD (-43.40)</td>
					<td>CHF (-4.99)</td>
					<td>38.41</td>
					<td>SELL</td>
					<td>Tier 2 (Moderate Conviction)</td>
				</tr>
			</tbody>
		</table>

		<h2>8. Technical Trade Plan &amp; Risk Sizing</h2>
		<p>
			The technical structure on NZDUSD remains distinctly bearish across daily and H4 horizons, trading beneath its 20-day moving average. Execution parameters are strictly governed by institutional risk management:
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
					<td>SELL NZDUSD</td>
					<td>Rank-1 pair by separation (59.49 points).</td>
				</tr>
				<tr>
					<td><strong>Reference Price</strong></td>
					<td>0.5470 (2026-11-20 22:00 UTC)</td>
					<td>Yahoo Finance daily OHLC (NZDUSD=X).</td>
				</tr>
				<tr>
					<td><strong>Execution Order</strong></td>
					<td>Limit Sell, unfilled (50.0 pips below zone)</td>
					<td>Executable only upon a relief pullback into the zone.</td>
				</tr>
				<tr>
					<td><strong>Entry Zone</strong></td>
					<td>0.5520 – 0.5540</td>
					<td>H4 double touch high 0.5534; broken daily support 0.5520.</td>
				</tr>
				<tr>
					<td><strong>Structural Stop Loss</strong></td>
					<td>0.5590 (70.0 pips from 0.5520 entry)</td>
					<td>Above H4 swing resistance cluster 0.5585.</td>
				</tr>
				<tr>
					<td><strong>Take Profit 1</strong></td>
					<td>0.5380 (140.0 pips, RR 2.00x)</td>
					<td>H4 support shelf; multi-touch structural target.</td>
				</tr>
				<tr>
					<td><strong>Take Profit 2</strong></td>
					<td>0.5300 (220.0 pips, RR 3.14x)</td>
					<td>Major psychological and historical demand boundary.</td>
				</tr>
				<tr>
					<td><strong>Position Sizing</strong></td>
					<td>0.14 standard lots ($98.00 risk)</td>
					<td>Strict 1.00% ceiling on $10,000 equity (pip value: $10.000).</td>
				</tr>
				<tr>
					<td><strong>Trade Management &amp; Carry</strong></td>
					<td>Close 50% at TP1, trail stop to BE+5 pips</td>
					<td>Swap carry disclosure: neutral to positive (~+0.20 pips/day).</td>
				</tr>
			</tbody>
		</table>

		<h2>9. Macroeconomic Catalysts &amp; Risk Management</h2>
		<p>
			Scheduled economic catalysts require automated risk governance. Mandatory 30-minute trading blackouts prohibit new orders before and after verified high-impact events:
		</p>
		<ul>
			<li><strong>23 Nov (19:45 PKT)</strong>: US S&P Global Flash Manufacturing PMI — Medium Impact.</li>
			<li><strong>24 Nov (20:00 PKT)</strong>: US CB Consumer Confidence Index — High Impact.</li>
			<li><strong>25 Nov (06:00 PKT)</strong>: RBNZ Monetary Policy Statement &amp; OCR — High Impact.</li>
			<li><strong>25 Nov (18:30 PKT)</strong>: US Preliminary GDP (Q3 Annualized) — High Impact.</li>
			<li><strong>25 Nov (20:00 PKT)</strong>: US Core PCE Price Index (MoM/YoY) — High Impact.</li>
			<li><strong>26 Nov (All Day)</strong>: US Thanksgiving Day Holiday (Markets Closed) — Low Impact.</li>
			<li><strong>Cross-Asset Veto</strong>: If US Dollar Index (DXY) daily closes below 104.50 or NZD 10-year yield breaks above 4.75%, USD-long bias is immediately invalidated.</li>
		</ul>

		<h2>10. Operational Expiry &amp; Conclusion</h2>
		<p>
			The weekly quantitative outlook remains resolutely bearish on NZDUSD, supported by a 59.49-point institutional separation and aligned monetary divergence favoring the US Dollar over the RBNZ. Strict execution discipline governs the trade: entry is strictly contingent upon a relief rally into the 0.5520–0.5540 zone. Under our weekend gap protocol, all untriggered limit orders must be purged at <strong>23:00 PKT Friday, 27 November</strong> (18:00 UTC), and any active positions closed at <strong>01:00 PKT Saturday, 28 November</strong> (20:00 UTC) to guard against unhedged weekend gap exposure.
		</p>

		<aside id="notice-board" style="background-color: #f8fafc; border-left: 4px solid #1e3a8a; padding: 16px 20px; margin: 25px 0; border-radius: 0 6px 6px 0;">
			<h2 style="margin-top: 0; color: #1e3a8a; font-size: 18px;">Performance Update &amp; Prior Trade Follow-Up</h2>
			<p style="margin-bottom: 10px;">
				<strong>Active Position Status (NZDJPY):</strong> In our previous weekly COT outlook, our quantitative model signaled a high-conviction <strong>SELL NZDJPY</strong> setup. That limit order executed precisely within our designated supply zone at <strong>88.80</strong>, governed by a structural stop loss on a daily close above <strong>89.50</strong>.
			</p>
			<p style="margin-bottom: 0;">
				The position is currently trading around <strong>87.52</strong> (+128 pips from entry). Traders should close this position now to fully lock in accumulated profits. In accordance with this week’s updated report, remain on the sidelines and wait for a fresh pullback into the structural supply zone (0.5520–0.5540 on NZDUSD) to initiate new sell opportunities as detailed in the trade plan.
			</p>
		</aside>

		<div style="text-align: center; margin: 35px 0 25px 0;">
			<a href="https://archive.org/download/nzdusd-cot-report-weekly-analysis-forecast-1121/report.pdf" style="background-color: #122e59; color: #ffffff; padding: 14px 28px; text-decoration: none; font-size: 16px; font-weight: bold; border-radius: 4px; display: inline-block;">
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
  "headline": "Weekly Forex COT Outlook — 21 November 2026: Institutional Positioning, Currency Strength & Trade Plan",
  "alternativeHeadline": "Quantitative Analysis of CFTC Commitments of Traders Data and Institutional Forex Strategy for Week of 21 November 2026",
  "image": "https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhrhQ9lBGhxySmJpSMoK5ZnRKTLM1VfcFLsGR6_NNpN2ElLsfDnddmqWTE2-lXvpKOjUQ_JqHCxqv9O9_vMtfC7JOwgBvV_XrhVu0-gl-rZigAJX4XdvluJ2PVO0B8rApe4oJ4KQeSLp0-pyr/s1600/post_title_image.jpg",
  "datePublished": "2026-11-21T09:47:00+05:00",
  "dateModified": "2026-11-21T09:47:00+05:00",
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
    "@id": "https://www.stockforexhub.com/2026/11/nzdusd-cot-report-weekly-analysis-forecast-1121.html"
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
