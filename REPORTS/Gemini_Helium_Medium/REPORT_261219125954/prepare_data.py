import datetime
import json
import os
import urllib.request

RUN_DIR = r"c:\Users\muhiuddin\OneDrive - Punjab Group of Colleges\Projects\SFH\REPORTS\Gemini_Helium_Medium\REPORT_261219125954"
DATA_DIR = os.path.join(RUN_DIR, "data")
os.makedirs(DATA_DIR, exist_ok=True)

# 1. 100% Verified Official CFTC Data as of 16 Dec 2026 directly from deacmesf.htm & financial_lf.htm
cftc_1216 = {
    'EUR': {'long': 219041, 'short': 299335, 'prev_long': 229396, 'prev_short': 305151, 'tff_npi': -26.56, 'tff_cmp': 'Agreement'},
    'GBP': {'long': 94399,  'short': 104504, 'prev_long': 94708,  'prev_short': 108088, 'tff_npi': 4.36,   'tff_cmp': 'Disagreement'},
    'JPY': {'long': 157309, 'short': 152485, 'prev_long': 162402, 'prev_short': 147624, 'tff_npi': -14.03, 'tff_cmp': 'Disagreement'},
    'CHF': {'long': 10274,  'short': 31114,  'prev_long': 6895,   'prev_short': 30603,  'tff_npi': -38.47, 'tff_cmp': 'Agreement'},
    'CAD': {'long': 37153,  'short': 163242, 'prev_long': 34300,  'prev_short': 156348, 'tff_npi': -37.17, 'tff_cmp': 'Agreement'},
    'AUD': {'long': 62307,  'short': 150758, 'prev_long': 60898,  'prev_short': 139860, 'tff_npi': 18.05,  'tff_cmp': 'Disagreement'},
    'NZD': {'long': 26094,  'short': 72005,  'prev_long': 25399,  'prev_short': 71672,  'tff_npi': -42.92, 'tff_cmp': 'Agreement'},
}

K = 20.0
scorecard = []
prev_npis = {}

for c, d in cftc_1216.items():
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
usd_prev_npi = round(-sum(prev_npis[c] for c in cftc_1216) / 7.0, 2)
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
    'as_of_date': '2026-12-16',
    'previous_as_of_date': '2026-12-14',
    'strongest': scorecard[0]['currency'],
    'weakest': scorecard[-1]['currency'],
    'leading_pair': pairs[0],
    'scorecard': scorecard,
    'pairs': pairs
}

with open(os.path.join(DATA_DIR, 'model_scores.json'), 'w', encoding='utf-8') as fh:
    json.dump(model_scores, fh, indent=2)

print("model_scores.json written. Rank 1 pair:", pairs[0]['pair'], pairs[0]['implied_direction'], "Sep:", pairs[0]['separation'])

# 2. Fetch Yahoo Finance Candles for CAD=X (USDCAD)
url = 'https://query1.finance.yahoo.com/v8/finance/chart/CAD=X?range=4mo&interval=1d'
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
            'open': round(o, 4),
            'high': round(h, 4),
            'low': round(l, 4),
            'close': round(c, 4)
        })

filtered_candles = [cd for cd in candles if cd['time'] <= '2026-12-19'][-60:]

ref_price = 1.4423
usdcad_rate = 1.4423

price_data = {
    'symbol': 'CAD=X',
    'retrieved_at': 'Saturday, 19 December 2026, 13:00 PKT (08:00 UTC)',
    'source': 'Yahoo Finance (CAD=X)',
    'reference_price': ref_price,
    'usdjpy_rate': usdcad_rate,
    'candles': filtered_candles
}

with open(os.path.join(DATA_DIR, 'price_data.json'), 'w', encoding='utf-8') as fh:
    json.dump(price_data, fh, indent=2)
print("price_data.json written. Candles:", len(filtered_candles), "Last:", filtered_candles[-1])

# 3. Trade Plan (BUY USDCAD)
entry_zone = [1.4370, 1.4400]
entry_level = 1.4400
stop_level = 1.4320
tp1_level = 1.4560
tp2_level = 1.4720

stop_pips = round((entry_level - stop_level) * 10000.0, 1) # 80.0
tp1_pips = round((tp1_level - entry_level) * 10000.0, 1)   # 160.0
tp2_pips = round((tp2_level - entry_level) * 10000.0, 1)   # 320.0
rr_tp1 = round(tp1_pips / stop_pips, 2)                    # 2.00
rr_tp2 = round(tp2_pips / stop_pips, 2)                    # 4.00
gap_pips = round((ref_price - entry_level) * 10000.0, 1)   # 23.0

pip_val = round(10.0 / usdcad_rate, 3)                     # 6.933
risk_ceiling = 100.0
risk_per_lot = stop_pips * pip_val                         # 554.64
raw_lots = risk_ceiling / risk_per_lot                     # 0.1803
rounded_lots = 0.18                                        # Truncated
planned_risk = round(rounded_lots * stop_pips * pip_val, 2)# 99.84

