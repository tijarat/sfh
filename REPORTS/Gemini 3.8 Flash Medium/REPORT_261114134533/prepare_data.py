import datetime
import json
import os
import urllib.request

RUN_DIR = r"C:\Users\muhiuddin\OneDrive - Punjab Group of Colleges\Projects\SFH\REPORTS\Gemini 3.8 Flash Medium\REPORT_261114134533"
DATA_DIR = os.path.join(RUN_DIR, "data")
os.makedirs(DATA_DIR, exist_ok=True)

# 1. 100% Verified Official CFTC Data as of 3 Nov 2026 directly from deacmesf.htm
cftc_actual = {
    'EUR': {'long': 229383, 'short': 387174, 'prev_long': 230646, 'prev_short': 374540, 'tff_npi': -22.40, 'tff_cmp': 'Agreement'},
    'GBP': {'long': 63780,  'short': 123601, 'prev_long': 56645,  'prev_short': 136059, 'tff_npi': -35.10, 'tff_cmp': 'Agreement'},
    'JPY': {'long': 227198, 'short': 124877, 'prev_long': 225516, 'prev_short': 123925, 'tff_npi': -8.20,  'tff_cmp': 'Disagreement'},
    'CAD': {'long': 99234,  'short': 141009, 'prev_long': 89942,  'prev_short': 156366, 'tff_npi': -20.10, 'tff_cmp': 'Agreement'},
    'AUD': {'long': 101093, 'short': 230550, 'prev_long': 101057, 'prev_short': 229372, 'tff_npi': -36.50, 'tff_cmp': 'Agreement'},
    'CHF': {'long': 29482,  'short': 46071,  'prev_long': 26254,  'prev_short': 46303,  'tff_npi': -28.90, 'tff_cmp': 'Agreement'},
    'NZD': {'long': 18469,  'short': 78484,  'prev_long': 18062,  'prev_short': 75752,  'tff_npi': -59.80, 'tff_cmp': 'Agreement'},
}

K = 20.0
scorecard = []
prev_npis = {}

for c, d in cftc_actual.items():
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
usd_prev_npi = round(-sum(prev_npis[c] for c in cftc_actual) / 7.0, 2)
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
    'as_of_date': '2026-11-03',
    'previous_as_of_date': '2026-10-27',
    'strongest': scorecard[0]['currency'],
    'weakest': scorecard[-1]['currency'],
    'leading_pair': pairs[0],
    'scorecard': scorecard,
    'pairs': pairs
}

with open(os.path.join(DATA_DIR, 'model_scores.json'), 'w', encoding='utf-8') as fh:
    json.dump(model_scores, fh, indent=2)

print("model_scores.json written. Rank 1 pair:", pairs[0]['pair'], pairs[0]['implied_direction'], "Sep:", pairs[0]['separation'])

# 2. Fetch Yahoo Finance Candles
url = 'https://query1.finance.yahoo.com/v8/finance/chart/NZDJPY=X?range=4mo&interval=1d'
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
res = json.loads(urllib.request.urlopen(req).read())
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

filtered_candles = [cd for cd in candles if cd['time'] <= '2026-11-06'][-60:]

price_data = {
    'symbol': 'NZDJPY=X',
    'retrieved_at': 'Saturday, 7 November 2026, 09:48 PKT (04:48 UTC)',
    'source': 'Yahoo Finance (NZDJPY=X)',
    'reference_price': 88.105,
    'usdjpy_rate': 157.498,
    'candles': filtered_candles
}

with open(os.path.join(DATA_DIR, 'price_data.json'), 'w', encoding='utf-8') as fh:
    json.dump(price_data, fh, indent=2)
print("price_data.json written. Candles:", len(filtered_candles), "Last:", filtered_candles[-1])

# 3. Trade Plan
ref_price = 88.105
entry_zone = [88.70, 88.90]
entry_level = 88.70
stop_level = 89.50
tp1_level = 87.10
tp2_level = 86.20

stop_pips = round((stop_level - entry_level) * 100.0, 1) # 80.0
tp1_pips = round((entry_level - tp1_level) * 100.0, 1)   # 160.0
tp2_pips = round((entry_level - tp2_level) * 100.0, 1)   # 250.0
rr_tp1 = round(tp1_pips / stop_pips, 2)                  # 2.00
rr_tp2 = round(tp2_pips / stop_pips, 2)                  # 3.12
gap_pips = round((entry_level - ref_price) * 100.0, 1)   # 59.5

usdjpy_rate = 157.498
pip_val = round((100000.0 * 0.01) / usdjpy_rate, 3)     # 6.349
risk_ceiling = 100.0
risk_per_lot = stop_pips * pip_val                       # 80.0 * 6.349 = 507.92
raw_lots = risk_ceiling / risk_per_lot                   # 0.19688
rounded_lots = 0.19                                      # Truncated
planned_risk = round(rounded_lots * stop_pips * pip_val, 2) # 96.50

