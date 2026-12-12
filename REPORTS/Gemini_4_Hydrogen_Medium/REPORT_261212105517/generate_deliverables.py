import datetime
import json
import os
import shutil
from PIL import Image, ImageDraw, ImageFont

RUN_DIR = r"c:\Users\muhiuddin\OneDrive - Punjab Group of Colleges\Projects\SFH\REPORTS\Gemini_4_Hydrogen_Medium\REPORT_261212105517"
DATA_DIR = os.path.join(RUN_DIR, "data")
CHARTS_DIR = os.path.join(RUN_DIR, "charts")
WEB_TEMPLATE_PATH = r"c:\Users\muhiuddin\OneDrive - Punjab Group of Colleges\Projects\SFH\WEB\SFH_POST_TEMPLATE\SFH_POST_TEMPLATE.html"

with open(os.path.join(DATA_DIR, "model_scores.json"), "r", encoding="utf-8") as f:
    model_scores = json.load(f)

with open(os.path.join(DATA_DIR, "trade_plan.json"), "r", encoding="utf-8") as f:
    trade_plan = json.load(f)

# -------------------------------------------------------------
# 0. CONVERT CHARTS TO JPG & WEBP (for Item 12 in 7. Info.txt)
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
# 1. GENERATE CSV: StockForexHub_Weekly_COT_Outlook_2026-12-12.csv
# -------------------------------------------------------------
csv_filename = "StockForexHub_Weekly_COT_Outlook_2026-12-12.csv"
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
# 2. GENERATE MARKDOWN: StockForexHub_Weekly_COT_Outlook_2026-12-12.md
# (Target: 750-900 words, strictly structured 10 sections)
# -------------------------------------------------------------
md_filename = "StockForexHub_Weekly_COT_Outlook_2026-12-12.md"
md_path = os.path.join(RUN_DIR, md_filename)

