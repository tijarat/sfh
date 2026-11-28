# TOKENS — what changes each week, and what never changes

The six-page PDF is produced by one frozen file, `master_6page.html`. A weekly run
never edits that file and never re-draws anything. It only replaces the values in
`tokens.json`, then runs `build_pdf.py`, which fills the template, prints it with
Microsoft Edge, measures every page against `geometry_spec.json`, and refuses to
finish if anything moved or if any slot is still empty.

---

## 1. FROZEN TEXT — change only in master_6page.html, never in tokens.json

These strings are hardcoded in the template, in the order they appear. Changing one
means editing that one line in the HTML; the position around it cannot shift.

| Where | Frozen string |
|---|---|
| Cover, super-header | STOCKFOREXHUB.COM RESEARCH DESK |
| Cover, title | Weekly Forex COT Outlook |
| Cover, subtitle lines 1–2 | Institutional Positioning, Eight-Currency Strength Model & / the Weekly Trade Plan |
| Cover, metadata box labels | Publication Date: / COT As-Of Date: / Official Release: / Data Retrieved: / Research Analysts: / Market Universe: / Leading Candidate: |
| Cover, box title | REPORT DETAILS |
| Cover, callout heading | THE WEEK AHEAD: PREPARE BEFORE MONDAY |
| Cover, callout body | The best market decisions begin before the start of week. Understand where speculative positioning stands, identify the gaining or losing momentums, and prepare your scenarios before the market presents its next opportunity. Before Monday’s session begins, have this report on your desk with a cup of coffee—whether you’re a trader, analyst, or finance professional. |
| Cover, prepared-by | Prepared by StockForexHub.com Research Desk |
| Cover, disclaimer | COT data reflects delayed futures positioning reported by market participants. This report is prepared for analytical, quantitative, and educational purposes only and does not constitute individual investment advice. |
| Pages 2–6, running header | STOCKFOREXHUB.COM · Weekly Forex COT Outlook & Quantitative Currency Strength · {{publication date}} |
| Pages 2–6, footer left | Financial Research | For Educational & Analytical Purposes Only |
| Pages 2–6, footer right | Page N of 6 |
| Page 2 | Section 1. Executive Summary & Market Direction / STRONGEST CURRENCY / WEAKEST CURRENCY / PRIMARY MODEL BIAS / Section 2. Eight-Currency Strength Scorecard / 11 column headers / Chart 1 title |
| Page 3 | Section 3. Weekly Institutional Positioning Dynamics / Section 4. TFF Leveraged Funds Comparison / Chart 2 title |
| Page 4 | Section 5. Complete 28-Pair Valuation Matrix & Separation Rankings / 6 column headers / Chart 3 title |
| Page 5 | Section 6. Leading Pair Technical Analysis / 9 trade-plan row labels / Section 7. Position-Sizing Example / Chart 4 title |
| Page 6 | Section 8. Upcoming High-Impact Economic Events / Section 9. Mandatory Weekend-Gap Risk Protocol / Section 10. Methodology Limitations & Risk Disclosure |

Section headings, column headers and row labels are frozen so a typo in one week's
run cannot become a layout change in the next.

---

## 2. TOKENS — the only values a weekly run replaces

`make_tokens.py` fills this file from the validated model outputs, so nothing is
retyped by hand. `tokens.json` holds:

### meta (12 values)
| Token | Example | Source |
|---|---|---|
| `publication_date` | Saturday, 24 October 2026 | official release date + 1 calendar day |
| `as_of_label` | 20 October 2026 (Tuesday Snapshot) | CFTC positions-as-of date |
| `as_of_iso` / `previous_as_of_iso` | 2026-10-20 / 2026-10-13 | the two CFTC weeks |
| `release_label` | Friday, 23 October 2026, 15:30 EDT | CFTC publication |
| `retrieved_label` | Saturday, 24 October 2026, 12:56 PKT (07:56 UTC) | verified retrieval log, never the build time |
| `analysts` | Naveed Najum, Muhiuddin, Nabi Ahmad Khan | publisher |
| `universe` | Eight Currencies … & 28 Pairs | fixed model definition |
| `lead_direction` / `lead_pair` | SELL / NZDJPY | rank-1 pair, mechanically selected |
| `lead_separation` | 65.06 | rank-1 separation |
| `strongest` / `strongest_score` | JPY / 20.23 | final score, rank 1 |
| `weakest` / `weakest_score` | NZD / -44.84 | final score, rank 8 |

### scorecard — 8 rows, 11 displayed fields
`rank, label, legacy_long, legacy_short, current_npi, previous_npi, delta_npi, c2, final, tff_npi, tff_cmp`
Synthetic USD carries `label: "Synthetic USD"` and `N/A` for contract counts and TFF.

### pairs — 28 rows, 6 displayed fields
`rank, pair, base ("NZD (-44.84)"), quote ("JPY (20.23)"), sep ("65.06"), dir ("SELL")`
Ranked from highest separation to lowest; all 28 appear exactly once.

