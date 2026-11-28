# PDF CONFORMANCE RECORD — 24 October 2026

Run folder: `REPORTS/Qoder Agent (undisclosed)/REPORT_261024171357/`
Model: Qoder Agent (model name/version not disclosed by the user; folder label used as authorised)
PDF under test: `report.pdf` (6 pages, A4)
Spec under test: `REPORT PROMPT/3. PDF Format.txt` (v2.0, Editorially Consolidated)
Renderer: `SFH_COT_LAYOUT/build_pdf.py` + `master_6page.html` + this run's `tokens.json`
Automated gate output: `qa/gate_checks.txt` — 0 failing geometry checks, 25 content checks, 0 failures.
Text evidence: `qa/text_dump.txt`. Visual evidence: `qa/view_p*.png`, `qa/zoom_*.png`.
Measurement method: PyMuPDF span and drawing extraction in millimetres (1 mm = 2.835 pt), plus the
gate's own measurements. Positions of text are given as ink/cap top; a text bounding-box top is
never used as a substitute for a cap top.

Result summary: 2 FAIL lines, both inherited from the frozen master and both on the Page 1 metadata
box; every other checked line passes. The two failures cannot be corrected inside a weekly run
without editing `master_6page.html`, which the frozen-layout rule forbids. See "Deviations".

---

## A. GLOBAL EDITORIAL RULES (spec lines 10-27)

| # | Expected | Observed | Result |
|---|---|---|---|
| 1 | Financially literate retail register, precise and evidence-led | Body text is plain English with figures tied to the tables; no jargon-only passages | PASS |
| 2 | Every paragraph, table, chart adds new information; no repeated figures | Section 8 duplication removed (BoJ stand-aside stated once, not in prose and again in prose); no section restates a table in full | PASS |
| 3 | No padding to word counts; ranges are ceilings | Counts: S1 198, S3 107+bullets, S4 88, S5 114+bullets, S6 94+bullets, S7 61, S8 103, S9 82, S10 136 | PASS |
| 4 | Separate fact, model output, interpretation, uncertainty | Chart 1 note "Model output, not a price forecast"; Section 10 discloses delays, proxy and unvalidated K | PASS |
| 5 | Identical validated values throughout | 65.06 / 89.399 / 89.56 / 90.02 / 88.70 / 88.28 / 0.34 / 99.74 identical on cover, pages 2-6 and CSV | PASS |
| 6 | No invented data; unavailable data labelled | Chart 4 uses verified daily OHLC; BoJ time "not published"; no unverified event given a time | PASS |
| 7 | Focus on the coming trading week | Sections 3-9 address the 26-30 October week only | PASS |
| 8 | Approved methodology unchanged (weights, K=20, C3=0, Method 1A) | Section 10 states K = 20, C3 = 0.00, equal-weighted synthetic USD; scorecard C2 uses ΔNPI/20 | PASS |
| 9 | Leading pair is mechanical #1; TA cannot replace it | Cover, Sections 1, 5 and 6 all use NZDJPY, separation 65.06 | PASS |
| 10 | If no defensible entry: "No valid entry at the time of analysis" | Cover card "limit order, not filled"; Section 1 "No valid entry is available at the time of analysis"; order status "unfilled" | PASS |
| 11 | Do not repeat full disclaimer/formula/rankings in prose | Scorecard and 28-pair table are not narrated row by row; disclaimer appears once (page 6) plus the approved short cover note | PASS |
| 12 | Four dates reported distinctly; no sample dates | Publication 24 Oct; as-of 20 Oct; release 23 Oct 15:30 EDT; retrieval 24 Oct 17:24 PKT (12:24 UTC) | PASS |
| 13 | Headers/footers pages 2-6 only; page 1 none | Page 1 text has no running header, footer or page number; pages 2-6 carry both | PASS |
| 14 | Footer left/right text, "Page 6 of 6" | Gate: p2-p6 header and footer text PASS for all five pages | PASS |
| 15 | Approved palette; readable, compact tables | Gate: "colours inside the approved palette" PASS; "no text below 7.0 pt" PASS (smallest 7.2 pt chart note) | PASS |
| 16 | Exact approved cover text and positions | Page 1 block below; 2 geometry deviations recorded there | FAIL (2 lines) |
| 17 | Charts generated programmatically and embedded as images | Four embedded 1500x420 px raster charts at 150x42 mm; no text diagrams | PASS |
| 18 | No fabricated candles; synthetic USD labelled | Chart 4 built from 60 verified daily sessions ending 23 Oct 2026; "Synthetic USD" used in scorecard, chart 1 and chart 2 | PASS |