md_content = """# Weekly Forex COT Outlook — 12 December 2026

## Institutional Positioning, Currency Strength & the Weekly Trade Plan

### 1. Executive Answer
The proprietary eight-currency quantitative strength model identifies **BUY USDCAD** as the primary directional setup for the coming week. The US Dollar leads as the strongest currency (+29.67), while the Canadian Dollar ranks weakest (-62.77). Their pairing establishes an extraordinary score separation of **92.44 points**, the widest in the 28-pair matrix. Although the institutional trend is firmly bullish, the setup is **not actionable at market price**. Spot closed Friday at 1.4382, roughly 52.0 pips above our entry boundary. Execution requires a patient limit order at 1.4330 to secure institutional reward-to-risk geometry.

### 2. COT Data Snapshot
This report analyzes Commodity Futures Trading Commission (CFTC) Commitments of Traders data as of Tuesday, 8 December 2026. The official report was released Friday, 11 December 2026, at 15:30 EST under the regular CFTC schedule, and retrieved Saturday, 12 December 2026, at 10:55 PKT (05:55 UTC). Dataset covers Non-Commercial speculative positioning in Futures-Only Legacy format across exchange-traded contracts at CME. Positions are standardized via the Non-Commercial Positioning Index (NPI): `(Long - Short) / (Long + Short) * 100`.

### 3. Currency-Strength Results
The normalized scorecard evaluates the eight currencies by baseline positioning (NPI, 60% weight) and weekly momentum (C2, 25% weight):
1. **USD (+29.67)**: Synthetic Method 1A proxy | NPI: +33.33%
2. **GBP (+16.27)**: Net -10,735 contracts | NPI: -5.70%
3. **JPY (-5.66)**: Net +40,557 contracts | NPI: +13.46%
4. **EUR (-8.69)**: Net -82,516 contracts | NPI: -15.98%
5. **AUD (-14.76)**: Net -95,822 contracts | NPI: -46.93%
6. **NZD (-30.32)**: Net -52,069 contracts | NPI: -58.36%
7. **CHF (-59.13)**: Net -20,487 contracts | NPI: -56.88%
8. **CAD (-62.77)**: Net -105,031 contracts | NPI: -62.95%

Separation between strongest (USD) and weakest (CAD) stands at 92.44 points.

### 4. Weekly Positioning Change
Compared to the 1 December report, institutional capital aggressively liquidated Canadian Dollar and Swiss Franc longs while rotating into US Dollar liquidity. Speculative accounts slashed Canadian Dollar gross longs by -39,683 contracts to 30,914 against 135,945 shorts, plunging CAD NPI to -62.95% (-31.39% delta). Swiss Franc longs dropped -17,407 contracts to 7,764 (NPI -56.88%). Conversely, British Pound longs surged +22,912 contracts, while Japanese Yen longs contracted -59,641 contracts.

### 5. TFF Comparison
Traders in Financial Futures (TFF) metrics confirm institutional distribution on the Canadian Dollar leg. Leveraged Funds hold 35,925 longs against 93,394 shorts (TFF NPI -44.44%), aligning cleanly with Legacy Non-Commercial positioning (-62.95%). Conversely, in British Pound (+6.30% TFF NPI) and Australian Dollar (+8.96% TFF NPI), Leveraged Funds maintain modest net-long exposure against net-short Legacy totals, indicating short-covering sensitivity.

### 6. USD Methodology
The US Dollar lacks an isolated single-currency CME contract. The model calculates Synthetic USD via Method 1A as the unweighted arithmetic inverse mean of the seven foreign currency NPI values: `-(1/7) * sum(NPI_i)`. For 8 December, this yields an NPI of +33.33% and score of +29.67, eliminating bilateral trade weighting distortions from currency baskets.

### 7. Why This Pair Leads
USDCAD was selected because its 92.44-point score divergence exceeds every other pair in the 28-cross matrix. The nearest competitor—USDCHF at 88.80 points—offers parallel US Dollar strength against Franc liquidation, while GBPCAD (79.04) and GBPCHF (75.40) sit lower in Tier 1. Congested crosses like EURJPY (3.03) lack directional edge. Pairing USD (+29.67) against CAD (-62.77) isolates the cleanest macroeconomic divergence.

### 8. Technical Trade Plan
The daily chart shows a strong bullish breakout above early-December consolidation, closing Friday at 1.4382. Rather than chasing price at highs, a defensive limit order is placed at broken H4 resistance:
- **Order Type**: Buy Limit
- **Entry Zone**: 1.4300 – 1.4330 (9 Dec daily high 1.4306 and 11 Dec H4 pullback low 1.4326)
- **Worst-Case Entry Boundary**: 1.4330
- **Stop Loss**: 1.4250 (structural invalidation; 80.0 pips below entry)
- **Take Profit 1**: 1.4490 (160.0 pips; RR = 2.00x)
- **Take Profit 2**: 1.4650 (320.0 pips; RR = 4.00x)
- **Position Sizing**: On a $10,000 account risking 1.00% ($100.00 ceiling) with pip value at $6.953 (USDCAD 1.4382), volume is truncated to **0.17 lots** ($94.56 planned risk).
- **Carry & Trailing**: Positive swap carry is ~+0.35 pips/day. At TP1, close 50% and trail stop to Break-Even +5 pips (1.4335).

### 9. Economic Catalysts and Risks
Execution parameters respect scheduled macroeconomic releases. Mandatory 30-minute trading blackouts prohibit new orders around high-impact events:
- **15 Dec (18:30 PKT)**: Canada Consumer Price Index (CPI YoY) & US Retail Sales (MoM).
- **17 Dec (00:00 PKT)**: US FOMC Interest Rate Decision & Statement.
- **17 Dec (18:30 PKT)**: US Initial Jobless Claims.
- **18 Dec (18:30 PKT)**: Canada Retail Sales (MoM).
- **Macro Cross-Asset Veto**: A WTI crude oil rally above $75.00/bbl or DXY daily close below 105.00 invalidates USD-long bias.

### 10. Weekly Conclusion
The quantitative outlook remains bullish on USDCAD, supported by a 92.44-point institutional separation and heavy Canadian Dollar long liquidation. Strict discipline governs execution: entry is contingent on a pullback into 1.4300–1.4330. All untriggered limit orders cancel at **23:00 PKT Friday, 18 December** (18:00 UTC), and active positions close at **01:00 PKT Saturday, 19 December** (20:00 UTC) to avoid unhedged weekend gap risk.
"""

