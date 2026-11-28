import json
import os

RUN_DIR = r"c:\Users\muhiuddin\OneDrive - Punjab Group of Colleges\Projects\SFH\REPORTS\Gemini 3.8 Flash Medium\REPORT_261121095326"
TOKENS_PATH = os.path.join(RUN_DIR, "tokens.json")

with open(TOKENS_PATH, "r", encoding="utf-8") as fh:
    tokens = json.load(fh)

# Page 2: Section 1
s1 = (
    "<p>The proprietary quantitative currency strength model identifies <b>SELL NZDUSD</b> as the premier institutional opportunity for the coming trading week. The pair exhibits the widest directional divergence across the entire 28-pair matrix, registering an absolute score separation of <b>59.49 points</b>. Institutional demand for the US Dollar surged into solid positive territory (+15.84), supported by robust synthetic capital inflows, while the New Zealand Dollar deteriorated to the weakest rank across the global universe (-43.65) amid pervasive commodity-currency distribution.</p>"
    "<p>Despite this decisive macroeconomic backdrop, <b>the setup is not actionable at current market prices</b>. Spot closed Friday at 0.5470 (Yahoo Finance), sitting 50.0 pips beneath our structural supply boundary. Chasing price into fresh multi-year lows severely compromises reward-to-risk geometry. Execution strictly demands a defensive limit order placed within the 0.5520–0.5540 resistance zone, with invalidation set above 0.5590 and targets at 0.5380 (TP1) and 0.5300 (TP2).</p>"
)

# Page 2: Section 2
s2 = (
    "<p>Data: CFTC Commitments of Traders, Futures Only, Legacy format, Non-Commercial positions as of Tuesday, 17 November 2026. Official release: Friday, 20 November 2026, 15:30 EST (regular CFTC schedule). Retrieved: Saturday, 21 November 2026, 09:47 PKT (04:47 UTC). Coverage: CME and ICE currency contracts. Normalization: Non-Commercial Positioning Index (NPI) = <code>(Long − Short) / (Long + Short) × 100</code>. Scores combine baseline positioning (60%), weekly delta momentum (25%), and historical percentiles (15%). US Dollar evaluated via Synthetic USD Method 1A.</p>"
)

# Page 3: Section 3
s3 = (
    "<p>Institutional positioning across CME currency futures reveals an aggressive expansion in US Dollar safe-haven strength alongside synchronized liquidation across commodity currencies. Speculative accounts trimmed Australian Dollar longs heavily by -17,299 contracts while adding +13,008 shorts, driving AUD NPI down to -52.87%. New Zealand Dollar positioning experienced continued deterioration, shedding -590 longs and expanding shorts by +7,289 contracts to reach 80,536, pushing net exposure to -63,245 contracts (NPI -64.65%).</p>"
    "<p>Conversely, the Japanese Yen (+12.75) and British Pound (-1.98) absorbed defensive rotation, while European currencies faced persistent consolidation. Synthetic USD advanced to an NPI of +22.65%, reflecting broad-based foreign currency depreciation and solid underlying demand across institutional funding markets.</p>"
)

# Page 3: Section 4
s4 = (
    "<p>Traders in Financial Futures (TFF) disaggregated data corroborates the underlying trend while revealing essential institutional market structure. In the New Zealand Dollar, Institutional Asset Managers (-47,524 net) and Leveraged Funds (-23,595 net) remain heavily short, confirming unified institutional distribution. In the British Pound, Leveraged Funds hold net-long allocations (+28,790) contrasting commercial hedging, creating upside squeeze sensitivity. In the Japanese Yen, Asset Managers hold substantial net-long allocations against Leveraged Fund short hedges, indicating structural institutional support.</p>"
)