## B. PAGE 1 — DEDICATED COVER (spec lines 30-127)

| Line | Expected | Observed | Result |
|---|---|---|---|
| 32 | No running header, footer or page number | Page 1 spans contain neither "STOCKFOREXHUB.COM" header line, nor "Financial Research |", nor "Page 1 of 6" | PASS |
| 34 | Cover kept spacious | Content band 16.8-285.0 mm with deliberate 40-50 mm gaps between title, box and callout | PASS |
| 36 | No charts, TOC, biographies, promotional copy, duplicate risk paragraph | 0 images on page 1; single 2-line disclaimer; no extra sections | PASS |
| 38-40 | Super-header "STOCKFOREXHUB.COM RESEARCH DESK", Arial Bold 20 pt, #122E59, centred, top 18.0 mm | Arial-BoldMT 19.99 pt #122e59; centred (ink 32.17-177.83, centre 105.0); cap top 18.043 mm | PASS |
| 42-44 | Divider #122E59, 150 mm, centred, top 24.0 mm | 150.02 mm at x0 29.90 (centre 104.91), y 24.00 mm, fill #122E59 | PASS |
| 46-48 | Title "Weekly Forex COT Outlook", Arial Bold 28 pt #122E59 centred, top 65.0 mm | Arial-BoldMT 28.00 pt #122e59; ink 41.42-168.57 (centre 104.99); cap top 65.059 mm | PASS |
| 50-51 | Subtitle text, Arial Bold 14 pt black, centred | Arial-BoldMT 13.99 pt #000000, two runs: "Institutional Positioning, Eight-Currency Strength Model &" / "the Weekly Trade Plan" | PASS |
| 52-53 | Subtitle line 1 cap top 77.00 mm; line 2 cap top 82.50 mm | 77.055 mm and 82.474 mm | PASS |
| 55-72 | Metadata box: #122E59 outline, 165 mm, centred, top 97.0 mm, radius 5px, 3 mm side padding, 30%/70% columns, 12 pt label bold / 12 pt value regular | Outline 22.62-187.46 mm (164.84 mm, centre 105.04), top 97.13 mm, rounded corners, stroke #122E59; labels x0 25.76 mm (= box + 3.14 mm), bold 12 pt; values x0 73.30 mm (= 25.62 + 47.65, i.e. 30% of 158.84 mm inner width), regular 12 pt | PASS |
| 58 | 15 pt spacing between metadata rows; 14 pt inside a wrapped row | Row tops 109.84 / 115.13 / 120.42 / 125.71 / 131.00 / 136.29 / 146.88 mm = 15.00 pt apart. Wrapped "Market Universe" value lines are 136.29 and 141.59 mm apart = 15.02 pt, not 14 pt | FAIL |
| 59-60 | Fit box to content, about 12 pt padding top/bottom, no trailing blank space | Top padding 4.23 mm (12.0 pt); bottom 4.79 mm to box edge (13.6 pt including descender); no blank row after the last value | PASS |
| 73-74 | "REPORT DETAILS" Arial Bold 12 pt #122E59 centred | Arial-BoldMT 12.00 pt #122e59, ink 86.69-123.30 mm, centre 104.99 mm | PASS |
| 75-79 | Visible underline, #122E59, 0.6 pt, centred, width matched to the rendered title, 1.5 pt gap, not across the box | Line at y 107.32-107.58 mm, width 25.93 mm, centred, stroke #122E59; gap 0.96 mm below the text box. Rendered title width is 36.61 mm (103.8 pt), so the rule is 10.68 mm narrower than the title. Stroke rasterised at 0.75 pt rather than 0.6 pt | FAIL |
| 80-81 | Publication Date = verified release date + 1 calendar day, date only | Release Friday 23 October 2026 + 1 = "Saturday, 24 October 2026" | PASS |
| 83-84 | COT As-Of Date = official positions date + weekday | "20 October 2026 (Tuesday Snapshot)"; 20 Oct 2026 is a Tuesday; CFTC file dated 2026-10-20 | PASS |
| 86-87 | Official Release = verified date, time, timezone | "Friday, 23 October 2026, 15:30 EDT"; CFTC futures-only release timestamp in the downloaded file | PASS |
| 88-89 | Data Retrieved = actual retrieval timestamp with timezone | "Saturday, 24 October 2026, 17:24 PKT (12:24 UTC)"; from `data/retrieval_log.json`, basis is the 17:24:31 PKT write time of the last source file (e-Stat calendar), not the build clock | PASS |
| 90 | Research Analysts exact string | "Naveed Najum, Muhiuddin, Nabi Ahmad Khan" | PASS |
| 91 | Market Universe exact string | "Eight Currencies (USD, EUR, GBP, JPY, CHF, CAD, AUD, NZD) & 28 Pairs", wrapped after "AUD," | PASS |
| 92-102 | Leading Candidate: exactly two runs; run 1 bold, SELL red / BUY green; run 2 regular navy starting "(Score Separation:"; value 65.06 | Two runs: "SELL NZDJPY" Arial-BoldMT 12 pt #dc2626, then " (Score Separation: 65.06 Points)" ArialMT 12 pt #122e59; gate check "leading candidate is two runs, direction coloured" PASS | PASS |
| 104-112 | Light-blue callout: top 207.0 mm, height fit to content, 4 mm padding, #122E59 165 mm centred, radius 5px | Outline 22.62-187.46 mm, y 207.13-246.56 mm; heading 4.0 mm below the top edge; text ends 4.5 mm above the bottom edge | PASS |
| 113-114 | Heading "THE WEEK AHEAD: PREPARE BEFORE MONDAY", Arial Bold 12 pt #122E59 centred | Arial-BoldMT 12.00 pt #122e59, ink 55.21-154.78 mm, centre 105.0 mm | PASS |
| 115-117 | Approved callout text, Arial 12 pt #122E59 justified | Text matches the approved wording (apostrophes and em dash render correctly); ArialMT 12.00 pt #122e59; all lines end flush at 183.23 mm | PASS |
| 119-122 | "Prepared by StockForexHub.com Research Desk", Arial 12 pt #122E59 centred, 26 mm above the bottom | ArialMT 12.00 pt, ink 58.65-151.34 mm, bottom 271.04 mm (= 297 - 26.0) | PASS |
| 124-127 | Institutional disclaimer exact text, Arial 8 pt #122E59 centred, 12 mm above the bottom | ArialMT 7.99 pt #122e59, two centred lines, bottom 284.99 mm (= 297 - 12.0) | PASS |