with open(md_path, "w", encoding="utf-8") as f:
    f.write(md_content.strip() + "\n")

word_count = len(md_content.split())
print(f"Generated {md_filename} with {word_count} words (Target: 750-900).")

# -------------------------------------------------------------
# 3. GENERATE INFORMATION.TXT (File 7 Updated Deliverable)
# -------------------------------------------------------------
info_path = os.path.join(RUN_DIR, "Information.txt")
short_desc = "Weekly Forex COT report: USDCAD Buy Limit (1.4300-1.4330) based on institutional divergence, 92.44 score separation, and strict 1% risk controls."

archive_heading = "Title Image - USDCAD COT Report | Weekly Analysis & Forecast | 12 Dec 2026"
image_url = "https://archive.org/download/usdcad-sfh-cot-1212/post-title-image.jpg"
post_url = "https://www.stockforexhub.com/2026/12/usdcad-cot-report-weekly-analysis-forecast-1212.html"
gh_base = "https://raw.githubusercontent.com/tijarat/sfh/main/REPORTS/Gemini_4_Hydrogen_Medium/REPORT_261212105517/charts"

gh_images = []
for ext in ("png", "jpg", "webp"):
    for cname in chart_names:
        gh_images.append(f"\t{gh_base}/{cname}.{ext}")
gh_images_block = "\n".join(gh_images)

info_content = f"""1. Slug: usdcad-cot-report-weekly-analysis-forecast-1212.html
2. Short Description: {short_desc}
3. Suggested Labels: Forex, COT Report, USDCAD, US Dollar, Canadian Dollar, CFTC, Currency Strength, Technical Analysis, Trading Strategy, Risk Management
4. Blog Title: USDCAD COT Report | Weekly Analysis & Forecast | 12 Dec 2026
5. Archive.org Description:
<img src="{image_url}" alt="{archive_heading}" title="{archive_heading}" style="max-width:100%; height:auto;" />
<p>This institutional research report delivers the comprehensive quantitative Commitments of Traders (COT) analysis for the trading week of 12 December 2026, analyzing CME non-commercial futures positioning as of 8 December 2026 (released Friday, 11 December 2026, 15:30 EST). The proprietary eight-currency strength model identifies an extraordinary institutional divergence favoring the US Dollar (+29.67) against the Canadian Dollar (-62.77), establishing BUY USDCAD as the Rank-1 primary trade candidate with an absolute score separation of 92.44 points. The publication provides full mathematical derivations, a complete 28-pair relative valuation matrix, and an institutional execution strategy calibrated to strict 1.00% capital preservation standards.</p>
<p>Technical confluence across daily and H4 charts establishes a conditional Buy Limit order within the 1.4300–1.4330 structural demand pullback zone, featuring an 80.0-pip stop loss at 1.4250 and dual profit targets at 1.4490 (TP1, 2.00x RR) and 1.4650 (TP2, 4.00x RR). Position sizing is conservatively truncated to 0.17 standard lots on a $10,000 baseline account, incorporating explicit positive carry disclosures (+0.35 pips/day), cross-asset macro veto triggers, and operational weekend-gap execution protocols ahead of the December FOMC decision and Canada CPI. Read the full interactive article, tables, and economic calendar context at <a href="{post_url}">StockForexHub Weekly COT Outlook</a>.</p>
6. Image Slug: usdcad-sfh-cot-1212\\post-title-image.jpg
7. Archive.org Heading: {archive_heading}
8. Image Creator: StockForexHub.Com Archive
9. Report Creator: StockForexHub.Com
10. Archive PDF URL: https://archive.org/download/usdcad-cot-report-weekly-analysis-forecast-1212/report.pdf
11. Archive URL: https://archive.org/details/usdcad-cot-report-weekly-analysis-forecast-1212
12. Images:
{gh_images_block}
"""

