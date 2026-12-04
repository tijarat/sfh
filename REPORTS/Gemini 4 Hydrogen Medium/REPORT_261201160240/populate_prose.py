import json
import os

RUN_DIR = r"c:\Users\muhiuddin\OneDrive - Punjab Group of Colleges\Projects\SFH\REPORTS\Gemini 4 Hydrogen Medium\REPORT_261201160240"
TOKENS_PATH = os.path.join(RUN_DIR, "tokens.json")

with open(TOKENS_PATH, "r", encoding="utf-8") as fh:
    tokens = json.load(fh)

# Page 2: Section 1
s1 = (
    "<p>The proprietary quantitative currency strength model selects <b>SELL AUDJPY</b> as the primary institutional opportunity for the week ahead. The pair establishes the widest directional divergence across the 28-pair universe, registering an absolute score separation of <b>62.61 points</b>. Speculative demand for the Japanese Yen surged back to the top rank (+27.50) on accelerating long accumulation and short covering, while the Australian Dollar fell to the weakest rank (-35.11) amid sustained speculative short interest.</p>"
    "<p>Despite this decisive institutional polarity, <b>the trade is not actionable at current market prices</b>. Spot trades at 106.199 (Yahoo Finance, 1 Dec 11:04 UTC), sitting 20.1 pips below our structural supply boundary. Execution requires a disciplined Sell Limit order within the 106.40–106.60 resistance zone, with structural invalidation above 107.40 and targets at 104.40 (TP1) and 102.30 (TP2).</p>"
)

# Page 2: Section 2
s2 = (
    "<p>Data: CFTC Commitments of Traders, Futures Only, Legacy format, Non-Commercial positions as of Tuesday, 24 November 2026. Official release: Monday, 30 November 2026, 15:30 EST (delayed from Friday due to US Thanksgiving holiday). Retrieved: Tuesday, 1 December 2026, 16:04 PKT (11:04 UTC). Coverage: CME currency contracts. Normalization: Non-Commercial Positioning Index (NPI) = <code>(Long − Short) / (Long + Short) × 100</code>. Scores combine baseline positioning (60%), weekly delta momentum (25%), and historical percentiles (15%). US Dollar evaluated via Synthetic USD Method 1A.</p>"
)

# Page 3: Section 3
s3 = (
    "<p>Institutional positioning across CME currency futures reflects a decisive rotation back into Japanese Yen safe-haven liquidity alongside continued commodity-currency distribution. Speculative accounts expanded Yen gross longs by +13,868 contracts to 272,624 while cutting shorts by -9,533, lifting net exposure to +139,718 contracts (NPI +34.45%). Conversely, the Australian Dollar shed -4,619 longs to 76,529 against 261,357 shorts (NPI -54.70%).</p>"
    "<p>The Swiss Franc (+3.98) and Euro (-9.00) recorded modest short-covering inflows, while the British Pound (-16.82) weakened on long liquidation. Synthetic USD held firm at +9.65 (NPI +20.52%), reinforcing broad G10 preference for defensive funding currencies over antipodean risk.</p>"
)

# Page 3: Section 4
s4 = (
    "<p>Traders in Financial Futures (TFF) disaggregated data highlights key microstructural divergences across the leading pair. In Australian Dollar futures, Leveraged Funds hold a net-long position (75,956 long vs 39,976 short; TFF NPI +31.04%), creating a sharp disagreement with Legacy Non-Commercials (-54.70%) and Asset Managers (-177,281 net short). In Japanese Yen futures, Leveraged Funds remain slightly net-short (-3.78% TFF NPI) against Asset Manager accumulation (+90,546 net long), signaling squeeze fuel if risk-off flows accelerate.</p>"
)

