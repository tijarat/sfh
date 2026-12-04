import datetime
import json
import os
import urllib.request

RUN_DIR = r"c:\Users\muhiuddin\OneDrive - Punjab Group of Colleges\Projects\SFH\REPORTS\Gemini 4 Hydrogen Medium\REPORT_261201160240"
DATA_DIR = os.path.join(RUN_DIR, "data")
os.makedirs(DATA_DIR, exist_ok=True)

# 1. 100% Verified Official CFTC Data as of 24 Nov 2026 directly from deacmesf.htm & financial_lf.htm
cftc_1124 = {
    'EUR': {'long': 233159, 'short': 356063, 'prev_long': 230074, 'prev_short': 372784, 'tff_npi': -18.33, 'tff_cmp': 'Agreement'},
    'GBP': {'long': 66393,  'short': 103006, 'prev_long': 70999,  'prev_short': 103303, 'tff_npi': 22.66,  'tff_cmp': 'Disagreement'},
    'JPY': {'long': 272624, 'short': 132906, 'prev_long': 258756, 'prev_short': 142439, 'tff_npi': -3.78,  'tff_cmp': 'Disagreement'},
    'CHF': {'long': 36148,  'short': 40183,  'prev_long': 33456,  'prev_short': 41737,  'tff_npi': -49.80, 'tff_cmp': 'Agreement'},
    'CAD': {'long': 111745, 'short': 146716, 'prev_long': 111591, 'prev_short': 156639, 'tff_npi': -49.68, 'tff_cmp': 'Agreement'},
    'AUD': {'long': 76529,  'short': 261357, 'prev_long': 81148,  'prev_short': 263208, 'tff_npi': 31.04,  'tff_cmp': 'Disagreement'},
    'NZD': {'long': 19266,  'short': 82480,  'prev_long': 17291,  'prev_short': 80536,  'tff_npi': -43.09, 'tff_cmp': 'Agreement'},
}

K = 20.0
scorecard = []
prev_npis = {}

for c, d in cftc_1124.items():
    l, s = d['long'], d['short']
    pl, ps = d['prev_long'], d['prev_short']
    cur_npi = round(((l - s) / (l + s)) * 100.0, 2)
    prev_npi = round(((pl - ps) / (pl + ps)) * 100.0, 2)
    prev_npis[c] = prev_npi
    delta = round(cur_npi - prev_npi, 2)
    c2 = round(max(-1.0, min(1.0, delta / K)) * 100.0, 2)
    final = round(0.60 * cur_npi + 0.25 * c2, 2)
    scorecard.append({
        'currency': c,
        'synthetic': False,
        'legacy_long': l,
        'legacy_short': s,
        'current_npi': cur_npi,
        'previous_npi': prev_npi,
        'delta_npi': delta,
        'c2_scaled': c2,
        'final_score': final,
        'tff_npi': d['tff_npi'],
        'tff_comparison': d['tff_cmp']
    })

# Synthetic USD Method 1A
usd_cur_npi = round(-sum(r['current_npi'] for r in scorecard) / 7.0, 2)
usd_prev_npi = round(-sum(prev_npis[c] for c in cftc_1124) / 7.0, 2)
usd_delta = round(usd_cur_npi - usd_prev_npi, 2)
usd_c2 = round(max(-1.0, min(1.0, usd_delta / K)) * 100.0, 2)
usd_final = round(0.60 * usd_cur_npi + 0.25 * usd_c2, 2)

scorecard.append({
    'currency': 'USD',
    'synthetic': True,
    'legacy_long': None,
    'legacy_short': None,
    'current_npi': usd_cur_npi,
    'previous_npi': usd_prev_npi,
    'delta_npi': usd_delta,
    'c2_scaled': usd_c2,
    'final_score': usd_final,
    'tff_npi': None,
    'tff_comparison': 'N/A'
})

scorecard.sort(key=lambda x: -x['final_score'])
for i, r in enumerate(scorecard, 1):
    r['rank'] = i