with open(info_path, "w", encoding="utf-8") as f:
    f.write(info_content.strip() + "\n")
print(f"Generated Information.txt with short desc length {len(short_desc)}.")

# -------------------------------------------------------------
# 4. GENERATE POST TITLE IMAGE: post-title-image.jpg & .png (1200x675)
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
draw.text((100, 390), "Score Separation: 92.44 Points", fill="#ffffff", font=font_detail)
draw.text((100, 425), "Order Type: Limit Buy (Zone: 1.4300 - 1.4330)", fill="#94a3b8", font=font_detail)
draw.text((100, 460), "Stop: 1.4250 (80 pips) | TP1: 1.4490 (RR 2.0x)", fill="#38bdf8", font=font_detail)

draw.rectangle([620, 270, 1120, 500], fill="#111c30", outline="#2563eb", width=2)
draw.rectangle([620, 270, 1120, 315], fill="#2563eb")
draw.text((635, 278), "INSTITUTIONAL POLARITY SCORECARD", fill="#ffffff", font=font_detail)
draw.text((640, 335), "Strongest: USD (+29.67)", fill="#22c55e", font=font_badge)
draw.text((640, 390), "Weakest: CAD (-62.77)", fill="#f87171", font=font_badge)
draw.text((640, 440), "Second Strongest: GBP (+16.27) | CHF: -59.13", fill="#94a3b8", font=font_detail)
draw.text((640, 470), "CFTC As-Of: 8 Dec 2026 | Released: 11 Dec 2026", fill="#64748b", font=font_detail)

draw.rectangle([60, 545, 1140, 625], fill="#0f172a")
draw.text((80, 570), "Report Cycle: 12 December 2026  |  Model: Gemini_4_Hydrogen_Medium", fill="#94a3b8", font=font_footer)
draw.text((80, 595), "Methodology: CFTC Legacy & TFF Futures  |  Worst-Case Boundary Risk Governance (1.00% Limit)", fill="#64748b", font=font_footer)

img.save(os.path.join(RUN_DIR, "post-title-image.png"), "PNG")
img.save(os.path.join(RUN_DIR, "post-title-image.jpg"), "JPEG", quality=95)
print("Generated post-title-image.png and post-title-image.jpg (1200x675).")

# -------------------------------------------------------------
# 5. GENERATE HTML ARTICLE: StockForexHub_Weekly_COT_Outlook_2026-12-12.html
# AND COPY TO WEB/SFH_POST_TEMPLATE/SFH_POST_TEMPLATE.html
# -------------------------------------------------------------
html_filename = "StockForexHub_Weekly_COT_Outlook_2026-12-12.html"
html_path = os.path.join(RUN_DIR, html_filename)

