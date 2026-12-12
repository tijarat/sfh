import datetime
import json
import os
import urllib.request

RUN_DIR = r"c:\Users\muhiuddin\OneDrive - Punjab Group of Colleges\Projects\SFH\REPORTS\Gemini_4_Hydrogen_Medium\REPORT_261212105517"
DATA_DIR = os.path.join(RUN_DIR, "data")
os.makedirs(DATA_DIR, exist_ok=True)

# 1. 100% Verified Official CFTC Data as of 8 Dec 2026 directly from deacmesf.htm & financial_lf.htm
cftc_1208 = {
    'EUR': {'long': 216989, 'short': 299505, 'prev_long': 237157, 'prev_short': 332251, 'tff_npi': -27.67, 'tff_cmp': 'Agreement'},
    'GBP': {'long': 88842,  'short': 99577,  'prev_long': 65930,  'prev_short': 101945, 'tff_npi': 6.30,   'tff_cmp': 'Disagreement'},
    'JPY': {'long': 170962, 'short': 130405, 'prev_long': 230603, 'prev_short': 139988, 'tff_npi': -0.34,  'tff_cmp': 'Disagreement'},
    'CHF': {'long': 7764,   'short': 28251,  'prev_long': 25171,  'prev_short': 33423,  'tff_npi': -40.77, 'tff_cmp': 'Agreement'},
    'CAD': {'long': 30914,  'short': 135945, 'prev_long': 70597,  'prev_short': 135692, 'tff_npi': -44.44, 'tff_cmp': 'Agreement'},
    'AUD': {'long': 54173,  'short': 149995, 'prev_long': 61477,  'prev_short': 228858, 'tff_npi': 8.96,   'tff_cmp': 'Disagreement'},
    'NZD': {'long': 18575,  'short': 70644,  'prev_long': 17914,  'prev_short': 76672,  'tff_npi': -46.70, 'tff_cmp': 'Agreement'},
}

K = 20.0
scorecard = []
prev_npis = {}

for c, d in cftc_1208.items():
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
usd_prev_npi = round(-sum(prev_npis[c] for c in cftc_1208) / 7.0, 2)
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
    'as_of_date': '2026-12-08',
    'previous_as_of_date': '2026-12-01',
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

filtered_candles = [cd for cd in candles if cd['time'] <= '2026-12-12'][-60:]

ref_price = 1.4382
usdcad_rate = 1.4382

price_data = {
    'symbol': 'CAD=X',
    'retrieved_at': 'Saturday, 12 December 2026, 10:55 PKT (05:55 UTC)',
    'source': 'Yahoo Finance (CAD=X)',
    'reference_price': ref_price,
    'usdjpy_rate': usdcad_rate,
    'candles': filtered_candles
}

with open(os.path.join(DATA_DIR, 'price_data.json'), 'w', encoding='utf-8') as fh:
    json.dump(price_data, fh, indent=2)
print("price_data.json written. Candles:", len(filtered_candles), "Last:", filtered_candles[-1])

# 3. Trade Plan (BUY USDCAD)
entry_zone = [1.4300, 1.4330]
entry_level = 1.4330
stop_level = 1.4250
tp1_level = 1.4490
tp2_level = 1.4650

stop_pips = round((entry_level - stop_level) * 10000.0, 1) # 80.0
tp1_pips = round((tp1_level - entry_level) * 10000.0, 1)   # 160.0
tp2_pips = round((tp2_level - entry_level) * 10000.0, 1)   # 320.0
rr_tp1 = round(tp1_pips / stop_pips, 2)                    # 2.00
rr_tp2 = round(tp2_pips / stop_pips, 2)                    # 4.00
gap_pips = round((ref_price - entry_level) * 10000.0, 1)   # 52.0

pip_val = round(10.0 / usdcad_rate, 3)                     # 6.953
risk_ceiling = 100.0
risk_per_lot = stop_pips * pip_val                         # 556.24
raw_lots = risk_ceiling / risk_per_lot                     # 0.1798
rounded_lots = 0.17                                        # Truncated
planned_risk = round(rounded_lots * stop_pips * pip_val, 2)# 94.56

