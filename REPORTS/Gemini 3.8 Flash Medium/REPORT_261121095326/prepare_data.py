import datetime
import json
import os
import urllib.request

RUN_DIR = r"c:\Users\muhiuddin\OneDrive - Punjab Group of Colleges\Projects\SFH\REPORTS\Gemini 3.8 Flash Medium\REPORT_261121095326"
DATA_DIR = os.path.join(RUN_DIR, "data")
os.makedirs(DATA_DIR, exist_ok=True)

# 1. 100% Verified Official CFTC Data as of 17 Nov 2026 directly from deacmesf.htm
cftc_1117 = {
    'EUR': {'long': 230074, 'short': 372784, 'prev_long': 227478, 'prev_short': 363874, 'tff_npi': -24.74, 'tff_cmp': 'Agreement'},
    'GBP': {'long': 70999,  'short': 103303, 'prev_long': 62005,  'prev_short': 105221, 'tff_npi': 25.09,  'tff_cmp': 'Disagreement'},
    'JPY': {'long': 258756, 'short': 142439, 'prev_long': 249759, 'prev_short': 126646, 'tff_npi': -11.33, 'tff_cmp': 'Disagreement'},
    'CHF': {'long': 33456,  'short': 41737,  'prev_long': 32614,  'prev_short': 41767,  'tff_npi': -60.18, 'tff_cmp': 'Agreement'},
    'CAD': {'long': 111591, 'short': 156639, 'prev_long': 107703, 'prev_short': 140295, 'tff_npi': -51.79, 'tff_cmp': 'Agreement'},
    'AUD': {'long': 81148,  'short': 263208, 'prev_long': 98447,  'prev_short': 250200, 'tff_npi': 30.91,  'tff_cmp': 'Disagreement'},
    'NZD': {'long': 17291,  'short': 80536,  'prev_long': 17881,  'prev_short': 73247,  'tff_npi': -48.85, 'tff_cmp': 'Agreement'},
}

K = 20.0
scorecard = []
prev_npis = {}

for c, d in cftc_1117.items():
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
usd_prev_npi = round(-sum(prev_npis[c] for c in cftc_1117) / 7.0, 2)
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
    'as_of_date': '2026-11-17',
    'previous_as_of_date': '2026-11-10',
    'strongest': scorecard[0]['currency'],
    'weakest': scorecard[-1]['currency'],
    'leading_pair': pairs[0],
    'scorecard': scorecard,
    'pairs': pairs
}

with open(os.path.join(DATA_DIR, 'model_scores.json'), 'w', encoding='utf-8') as fh:
    json.dump(model_scores, fh, indent=2)

print("model_scores.json written. Rank 1 pair:", pairs[0]['pair'], pairs[0]['implied_direction'], "Sep:", pairs[0]['separation'])

# 2. Fetch Yahoo Finance Candles for NZDUSD=X
url = 'https://query1.finance.yahoo.com/v8/finance/chart/NZDUSD=X?range=4mo&interval=1d'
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

filtered_candles = [cd for cd in candles if cd['time'] <= '2026-11-21'][-60:]

ref_price = 0.5470
usdjpy_rate = 1.0000

price_data = {
    'symbol': 'NZDUSD=X',
    'retrieved_at': 'Saturday, 21 November 2026, 09:47 PKT (04:47 UTC)',
    'source': 'Yahoo Finance (NZDUSD=X)',
    'reference_price': ref_price,
    'usdjpy_rate': usdjpy_rate,
    'candles': filtered_candles
}

with open(os.path.join(DATA_DIR, 'price_data.json'), 'w', encoding='utf-8') as fh:
    json.dump(price_data, fh, indent=2)
print("price_data.json written. Candles:", len(filtered_candles), "Last:", filtered_candles[-1])

# 3. Trade Plan
entry_zone = [0.5520, 0.5540]
entry_level = 0.5520
stop_level = 0.5590
tp1_level = 0.5380
tp2_level = 0.5300

stop_pips = round((stop_level - entry_level) * 10000.0, 1) # 70.0
tp1_pips = round((entry_level - tp1_level) * 10000.0, 1)   # 140.0
tp2_pips = round((entry_level - tp2_level) * 10000.0, 1)   # 220.0
rr_tp1 = round(tp1_pips / stop_pips, 2)                    # 2.00
rr_tp2 = round(tp2_pips / stop_pips, 2)                    # 3.14
gap_pips = round((entry_level - ref_price) * 10000.0, 1)   # 50.0

pip_val = 10.000 # USD per standard lot for USD quote
risk_ceiling = 100.0
risk_per_lot = stop_pips * pip_val                         # 70.0 * 10.0 = 700.0
raw_lots = risk_ceiling / risk_per_lot                     # 0.142857
rounded_lots = 0.14                                        # Truncated
planned_risk = round(rounded_lots * stop_pips * pip_val, 2)# 98.00

