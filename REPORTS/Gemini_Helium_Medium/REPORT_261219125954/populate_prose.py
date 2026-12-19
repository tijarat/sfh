import json
import os

RUN_DIR = r"c:\Users\muhiuddin\OneDrive - Punjab Group of Colleges\Projects\SFH\REPORTS\Gemini_Helium_Medium\REPORT_261219125954"
TOKENS_PATH = os.path.join(RUN_DIR, "tokens.json")

with open(TOKENS_PATH, "r", encoding="utf-8") as fh:
    tokens = json.load(fh)

# Page 2: Section 1
s1 = (
    "<p>The proprietary quantitative currency strength model selects <b>BUY USDCAD</b> as the primary institutional opportunity for the Christmas-shortened week ahead. The pair establishes the widest directional divergence across the 28-pair universe, registering an absolute score separation of <b>53.56 points</b>. Synthetic US Dollar strength remains at rank 1 (+17.18), while the Canadian Dollar holds the weakest rank (-36.38) on persistent Non-Commercial short pressure (163,242 shorts vs. 37,153 longs).</p>"
    "<p>Despite this clear institutional polarity, <b>the setup is not actionable at current market prices</b>. Spot closed Friday at 1.4423 (Yahoo Finance, 18 Dec 22:00 UTC), sitting 23.0 pips above our structural demand zone. Execution requires a disciplined Buy Limit order within 1.4370–1.4400, with invalidation below 1.4320 and targets at 1.4560 (TP1) and 1.4720 (TP2).</p>"
)

# Page 2: Section 2
s2 = (
    "<p>Data: CFTC Commitments of Traders, Futures Only, Legacy format, Non-Commercial positions as of Wednesday, 16 December 2026 (2-day lag). Official release: Friday, 18 December 2026, 15:30 EST (regular CFTC schedule). Retrieved: Saturday, 19 December 2026, 13:00 PKT (08:00 UTC). Coverage: CME currency contracts. Normalization: Non-Commercial Positioning Index (NPI) = <code>(Long − Short) / (Long + Short) × 100</code>. Scores combine baseline positioning (60%), delta momentum (25%), and historical percentiles (15%). US Dollar evaluated via Synthetic USD Method 1A.</p>"
)

# Page 3: Section 3
s3 = (
    "<p>Institutional positioning across CME currency futures reflects broad post-roll contraction in open interest following the December quarterly contract expiry. Comparing the 16 December snapshot against the 14 December baseline, Canadian Dollar Non-Commercial shorts expanded by +6,894 contracts to 163,242 against 37,153 longs (NPI -62.92%). Australian Dollar shorts rose by +10,898 contracts to 150,758 (NPI -41.51%).</p>"
    "<p>The Swiss Franc (-14.12) posted the sharpest short-covering rebound (+12.87% NPI delta), while British Pound (-1.15) and Japanese Yen (-3.08) traded near neutral. Synthetic USD remained firmly dominant at +17.18 (NPI +31.51%), sustaining broad preference for US Dollar liquidity entering year-end.</p>"
)

# Page 3: Section 4
s4 = (
    "<p>Traders in Financial Futures (TFF) disaggregated data confirms institutional alignment on the short Canadian Dollar leg. Leveraged Funds hold 48,310 longs against 105,478 shorts (TFF NPI -37.17%), matching Legacy Non-Commercial distribution (-62.92%). Conversely, in Australian Dollar (+18.05% TFF NPI) and British Pound (+4.36% TFF NPI), Leveraged Funds maintain modest net-long exposure against net-short Legacy totals, indicating short-term squeeze sensitivity.</p>"
)

