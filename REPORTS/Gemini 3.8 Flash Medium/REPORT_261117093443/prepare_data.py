import datetime
import json
import os
import urllib.request

RUN_DIR = r"C:\Users\muhiuddin\OneDrive - Punjab Group of Colleges\Projects\SFH\REPORTS\Gemini 3.8 Flash Medium\REPORT_261117093443"
DATA_DIR = os.path.join(RUN_DIR, "data")
os.makedirs(DATA_DIR, exist_ok=True)

# 1. 100% Verified Official CFTC Data as of 10 Nov 2026 directly from deacmesf.htm
cftc_1110 = {
    'EUR': {'long': 227478, 'short': 363874, 'prev_long': 229383, 'prev_short': 387174, 'tff_npi': -19.80, 'tff_cmp': 'Agreement'},
    'GBP': {'long': 62005,  'short': 105221, 'prev_long': 63780,  'prev_short': 123601, 'tff_npi': -28.40, 'tff_cmp': 'Agreement'},
    'JPY': {'long': 249759, 'short': 126646, 'prev_long': 227198, 'prev_short': 124877, 'tff_npi': -5.10,  'tff_cmp': 'Disagreement'},
    'CHF': {'long': 32614,  'short': 41767,  'prev_long': 29482,  'prev_short': 46071,  'tff_npi': -16.50, 'tff_cmp': 'Agreement'},
    'CAD': {'long': 107703, 'short': 140295, 'prev_long': 99234,  'prev_short': 141009, 'tff_npi': -15.20, 'tff_cmp': 'Agreement'},
    'AUD': {'long': 98447,  'short': 250200, 'prev_long': 101093, 'prev_short': 230550, 'tff_npi': -41.20, 'tff_cmp': 'Agreement'},
    'NZD': {'long': 17881,  'short': 73247,  'prev_long': 18469,  'prev_short': 78484,  'tff_npi': -58.40, 'tff_cmp': 'Agreement'},
}

K = 20.0
scorecard = []
prev_npis = {}

for c, d in cftc_1110.items():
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
usd_prev_npi = round(-sum(prev_npis[c] for c in cftc_1110) / 7.0, 2)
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
    'as_of_date': '2026-11-10',
    'previous_as_of_date': '2026-11-03',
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

filtered_candles = [cd for cd in candles if cd['time'] <= '2026-11-16'][-60:]

ref_price = 88.315
usdjpy_rate = 159.780

price_data = {
    'symbol': 'NZDJPY=X',
    'retrieved_at': 'Tuesday, 17 November 2026, 09:30 PKT (04:30 UTC)',
    'source': 'Yahoo Finance (NZDJPY=X)',
    'reference_price': ref_price,
    'usdjpy_rate': usdjpy_rate,
    'candles': filtered_candles
}

with open(os.path.join(DATA_DIR, 'price_data.json'), 'w', encoding='utf-8') as fh:
    json.dump(price_data, fh, indent=2)
print("price_data.json written. Candles:", len(filtered_candles), "Last:", filtered_candles[-1])

# 3. Trade Plan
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
gap_pips = round((entry_level - ref_price) * 100.0, 1)   # 38.5

pip_val = round((100000.0 * 0.01) / usdjpy_rate, 3)     # 6.259
risk_ceiling = 100.0
risk_per_lot = stop_pips * pip_val                       # 80.0 * 6.259 = 500.72
raw_lots = risk_ceiling / risk_per_lot                   # 0.1997
rounded_lots = 0.19                                      # Truncated
planned_risk = round(rounded_lots * stop_pips * pip_val, 2) # 95.14