### plan — the trade-plan table
`pair, direction, price, price_time, venue, order_type, entry_zone, entry, stop, tp1, tp2,
stop_pips, tp1_pips, tp2_pips, rr1, rr2, account, risk_pct, risk_budget, pip_value, lots,
risk_actual, usd_jpy`

### plan_rows — the nine displayed rows, in frozen label order
Nine entries of `{v: "Specification & Level", j: "Structural Justification"}`. The row
labels themselves are frozen in `master_6page.html`; a weekly run supplies only `v` and
`j`. `make_tokens.py` derives all nine from `trade_plan.json` and `weekend_deadlines`
(invalidation and expiry included), so none are left blank. Keep each cell short enough
to stay inside its column: the table is fixed at 10 pt and a wrapped row consumes page-5
space needed by Section 7.

### events — one row per verified calendar item
`when_pkt, event, currency, impact, verified, source`
`verified: false` prints the row in muted red with the reason, never as a scheduled time.

### weekend — the Section 9 protocol
`new_york_close_convention, close_utc, us_dst_ends, pending_order_expiry, position_close, status`

### charts — four PNG paths, rendered into fixed 150 × 42 mm boxes
Charts are generated each week by Python at 1500 × 420 px (a 25:7 canvas matching the
box) from the validated data. The template fixes where they sit and `object-fit:contain`
letterboxes any mismatch, so a taller or shorter image cannot move the page — but a
non-matching aspect ratio wastes box height. File 3 sets no chart size; 42 mm is the
largest height that lets page 5 hold its mandated content.

### prose — the written analysis, one slot per section
`s1 … s10`, with the word ceilings file 3 sets (`prose_limits`). Empty slots fail the
build. This is the only part of the report that legitimately changes length, and the
gate checks each block stays inside its box.

---

## 3. Weekly run order

1. `python run_report.py --new --model "<full model name and version>"` — creates this
   run's folder `REPORTS\<MODEL>\REPORT_<ts>\` with `data\` and `charts\`.
2. Validate the CFTC data and compute the scores (files 1–2 rules), writing them into
   that run's `data\` only.
3. `python run_report.py --run <run folder>` — `charts.py` draws the four 1500 × 420
   PNGs into `<run>\charts\`, then `make_tokens.py --data <run>\data --out
   <run>\tokens.json` fills every numeric token, `plan_rows` and `events` from that
   folder only. No path is built in: a run reads its own data and nothing else. If any
   prose slot is empty the command lists the slots and exits 2 without rendering.
4. Write the prose slots `s1 … s10` in `<run>\tokens.json`.
5. Run the same `--run` command. `make_tokens.py` keeps the prose already written, then
   `build_pdf.py --tokens <run>\tokens.json --charts-dir <run> --out
   <run>\report.pdf` runs spec lock → fill → render → measure → gate. Charts are
   resolved inside `<run>\charts\`.
6. Exit 0 means every check passed and the six 910 × 1287 JPGs are in `<run>\`; on any
   failure nothing is captured and the full gate output is in `<run>\qa\gate_checks.txt`.

`run_report.py` is the only entry point a weekly run needs; `charts.py` (150 × 42 mm
figures at 254 dpi, so a 7 pt label in the image is 7 pt on paper) and
`make_tokens.py` are its steps and can still be run alone for debugging.

`build_pdf.py` stops before rendering on any missing input — empty prose slot, blank
trade-plan cell, missing `sources_line`, unknown token or missing chart — and exits
non-zero on any failed check, so a run cannot quietly ship a drifted page. `--filler`
substitutes worst-case prose and demo values for a layout proof only.

Before step 5 the build checks `spec_fingerprint.json`: if any file in `REPORT PROMPT`
changed since the last accepted review, it stops and lists the changed files. Update
the HTML/scripts to match the new wording, then `python spec_sync.py --accept --note
"<what changed>"`. See `AGENT_RULES.md` §1A.

`gate_layout.py` is the conformance gate: geometry (every anchored edge, clearance and
chart box against `geometry_spec.json`) plus font names, palette, type sizes, the ten
frozen section headings, per-page header/footer text and leftover `{{tokens}}`. Its
data-derived checks read the run's `tokens.json` — the pale-blue/pale-red highlight
rows and the rank-1 pair — so a new week's leaders are verified, not last week's. It
takes the tokens as a second argument when run alone:
`python gate_layout.py <run>\report.pdf <run>\tokens.json`. A run is not finished while
it reports any failure.

`AGENT_RULES.md` is the one-page brief to give an agent that will produce the PDF.

---

## 4. Geometry — fixed, calibrated once

Every page-anchor position lives in the `:root` block at the top of
`master_6page.html` as a snapped base `top` plus a `*-dy` paint-time nudge. Do not move
an anchor by editing a rule elsewhere; edit the variable. `calibrate.py` measures a
rendered proof, computes the signed nudge for each anchor against `geometry_spec.json`
and rewrites the `*-dy` values until every anchor is within 0.09 mm. Run it only after
editing the master, then re-run `measure_layout.py` to confirm 0 failures.