# Page 4: Section 5
s5 = (
    "<p>The complete 28-pair relative valuation matrix evaluates every cross within the eight-currency universe. Score separation represents the absolute divergence between base and quote currencies, establishing objective directional bias without chart subjectivity. Tiers reflect conviction thresholds: Tier 1 (separation ≥ 40.0), Tier 2 (25.0–39.9), Tier 3 (15.0–24.9), and Tier 4 (< 15.0, neutral chop).</p>"
    "<ul>"
    "<li><b>Primary Selection:</b> AUDJPY leads all 28 crosses at 62.61 separation, pairing the weakest currency against the strongest.</li>"
    "<li><b>Close Alternative:</b> NZDJPY ranks second with 61.63 separation, offering parallel Yen-strength and antipodean weakness.</li>"
    "<li><b>Dollar Crosses:</b> AUDUSD (44.76) and NZDUSD (43.78) occupy Tier 1 alongside GBPJPY (44.32).</li>"
    "<li><b>Impact on Next Week:</b> AUDJPY delivers peak institutional polarity; avoid congested crosses like EURCAD (4.96).</li>"
    "</ul>"
)

# Page 5: Section 6
s6 = (
    "<p>AUDJPY trades within a descending daily structure beneath its falling 20-day moving average, at 106.199 (Yahoo Finance, 1 Dec 11:04 UTC), 20.1 pips below the 106.40–106.60 supply shelf. Immediate market shorts are prohibited. The plan deploys a conditional Sell Limit awaiting an H4 supply retest.</p>"
    "<ul>"
    "<li><b>Entry Zone:</b> 106.40–106.60, aligned with the 20 Nov daily high (106.412) and 27 Nov H4 high (106.556).</li>"
    "<li><b>Structural Invalidation:</b> 107.40 (100.0 pips above entry), clearing the 17–19 Nov resistance shelf (107.412).</li>"
    "<li><b>Profit Targets:</b> TP1 at 104.40 (200.0 pips, 2.00x RR); TP2 at 102.30 (410.0 pips, 4.10x RR).</li>"
    "<li><b>Carry &amp; Trailing:</b> Negative swap (~-0.55 pips/day); at TP1 close 50% and trail stop to BE + 5 pips.</li>"
    "</ul>"
)

# Page 5: Section 7
s7 = (
    "<ul>"
    "<li>Illustrative account: USD 10,000; maximum planned risk: 1.00% (USD 100.00 ceiling).</li>"
    "<li>Worst-case boundary entry: 106.40; structural stop: 107.40; stop distance = <b>100.0 pips</b>.</li>"
    "<li>Pip value (1 standard lot, USDJPY 159.748): (100,000 × 0.01) / 159.748 = <b>USD 6.260</b>.</li>"
    "<li>Position sizing: USD 100.00 / (100.0 × USD 6.260) = 0.1597 lots → truncated to <b>0.15 lots</b>.</li>"
    "<li>Planned capital risk: 0.15 × 100.0 × USD 6.260 = <b>USD 93.90</b> (0.94% of equity, within 1% budget).</li>"
    "<li>Caveat: Strictly calibrated to boundary condition; cross-asset veto triggers if USDJPY closes above 161.50.</li>"
    "</ul>"
)

# Page 6: Section 8
s8 = (
    "<p>High-impact economic releases trigger sharp spread expansion and slippage. A mandatory 30-minute trading blackout applies before and after verified events. Orders must remain automated with hard stops across key catalysts: US ISM Manufacturing PMI (1 Dec), Australia Q3 GDP (2 Dec), US ADP Employment (2 Dec), US ISM Services PMI (3 Dec), and US Non-Farm Payrolls (4 Dec).</p>"
)

# Page 6: Section 9
s9 = (
    "<ul>"
    "<li><b>Benchmark Market Close:</b> Friday 5:00 p.m. New York Time (EST, UTC−5), corresponding to 22:00 UTC / 03:00 PKT Saturday.</li>"
    "<li><b>Pending Order Cancellation:</b> Purge all untriggered limit orders at <b>23:00 PKT Friday, 4 December</b> (18:00 UTC), four hours prior to close.</li>"
    "<li><b>Position Liquidation:</b> Close open trades at <b>01:00 PKT Saturday, 5 December</b> (20:00 UTC), eliminating unhedged weekend gap risk.</li>"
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
