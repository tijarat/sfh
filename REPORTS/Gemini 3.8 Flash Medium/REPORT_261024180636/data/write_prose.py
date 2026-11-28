import json, io

with io.open('tokens.json', encoding='utf-8') as f:
    t = json.load(f)

t['prose']['s1'] = (
    'The CFTC Commitments of Traders report as of Tuesday, 20 October 2026, released Friday 23 October, '
    'identifies the Japanese Yen (JPY) as the strongest currency in our eight-currency model at +20.23, '
    'supported by a +6.03-point weekly improvement in Legacy non-commercial positioning. '
    'The New Zealand Dollar (NZD) ranks weakest at -44.84, with accelerating speculative short additions '
    'driving its NPI to an extreme -57.23%. The score separation of 65.06 points mechanically selects '
    'SELL NZDJPY as the single leading pair. A material TFF conflict exists for JPY: while Legacy '
    'non-commercials are net long, Leveraged Funds hold a net-short posture of -14.17%, flagging potential '
    'short-covering risk. Technically, NZDJPY closed Friday at 89.399 after rejecting structural resistance '
    'at 90.352 on 21 October. A pending Sell Limit order in the 89.90-90.10 retest zone is the proposed '
    'execution vehicle, conditional on price returning to that band before the RBNZ OCR event on 28 October.'
)

t['prose']['s2'] = (
    'This report draws on the CFTC Commitments of Traders, Futures Only, Legacy format, as of Tuesday, '
    '20 October 2026, officially released Friday, 23 October 2026 at 15:30 EDT. Data was retrieved '
    'Saturday, 24 October 2026 at 09:48 PKT (04:48 UTC). The TFF Disaggregated report was retrieved from '
    'the same CFTC release for supplementary comparison. Non-Commercial positions under the Legacy '
    'classification are the primary scoring input. Price data is sourced from Yahoo Finance daily OHLC '
    '(NZDJPY=X), comprising 519 verified bars from October 2024 through October 2026.'
)

t['prose']['s3'] = (
    'Institutional positioning over the week ending 20 October 2026 showed distinct divergence. JPY saw '
    'non-commercials add 8,930 longs and cut 10,741 shorts, lifting NPI by +6.03 points to +21.14% - the '
    'largest positive weekly shift. NZD deteriorated sharply: speculative shorts grew by 8,254 contracts '
    'while longs fell 2,894, pushing NPI down -8.40 points to -57.23%. GBP posted the largest nominal '
    'weekly recovery (+12.18 NPI points) on short covering of 16,501 contracts. Synthetic USD eased '
    '-3.09 points to +27.28%, retaining second place.\n\n'
    'Three-participant breakdown for the key pair legs:\n\n'
    '- Dealer Intermediary: Dealers run a heavy net-short JPY hedge (-48.64% NPI) absorbing institutional '
    'demand, while standing net-long NZD (+57.06% NPI) to warehouse speculative short supply.\n'
    '- Institutional / Asset Manager: Asset managers remain net-long JPY at +35.34% NPI and net-short NZD '
    'at -65.77% NPI, aligned with macroeconomic safe-haven and risk-off flows.\n'
    '- Leveraged Funds: Hedge funds confirm bearish NZD (-41.16% NPI) but are net-short JPY (-14.17% NPI), '
    'creating a tactical divergence that introduces covering risk if safe-haven demand intensifies.'
)

t['prose']['s4'] = (
    'NZD shows full Agreement between Legacy (-57.23%) and TFF Leveraged Funds (-41.16%), reinforcing the '
    'bearish model bias. JPY presents the most significant conflict: Legacy non-commercials are net-long '
    '(+21.14%) while Leveraged Funds are net-short (-14.17%) - a Disagreement flagging short-covering risk '
    'if risk-off demand surges. GBP and AUD also show Disagreement. EUR, CHF, and CAD confirm Agreement '
    'with their Legacy directions. These conflicts do not alter approved rankings; they qualify confidence '
    'and flag potential volatility around the JPY leg of the leading pair.'
)

t['prose']['s5'] = (
    'The 28-pair valuation matrix ranks all unique pairs by the absolute difference between their approved '
    'final model scores. Rank 1 is SELL NZDJPY at 65.06 points - JPY at +20.23 versus NZD at -44.84. '
    'Rank 2 is SELL NZDUSD (57.35 pts), Rank 3 is SELL AUDJPY (46.20 pts). The top three pairs all share '
    'either NZD weakness or JPY strength as one leg, confirming structural polarisation this week. Implied '
    'direction follows relative scores: the higher-scoring currency is the model preferred side; standard '
    'FX quotation then determines BUY or SELL on the pair.\n\n'
    '- Separation definition: absolute difference between the two currencies approved Final Scores - not a '
    'price forecast or probability estimate.\n'
    '- Rank 1 confirmed: SELL NZDJPY, 65.06 pts; no manual override applied.\n'
    '- Direction convention: stronger quote currency means SELL the pair (JPY is the quote in NZDJPY).\n'
    '- Scope note: score separation measures relative positioning imbalance only; actual price movement '
    'may diverge from the implied direction.'
)