html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Weekly Forex COT Outlook — 12 December 2026: Institutional Positioning, Currency Strength & Trade Plan</title>
<!-- Metadata for Blogger / CMS -->
<!-- Slug: usdcad-cot-report-weekly-analysis-forecast-1212.html -->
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
			<a href="{image_url}" imageanchor="1">
				<img alt="Weekly Forex COT Outlook — 12 December 2026 | StockForexHub" border="0" src="{image_url}" title="Weekly Forex COT Outlook — 12 December 2026" style="max-width: 100%; height: auto; border-radius: 6px; box-shadow: 0 4px 12px rgba(0,0,0,0.15);" />
			</a>
		</div>

		<h1>Weekly Forex COT Outlook — 12 December 2026</h1>
		<h3>Institutional Positioning, Currency Strength &amp; the Weekly Trade Plan</h3>

		<h2>1. Executive Summary</h2>
		<p>
			The proprietary eight-currency quantitative strength model identifies <strong>BUY USDCAD</strong> as the primary directional setup for the coming trading week. The US Dollar emerges as the strongest major currency on the institutional scorecard (+29.67), while the Canadian Dollar registers as the weakest (-62.77). Their pairing produces an absolute score separation of <strong>92.44 points</strong>, the widest across the entire 28-pair currency universe. Although institutional bias is heavily tilted upward, the trade is <strong>not actionable at current market prices</strong>. Spot closed Friday at 1.4382, sitting 52.0 pips above our structural demand boundary. Execution requires a patient limit order at 1.4330 to secure institutional reward-to-risk geometry.
		</p>

		<h2>2. COT Data Snapshot</h2>
		<p>
			This report analyzes data from the Commodity Futures Trading Commission (CFTC) Commitments of Traders (COT) report as of Tuesday, 8 December 2026. The official report was released on Friday, 11 December 2026, at 15:30 EST under the regular CFTC publication schedule, and retrieved on Saturday, 12 December 2026, at 10:55 PKT (05:55 UTC). The primary dataset comprises Non-Commercial speculative positions in the Futures-Only Legacy format across exchange-traded contracts at CME. Positions are standardized via the Non-Commercial Positioning Index (NPI), which calculates net positioning as a percentage of total open non-commercial interest: <code>(Long - Short) / (Long + Short) * 100</code>.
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
					<td>+33.33%</td>
					<td>+25.59%</td>
					<td>+7.74%</td>
					<td>+38.70</td>
					<td>+29.67</td>
					<td>N/A</td>
				</tr>
				<tr>
					<td>2</td>
					<td>GBP</td>
					<td>88,842</td>
					<td>99,577</td>
					<td>-5.70%</td>
					<td>-21.45%</td>
					<td>+15.75%</td>
					<td>+78.75</td>
					<td>+16.27</td>
					<td>Disagreement</td>
				</tr>
				<tr>
					<td>3</td>
					<td>JPY</td>
					<td>170,962</td>
					<td>130,405</td>
					<td>+13.46%</td>
					<td>+24.45%</td>
					<td>-10.99%</td>
					<td>-54.95</td>
					<td>-5.66</td>
					<td>Disagreement</td>
				</tr>
				<tr>
					<td>4</td>
					<td>EUR</td>
					<td>216,989</td>
					<td>299,505</td>
					<td>-15.98%</td>
					<td>-16.70%</td>
					<td>+0.72%</td>
					<td>+3.60</td>
					<td>-8.69</td>
					<td>Agreement</td>
				</tr>
				<tr>
					<td>5</td>
					<td>AUD</td>
					<td>54,173</td>
					<td>149,995</td>
					<td>-46.93%</td>
					<td>-57.65%</td>
					<td>+10.72%</td>
					<td>+53.60</td>
					<td>-14.76</td>
					<td>Disagreement</td>
				</tr>
				<tr>
					<td>6</td>
					<td>NZD</td>
					<td>18,575</td>
					<td>70,644</td>
					<td>-58.36%</td>
					<td>-62.12%</td>
					<td>+3.76%</td>
					<td>+18.80</td>
					<td>-30.32</td>
					<td>Agreement</td>
				</tr>
				<tr>
					<td>7</td>
					<td>CHF</td>
					<td>7,764</td>
					<td>28,251</td>
					<td>-56.88%</td>
					<td>-14.08%</td>
					<td>-42.80%</td>
					<td>-100.00</td>
					<td>-59.13</td>
					<td>Agreement</td>
				</tr>
				<tr style="background-color: #fee2e2; font-weight: bold;">
					<td>8</td>
					<td>CAD</td>
					<td>30,914</td>
					<td>135,945</td>
					<td>-62.95%</td>
					<td>-31.56%</td>
					<td>-31.39%</td>
					<td>-100.00</td>
					<td>-62.77</td>
					<td>Agreement</td>
				</tr>
			</tbody>
		</table>

		<h2>4. Weekly Positioning Dynamics</h2>
		<p>
			Compared to the prior snapshot of 1 December 2026, institutional capital aggressively liquidated Canadian Dollar and Swiss Franc longs while rotating into US Dollar liquidity. Speculative accounts slashed Canadian Dollar gross longs by -39,683 contracts to 30,914 against 135,945 shorts, plunging CAD NPI to -62.95% (-31.39% delta). Swiss Franc longs dropped -17,407 contracts to 7,764 (NPI -56.88%). Conversely, British Pound longs surged +22,912 contracts, while Japanese Yen longs contracted -59,641 contracts.
		</p>

		<h2>5. Traders in Financial Futures (TFF) Disaggregated Analysis</h2>
		<p>
			Disaggregated Traders in Financial Futures (TFF) metrics confirm institutional distribution on the Canadian Dollar leg. Leveraged Funds hold 35,925 longs against 93,394 shorts (TFF NPI -44.44%), aligning cleanly with Legacy Non-Commercial positioning (-62.95%). Conversely, in British Pound (+6.30% TFF NPI) and Australian Dollar (+8.96% TFF NPI), Leveraged Funds maintain modest net-long exposure against net-short Legacy totals, indicating short-term short-covering sensitivity.
		</p>

		<h2>6. Synthetic USD Calculation Methodology</h2>
		<p>
			The US Dollar does not possess an isolated single-currency futures contract on the CME comparable to other majors. To preserve model integrity, the US Dollar is evaluated via Synthetic USD Method 1A. Synthetic USD NPI is computed as the exact unweighted arithmetic inverse mean of the seven foreign currency NPI values: <code>-(1/7) * sum(NPI_i)</code>. For 8 December 2026, this calculation yields an NPI of +33.33% and a final score of +29.67. The equal-weighting methodology avoids bilateral weighting distortions from trade baskets, though users must note it represents an analytical proxy rather than an official exchange-reported metric.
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
					<td>USD (+29.67)</td>
					<td>CAD (-62.77)</td>
					<td>92.44</td>
					<td>BUY</td>
					<td>Tier 1 (High Conviction)</td>
				</tr>
				<tr>
					<td>2</td>
					<td>USDCHF</td>
					<td>USD (+29.67)</td>
					<td>CHF (-59.13)</td>
					<td>88.80</td>
					<td>BUY</td>
					<td>Tier 1 (High Conviction)</td>
				</tr>
				<tr>
					<td>3</td>
					<td>GBPCAD</td>
					<td>GBP (+16.27)</td>
					<td>CAD (-62.77)</td>
					<td>79.04</td>
					<td>BUY</td>
					<td>Tier 1 (High Conviction)</td>
				</tr>
				<tr>
					<td>4</td>
					<td>GBPCHF</td>
					<td>GBP (+16.27)</td>
					<td>CHF (-59.13)</td>
					<td>75.40</td>
					<td>BUY</td>
					<td>Tier 1 (High Conviction)</td>
				</tr>
				<tr>
					<td>5</td>
					<td>NZDUSD</td>
					<td>NZD (-30.32)</td>
					<td>USD (+29.67)</td>
					<td>59.99</td>
					<td>SELL</td>
					<td>Tier 1 (High Conviction)</td>
				</tr>
				<tr>
					<td>6</td>
					<td>CADJPY</td>
					<td>CAD (-62.77)</td>
					<td>JPY (-5.66)</td>
					<td>57.11</td>
					<td>SELL</td>
					<td>Tier 1 (High Conviction)</td>
				</tr>
				<tr>
					<td>7</td>
					<td>EURCAD</td>
					<td>EUR (-8.69)</td>
					<td>CAD (-62.77)</td>
					<td>54.08</td>
					<td>BUY</td>
					<td>Tier 1 (High Conviction)</td>
				</tr>
				<tr>
					<td>8</td>
					<td>CHFJPY</td>
					<td>CHF (-59.13)</td>
					<td>JPY (-5.66)</td>
					<td>53.47</td>
					<td>SELL</td>
					<td>Tier 1 (High Conviction)</td>
				</tr>
			</tbody>
		</table>

		<h2>8. Technical Trade Plan &amp; Risk Sizing</h2>
		<p>
			The technical structure on USDCAD remains distinctly bullish across daily and H4 horizons following its breakout above early-December consolidation. Execution parameters are strictly governed by institutional risk management:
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
					<td>Rank-1 pair by separation (92.44 points).</td>
				</tr>
				<tr>
					<td><strong>Reference Price</strong></td>
					<td>1.4382 (2026-12-11 22:00 UTC)</td>
					<td>Yahoo Finance daily OHLC (CAD=X).</td>
				</tr>
				<tr>
					<td><strong>Execution Order</strong></td>
					<td>Limit Buy, unfilled (52.0 pips below spot)</td>
					<td>Executable only upon a pullback into the zone.</td>
				</tr>
				<tr>
					<td><strong>Entry Zone</strong></td>
					<td>1.4300 – 1.4330</td>
					<td>9 Dec daily high 1.4306; 11 Dec H4 pullback low 1.4326.</td>
				</tr>
				<tr>
					<td><strong>Structural Stop Loss</strong></td>
					<td>1.4250 (80.0 pips from 1.4330 entry)</td>
					<td>Below 8–9 Dec H4 support shelf 1.4241.</td>
				</tr>
				<tr>
					<td><strong>Take Profit 1</strong></td>
					<td>1.4490 (160.0 pips, RR 2.00x)</td>
					<td>Verified H4/daily resistance shelf (3 touches).</td>
				</tr>
				<tr>
					<td><strong>Take Profit 2</strong></td>
					<td>1.4650 (320.0 pips, RR 4.00x)</td>
					<td>Major structural extension toward Feb 2025 highs.</td>
				</tr>
				<tr>
					<td><strong>Position Sizing</strong></td>
					<td>0.17 standard lots ($94.56 risk)</td>
					<td>Strict 1.00% ceiling on $10,000 equity (pip value: $6.953).</td>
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
			Scheduled economic catalysts require automated risk governance. Mandatory 30-minute trading blackouts prohibit new orders before and after verified high-impact events:
		</p>
		<ul>
			<li><strong>15 Dec (18:30 PKT)</strong>: Canada Consumer Price Index (CPI YoY) — High Impact.</li>
			<li><strong>15 Dec (18:30 PKT)</strong>: US Retail Sales (MoM) — High Impact.</li>
			<li><strong>17 Dec (00:00 PKT)</strong>: US FOMC Interest Rate Decision &amp; Statement — High Impact.</li>
			<li><strong>17 Dec (18:30 PKT)</strong>: US Initial Jobless Claims — Medium Impact.</li>
			<li><strong>18 Dec (18:30 PKT)</strong>: Canada Retail Sales (MoM) — Medium Impact.</li>
			<li><strong>Cross-Asset Veto</strong>: If WTI crude oil rallies above $75.00/bbl or DXY daily closes below 105.00, USD-long bias is immediately invalidated.</li>
		</ul>

		<h2>10. Operational Expiry &amp; Conclusion</h2>
		<p>
			The weekly quantitative outlook remains resolutely bullish on USDCAD, supported by a 92.44-point institutional separation and heavy Canadian Dollar long liquidation. Strict execution discipline governs the trade: entry is strictly contingent upon a pullback into the 1.4300–1.4330 zone. Under our weekend gap protocol, all untriggered limit orders must be purged at <strong>23:00 PKT Friday, 18 December</strong> (18:00 UTC), and any active positions closed at <strong>01:00 PKT Saturday, 19 December</strong> (20:00 UTC) to guard against unhedged weekend gap exposure.
		</p>

		<div style="text-align: center; margin: 35px 0 25px 0;">
			<a href="https://archive.org/download/usdcad-cot-report-weekly-analysis-forecast-1212/report.pdf" style="background-color: #122e59; color: #ffffff; padding: 14px 28px; text-decoration: none; font-size: 16px; font-weight: bold; border-radius: 4px; display: inline-block;">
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
  "headline": "Weekly Forex COT Outlook — 12 December 2026: Institutional Positioning, Currency Strength & Trade Plan",
  "alternativeHeadline": "Quantitative Analysis of CFTC Commitments of Traders Data and Institutional Forex Strategy for Week of 12 December 2026",
  "image": "{image_url}",
  "datePublished": "2026-12-12T10:55:00+05:00",
  "dateModified": "2026-12-12T10:55:00+05:00",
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