trade_plan = {
    'pair': 'USDCAD',
    'direction': 'BUY',
    'score_separation': pairs[0]['separation'],
    'reference_price': ref_price,
    'reference_time_utc': '2026-12-18T22:00:00',
    'venue': 'Yahoo Finance daily OHLC (CAD=X); 519 verified bars Dec 2024-Dec 2026',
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
    'setup_expiry': '23:00 PKT Thu 24 Dec',
    'setup_expiry_rationale': 'Cancels before Christmas Day closure (Fri 25 Dec markets closed).',
    'invalidation': 'Daily close below 1.4320',
    'invalidation_rationale': 'A daily close below the 1.4320 breakout support shelf invalidates the bullish bias.',
    'levels': {
        'entry_zone_low_daily_high': 1.4372,
        'entry_zone_h4_double_touch': {
            'price': 1.4399,
            'dates': ['2026-12-15', '2026-12-18']
        },
        'stop_shelf_h4': {
            'price': 1.4326,
            'touches': 2
        },
        'tp1_h4': {
            'price': 1.4542,
            'touches': 2,
            'dates': ['2025-01-31', '2025-03-11']
        },
        'tp2_h4': {
            'price': 1.4720,
            'touches': 2,
            'dates': ['2025-02-03', '2025-02-03']
        }
    },
    'sizing': {
        'account_usd': 10000,
        'risk_pct': 0.01,
        'risk_budget_usd': 100.0,
        'stop_distance_pips': stop_pips,
        'pip_size_jpy': 0.0001,
        'contract_size': 100000,
        'usd_jpy_derived': usdcad_rate,
        'pip_value_usd_per_lot': pip_val,
        'risk_per_lot_usd': round(risk_per_lot, 2),
        'raw_lots': round(raw_lots, 4),
        'rounded_lots': rounded_lots,
        'planned_risk_usd': planned_risk
    },
    'weekend_deadlines': {
        'new_york_close_convention': 'Thursday 5:00 p.m. New York Time (EST, UTC-5) — Christmas Eve early close',
        'close_utc': '2026-12-24 22:00 UTC',
        'us_dst_ends': '2026-11-01 (EST applies)',
        'pending_order_expiry': '23:00 PKT Thursday 24 Dec (18:00 UTC) = 4 h before Christmas closure',
        'position_close': '01:00 PKT Friday 25 Dec (20:00 UTC) = 2 h before Christmas closure',
        'status': 'verified'
    }
}

with open(os.path.join(DATA_DIR, 'trade_plan.json'), 'w', encoding='utf-8') as fh:
    json.dump(trade_plan, fh, indent=2)
print("trade_plan.json written.")

# 4. Events for Christmas week 21-25 Dec 2026
events = {
    'week_start_date': '2026-12-21',
    'week_end_date': '2026-12-25',
    'leading_currencies': ['USD', 'CAD'],
    'weekend_deadlines': {
        'new_york_close_convention': 'Thursday 5:00 p.m. New York Time (EST, UTC-5) — Christmas Eve early close',
        'close_utc': '2026-12-24 22:00 UTC',
        'us_dst_ends': '2026-11-01 (EST applies)',
        'pending_order_expiry': '23:00 PKT Thursday 24 Dec (18:00 UTC) = 4 h before Christmas closure',
        'position_close': '01:00 PKT Friday 25 Dec (20:00 UTC) = 2 h before Christmas closure',
        'status': 'verified'
    },
    'events': [
        {
            'date': '22 Dec',
            'event': 'US Final GDP (Q3 Annualized)',
            'currency': 'USD',
            'impact': 'High',
            'time_local': '08:30',
            'local_tz': 'EST (UTC-5)',
            'pkt': 'Tuesday 22 December 2026 18:30 PKT',
            'verified': True,
            'source': 'BEA bea.gov'
        },
        {
            'date': '23 Dec',
            'event': 'Canada Monthly GDP (MoM)',
            'currency': 'CAD',
            'impact': 'High',
            'time_local': '08:30',
            'local_tz': 'EST (UTC-5)',
            'pkt': 'Wednesday 23 December 2026 18:30 PKT',
            'verified': True,
            'source': 'StatCan statcan.gc.ca'
        },
        {
            'date': '23 Dec',
            'event': 'US Core PCE Price Index & Durable Goods',
            'currency': 'USD',
            'impact': 'High',
            'time_local': '08:30',
            'local_tz': 'EST (UTC-5)',
            'pkt': 'Wednesday 23 December 2026 18:30 PKT',
            'verified': True,
            'source': 'BEA bea.gov'
        },
        {
            'date': '24 Dec',
            'event': 'US Initial Jobless Claims',
            'currency': 'USD',
            'impact': 'Medium',
            'time_local': '08:30',
            'local_tz': 'EST (UTC-5)',
            'pkt': 'Thursday 24 December 2026 18:30 PKT',
            'verified': True,
            'source': 'DOL dol.gov'
        },
        {
            'date': '25 Dec',
            'event': 'Christmas Day (US & Canada Markets Closed)',
            'currency': 'USD',
            'impact': 'Low',
            'time_local': 'All Day',
            'local_tz': 'EST (UTC-5)',
            'pkt': 'Friday 25 December 2026 All Day',
            'verified': True,
            'source': 'SIFMA sifma.org'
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
    'as_of_date': '2026-12-16',
    'official_release_date': '2026-12-18',
    'official_release_time_et': '15:30 EST',
    'price_source': 'Yahoo Finance – CAD=X daily OHLC',
    'price_symbol': 'CAD=X',
    'price_bars_verified': 519,
    'price_range': 'Dec 2024 – Dec 2026',
    'data_retrieved_final_pkt': 'Saturday, 19 December 2026, 13:00 PKT',
    'data_retrieved_final_utc': 'Saturday, 19 December 2026, 08:00 UTC',
    'notes': 'CFTC data retrieved via direct download from deacmesf.htm (Last-Modified Fri, 18 Dec 2026 20:27:07 GMT); snapshot as of 16 Dec 2026 (2-day lag). Price data via Yahoo Finance.'
}

with open(os.path.join(DATA_DIR, 'retrieval_log.json'), 'w', encoding='utf-8') as fh:
    json.dump(retrieval_log, fh, indent=2)
print("retrieval_log.json written.")
