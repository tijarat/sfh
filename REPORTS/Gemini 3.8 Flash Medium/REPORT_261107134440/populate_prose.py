import json
import os

RUN_DIR = r"C:\Users\muhiuddin\OneDrive - Punjab Group of Colleges\Projects\SFH\REPORTS\Gemini 3.8 Flash Medium\REPORT_261107134440"
TOKENS_PATH = os.path.join(RUN_DIR, "tokens.json")

with open(TOKENS_PATH, "r", encoding="utf-8") as fh:
    tokens = json.load(fh)

s1 = (
    "<p>The quantitative currency strength model selects <b>SELL NZDJPY</b> as the primary directional "
    "opportunity for the coming trading week. The pair establishes the widest structural divergence across "
    "the twenty-eight pair universe, registering an absolute score separation of <b>52.15 points</b>. "
    "Institutional positioning remains decidedly one-sided, as non-commercial speculators heavily favor "
    "the Japanese yen (+14.07) while aggressively shorting the New Zealand dollar (-38.08). Persistent monetary "
    "divergence between the Bank of Japan's tightening trajectory and the Reserve Bank of New Zealand's dovish "
    "easing cycle provides fundamental backing to this institutional divergence.</p>"
    "<p>Despite the pronounced institutional bias, immediate market execution is rejected. Spot closed the "
    "week at 88.105, precisely 59.5 pips below our institutional retest barrier. A conditional Sell Limit "
    "is established within the 88.70-88.90 supply zone to capitalize on mean-reverting liquidity while strictly "
    "governing downside risk. Macroeconomic context, cross-asset veto conditions, and weekend gap protocols "
    "govern all order parameters throughout the cycle.</p>"
)

s2 = (
    "<p>Data: CFTC Commitments of Traders, Futures Only, Legacy format, Non-Commercial positions as of "
    "Tuesday, 3 November 2026. Official release: Friday, 6 November 2026, 15:30 EST. Retrieved: Saturday, "
    "7 November 2026, 09:48 PKT (04:48 UTC). Non-commercial positions are normalized via the Non-Commercial "
    "Positioning Index (NPI) formula: (Long - Short) / (Long + Short) * 100. Synthetic USD is calculated via "
    "Method 1A as the unweighted arithmetic inverse mean of the seven foreign currency NPI values.</p>"
)

s3 = (
    "<p>Institutional positioning across CME currency futures highlights a pronounced bifurcation between "
    "defensive liquidity and growth-sensitive commodity currencies. Non-commercial accounts maintained significant "
    "net-long exposure in the Japanese yen (+93,573 contracts) despite mild weekly profit-taking, while the "
    "New Zealand dollar saw ongoing short accumulation, keeping net positioning heavily suppressed at -58,400 "
    "contracts (NPI -62.13%).</p>"
    "<p>Broader macroeconomic cross-currents reinforce this dynamic. While resilient US labor data supported "
    "the greenback, softening Chinese demand metrics continued to exert heavy downward pressure on antipodean "
    "growth outlooks, justifying persistent institutional shorting.</p>"
    "<ul>"
    "<li><b>Dealer Intermediary:</b> Maintained expansive short hedges across core majors, reflecting conservative inventory management ahead of upcoming US inflation releases.</li>"
    "<li><b>Institutional Asset Manager:</b> Expanded core long allocations in Japanese yen for defensive portfolio duration, while pruning antipodean commodity holdings.</li>"
    "<li><b>Leveraged Funds:</b> Accelerated gross short positions in New Zealand dollar futures, targeting cyclical yield erosion and softening global trade volumes.</li>"
    "</ul>"
)

s4 = (
    "<p>Traders in Financial Futures (TFF) disaggregated data corroborates the underlying institutional trend while "
    "offering vital microstructural clarity. In the Japanese yen, Leveraged Funds show moderate net-short positions "
    "against Asset Manager accumulation, reflecting speculative carry positioning that remains vulnerable to sudden "
    "short-squeeze spikes upon any escalation in risk aversion. For the New Zealand dollar, Asset Managers and "
    "Leveraged Funds remain in definitive agreement, both maintaining heavy net-short allocations that confirm "
    "systemic institutional distribution across the entire antipodean complex.</p>"
)