# Page 4: Section 5
s5 = (
    "<p>The complete 28-pair relative valuation matrix evaluates every cross within the eight-currency universe. Score separation represents the absolute divergence between base and quote currencies, establishing objective directional bias without chart subjectivity. Tiers reflect conviction thresholds: Tier 1 (separation ≥ 40.0), Tier 2 (25.0–39.9), Tier 3 (15.0–24.9), and Tier 4 (< 15.0, neutral chop).</p>"
    "<ul>"
    "<li><b>Primary Selection:</b> USDCAD leads all 28 crosses at 53.56 separation, pairing the strongest currency against the weakest.</li>"
    "<li><b>Close Alternatives:</b> AUDUSD (44.81) and NZDUSD (44.17) occupy Tier 1, reflecting ongoing antipodean weakness.</li>"
    "<li><b>Cross-CAD Pairs:</b> GBPCAD (35.23) and CADJPY (33.30) sit in Tier 2, reinforcing broad Canadian Dollar pressure.</li>"
    "<li><b>Impact on Next Week:</b> USDCAD delivers peak directional clarity; avoid congested crosses like GBPJPY (1.93).</li>"
    "</ul>"
)

# Page 5: Section 6
s6 = (
    "<p>USDCAD extended higher to 1.4481 on 17 Dec before pulling back to close Friday at 1.4423 (Yahoo Finance, 18 Dec 22:00 UTC), 23.0 pips above the 1.4370–1.4400 demand zone. Immediate market buys are prohibited. The plan deploys a conditional Buy Limit awaiting a structural pullback.</p>"
    "<ul>"
    "<li><b>Entry Zone:</b> 1.4370–1.4400, aligned with the 14 Dec daily low (1.4372) and 15 Dec daily low (1.4399).</li>"
    "<li><b>Structural Invalidation:</b> 1.4320 (80.0 pips below entry), clearing the 11 Dec H4 pullback low (1.4326).</li>"
    "<li><b>Profit Targets:</b> TP1 at 1.4560 (160.0 pips, 2.00x RR); TP2 at 1.4720 (320.0 pips, 4.00x RR).</li>"
    "<li><b>Carry &amp; Trailing:</b> Positive swap carry (~+0.35 pips/day); at TP1 close 50% and trail stop to BE + 5 pips.</li>"
    "</ul>"
)

# Page 5: Section 7
s7 = (
    "<ul>"
    "<li>Illustrative account: USD 10,000; maximum planned risk: 1.00% (USD 100.00 ceiling).</li>"
    "<li>Worst-case boundary entry: 1.4400; structural stop: 1.4320; stop distance = <b>80.0 pips</b>.</li>"
    "<li>Pip value (1 standard lot, USDCAD 1.4423): 10.00 CAD / 1.4423 = <b>USD 6.933</b>.</li>"
    "<li>Position sizing: USD 100.00 / (80.0 × USD 6.933) = 0.1803 lots → truncated to <b>0.18 lots</b>.</li>"
    "<li>Planned capital risk: 0.18 × 80.0 × USD 6.933 = <b>USD 99.84</b> (1.00% of equity, within budget).</li>"
    "<li>Caveat: Strictly calibrated to boundary condition; cross-asset veto triggers if WTI crude rallies above $75.00.</li>"
    "</ul>"
)

# Page 6: Section 8
s8 = (
    "<p>High-impact economic releases trigger sharp spread expansion and slippage during holiday-thinned liquidity. A mandatory 30-minute trading blackout applies before and after verified events. Orders must remain automated with hard stops across key catalysts: US Final GDP Q3 (22 Dec), Canada Monthly GDP (23 Dec), US Core PCE &amp; Durable Goods (23 Dec), US Initial Jobless Claims (24 Dec), and Christmas Day closure (25 Dec).</p>"
)

# Page 6: Section 9
s9 = (
    "<ul>"
    "<li><b>Benchmark Holiday Close:</b> Thursday 5:00 p.m. New York Time (EST, UTC−5) ahead of Christmas Day closure (22:00 UTC / 03:00 PKT Friday).</li>"
    "<li><b>Pending Order Cancellation:</b> Purge all untriggered limit orders at <b>23:00 PKT Thursday, 24 December</b> (18:00 UTC), four hours prior to closure.</li>"
    "<li><b>Position Liquidation:</b> Close open trades at <b>01:00 PKT Friday, 25 December</b> (20:00 UTC), eliminating unhedged holiday gap risk.</li>"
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
