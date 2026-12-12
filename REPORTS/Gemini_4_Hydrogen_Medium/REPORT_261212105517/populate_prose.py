import json
import os

RUN_DIR = r"c:\Users\muhiuddin\OneDrive - Punjab Group of Colleges\Projects\SFH\REPORTS\Gemini_4_Hydrogen_Medium\REPORT_261212105517"
TOKENS_PATH = os.path.join(RUN_DIR, "tokens.json")

with open(TOKENS_PATH, "r", encoding="utf-8") as fh:
    tokens = json.load(fh)

# Page 2: Section 1
s1 = (
    "<p>The proprietary quantitative currency strength model selects <b>BUY USDCAD</b> as the primary institutional opportunity for the week ahead. The pair establishes the widest directional divergence across the 28-pair universe, registering an extraordinary score separation of <b>92.44 points</b>. Synthetic US Dollar strength surged to the top rank (+29.67) on broad foreign-currency liquidation, while the Canadian Dollar collapsed to the weakest rank (-62.77) following a massive -39,683-contract flush in Non-Commercial longs.</p>"
    "<p>Despite this powerful institutional polarity, <b>the setup is not actionable at current market prices</b>. Spot closed Friday at 1.4382 (Yahoo Finance, 11 Dec 22:00 UTC), sitting 52.0 pips above our structural demand boundary. Execution requires a patient Buy Limit order within the 1.4300–1.4330 pullback zone, with invalidation below 1.4250 and targets at 1.4490 (TP1) and 1.4650 (TP2).</p>"
)

# Page 2: Section 2
s2 = (
    "<p>Data: CFTC Commitments of Traders, Futures Only, Legacy format, Non-Commercial positions as of Tuesday, 8 December 2026. Official release: Friday, 11 December 2026, 15:30 EST (regular CFTC schedule). Retrieved: Saturday, 12 December 2026, 10:55 PKT (05:55 UTC). Coverage: CME currency contracts. Normalization: Non-Commercial Positioning Index (NPI) = <code>(Long − Short) / (Long + Short) × 100</code>. Scores combine baseline positioning (60%), weekly delta momentum (25%), and historical percentiles (15%). US Dollar evaluated via Synthetic USD Method 1A.</p>"
)

# Page 3: Section 3
s3 = (
    "<p>Institutional positioning across CME currency futures reflects aggressive liquidation in Canadian Dollar and Swiss Franc contracts alongside broad US Dollar accumulation. Speculative accounts slashed Canadian Dollar gross longs by -39,683 contracts to just 30,914 against 135,945 shorts, driving CAD NPI down to -62.95% (-31.39% delta). Similarly, Swiss Franc longs fell by -17,407 contracts to 7,764 (NPI -56.88%).</p>"
    "<p>Conversely, the British Pound (+16.27) surged on +22,912 fresh long contracts, while the Japanese Yen (-5.66) saw -59,641 longs liquidated. Synthetic USD climbed to +29.67 (NPI +33.33%), underscoring decisive institutional demand for US Dollar liquidity ahead of the December FOMC meeting.</p>"
)

# Page 3: Section 4
s4 = (
    "<p>Traders in Financial Futures (TFF) disaggregated data confirms institutional alignment on the short Canadian Dollar leg while highlighting tactical divergences elsewhere. In Canadian Dollar futures, Leveraged Funds hold 35,925 longs against 93,394 shorts (TFF NPI -44.44%), matching Legacy Non-Commercial distribution (-62.95%). In British Pound (+6.30% TFF NPI) and Australian Dollar (+8.96% TFF NPI), Leveraged Funds hold modest net-long exposure against net-short Legacy positioning, signaling short-term short-covering sensitivity.</p>"
)

# Page 4: Section 5
s5 = (
    "<p>The complete 28-pair relative valuation matrix evaluates every cross within the eight-currency universe. Score separation represents the absolute divergence between base and quote currencies, establishing objective directional bias without chart subjectivity. Tiers reflect conviction thresholds: Tier 1 (separation ≥ 40.0), Tier 2 (25.0–39.9), Tier 3 (15.0–24.9), and Tier 4 (< 15.0, neutral chop).</p>"
    "<ul>"
    "<li><b>Primary Selection:</b> USDCAD leads all 28 crosses at 92.44 separation, pairing the strongest currency against the weakest.</li>"
    "<li><b>Close Alternative:</b> USDCHF ranks second with 88.80 separation, offering parallel US Dollar strength against Franc liquidation.</li>"
    "<li><b>Pound Crosses:</b> GBPCAD (79.04) and GBPCHF (75.40) occupy Tier 1, reflecting acute CAD and CHF weakness.</li>"
    "<li><b>Impact on Next Week:</b> USDCAD delivers peak directional clarity; avoid congested crosses like EURJPY (3.03).</li>"
    "</ul>"
)