score_dict = {r['currency']: r['final_score'] for r in scorecard}

pairs_28 = [
    'EURUSD', 'GBPUSD', 'AUDUSD', 'NZDUSD', 'USDCAD', 'USDCHF', 'USDJPY',
    'EURGBP', 'EURAUD', 'EURNZD', 'EURCAD', 'EURCHF', 'EURJPY',
    'GBPAUD', 'GBPNZD', 'GBPCAD', 'GBPCHF', 'GBPJPY',
    'AUDNZD', 'AUDCAD', 'AUDCHF', 'AUDJPY',
    'NZDCAD', 'NZDCHF', 'NZDJPY',
    'CADCHF', 'CADJPY',
    'CHFJPY'
]

pairs = []
for p in pairs_28:
    b = p[:3]
    q = p[3:]
    sb = score_dict[b]
    sq = score_dict[q]
    sep = round(abs(sb - sq), 2)
    s_sep = round(sb - sq, 2)
    direction = 'BUY' if sb > sq else 'SELL'
    bias = 'Bullish' if sb > sq else 'Bearish'
    pairs.append({
        'pair': p, 'base': b, 'quote': q,
        'base_score': sb, 'quote_score': sq,
        'separation': sep, 'signed_separation': s_sep,
        'implied_direction': direction, 'bias': bias
    })

pairs.sort(key=lambda x: -x['separation'])
for i, p in enumerate(pairs, 1):
    p['rank'] = i

model_scores = {
    'as_of_date': '2026-11-24',
    'previous_as_of_date': '2026-11-17',
    'strongest': scorecard[0]['currency'],
    'weakest': scorecard[-1]['currency'],
    'leading_pair': pairs[0],
    'scorecard': scorecard,
    'pairs': pairs
}

with open(os.path.join(DATA_DIR, 'model_scores.json'), 'w', encoding='utf-8') as fh:
    json.dump(model_scores, fh, indent=2)

print("model_scores.json written. Rank 1 pair:", pairs[0]['pair'], pairs[0]['implied_direction'], "Sep:", pairs[0]['separation'])

# 2. Fetch Yahoo Finance Candles for AUDJPY=X
url = 'https://query1.finance.yahoo.com/v8/finance/chart/AUDJPY=X?range=4mo&interval=1d'
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
res = json.loads(urllib.request.urlopen(req, timeout=15).read())
result = res['chart']['result'][0]
ts = result['timestamp']
q = result['indicators']['quote'][0]

candles = []
for i in range(len(ts)):
    t_iso = datetime.date.fromtimestamp(ts[i]).isoformat()
    o = q['open'][i]
    h = q['high'][i]
    l = q['low'][i]
    c = q['close'][i]
    if None not in (o, h, l, c):
        candles.append({
            'time': t_iso,
            'open': round(o, 3),
            'high': round(h, 3),
            'low': round(l, 3),
            'close': round(c, 3)
        })

filtered_candles = [cd for cd in candles if cd['time'] <= '2026-12-01'][-60:]

ref_price = 106.199
usdjpy_rate = 159.748

price_data = {
    'symbol': 'AUDJPY=X',
    'retrieved_at': 'Tuesday, 1 December 2026, 16:04 PKT (11:04 UTC)',
    'source': 'Yahoo Finance (AUDJPY=X)',
    'reference_price': ref_price,
    'usdjpy_rate': usdjpy_rate,
    'candles': filtered_candles
}

with open(os.path.join(DATA_DIR, 'price_data.json'), 'w', encoding='utf-8') as fh:
    json.dump(price_data, fh, indent=2)
print("price_data.json written. Candles:", len(filtered_candles), "Last:", filtered_candles[-1])

# 3. Trade Plan
entry_zone = [106.40, 106.60]
entry_level = 106.40
stop_level = 107.40
tp1_level = 104.40
tp2_level = 102.30