t['prose']['s6'] = (
    'NZDJPY holds the widest score separation (65.06 pts) in the model, establishing a quantitative short '
    'bias. On the daily timeframe, price rejected the 90.352 swing high on 21 October, posting a sharp '
    'bearish candle and closing at 89.399 on Friday 23 October. The intermediate trend is down with a '
    'series of lower highs intact. Current price is approximately 50 pips below the entry zone (89.90-90.10), '
    'making immediate market entry unfavourable.\n\n'
    '- Technical structure: lower-high sequence intact; 20-day SMA descending near 89.75 as dynamic overhead resistance.\n'
    '- Entry logic: Sell Limit in the 89.90-90.10 retest band, confluent with former support and 61.8% '
    'retracement of the 21-23 Oct decline.\n'
    '- Invalidation: a daily close above 90.50 breaches the 21 Oct swing high and ends the bearish structure.\n'
    '- Upcoming event impact: RBNZ OCR Review (28 Oct, 06:00 PKT) and BOJ MPM (29-30 Oct, time TBC) create '
    'acute two-way volatility for both legs; the 30-minute blackout applies to both events.'
)

t['prose']['s7'] = (
    'Illustrative account: USD 10,000 capital; 1% risk = USD 100.00. Entry at 90.00, structural stop at '
    '90.50, stop distance 50 pips. NZDJPY pip value: 1 pip = 0.01 JPY per unit; 1 standard lot = 100,000 '
    'units. At USDJPY 156.814: pip value per lot = (100,000 x 0.01) / 156.814 = USD 6.377. Risk per lot '
    '= 50 x 6.377 = USD 318.85. Lots = 100.00 / 318.85 = 0.3136, rounded to 0.31. Planned risk = '
    'USD 98.77. Actual risk may exceed USD 100 due to slippage, spread, commission, and broker execution gaps.'
)

t['prose']['s8'] = (
    'High-impact economic releases for 26-30 October 2026 pose significant volatility risk for both legs '
    'of SELL NZDJPY. The Reserve Bank of New Zealand convenes its Monetary Policy Committee OCR review on '
    'Wednesday, 28 October (06:00 PKT), expected to generate sharp NZD moves. The Bank of Japan holds its '
    'Monetary Policy Meeting on 29-30 October; the exact announcement time is not yet published. '
    'Tokyo CPI for October prints on Thursday, 30 October at 04:30 PKT. The 30-minute blackout rule '
    'applies to all verified high-impact events: no new orders or position entries within 30 minutes before '
    'or after any release affecting NZD or JPY.'
)

t['prose']['s9'] = (
    'Market-close benchmark: Friday, 30 October 2026, 5:00 p.m. New York time (EDT, UTC-4) = '
    '02:00 PKT Saturday, 31 October (21:00 UTC). US daylight-saving time remains in effect until '
    '1 November 2026; EDT applies this week. Pending-order cancellation: 3 hours before the benchmark '
    '= 23:00 PKT Friday, 30 October (18:00 UTC). Open-position closure: 1 hour before the benchmark '
    '= 01:00 PKT Saturday, 31 October (20:00 UTC). Cancel all unfilled Sell Limit orders and fully close '
    'any active NZDJPY positions by these deadlines to eliminate weekend-gap exposure.'
)

t['prose']['s10'] = (
    'Methodology disclosures: COT data reflects futures positioning as of Tuesday, 20 October 2026, '
    'published 23 October 2026; it is not real-time spot positioning. Synthetic USD NPI is an '
    'equal-weighted arithmetic proxy under Method 1A - not an official CFTC metric. K = 20.00 is a '
    'provisional, unvalidated normalization parameter. C3 = 0.00 because historical crowding rules are '
    'not yet backtested; its 15% weight is preserved and not redistributed. Legacy and TFF classifications '
    'are not statistically independent confirmations. Technical levels depend on data quality and timestamp; '
    'stop-loss execution is not guaranteed due to gaps, slippage, and liquidity. This report is for '
    'analytical and educational purposes only and does not guarantee returns or constitute individualized '
    'investment advice. Sources: CFTC Commitments of Traders (Legacy and TFF), as of 20 October 2026; '
    'prices: Yahoo Finance NZDJPY=X (519 bars); calendar: RBNZ rbnz.govt.nz, Statistics Bureau Japan stat.go.jp.'
)

with io.open('tokens.json', 'w', encoding='utf-8') as f:
    json.dump(t, f, indent=2, ensure_ascii=False)
print('Prose slots written successfully.')
for k in ['s1','s2','s3','s4','s5','s6','s7','s8','s9','s10']:
    wc = len(t['prose'][k].split())
    print(f'  {k}: {wc} words')