# Page 5: Section 6
s6 = (
    "<p>USDCAD broke sharply higher out of its early-December consolidation, closing Friday at 1.4382 (Yahoo Finance, 11 Dec 22:00 UTC), 52.0 pips above the 1.4300–1.4330 demand zone. Immediate market buys are prohibited. The plan deploys a conditional Buy Limit awaiting a structural pullback.</p>"
    "<ul>"
    "<li><b>Entry Zone:</b> 1.4300–1.4330, aligned with the 9 Dec daily high (1.4306) and 11 Dec H4 pullback low (1.4326).</li>"
    "<li><b>Structural Invalidation:</b> 1.4250 (80.0 pips below entry), clearing the 8–9 Dec H4 support shelf (1.4241).</li>"
    "<li><b>Profit Targets:</b> TP1 at 1.4490 (160.0 pips, 2.00x RR); TP2 at 1.4650 (320.0 pips, 4.00x RR).</li>"
    "<li><b>Carry &amp; Trailing:</b> Positive swap carry (~+0.35 pips/day); at TP1 close 50% and trail stop to BE + 5 pips.</li>"
    "</ul>"
)

# Page 5: Section 7
s7 = (
    "<ul>"
    "<li>Illustrative account: USD 10,000; maximum planned risk: 1.00% (USD 100.00 ceiling).</li>"
    "<li>Worst-case boundary entry: 1.4330; structural stop: 1.4250; stop distance = <b>80.0 pips</b>.</li>"
    "<li>Pip value (1 standard lot, USDCAD 1.4382): 10.00 CAD / 1.4382 = <b>USD 6.953</b>.</li>"
    "<li>Position sizing: USD 100.00 / (80.0 × USD 6.953) = 0.1798 lots → truncated to <b>0.17 lots</b>.</li>"
    "<li>Planned capital risk: 0.17 × 80.0 × USD 6.953 = <b>USD 94.56</b> (0.95% of equity, within 1% budget).</li>"
    "<li>Caveat: Strictly calibrated to boundary condition; cross-asset veto triggers if WTI crude rallies above $75.00.</li>"
    "</ul>"
)

# Page 6: Section 8
s8 = (
    "<p>High-impact economic releases trigger sharp spread expansion and slippage. A mandatory 30-minute trading blackout applies before and after verified events. Orders must remain automated with hard stops across key catalysts: Canada CPI (15 Dec), US Retail Sales (15 Dec), US FOMC Rate Decision (16 Dec), US Initial Jobless Claims (17 Dec), and Canada Retail Sales (18 Dec).</p>"
)

# Page 6: Section 9
s9 = (
    "<ul>"
    "<li><b>Benchmark Market Close:</b> Friday 5:00 p.m. New York Time (EST, UTC−5), corresponding to 22:00 UTC / 03:00 PKT Saturday.</li>"
    "<li><b>Pending Order Cancellation:</b> Purge all untriggered limit orders at <b>23:00 PKT Friday, 18 December</b> (18:00 UTC), four hours prior to close.</li>"
    "<li><b>Position Liquidation:</b> Close open trades at <b>01:00 PKT Saturday, 19 December</b> (20:00 UTC), eliminating unhedged weekend gap risk.</li>"
    "</ul>"
)

# Page 6: Section 10
s10 = (
    "<p>This report is prepared for analytical, quantitative, and educational purposes only and does not constitute individual investment advice. Foreign exchange trading carries substantial risk of capital loss. Past positioning divergence and quantitative model scores do not guarantee future market outcomes. StockForexHub Research Desk operates under strict quantitative risk governance.</p>"
)

tokens["prose"]["s1"] = s1
tokens["prose"]["s2"] = s2
tokens["prose"]["s3"] = s3
tokens["prose"]["s4"] = s4
tokens["prose"]["s5"] = s5
tokens["prose"]["s6"] = s6
tokens["prose"]["s7"] = s7
tokens["prose"]["s8"] = s8
tokens["prose"]["s9"] = s9
tokens["prose"]["s10"] = s10

with open(TOKENS_PATH, "w", encoding="utf-8") as fh:
    json.dump(tokens, fh, indent=2, ensure_ascii=False)

print("tokens.json prose successfully populated.")