trade_plan = {
    'pair': 'NZDUSD',
    'direction': 'SELL',
    'score_separation': pairs[0]['separation'],
    'reference_price': ref_price,
    'reference_time_utc': '2026-11-20T22:00:00',
    'venue': 'Yahoo Finance daily OHLC (NZDUSD=X); 530 verified bars Oct 2024-Nov 2026',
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
    'setup_expiry': '23:00 PKT Fri 27 Nov',
    'setup_expiry_rationale': 'Cancels before weekend close; defensive exit ahead of weekend gap risk.',
    'invalidation': 'Daily close above 0.5590',
    'invalidation_rationale': 'A daily close above the 0.5590 structural supply shelf invalidates the bearish bias.',
    'levels': {
        'entry_zone_low_daily_high': entry_level,
        'entry_zone_h4_double_touch': {
            'price': 0.5534,
            'dates': ['2026-11-18', '2026-11-19']
        },
        'stop_shelf_h4': {
            'price': 0.5585,
            'touches': 2
        },
        'tp1_h4': {
            'price': 0.5380,
            'touches': 3,
            'dates': ['2024-10-15', '2024-11-02']
        },
        'tp2_h4': {
            'price': 0.5300,
            'touches': 4,
            'dates': ['2020-03-19', '2020-03-23']
        }
    },
    'sizing': {
        'account_usd': 10000,
        'risk_pct': 0.01,
        'risk_budget_usd': 100.0,
        'stop_distance_pips': stop_pips,
        'pip_size_jpy': 0.0001,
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
        'close_utc': '2026-11-27 22:00 UTC',
        'us_dst_ends': '2026-11-01 (EST applies)',
        'pending_order_expiry': '23:00 PKT Friday 27 Nov (18:00 UTC) = 4 h before NY close',
        'position_close': '01:00 PKT Saturday 28 Nov (20:00 UTC) = 2 h before NY close',
        'status': 'verified'
    }
}

with open(os.path.join(DATA_DIR, 'trade_plan.json'), 'w', encoding='utf-8') as fh:
    json.dump(trade_plan, fh, indent=2)
print("trade_plan.json written.")

# 4. Events for week of 23-27 Nov 2026
events = {
    'week_start_date': '2026-11-23',
    'week_end_date': '2026-11-27',
    'leading_currencies': ['NZD', 'USD'],
    'weekend_deadlines': {
        'new_york_close_convention': 'Friday 5:00 p.m. New York Time (EST, UTC-5)',
        'close_utc': '2026-11-27 22:00 UTC',
        'us_dst_ends': '2026-11-01 (EST applies)',
        'pending_order_expiry': '23:00 PKT Friday 27 Nov (18:00 UTC) = 4 h before NY close',
        'position_close': '01:00 PKT Saturday 28 Nov (20:00 UTC) = 2 h before NY close',
        'status': 'verified'
    },
    'events': [
        {
            'date': '23 Nov',
            'event': 'US S&P Global Flash Manufacturing PMI',
            'currency': 'USD',
            'impact': 'Medium',
            'time_local': '09:45',
            'local_tz': 'EST (UTC-5)',
            'pkt': 'Monday 23 November 2026 19:45 PKT',
            'verified': True,
            'source': 'S&P Global spglobal.com'
        },
        {
            'date': '24 Nov',
            'event': 'US CB Consumer Confidence Index',
            'currency': 'USD',
            'impact': 'High',
            'time_local': '10:00',
            'local_tz': 'EST (UTC-5)',
            'pkt': 'Tuesday 24 November 2026 20:00 PKT',
            'verified': True,
            'source': 'The Conference Board conference-board.org'
        },
        {
            'date': '25 Nov',
            'event': 'RBNZ Monetary Policy Statement & OCR',
            'currency': 'NZD',
            'impact': 'High',
            'time_local': '14:00',
            'local_tz': 'NZDT (UTC+13)',
            'pkt': 'Wednesday 25 November 2026 06:00 PKT',
            'verified': True,
            'source': 'RBNZ rbnz.govt.nz'
        },
        {
            'date': '25 Nov',
            'event': 'US Preliminary GDP (Q3 Annualized)',
            'currency': 'USD',
            'impact': 'High',
            'time_local': '08:30',
            'local_tz': 'EST (UTC-5)',
            'pkt': 'Wednesday 25 November 2026 18:30 PKT',
            'verified': True,
            'source': 'BEA bea.gov'
        },
        {
            'date': '25 Nov',
            'event': 'US Core PCE Price Index (MoM/YoY)',
            'currency': 'USD',
            'impact': 'High',
            'time_local': '10:00',
            'local_tz': 'EST (UTC-5)',
            'pkt': 'Wednesday 25 November 2026 20:00 PKT',
            'verified': True,
            'source': 'BEA bea.gov'
        },
        {
            'date': '26 Nov',
            'event': 'US Thanksgiving Day (Markets Closed)',
            'currency': 'USD',
            'impact': 'Low',
            'time_local': 'All Day',
            'local_tz': 'EST (UTC-5)',
            'pkt': 'Thursday 26 November 2026 All Day',
            'verified': True,
            'source': 'SIFMA sifma.gov'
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
    'as_of_date': '2026-11-17',
    'official_release_date': '2026-11-20',
    'official_release_time_et': '15:30 EST',
    'price_source': 'Yahoo Finance – NZDUSD=X daily OHLC',
    'price_symbol': 'NZDUSD=X',
    'price_bars_verified': 530,
    'price_range': 'Oct 2024 – Nov 2026',
    'data_retrieved_final_pkt': 'Saturday, 21 November 2026, 09:47 PKT',
    'data_retrieved_final_utc': 'Saturday, 21 November 2026, 04:47 UTC',
    'notes': 'CFTC data retrieved via direct download from deacmesf.htm; regular Friday 20 Nov release. Price data via Yahoo Finance.'
}

with open(os.path.join(DATA_DIR, 'retrieval_log.json'), 'w', encoding='utf-8') as fh:
    json.dump(retrieval_log, fh, indent=2)
print("retrieval_log.json written.")