s5 = (
    "<p>The complete 28-pair relative valuation matrix evaluates every possible two-currency cross from the approved "
    "eight-currency strength scorecard. Score separation reflects the absolute mathematical divergence between base "
    "and quote currencies, establishing objective directional bias without chart selection bias. Sixteen crosses "
    "cluster tightly within a narrow 20-point neutral band, while the antipodean-versus-safe-haven crosses occupy "
    "the outer structural extremes.</p>"
    "<ul>"
    "<li><b>Primary Divergence Extremes:</b> NZDJPY leads all pairs at 52.15 points separation, followed by NZDUSD (50.90) and CADJPY (37.60).</li>"
    "<li><b>Commodity Weakness:</b> NZD and AUD crosses occupy three of the top five ranks, demonstrating synchronized institutional selling.</li>"
    "<li><b>European Congestion:</b> Core European pairs show minimal separation (EURGBP at 10.08, EURCHF at 2.05), reflecting directionless chop.</li>"
    "<li><b>Next Week's Impact:</b> High separation on NZDJPY establishes strong downside continuation bias, favoring limit execution on pullbacks.</li>"
    "</ul>"
)

# Keep s6 tight and punchy to preserve Page 5 bottom clearance (>= 2.0 mm)
s6 = (
    "<p>NZDJPY trades in a clear descending channel beneath its 20-day moving average, closing Friday at 88.105 "
    "(Yahoo Finance), 59.5 pips below the 88.70–88.90 supply shelf. Immediate execution is not actionable at current "
    "levels. Setup deploys a conditional Sell Limit awaiting an H4 supply retest.</p>"
    "<ul>"
    "<li><b>Supply Shelf:</b> Entry band aligns with H4 double-touch high (88.850) and prior broken daily support at 88.700.</li>"
    "<li><b>Boundary Sizing:</b> Calibrated to 88.70 boundary (80 pips stop to 89.50) yielding 0.19 lots ($96.50 planned risk).</li>"
    "<li><b>Trade Management:</b> At TP1 (87.10), close 50% and trail to break-even +5 pips. Negative carry: ~−0.48 pips/day.</li>"
    "<li><b>Next Week's Impact:</b> Setup cancels 23:00 PKT Friday; immediate invalidation veto applies if USDJPY closes above 158.50.</li>"
    "</ul>"
)

# s7 exact compact bullets
s7 = (
    "<ul>"
    "<li>Illustrative account: USD 10,000; maximum planned risk: 1.00% (USD 100.00).</li>"
    "<li>Worst-case boundary entry: 88.70; structural stop: 89.50; stop distance = <b>80.0 pips</b>.</li>"
    "<li>Pip value (1 standard lot, USDJPY 157.498): (100,000 × 0.01) / 157.498 = <b>USD 6.349</b>.</li>"
    "<li>Position size: 100.00 / (80.0 × 6.349) = 0.1969; truncated to <b>0.19 lots</b> (planned risk <b>USD 96.50</b>).</li>"
    "<li>Actual risk may vary slightly due to market spread, broker commissions, slippage, and swap debits.</li>"
    "</ul>"
)

s8 = (
    "<p>High-impact economic releases generate severe volatility, spread expansion, and liquidity voids. A mandatory "
    "30-minute trading blackout applies before and after verified events. Order parameters must remain automated and "
    "protected by hard stops during releases including US CPI (10 Nov) and UK GDP (12 Nov).</p>"
)

s9 = (
    "<ul>"
    "<li><b>Benchmark Market Close:</b> Friday 5:00 p.m. New York Time (EST, UTC−5), corresponding to 22:00 UTC / 03:00 PKT Saturday.</li>"
    "<li><b>Pending Order Cancellation:</b> Purge all untriggered limit orders at <b>23:00 PKT Friday, 13 November</b> (18:00 UTC), four hours prior to close.</li>"
    "<li><b>Active Position Liquidation:</b> Close all open positions at <b>01:00 PKT Saturday, 14 November</b> (20:00 UTC), two hours prior to close, eliminating unhedged weekend gap exposure.</li>"
    "</ul>"
)

s10 = (
    "<p>This report is prepared for analytical, quantitative, and educational purposes only and does not constitute "
    "individual investment advice. Foreign exchange trading carries substantial risk of capital loss. Past positioning "
    "divergence and quantitative model scores do not guarantee future market outcomes.</p>"
)

tokens["prose"] = {
    "s1": s1,
    "s2": s2,
    "s3": s3,
    "s4": s4,
    "s5": s5,
    "s6": s6,
    "s7": s7,
    "s8": s8,
    "s9": s9,
    "s10": s10
}

with open(TOKENS_PATH, "w", encoding="utf-8") as fh:
    json.dump(tokens, fh, indent=2, ensure_ascii=False)

print("Updated tokens.json with calibrated lengths.")