# Page 4: Section 5
s5 = (
    "<p>The complete 28-pair relative valuation matrix evaluates every cross within the eight-currency universe. Score separation represents the absolute divergence between base and quote currencies, establishing objective directional bias without chart subjectivity. Tiers reflect conviction thresholds: Tier 1 (separation ≥ 40.0), Tier 2 (25.0–39.9), Tier 3 (15.0–24.9), and Tier 4 (< 15.0, neutral chop).</p>"
    "<ul>"
    "<li><b>Primary Selection:</b> NZDUSD leads all crosses at 59.49 separation, pairing the weakest currency against the strongest.</li>"
    "<li><b>Close Alternative:</b> AUDUSD ranks second with 59.24 separation, offering equivalent institutional commodity-liquidation exposure.</li>"
    "<li><b>Yen Crosses:</b> NZDJPY (56.41) and AUDJPY (56.15) occupy Tier 1, reinforcing widespread Kiwi and Aussie vulnerability.</li>"
    "<li><b>Impact on Next Week:</b> NZDUSD provides superior trend purity; avoid congested European crosses like EURGBP (12.98).</li>"
    "</ul>"
)

# Page 5: Section 6
s6 = (
    "<p>NZDUSD trades in a defined multi-week bearish channel beneath its descending 20-day exponential moving average, closing Friday at 0.5470 (Yahoo Finance), approximately 50.0 pips below the 0.5520–0.5540 supply shelf. Immediate shorting at current levels is strictly prohibited. The strategy deploys a conditional Sell Limit awaiting a structural relief retest into broken daily support.</p>"
    "<ul>"
    "<li><b>Entry Zone:</b> 0.5520–0.5540, aligned with the H4 double-touch supply high at 0.5534.</li>"
    "<li><b>Structural Invalidation:</b> 0.5590 (70.0 pips above entry), clearing H4 resistance cluster at 0.5585.</li>"
    "<li><b>Profit Targets:</b> TP1 at 0.5380 (140.0 pips, 2.00x RR); TP2 at 0.5300 (220.0 pips, 3.14x RR).</li>"
    "<li><b>Execution Horizon:</b> Trailing stop to BE + 5 pips upon securing TP1; swap carry is neutral to positive (~+0.20 pips/day).</li>"
    "</ul>"
)

# Page 5: Section 7
s7 = (
    "<ul>"
    "<li>Illustrative account: USD 10,000; maximum planned risk: 1.00% (USD 100.00 ceiling).</li>"
    "<li>Worst-case boundary entry: 0.5520; structural stop: 0.5590; stop distance = <b>70.0 pips</b>.</li>"
    "<li>Pip value (1 standard lot, USD quote): 100,000 × 0.0001 = <b>USD 10.000</b>.</li>"
    "<li>Position sizing: USD 100.00 / (70.0 × USD 10.00) = 0.1428 lots → truncated to <b>0.14 lots</b>.</li>"
    "<li>Planned capital risk: 0.14 × 70.0 × USD 10.00 = <b>USD 98.00</b> (0.98% of equity, below 1% budget).</li>"
    "<li>Caveat: Execution strictly calibrated to boundary condition; do not average down or resize without revised stops.</li>"
    "</ul>"
)

# Page 6: Section 8
s8 = (
    "<p>High-impact economic catalysts trigger substantial spread expansion and execution slippage. A mandatory 30-minute trading blackout applies before and after verified releases. Orders must remain automated with hard stops across key catalysts: US Flash PMI (23 Nov), US Consumer Confidence (24 Nov), RBNZ OCR Decision (25 Nov), US Prelim GDP & Core PCE (25 Nov), and US Thanksgiving Market Closure (26 Nov).</p>"
)

# Page 6: Section 9
s9 = (
    "<ul>"
    "<li><b>Benchmark Market Close:</b> Friday 5:00 p.m. New York Time (EST, UTC−5), corresponding to 22:00 UTC / 03:00 PKT Saturday.</li>"
    "<li><b>Pending Order Cancellation:</b> Purge all untriggered limit orders at <b>23:00 PKT Friday, 27 November</b> (18:00 UTC), four hours prior to close.</li>"
    "<li><b>Position Liquidation:</b> Close open trades at <b>01:00 PKT Saturday, 28 November</b> (20:00 UTC), eliminating unhedged weekend gap risk.</li>"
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