## C. PAGE 2 — EXECUTIVE SUMMARY & CURRENCY SCORECARD (spec lines 130-170)

| Line | Expected | Observed | Result |
|---|---|---|---|
| 132-133 | Header left/centre/right; thin pale blue-gray divider below | Left "STOCKFOREXHUB.COM", centre "Weekly Forex COT Outlook & Quantitative Currency Strength", right "Saturday, 24 October 2026"; rule #dbeafe 190.24 mm at y 23.00 mm | PASS |
| 135-136 | "Section 1. Executive Summary & Market Direction", Arial Bold 16 pt navy | Arial-BoldMT 16.00 pt #122e59, cap top 29.072 mm | PASS |
| 137-139 | One or two paragraphs, about 180-220 words, justified, Arial 12 pt navy | Two paragraphs, 198 words, ArialMT 12 pt #122e59, justified (line ends at 200.00 mm) | PASS |
| 140-144 | State only: strongest/weakest with scores; #1 pair, direction, separation; key positioning change/conflict; whether an entry exists now | States JPY +20.23 and NZD -44.84; SELL NZDJPY 65.06; GBP improvement and TFF/Legacy conflict on JPY; "No valid entry is available at the time of analysis" | PASS |
| 145 | Do not reproduce the scorecard or formula | No row-by-row restatement and no formula in Section 1 | PASS |
| 147-151 | Three compact cards in one row; green/red accents by direction; neutral when no trade | Three cards at y 108.09-129.52 mm, 61.38 mm each; green, red and neutral gray left accents; SELL card uses neutral styling with "limit order, not filled" | PASS |
| 152 | Divider #122E59, 200 mm, centred | 200.02 mm at x0 5.03 mm, y 132.96 mm | PASS |
| 154-157 | Section 2 heading 16 pt; 11-column table in the approved order | Heading Arial-BoldMT 16.00 pt; table columns Rank, Currency, Legacy Long, Legacy Short, Current NPI (%), Previous NPI (%), Delta NPI, C2 Scaled, Final Score, TFF NPI (%), TFF Comparison | PASS |
| 158 | USD labelled "Synthetic USD"; N/A for non-applicable fields | Row 2 reads "Synthetic" / "USD" with N/A in both Legacy columns and both TFF columns | PASS |
| 159 | No C1 or C3 column | Columns stop at the approved eleven; C3 = 0.00 is disclosed in Section 10 only | PASS |
| 160 | Highest pale blue, lowest pale red | Gate colour probes on the JPY and NZD rows PASS | PASS |
| 161 | Consistent two-decimal precision | All percentages, deltas, C2 and final scores carry two decimals; lot counts carry thousands separators | PASS |
| 162 | Divider 200 mm centred | 200.02 mm at x0 5.03 mm, y 205.98 mm | PASS |
| 163-164 | Chart 1 title exact, Arial Bold 14 pt navy centred | "Chart 1: Eight-Currency Strength Scorecard — CFTC COT Model", Arial-BoldMT 14.0 pt #122e59 | PASS |
| 165-166 | Horizontal bars for all eight, sorted; green positive, red negative; value labels; zero line | 1500x420 px image; eight bars from JPY (+20.23) to NZD (-44.84); green/red; labelled values; zero reference | PASS |
| 167 | Axis "Final Currency Score"; context without predictive claim | Axis label present; note reads "higher = more bullish institutional positioning. Model output, not a price forecast." | PASS |
| 168 | Same values as scorecard; no second prose ranking | Bar values equal the Final Score column; no prose ranking below | PASS |
| 170 | Footer exact | "Financial Research | For Educational & Analytical Purposes Only" left, "Page 2 of 6" right | PASS |