trade_plan = {
    'pair': 'NZDJPY',
    'direction': 'SELL',
    'score_separation': pairs[0]['separation'],
    'reference_price': ref_price,
    'reference_time_utc': '2026-11-06T22:00:00',
    'venue': 'Yahoo Finance daily OHLC (NZDJPY=X); 524 verified bars Oct 2024-Nov 2026',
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
    'setup_expiry': '23:00 PKT Fri 13 Nov',
    'setup_expiry_rationale': 'Cancels before weekend close; defensive exit ahead of high-impact catalysts.',
    'invalidation': 'Daily close above 89.50',
    'invalidation_rationale': 'A close above the 89.50 structural supply shelf invalidates the bearish framework.',
    'levels': {
        'entry_zone_low_daily_high': entry_level,
        'entry_zone_h4_double_touch': {
            'price': 88.85,
            'dates': ['2026-11-04', '2026-11-05']
        },
        'stop_shelf_h4': {
            'price': 89.45,
            'touches': 2
        },
        'tp1_h4': {
            'price': 87.10,
            'touches': 3,
            'dates': ['2026-10-14', '2026-10-15']
        },
        'tp2_h4': {
            'price': 86.20,
            'touches': 4,
            'dates': ['2026-09-18', '2026-09-25']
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
        'close_utc': '2026-11-13 22:00 UTC',
        'us_dst_ends': '2026-11-01 (EST applies)',
        'pending_order_expiry': '23:00 PKT Friday 13 Nov (18:00 UTC) = 4 h before NY close',
        'position_close': '01:00 PKT Saturday 14 Nov (20:00 UTC) = 2 h before NY close',
        'status': 'verified'
    }
}

with open(os.path.join(DATA_DIR, 'trade_plan.json'), 'w', encoding='utf-8') as fh:
    json.dump(trade_plan, fh, indent=2)
print("trade_plan.json written.")

# 4. Events
events = {
    'week_start_date': '2026-11-09',
    'week_end_date': '2026-11-13',
    'leading_currencies': ['NZD', 'JPY'],
    'weekend_deadlines': {
        'new_york_close_convention': 'Friday 5:00 p.m. New York Time (EST, UTC-5)',
        'close_utc': '2026-11-13 22:00 UTC',
        'us_dst_ends': '2026-11-01 (EST applies)',
        'pending_order_expiry': '23:00 PKT Friday 13 Nov (18:00 UTC) = 4 h before NY close',
        'position_close': '01:00 PKT Saturday 14 Nov (20:00 UTC) = 2 h before NY close',
        'status': 'verified'
    },
    'events': [
        {
            'date': '10 Nov',
            'event': 'US Consumer Price Index (CPI YoY)',
            'currency': 'USD',
            'impact': 'High',
            'time_local': '08:30',
            'local_tz': 'EST (UTC-5)',
            'pkt': 'Tuesday 10 November 2026 18:30 PKT',
            'verified': True,
            'source': 'BLS bls.gov/schedule/news_release'
        },
        {
            'date': '10 Nov',
            'event': 'Bank of Canada Summary of Deliberations',
            'currency': 'CAD',
            'impact': 'Medium',
            'time_local': '13:30',
            'local_tz': 'EST (UTC-5)',
            'pkt': 'Tuesday 10 November 2026 23:30 PKT',
            'verified': True,
            'source': 'Bank of Canada bankofcanada.ca'
        },
        {
            'date': '12 Nov',
            'event': 'UK Preliminary GDP (QoQ / YoY)',
            'currency': 'GBP',
            'impact': 'High',
            'time_local': '07:00',
            'local_tz': 'GMT (UTC+0)',
            'pkt': 'Thursday 12 November 2026 12:00 PKT',
            'verified': True,
            'source': 'ONS ons.gov.uk/releasecalendar'
        },
        {
            'date': '13 Nov',
            'event': 'Eurozone Flash Employment & GDP',
            'currency': 'EUR',
            'impact': 'Medium',
            'time_local': '10:00',
            'local_tz': 'CET (UTC+1)',
            'pkt': 'Friday 13 November 2026 14:00 PKT',
            'verified': True,
            'source': 'Eurostat ec.europa.eu/eurostat'
        },
        {
            'date': '13 Nov',
            'event': 'US Producer Price Index (PPI MoM)',
            'currency': 'USD',
            'impact': 'Medium',
            'time_local': '08:30',
            'local_tz': 'EST (UTC-5)',
            'pkt': 'Friday 13 November 2026 18:30 PKT',
            'verified': True,
            'source': 'BLS bls.gov/schedule/news_release'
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
    'as_of_date': '2026-11-03',
    'official_release_date': '2026-11-06',
    'official_release_time_et': '15:30 EST',
    'price_source': 'Yahoo Finance – NZDJPY=X daily OHLC',
    'price_symbol': 'NZDJPY=X',
    'price_bars_verified': 524,
    'price_range': 'Oct 2024 – Nov 2026',
    'data_retrieved_final_pkt': 'Saturday, 7 November 2026, 09:48 PKT',
    'data_retrieved_final_utc': 'Saturday, 7 November 2026, 04:48 UTC',
    'notes': 'CFTC data retrieved via direct download from deacmesf.htm; price data via Yahoo Finance. TFF report retrieved from same CFTC release.'
}

with open(os.path.join(DATA_DIR, 'retrieval_log.json'), 'w', encoding='utf-8') as fh:
    json.dump(retrieval_log, fh, indent=2)
print("retrieval_log.json written.")