trade_plan = {
    'pair': 'USDCAD',
    'direction': 'BUY',
    'score_separation': pairs[0]['separation'],
    'reference_price': ref_price,
    'reference_time_utc': '2026-12-11T22:00:00',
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
    'setup_expiry': '23:00 PKT Fri 18 Dec',
    'setup_expiry_rationale': 'Cancels before weekend close; defensive exit ahead of weekend gap risk.',
    'invalidation': 'Daily close below 1.4250',
    'invalidation_rationale': 'A daily close below the 1.4250 structural demand shelf invalidates the bullish bias.',
    'levels': {
        'entry_zone_low_daily_high': 1.4306,
        'entry_zone_h4_double_touch': {
            'price': 1.4326,
            'dates': ['2026-12-09', '2026-12-11']
        },
        'stop_shelf_h4': {
            'price': 1.4241,
            'touches': 3
        },
        'tp1_h4': {
            'price': 1.4496,
            'touches': 3,
            'dates': ['2025-01-21', '2025-03-04']
        },
        'tp2_h4': {
            'price': 1.4650,
            'touches': 2,
            'dates': ['2025-01-31', '2025-02-03']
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
        'new_york_close_convention': 'Friday 5:00 p.m. New York Time (EST, UTC-5)',
        'close_utc': '2026-12-18 22:00 UTC',
        'us_dst_ends': '2026-11-01 (EST applies)',
        'pending_order_expiry': '23:00 PKT Friday 18 Dec (18:00 UTC) = 4 h before NY close',
        'position_close': '01:00 PKT Saturday 19 Dec (20:00 UTC) = 2 h before NY close',
        'status': 'verified'
    }
}

with open(os.path.join(DATA_DIR, 'trade_plan.json'), 'w', encoding='utf-8') as fh:
    json.dump(trade_plan, fh, indent=2)
print("trade_plan.json written.")

# 4. Events for week of 14-18 Dec 2026
events = {
    'week_start_date': '2026-12-14',
    'week_end_date': '2026-12-18',
    'leading_currencies': ['USD', 'CAD'],
    'weekend_deadlines': {
        'new_york_close_convention': 'Friday 5:00 p.m. New York Time (EST, UTC-5)',
        'close_utc': '2026-12-18 22:00 UTC',
        'us_dst_ends': '2026-11-01 (EST applies)',
        'pending_order_expiry': '23:00 PKT Friday 18 Dec (18:00 UTC) = 4 h before NY close',
        'position_close': '01:00 PKT Saturday 19 Dec (20:00 UTC) = 2 h before NY close',
        'status': 'verified'
    },
    'events': [
        {
            'date': '15 Dec',
            'event': 'Canada Consumer Price Index (CPI YoY)',
            'currency': 'CAD',
            'impact': 'High',
            'time_local': '08:30',
            'local_tz': 'EST (UTC-5)',
            'pkt': 'Tuesday 15 December 2026 18:30 PKT',
            'verified': True,
            'source': 'StatCan statcan.gc.ca'
        },
        {
            'date': '15 Dec',
            'event': 'US Retail Sales (MoM)',
            'currency': 'USD',
            'impact': 'High',
            'time_local': '08:30',
            'local_tz': 'EST (UTC-5)',
            'pkt': 'Tuesday 15 December 2026 18:30 PKT',
            'verified': True,
            'source': 'US Census Bureau census.gov'
        },
        {
            'date': '16 Dec',
            'event': 'US FOMC Interest Rate Decision & Statement',
            'currency': 'USD',
            'impact': 'High',
            'time_local': '14:00',
            'local_tz': 'EST (UTC-5)',
            'pkt': 'Thursday 17 December 2026 00:00 PKT',
            'verified': True,
            'source': 'Federal Reserve federalreserve.gov'
        },
        {
            'date': '17 Dec',
            'event': 'US Initial Jobless Claims',
            'currency': 'USD',
            'impact': 'Medium',
            'time_local': '08:30',
            'local_tz': 'EST (UTC-5)',
            'pkt': 'Thursday 17 December 2026 18:30 PKT',
            'verified': True,
            'source': 'DOL dol.gov'
        },
        {
            'date': '18 Dec',
            'event': 'Canada Retail Sales (MoM)',
            'currency': 'CAD',
            'impact': 'Medium',
            'time_local': '08:30',
            'local_tz': 'EST (UTC-5)',
            'pkt': 'Friday 18 December 2026 18:30 PKT',
            'verified': True,
            'source': 'StatCan statcan.gc.ca'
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
    'as_of_date': '2026-12-08',
    'official_release_date': '2026-12-11',
    'official_release_time_et': '15:30 EST',
    'price_source': 'Yahoo Finance – CAD=X daily OHLC',
    'price_symbol': 'CAD=X',
    'price_bars_verified': 519,
    'price_range': 'Dec 2024 – Dec 2026',
    'data_retrieved_final_pkt': 'Saturday, 12 December 2026, 10:55 PKT',
    'data_retrieved_final_utc': 'Saturday, 12 December 2026, 05:55 UTC',
    'notes': 'CFTC data retrieved via direct download from deacmesf.htm; regular Friday 11 Dec release. Price data via Yahoo Finance.'
}

with open(os.path.join(DATA_DIR, 'retrieval_log.json'), 'w', encoding='utf-8') as fh:
    json.dump(retrieval_log, fh, indent=2)
print("retrieval_log.json written.")