## D. PAGE 3 — POSITIONING DYNAMICS & TFF (spec lines 172-205)

| Line | Expected | Observed | Result |
|---|---|---|---|
| 173 | Standard header and divider | Header trio present; pale rule at y 23.00 mm | PASS |
| 175-178 | Section 3 heading 16 pt; two paragraphs about 100-120 words, justified, 12 pt | Heading 16.00 pt; paragraphs total 107 words; ArialMT 12 pt; justified to 200.00 mm | PASS |
| 179-180 | Three bullets: Dealer, Institutional/AM, Leveraged funds | Three bullets, one per category, each with NZD and JPY values | PASS |
| 181-185 | Two or three most decision-relevant developments, verified components, synthetic USD labelled, material shift | NZD deterioration (longs -2,894, shorts +8,254), GBP improvement (longs +10,043, shorts -16,501), JPY gain (longs +8,930, shorts -10,741), CAD +7.62; synthetic USD "proxy" named; relative-strength link stated | PASS |
| 186 | Explain what changed and why it matters; no repetition of all eight NPIs | Four currencies discussed only; scorecard values are not restated in full | PASS |
| 187 | No "unprecedented", "capitulation", "record" | None of the banned terms appear; "largest" is used only for the current week's eight-currency comparison | PASS |
| 188 | Divider 200 mm centred | 200.02 mm at x0 5.03 mm, y 117.35 mm | PASS |
| 192-193 | Chart 2 title exact, 14 pt bold navy centred | "Chart 2: COT Positioning — Current vs Previous Reporting Week", Arial-BoldMT 14.0 pt #122e59 | PASS |
| 194-197 | Clustered bars, current vs previous, all eight, dates labelled, muted blue/navy, zero line, NPI axis, USD synthetic | 1500x420 px; eight currencies incl. "USD (Synthetic)"; legend "13 Oct (previous)" / "20 Oct (current)"; muted blue and navy; zero line and NPI (%) axis | PASS |
| 198 | Divider 200 mm centred | 200.02 mm at x0 5.03 mm, y 175.82 mm | PASS |
| 199-201 | Section 4 heading 16 pt; max about 120 words | Heading 16.00 pt; 88 words | PASS |
| 202-203 | Agreement, disagreement, unavailable data; focus on pair and extremes; no repetition of every TFF value | Four agreements, three disagreements and USD N/A named; leading-pair conflict and its execution consequence stated; only the seven relevant TFF figures are quoted | PASS |
| 204 | TFF supplementary and not reversible | "That conflict argues for the resting order and smaller size, not for reversing the Legacy ranking." | PASS |
| 205 | Footer exact | Present, "Page 3 of 6" | PASS |