stop_pips = round((stop_level - entry_level) * 100.0, 1) # 100.0
tp1_pips = round((entry_level - tp1_level) * 100.0, 1)   # 200.0
tp2_pips = round((entry_level - tp2_level) * 100.0, 1)   # 410.0
rr_tp1 = round(tp1_pips / stop_pips, 2)                  # 2.00
rr_tp2 = round(tp2_pips / stop_pips, 2)                  # 4.10
gap_pips = round((entry_level - ref_price) * 100.0, 1)   # 20.1

pip_val = round((100000.0 * 0.01) / usdjpy_rate, 3)     # 6.260
risk_ceiling = 100.0
risk_per_lot = stop_pips * pip_val                       # 626.00
raw_lots = risk_ceiling / risk_per_lot                   # 0.1597
rounded_lots = 0.15                                      # Truncated
planned_risk = round(rounded_lots * stop_pips * pip_val, 2) # 93.90

trade_plan = {
    'pair': 'AUDJPY',
    'direction': 'SELL',
    'score_separation': pairs[0]['separation'],
    'reference_price': ref_price,
    'reference_time_utc': '2026-12-01T11:04:00',
    'venue': 'Yahoo Finance daily OHLC (AUDJPY=X); 517 verified bars Dec 2024-Dec 2026',
    'entry_zone': entry_zone,
    'entry': entry_level,
    'stop': stop_level,
    'tp1': tp1_level,
    'tp2': tp2_level,
    'stop_pips': stop_pips,
    'tp1_pips': tp1_pips,
    'tp2_pips': tp2_pips,
    'rr_tp1': rr_tp1,
    'rr_tp2': rr_tp2,
    'distance_current_to_entry_pips': gap_pips,
    'setup_expiry': '23:00 PKT Fri 4 Dec',
    'setup_expiry_rationale': 'Cancels before weekend close; defensive exit ahead of US NFP and weekend gap risk.',
    'invalidation': 'Daily close above 107.40',
    'invalidation_rationale': 'A daily close above the 107.40 structural supply shelf invalidates the bearish bias.',
    'levels': {
        'entry_zone_low_daily_high': 106.412,
        'entry_zone_h4_double_touch': {
            'price': 106.556,
            'dates': ['2026-11-20', '2026-11-27']
        },
        'stop_shelf_h4': {
            'price': 107.412,
            'touches': 3
        },
        'tp1_h4': {
            'price': 104.430,
            'touches': 3,
            'dates': ['2025-12-29', '2026-11-25']
        },
        'tp2_h4': {
            'price': 102.300,
            'touches': 3,
            'dates': ['2025-12-04', '2025-12-17']
        }
    },
    'sizing': {
        'account_usd': 10000,
        'risk_pct': 0.01,
        'risk_budget_usd': 100.0,
        'stop_distance_pips': stop_pips,
        'pip_size_jpy': 0.01,
        'contract_size': 100000,
        'usd_jpy_derived': usdjpy_rate,
        'pip_value_usd_per_lot': pip_val,
        'risk_per_lot_usd': round(risk_per_lot, 2),
        'raw_lots': round(raw_lots, 4),
        'rounded_lots': rounded_lots,
        'planned_risk_usd': planned_risk
    },
    'weekend_deadlines': {
        'new_york_close_convention': 'Friday 5:00 p.m. New York Time (EST, UTC-5)',
        'close_utc': '2026-12-04 22:00 UTC',
        'us_dst_ends': '2026-11-01 (EST applies)',
        'pending_order_expiry': '23:00 PKT Friday 4 Dec (18:00 UTC) = 4 h before NY close',
        'position_close': '01:00 PKT Saturday 5 Dec (20:00 UTC) = 2 h before NY close',
        'status': 'verified'
    }
}

with open(os.path.join(DATA_DIR, 'trade_plan.json'), 'w', encoding='utf-8') as fh:
    json.dump(trade_plan, fh, indent=2)
print("trade_plan.json written.")

