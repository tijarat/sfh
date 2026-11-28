# PYTHON SOURCE RECORD — 24 October 2026

Deliverable B of `2. Instructions.txt` section 20. Every script below was executed in this run;
none is an unexecuted draft. The frozen layout scripts (`SFH_COT_LAYOUT/*.py`) are referenced, not
copied, because the weekly run may not modify or re-create them.

## Scripts in this run (`code/`)

| File | Role | Executed | Evidence |
|---|---|---|---|
| `retrieve_cot.py` | Downloads the CFTC Legacy and TFF futures-only ZIPs for the 20 and 13 October report dates and scores the eight-currency model | Yes | `data/raw/deacot2026.zip`, `data/raw/fut_fin_txt_2026.zip`, `data/model_scores.json` |
| `retrieve_prices.py` | Fetches NZDJPY OHLC and USDJPY conversion from Yahoo Finance (Kraken unreachable from this host) and writes `data/price_data.json` | Yes | `data/price_data.json` (symbol NZDJPY=X, latest 89.399 at 2026-10-23T21:29:27Z) |
| `tff_breakdown.py` | Parses the TFF ZIP into Dealer / Asset Manager / Leveraged Funds NPIs for current and previous weeks | Yes | `data/tff_breakdown.json` (7 currencies, three categories, deltas) |
| `build_candles.py` | Builds H4 and 21:00-UTC FX-day candles from the Yahoo 60-minute series and derives swing highs, swing lows and structural touch levels | Yes | `data/candles_analysis.json` (4,188 H4 bars, 574 daily bars, touch counts) |
| `daily_sessions.py` | Aggregates H4 bars into 21:00-UTC-anchored daily sessions for chart 4, keeps sessions with at least five bars and a 17:00 bar, merges the final close tick | Yes | 718 sessions in `data/price_data.json["candles"]`, last close 89.399 on 2026-10-23 |
| `chart_input.py` | Superseded first attempt at the daily series; retained for the audit trail, not used in the final build | Yes (superseded) | Replaced because the vendor daily series drops Monday sessions |
| `fill_prose.py` | Writes the ten editorial prose slots into `tokens.json` and corrects three generated table cells | Yes | Printed word counts: S1 198, S3 107, S4 88, S5 114, S6 94, S7 61, S8 103, S9 82, S10 136 |
| `make_csv.py` | Emits the 8-currency and 28-pair CSV from the validated model output | Yes | `StockForexHub_Weekly_COT_Outlook_2026-10-24.csv` (asserts 8 currencies, 28 unique pairs, rank 1 = NZDJPY) |

## Frozen project scripts used (not modified)

| File | Role |
|---|---|
| `SFH_COT_LAYOUT/charts.py` | Renders charts 1-4 to 1500x420 PNG from the run's data folder |
| `SFH_COT_LAYOUT/make_tokens.py` | Builds `tokens.json` from the run's JSON inputs (rows, tables, meta, plan) |
| `SFH_COT_LAYOUT/build_pdf.py` | Substitutes tokens into `master_6page.html`, prints to PDF with Edge, then runs the gate |
| `SFH_COT_LAYOUT/gate_layout.py` | Geometry and content conformance gate |
| `SFH_COT_LAYOUT/measure_layout.py` | Measurement helpers behind the gate |
| `SFH_COT_LAYOUT/run_report.py` | `capture_jpgs()` used to write the six 910x1287 page images |

## Execution order in this run

1. `python code/fill_prose.py --tokens tokens.json`
2. `python SFH_COT_LAYOUT/build_pdf.py --tokens tokens.json --charts-dir <run> --out <run>/report.pdf`
   (gate: 0 failing checks, 25 content checks, 0 failures)
3. `run_report.capture_jpgs(report.pdf, <run>)` -> `page_1.jpg` ... `page_6.jpg`, each 910x1287
4. `python code/make_csv.py --data data --out StockForexHub_Weekly_COT_Outlook_2026-10-24.csv`

The two open cover deviations in `qa/PDF_CONFORMANCE_2026-10-24.md` are properties of
`master_6page.html` and were deliberately not patched from this run.

`data/trade_plan.json`, `data/events.json` and `data/retrieval_log.json` were assembled with inline
Python while the price levels, calendar entries and file timestamps were being verified, so no
standalone script was retained for them. Their derivation is recorded in the files themselves:
each level carries its touch count, dates and note, each event carries its source string and
verification flag, and the retrieval log records the per-source file time that fixes the
17:24:31 PKT retrieval stamp.