## E. PAGE 4 — 28-PAIR MATRIX (spec lines 207-233)

| Line | Expected | Observed | Result |
|---|---|---|---|
| 208 | Standard header and divider | Present | PASS |
| 210-213 | Section 5 heading 16 pt; intro about 100-120 words, justified 12 pt | Heading 16.00 pt; intro 114 words; ArialMT 12 pt; justified | PASS |
| 214-215 | Exactly four decisive bullets | Four bullets, last one about next week's yen releases | PASS |
| 217 | Explain separation once and direction from relative scores | One explanation in the intro; not repeated later | PASS |
| 218 | Divider 200 mm centred | 200.02 mm at x0 5.03 mm, y 121.05 mm | PASS |
| 219-221 | All 28 pairs, ranked, two blocks, six columns | Two side-by-side blocks of 14 rows; Rank, Pair, Base (Score), Quote (Score), Sep., Direction (header abbreviated "Sep." for width) | PASS |
| 222 | Rank 1 highlighted; 28 unique pairs; correct notation and direction | Gate pale-blue probe on NZDJPY PASS; 28 distinct pairs; direction follows the stronger/weaker rule (spot-checked across all blocks) | PASS |
| 223 | No prose per row | Table only | PASS |
| 224 | Divider 200 mm centred | 200.02 mm at x0 5.03 mm, y 204.66 mm | PASS |
| 225-226 | Chart 3 title exact, 14 pt bold navy centred | "Chart 3: Leading Currency Pairs — Score Separation", Arial-BoldMT 14.0 pt #122e59 | PASS |
| 227-230 | Top eight, sorted, value and direction at bar end, red SELL / green BUY, axis label | Eight bars 65.06 SELL down to 33.13 SELL; GBPNZD 34.52 BUY in green; axis label present | PASS |
| 231 | Same values/directions as the table; no separate paragraph describing the top eight | Bar values match rows 1-8; no prose restatement | PASS |
| 233 | Footer exact | Present, "Page 4 of 6" | PASS |

## F. PAGE 5 — TECHNICAL ANALYSIS & RISK (spec lines 235-287)

| Line | Expected | Observed | Result |
|---|---|---|---|
| 236 | Standard header and divider | Present | PASS |
| 238-241 | Section 6 heading with pair and direction, 16 pt; paragraph about 80-100 words, justified 12 pt | "Section 6. Leading Pair Technical Analysis: SELL NZDJPY", 16.00 pt; paragraph 94 words; justified | PASS |
| 242-243 | Four bullets, last about the pair's next-week impact | Four bullets; last cites the 30 October yen events (Labour Force Survey and BoJ) | PASS |
| 244 | Structure, price with timestamp/source, entry logic, invalidation, executability | 89.399 on 23 October 2026 21:29 UTC Yahoo composite; zone 89.50-89.62; invalidation daily close above 90.02; "executable only on a return into the zone" | PASS |
| 245 | TA must not change the model pair | Pair and direction unchanged from the model | PASS |
| 246 | Verified daily/H4 data; no claim that COT generates levels | Levels come from H4/daily structure with touch counts; COT is not cited as a level source | PASS |
| 247 | Divider 200 mm centred | 200.02 mm at x0 5.03 mm, y 110.47 mm | PASS |
| 252-253 | Chart 4 title exact, 14 pt bold navy centred | "Chart 4: NZDJPY — Technical Structure & Trade Plan", Arial-BoldMT 14.0 pt | PASS |
| 254-258 | Real OHLC; price, entry zone, stop, TP1, TP2 with verified basis; dates and scale; distinct styles and legend | 60 verified daily sessions (1500x420 px); entry band 89.50-89.62; H4 double touch 89.56; stop 90.02 dashed red; TP1 88.70; TP2 88.28; legend above axes; date ticks and price scale | PASS |
| 259-260 | Caption: source/venue, symbol, interval, timezone, latest completed candle | "NZDJPY · Yahoo Finance composite · daily candles · latest completed 23 Oct 2026 21:29 UTC · levels from the plan table" (timezone stated as UTC in the timestamp) | PASS |
| 261-262 | No fabricated candles or levels; TP2 only when defensible | Candles reconcile to the retrieved Yahoo data; TP2 plotted because six verified touches exist | PASS |
| 264-266 | Plan table: 9 rows, 3 columns, 10 pt, values bold | 9 rows and 3 columns; all spans 10.0 pt; Specification & Level cells Arial-BoldMT | PASS |
| 272-274 | TP1 and TP2 rows state pips and RR at the level; no extra row | "88.70 (86.0 pips, RR 1.87)" and "88.28 (128.0 pips, RR 2.78)" | PASS |
| 275 | Concise structural reason per level; no repetition of the paragraph | One short justification per row | PASS |
| 277 | Divider 200 mm centred | 200.02 mm at x0 5.03 mm, y 231.38 mm | PASS |
| 279-287 | Section 7 heading 16 pt; formula, stop distance, pip value, lot size, rounded size, caveat; use bullets | Heading 16.00 pt; four bullets: budget, pip value (USD 6.377), size 100 / (46.0 x 6.377) = 0.34 lots with planned risk USD 99.74, and the spread/commission/slippage/gaps caveat | PASS |
| 288 | Footer exact | Present, "Page 5 of 6" | PASS |