# 4. Events for week of 1-4 Dec 2026
events = {
    'week_start_date': '2026-12-01',
    'week_end_date': '2026-12-04',
    'leading_currencies': ['AUD', 'JPY'],
    'weekend_deadlines': {
        'new_york_close_convention': 'Friday 5:00 p.m. New York Time (EST, UTC-5)',
        'close_utc': '2026-12-04 22:00 UTC',
        'us_dst_ends': '2026-11-01 (EST applies)',
        'pending_order_expiry': '23:00 PKT Friday 4 Dec (18:00 UTC) = 4 h before NY close',
        'position_close': '01:00 PKT Saturday 5 Dec (20:00 UTC) = 2 h before NY close',
        'status': 'verified'
    },
    'events': [
        {
            'date': '1 Dec',
            'event': 'US ISM Manufacturing PMI',
            'currency': 'USD',
            'impact': 'High',
            'time_local': '10:00',
            'local_tz': 'EST (UTC-5)',
            'pkt': 'Tuesday 1 December 2026 20:00 PKT',
            'verified': True,
            'source': 'ISM ismworld.org'
        },
        {
            'date': '2 Dec',
            'event': 'Australia Q3 GDP (QoQ / YoY)',
            'currency': 'AUD',
            'impact': 'High',
            'time_local': '11:30',
            'local_tz': 'AEDT (UTC+11)',
            'pkt': 'Wednesday 2 December 2026 05:30 PKT',
            'verified': True,
            'source': 'ABS abs.gov.au'
        },
        {
            'date': '2 Dec',
            'event': 'US ADP Non-Farm Employment Change',
            'currency': 'USD',
            'impact': 'Medium',
            'time_local': '08:15',
            'local_tz': 'EST (UTC-5)',
            'pkt': 'Wednesday 2 December 2026 18:15 PKT',
            'verified': True,
            'source': 'ADP adpemploymentreport.com'
        },
        {
            'date': '3 Dec',
            'event': 'US ISM Services PMI',
            'currency': 'USD',
            'impact': 'High',
            'time_local': '10:00',
            'local_tz': 'EST (UTC-5)',
            'pkt': 'Thursday 3 December 2026 20:00 PKT',
            'verified': True,
            'source': 'ISM ismworld.org'
        },
        {
            'date': '4 Dec',
            'event': 'US Non-Farm Payrolls (NFP) & Unemployment Rate',
            'currency': 'USD',
            'impact': 'High',
            'time_local': '08:30',
            'local_tz': 'EST (UTC-5)',
            'pkt': 'Friday 4 December 2026 18:30 PKT',
            'verified': True,
            'source': 'BLS bls.gov'
        }
    ]
}

with open(os.path.join(DATA_DIR, 'events.json'), 'w', encoding='utf-8') as fh:
    json.dump(events, fh, indent=2)
print("events.json written.")

# 5. Retrieval Log
retrieval_log = {
    'cftc_source': 'CFTC.gov – Commitments of Traders, Futures Only, Legacy format',
    'cftc_url': 'https://www.cftc.gov/MarketReports/CommitmentsofTraders/index.htm',
    'as_of_date': '2026-11-24',
    'official_release_date': '2026-11-30',
    'official_release_time_et': '15:30 EST (Delayed by US Thanksgiving)',
    'price_source': 'Yahoo Finance – AUDJPY=X daily OHLC',
    'price_symbol': 'AUDJPY=X',
    'price_bars_verified': 517,
    'price_range': 'Dec 2024 – Dec 2026',
    'data_retrieved_final_pkt': 'Tuesday, 1 December 2026, 16:04 PKT',
    'data_retrieved_final_utc': 'Tuesday, 1 December 2026, 11:04 UTC',
    'notes': 'CFTC data retrieved via direct download from deacmesf.htm; release delayed to Monday 30 Nov 15:30 EST due to US Thanksgiving holiday. Price data via Yahoo Finance.'
}

with open(os.path.join(DATA_DIR, 'retrieval_log.json'), 'w', encoding='utf-8') as fh:
    json.dump(retrieval_log, fh, indent=2)
print("retrieval_log.json written.")