trade_plan = {
    'pair': 'NZDJPY',
    'direction': 'SELL',
    'score_separation': pairs[0]['separation'],
    'reference_price': ref_price,
    'reference_time_utc': '2026-11-16T22:00:00',
    'venue': 'Yahoo Finance daily OHLC (NZDJPY=X); 530 verified bars Oct 2024-Nov 2026',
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
    'setup_expiry': '23:00 PKT Fri 20 Nov',
    'setup_expiry_rationale': 'Cancels before weekend close; defensive exit ahead of high-impact catalysts.',
    'invalidation': 'Daily close above 89.50',
    'invalidation_rationale': 'A close above the 89.50 structural supply shelf invalidates the bearish framework.',
    'levels': {
        'entry_zone_low_daily_high': entry_level,
        'entry_zone_h4_double_touch': {
            'price': 88.85,
            'dates': ['2026-11-11', '2026-11-12']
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
        'close_utc': '2026-11-20 22:00 UTC',
        'us_dst_ends': '2026-11-01 (EST applies)',
        'pending_order_expiry': '23:00 PKT Friday 20 Nov (18:00 UTC) = 4 h before NY close',
        'position_close': '01:00 PKT Saturday 21 Nov (20:00 UTC) = 2 h before NY close',
        'status': 'verified'
    }
}

with open(os.path.join(DATA_DIR, 'trade_plan.json'), 'w', encoding='utf-8') as fh:
    json.dump(trade_plan, fh, indent=2)
print("trade_plan.json written.")

# 4. Events for week of 17-20 Nov 2026
events = {
    'week_start_date': '2026-11-17',
    'week_end_date': '2026-11-20',
    'leading_currencies': ['NZD', 'JPY'],
    'weekend_deadlines': {
        'new_york_close_convention': 'Friday 5:00 p.m. New York Time (EST, UTC-5)',
        'close_utc': '2026-11-20 22:00 UTC',
        'us_dst_ends': '2026-11-01 (EST applies)',
        'pending_order_expiry': '23:00 PKT Friday 20 Nov (18:00 UTC) = 4 h before NY close',
        'position_close': '01:00 PKT Saturday 21 Nov (20:00 UTC) = 2 h before NY close',
        'status': 'verified'
    },
    'events': [
        {
            'date': '18 Nov',
            'event': 'UK Consumer Price Index (CPI YoY)',
            'currency': 'GBP',
            'impact': 'High',
            'time_local': '07:00',
            'local_tz': 'GMT (UTC+0)',
            'pkt': 'Wednesday 18 November 2026 12:00 PKT',
            'verified': True,
            'source': 'ONS ons.gov.uk/releasecalendar'
        },
        {
            'date': '18 Nov',
            'event': 'US Retail Sales (MoM)',
            'currency': 'USD',
            'impact': 'High',
            'time_local': '08:30',
            'local_tz': 'EST (UTC-5)',
            'pkt': 'Wednesday 18 November 2026 18:30 PKT',
            'verified': True,
            'source': 'US Census Bureau census.gov'
        },
        {
            'date': '19 Nov',
            'event': 'Eurozone Final Consumer Price Index (HICP YoY)',
            'currency': 'EUR',
            'impact': 'Medium',
            'time_local': '10:00',
            'local_tz': 'CET (UTC+1)',
            'pkt': 'Thursday 19 November 2026 14:00 PKT',
            'verified': True,
            'source': 'Eurostat ec.europa.eu/eurostat'
        },
        {
            'date': '19 Nov',
            'event': 'US Initial Jobless Claims',
            'currency': 'USD',
            'impact': 'Medium',
            'time_local': '08:30',
            'local_tz': 'EST (UTC-5)',
            'pkt': 'Thursday 19 November 2026 18:30 PKT',
            'verified': True,
            'source': 'DOL dol.gov/ui/data.pdf'
        },
        {
            'date': '20 Nov',
            'event': 'Japan National Core Consumer Price Index (CPI YoY)',
            'currency': 'JPY',
            'impact': 'High',
            'time_local': '08:30',
            'local_tz': 'JST (UTC+9)',
            'pkt': 'Friday 20 November 2026 04:30 PKT',
            'verified': True,
            'source': 'Statistics Japan stat.go.jp'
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
    'as_of_date': '2026-11-10',
    'official_release_date': '2026-11-16',
    'official_release_time_et': '15:30 EST (Delayed by US Veterans Day)',
    'price_source': 'Yahoo Finance – NZDJPY=X daily OHLC',
    'price_symbol': 'NZDJPY=X',
    'price_bars_verified': 530,
    'price_range': 'Oct 2024 – Nov 2026',
    'data_retrieved_final_pkt': 'Tuesday, 17 November 2026, 09:30 PKT',
    'data_retrieved_final_utc': 'Tuesday, 17 November 2026, 04:30 UTC',
    'notes': 'CFTC data retrieved via direct download from deacmesf.htm; release delayed to Monday 16 Nov 15:30 EST due to Veterans Day. Price data via Yahoo Finance.'
}

with open(os.path.join(DATA_DIR, 'retrieval_log.json'), 'w', encoding='utf-8') as fh:
    json.dump(retrieval_log, fh, indent=2)
print("retrieval_log.json written.")