## G. PAGE 6 — EVENTS, WEEKEND PROTOCOL, DISCLOSURES (spec lines 290-338)

| Line | Expected | Observed | Result |
|---|---|---|---|
| 291 | Standard header and divider | Present | PASS |
| 293-295 | Section 8 heading 16 pt; introductory copy about 100 words, 12 pt | Heading 16.00 pt; copy 103 words; ArialMT 12 pt | PASS (spec says "one short introductory sentence ... about 100 words"; the two clauses conflict, length used) |
| 296 | Verified events only, no forced row count | Seven events: one StatsNZ, five e-Stat, one BoJ schedule entry | PASS |
| 297 | Divider 200 mm centred | 200.02 mm at x0 5.03 mm, y 76.34 mm | PASS |
| 298-301 | Seven columns in the approved order; 10 pt; original timezone plus PKT; no guessed times or impact | Date, Original Time / TZ, Time (PKT, UTC+5), Currency, Event, Impact, Trade Policy; all 10.0 pt; NZ 10:45 NZDT -> 02:45 PKT; JP 09:30 JST -> 05:30 PKT; 08:30 -> 04:30; 08:50 -> 04:50; BoJ "not published" | PASS |
| 302-303 | 30-minute blackout stated once, not in repeated prose | Stated once in the intro; per-row policy column repeats only the disposition, as required by the column | PASS |
| 304 | If the calendar cannot be verified, say so and do not guess | All dates trace to saved calendars; the one unverified time is shown as "not published" and red-flagged | PASS |
| 306-315 | Section 9 heading 16 pt; one compact paragraph or three bullets; 17:00 New York, -3 h cancel, -1 h close, correct EDT/EST | Heading 16.00 pt; paragraph gives 17:00 EDT = 02:00 PKT Saturday, cancel 23:00 PKT Friday, close 01:00 PKT Saturday, and notes EST takes over from 1 November | PASS |
| 316 | Divider 200 mm centred | 200.02 mm at x0 5.03 mm, y 172.12 mm | PASS |
| 318-320 | Section 10 heading 16 pt; compact disclosure block; source line naming report type/as-of, price venue/symbol, calendar bodies | Heading 16.00 pt; block 11.0 pt; source line names CFTC Legacy and TFF as of 20 October 2026, Yahoo Finance NZDJPY=X 23 October 2026 21:29 UTC, StatsNZ and e-Stat | PASS |
| 321-334 | All listed disclosures present, 11 pt | Delayed COT, synthetic USD proxy, K = 20 provisional, C3 = 0.00 with 15% not redistributed, Legacy/TFF not independent, data-quality caveat, leverage/slippage/gap caveat, educational-purpose statement — all present at 11.0 pt | PASS |
| 336 | Footer exact, "Page 6 of 6" | Present | PASS |
| 339 | No overflow to a seventh page | Exactly 6 pages; page 6 content bottom clearance 8.63 mm above the footer | PASS |

## H. FINAL PDF ACCEPTANCE CHECKLIST (spec lines 340-350)

| # | Check | Evidence | Result |
|---|---|---|---|
| 1 | Exactly six A4 portrait pages incl. cover | Gate: page count 6; 209.89 x 297.01 mm | PASS |
| 2 | Cover has no header/footer/number; title, subtitle, metadata, bottom disclaimer legible | Page 1 measurements in section B | PASS |
| 3 | Reporting dates current, verified, distinct | Four distinct dates on the cover; as-of and release match the CFTC file | PASS |
| 4 | Scorecard: eight currencies, all fields | Rows 1-8, eleven columns | PASS |
| 5 | 28 unique pairs, ranked and directed | Two blocks, ranks 1-28, no duplicates | PASS |
| 6 | Charts 1-3 from validated data; chart 4 verified OHLC | Four 1500x420 px rendered charts; chart 4 from 60 verified sessions | PASS |
| 7 | Genuine programmatic chart images | Matplotlib PNGs embedded (`charts/*.png`) | PASS |
| 8 | Every source named and traceable | Source line plus `data/retrieval_log.json` per-source timestamps | PASS |
| 9 | Leading pair is model #1; TA did not substitute | NZDJPY 65.06 throughout | PASS |
| 10 | Entry/stop/targets/pips/value/lots consistent | 46.0 pips = 90.02 - 89.56; 86.0 = 89.56 - 88.70; 128.0 = 89.56 - 88.28; RR 1.87 and 2.78; 100 / (46 x 6.377) = 0.34; 0.34 x 46 x 6.377 = 99.74 | PASS |
| 11 | Event dates/times verified and converted to PKT | Table conversions re-checked: -8 h NZDT, -4 h JST | PASS |
| 12 | Weekend deadlines use the correct EDT/EST offset | 30 October is EDT (UTC-4); 21:00 UTC = 02:00 PKT Saturday | PASS |
| 13 | No repeated paragraphs, filler, unsupported superlatives, placeholders, conflicting figures | Duplicate BoJ sentence removed; no placeholders (`{{...}}` gate check PASS); no banned superlatives | PASS |
| 14 | Tables/charts readable; no clipping, overlap, blank pages, wrong numbering | Six full pages; bottom clearances 16.13 / 59.43 / 17.45 / 8.63 / 2.27 mm; page numbers 2-6 correct | PASS |
| 15 | Unavailable data disclosed, not fabricated | BoJ time, TFF for synthetic USD, and RBNZ omission handled by disclosure or exclusion | PASS |

## I. DEVIATIONS (open)

1. **Page 1 metadata underline width — FAIL.** Spec lines 77-78 require the underline to match the
   rendered "REPORT DETAILS" text. The frozen master hardcodes `.obs-underline{width:74pt}`; the
   rendered title is 103.8 pt (36.61 mm), so the rule is 25.93 mm and stops 5.3 mm short on each
   side. The identical geometry is present in `SFH_COT_LAYOUT/LAYOUT_PROOF_2026-10-24.pdf`, so this
   is inherited from the approved master, not introduced by this run.
2. **Page 1 wrapped metadata line spacing — FAIL.** Spec line 58 requires 14 pt between the two
   lines of one wrapped value. "Market Universe" wraps at 15.02 pt, the same 15 pt row rhythm.

Both fixes are one-line CSS changes in `master_6page.html` (underline width 74pt -> about 104pt;
`.meta .v` line-height 14pt), which a weekly run is not permitted to make. No other line failed.

Minor frozen-layout abbreviations, not treated as failures because the meaning is unambiguous and
the spec's column list is honoured: the 28-pair table header reads "Sep." for "Separation", and the
chart notes under charts 1 and 3 restate the axis label in shorter form.

## J. AUTO-CHECK CROSS-REFERENCE

`qa/gate_checks.txt` (this build): 0 failing checks, 25 content checks with 0 failures, including
page count, page size, all ten 16 pt headings, four 14 pt chart titles, cover 20/28/14/8 pt runs,
leading-candidate run structure, palette, minimum type size, table row highlights and per-page
header/footer text.
