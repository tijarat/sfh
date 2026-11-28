# PDF Conformance Record — final rendered artifact

**Run:** `REPORT_261024121337`  
**Artifact:** `Weekly_Forex_COT_Outlook_2026-10-24.pdf`  
**Model:** GPT-6 (Codex); exact model version and reasoning tier/effort are not exposed by this runtime. The report directory explicitly marks those fields unavailable.  
**Specification:** `REPORT PROMPT/3. PDF Format.txt` (338 lines, read completely); methodology cross-check: `REPORT PROMPT/2. Instructions.txt` (817 lines, read completely).  
**Render inspected:** the saved PDF rendered to six 1241 × 1754 px A4 page images at 150 dpi in `qa_render/latest-1.png` through `latest-6.png`; each page was visually inspected. PDF text spans, font metadata, colors, coordinates, vector drawings, image bounds and the saved source inputs were checked.  
**Disposition:** PASS. The report conforms to the rendered-PDF gate, including the user-authorized Page 1 callout padding revision described below. Final JPG export is permitted after this record passes.

## Global PDF acceptance

| Requirement | Expected | Observed in the rendered PDF | Result |
|---|---|---|---|
| Exactly six pages | Six A4 portrait pages including cover | Six pages; every page is 210.00 × 297.00 mm; the cover has no page number and pages 2–6 read “Page 2 of 6” through “Page 6 of 6”. | PASS |
| Reporting cycle dates | Publication 24 Oct; COT as-of 20 Oct; release 23 Oct; next week 26–30 Oct | Cover and running header show Saturday, 24 October 2026; cover shows 20 October 2026 snapshot and Friday, 23 October 2026, 15:30 EDT. Content uses the 26–30 October week. | PASS |
| Source retrieval time | Verified retrieval with PKT and UTC, distinct from PDF build time | Cover: `2026-10-24 12:39:48 PKT (07:39:48 UTC)`; source log records the same CFTC retrieval event and full dates in both zones. PDF creation metadata is 24 Oct 2026 at 13:12:24 PKT, a later distinct build time. | PASS |
| Shared model output | Identical supported scores, ranking, leader, direction and separation | Independently recalculated all 8 currencies and all 28 pairs from this run’s `source_inputs.json`; rounded outputs match CSV and PDF to two decimals. Leader is NZDJPY SELL, separation 65.06. | PASS |
| No fabricated trading data | Unavailable data disclosed; no invented candles, technical levels or executable order | PDF states the Twelve Data quote is indicative, broker/OHLC data are unavailable, no valid entry is available, no levels are assigned, and no order is proposed. Chart 4 is the specified unavailable note. | PASS |
| Palette conflict resolved | Apply page-specific #122E59 to explicitly specified navy items; use global #0f274a where no page-specific color is given | Section and cover elements explicitly requiring navy render #122E59. Unspecified running header/footer text uses global #0f274a. | PASS |
| Page-wide clipping/overlap | All visible text, tables, chart images, headers and footers inside page bounds and readable | All six final renders inspected. Content remains within page bounds; tables/charts do not overlap; no clipped or obscured text. Page 1 super-header/divider contact is retained per the user’s explicit instruction to accept that overlap. | PASS |

## Page 1 — dedicated cover

Each row records the exact requirement, expected rendered value and the measured/observed PDF evidence. Position values are millimetres from the visible paper edge; cap tops are not inferred from baselines.

| Spec item | Expected | Observed in rendered PDF | Result |
|---|---|---|---|
| Page format and cover furniture | A4 portrait; no running header, footer or page number | 210.00 × 297.00 mm; no footer/page-number; only the approved super-header and cover text. | PASS |
| Super-header wording | `STOCKFOREXHUB.COM RESEARCH DESK` | Exact wording and capitalization. | PASS |
| Super-header type and color | Arial Bold, 20 pt, #122E59, centered | Rendered span `Arial-BoldMT`, 20.0 pt, RGB #122E59; center x=105.00 mm. | PASS |
| Super-header position | Visible cap-top 18.00 mm | Rendered ink top 18.00 mm (measured approximately 18.004 mm from PDF/raster evidence). | PASS |
| Cover divider | #122E59, 150 mm wide, centered, top at 24.00 mm | Vector line x=30.00–180.00 mm, width 150.00 mm; y=24.00 mm; stroke 1.2 pt; #122E59. Its contact with the super-header is retained under the user’s explicit approval. | PASS — approved overlap |
| Main title wording | `Weekly Forex COT Outlook` | Exact wording and punctuation. | PASS |
| Main title type/color/alignment | Arial Bold, 28 pt, #122E59, centered | Rendered span `Arial-BoldMT`, 28.0 pt, #122E59; center x=105.00 mm. | PASS |
| Main title position | Visible top 65.00 mm | Rendered text top 65.00 mm. | PASS |
| Subtitle first line | `Institutional Positioning, Eight-Currency Strength Model &` | Exact rendered wording; no added words. | PASS |
| Subtitle second line | `the Weekly Trade Plan` | Exact rendered wording and capitalization. | PASS |
| Subtitle type/color/alignment | Arial Bold, 14 pt, black, centered | Both rendered spans `Arial-BoldMT`, 14.0 pt, #000000; each centered at x=105.00 mm. | PASS |
| Subtitle cap-top positions | First 77.00 mm; second 82.50 mm | Rendered cap tops 77.00 and 82.50 mm. | PASS |
| Metadata box geometry | 165 mm wide; top 97.00 mm; 5 px rounded corners; navy outline | Rendered outline x=22.50–187.50 mm, y=97.00–153.92 mm; width 165.00 mm; 1 pt stroke #122E59; 1.3 mm corner radius (5 px at CSS 96 dpi). | PASS |
| Metadata box title | `REPORT DETAILS`, Arial Bold 12 pt, #122E59, centered | Exact wording; `Arial-BoldMT`, 12.0 pt, #122E59; center x=105.00 mm; rendered top 101.15 mm. | PASS |
| Metadata title underline | 0.6 pt #122E59, centered, rendered-title width, 1.5 pt below visible letters | Vector line x=86.537–123.463 mm (36.926 mm); 0.6 pt; centered; raster shows a 1.5 pt visible-ink gap. It does not extend across the box. | PASS |
| Metadata columns and type | Labels left aligned in first fixed column; values in second; Arial Bold/Arial 12 pt, #122E59 | Label x=26.50 mm; value x=76.00 mm; all labels `Arial-BoldMT` 12 pt and values `ArialMT` 12 pt, #122E59. Values wrap within their column. | PASS |
| Metadata row spacing and padding | 15 pt (5.29 mm) baseline spacing; about 12 pt top/bottom box padding | Baselines advance 5.29 mm; the wrapped Market Universe line advances 5.29 mm. Visible top and bottom content clearances are approximately 12 pt. No excess bottom gap. | PASS |
| Publication Date | `Saturday, 24 October 2026` | Exact value, rendered in the Publication Date row. | PASS |
| COT As-Of Date | `20 October 2026 (Tuesday Snapshot)` | Exact value, rendered in the COT As-Of Date row. | PASS |
| Official Release | `Friday, 23 October 2026, 15:30 EDT` | Exact value, rendered in the Official Release row. | PASS |
| Data Retrieved | Verified PKT retrieval and matching UTC time | `2026-10-24 12:39:48 PKT (07:39:48 UTC)`; matches source-access log. | PASS |
| Research Analysts | `Naveed Najum, Muhiuddin, Nabi Ahmad Khan` | Exact user-approved analyst line. | PASS |
| Market Universe | `Eight Currencies (USD, EUR, GBP, JPY, CHF, CAD, AUD, NZD) & 28 Pairs` | Exact value; naturally wraps after `CAD,` into two lines inside the value column. | PASS |
| Leading Candidate wording and value | `[DIRECTION] [PAIR] (Score Separation: [XX.XX] Points)` | Rendered as `SELL NZDJPY (Score Separation: 65.06 Points)`; matches the scorecard and pair matrix. | PASS |
| Leading Candidate required run count/content | Exactly two text runs; first run is `SELL NZDJPY`; second run begins with `(` | Two PDF drawing/text spans. Source string for run 1 is exactly `SELL NZDJPY`, bold red; source string for run 2 is exactly `(Score Separation: 65.06 Points)`, regular navy. Rendered inter-run gap supplies the visible separating space. | PASS |
| Leading Candidate type/color | Run 1 Arial Bold 12 pt #dc2626; run 2 Arial regular 12 pt #122E59; pair never separated from direction | Rendered run 1 `Arial-BoldMT` 12 pt #dc2626; run 2 `ArialMT` 12 pt #122E59; both share the same baseline. | PASS |
| Callout box position and geometry | Top 207.00 mm; 165 mm wide; pale blue fill; #122E59 outline; rounded | Rendered x=22.50–187.50 mm, y=207.00–255.68 mm (165.00 × 48.68 mm); fill #dbeafe, 1 pt #122E59 outline, 1.3 mm radius. | PASS |
| Callout heading | `THE WEEK AHEAD: PREPARE BEFORE MONDAY`; Arial Bold 12 pt #122E59 centered | Exact wording; `Arial-BoldMT`, 12 pt, #122E59, centered x=105.00 mm; visible top 211.46 mm. | PASS |
| Callout body wording and punctuation | Exact supplied body with line break after `opportunity`; no extra period there | Exact rendered text; first paragraph ends `opportunity`, second starts `Before Monday’s`; curly apostrophe and em dash render correctly. Five justified lines. | PASS |
| Callout body type/alignment/line spacing | Arial regular 12 pt #122E59; justified; 5.46 mm baseline spacing | Rendered spans `ArialMT`, 12 pt, #122E59; justified; baseline increments 5.461 mm. Heading-to-first-body baseline gap is 7.413 mm. | PASS |
| Callout padding | Spec’s 4 mm bottom padding conflicts with the exact approved copy, fixed box and exact line gaps. | User explicitly authorized revising only bottom padding to about 11 mm while retaining exact text, fonts, box and line spacing. Rendered top clearance 4.46 mm; final body ink bottom 244.69 mm in box ending 255.68 mm, giving 10.99 mm bottom clearance. | PASS — user-authorized revision |
| Prepared-by line | `Prepared by StockForexHub.com Research Desk`; Arial regular 12 pt #122E59, centered; bottom margin 26 mm | Exact wording and style; centered x=105.00 mm; visible ink bottom at 271.00 mm, exactly 26.00 mm from paper bottom. | PASS |
| Institutional disclaimer | Exact specified sentence; Arial regular 8 pt #122E59, centered; bottom margin 12 mm | Exact wording and punctuation; two centered lines; rendered 8 pt #122E59; last visible ink ends at 285.00 mm, exactly 12.00 mm above page bottom. | PASS |
| No extras on cover | No chart, TOC, biography, promotion or duplicate risk paragraph | None present. | PASS |

## Page 2 — executive summary and currency scorecard

| Spec item | Expected | Observed in rendered PDF | Result |
|---|---|---|---|
| Running header/divider | Left site name, centered report title, right publication date; pale-blue divider | All three strings visible at x=10/105/200 mm; header sizes 9/9/8 pt, Arial; global navy #0f274a; pale-blue 0.6 pt line x=10–200 mm at y=15 mm. | PASS |
| Section 1 heading | Exact section heading, Arial Bold 16 pt #122E59 | `Section 1. Executive Summary & Market Direction`, rendered 16 pt Arial Bold #122E59. | PASS |
| Executive summary | 180–220 words, one or two concise justified paragraphs, Arial 12 pt; only key ranking/signal/entry points | One justified 182-word paragraph, Arial 12 pt #122E59; states strongest/weakest scores, leading pair/direction/separation, relevant positioning/TFF conflict, and unavailable entry; no formula or row-by-row scorecard repetition. | PASS |
| Three callout cards | Strongest, weakest, primary model bias; concise evidence; correct green/red/neutral accents; no executable-order implication | Three cards in one row: JPY 20.23, NZD −44.84, SELL NZDJPY 65.06/no valid entry. Green, red and neutral borders; no order claim. | PASS |
| First 200 mm divider | Centered, navy #122E59, 200 mm | Rendered vector line x=5–205 mm, centered x=105 mm; 0.7 pt #122E59. | PASS |
| Section 2 heading | Exact heading, Arial Bold 16 pt #122E59 | Rendered at 16 pt Arial Bold #122E59. | PASS |
| Scorecard columns | 11 columns in specified order | Rank, Currency, Legacy Long, Legacy Short, Current NPI, Previous NPI, Delta NPI, C2 Scaled, Final Score, TFF NPI, TFF Comparison appear in order. | PASS |
| Scorecard coverage and USD label | Eight currencies; Synthetic USD; N/A where contract/TFF fields do not apply | Eight ranked rows. Synthetic USD has N/A Long, Short, TFF NPI and TFF Comparison; not called official USD positioning. | PASS |
| Scorecard values/precision | Validated values, normally two decimals; highest/lowest highlighted pale blue/red | Current, previous, delta, C2, final score and TFF values are shown at two decimals; JPY rank 1 pale blue; NZD rank 8 pale red. | PASS |
| Scorecard readability | Compact table, readable type, no overlap/clipping | 9 pt Arial table; Rank column widened to keep “Rank” separate from “Currency”; rendered header boxes do not overlap. Synthetic USD wraps within its row. | PASS |
| Model context note | No guaranteed price implication; retain C3 neutral and 15% weight; disclose effective range | Rendered note states Synthetic USD is derived, C3=0.00 for every currency with 15% retained, effective score range −85 to +85, scores are relative not forecasts. | PASS |
| Second 200 mm divider | Centered, navy #122E59, 200 mm | Rendered x=5–205 mm, centered, 0.7 pt #122E59. | PASS |
| Chart 1 title/data | `Eight-Currency Strength Scorecard — CFTC COT Model`; all eight final scores, sorted | Exact centered title visible above chart; eight values match the scorecard and are sorted by score. | PASS |
| Chart 1 design/axis/context | Positive green, negative red, readable values, zero line, axis “Final Currency Score”, valid scale context | Render shows green positive bars, red negative bars, value labels and zero line; exact axis label present. The −85 to +85 effective scale is stated immediately above; chart does not imply prediction. | PASS |
| No second ranking prose | Do not repeat a ranking below chart | No ranking paragraph appears beneath chart. | PASS |
| Footer | Exact disclaimer left and `Page 2 of 6` right | Exact text and page count visible at lower margin; global navy #0f274a. | PASS |

## Page 3 — positioning dynamics and TFF comparison

| Spec item | Expected | Observed in rendered PDF | Result |
|---|---|---|---|
| Running header/divider | Standard header and pale-blue divider | Three correct header strings and 0.6 pt pale-blue rule rendered at the standard positions. | PASS |
| Section 3 heading | Arial Bold 16 pt #122E59 | Exact heading rendered at 16 pt Arial Bold #122E59. | PASS |
| Section 3 narrative | Two justified paragraphs, approximately 100–120 words total, Arial 12 pt | Exactly two paragraphs, 99 words total, 12 pt Arial #122E59. | PASS |
| Decision-relevant changes | Two or three developments; verified weekly position changes; explain significance; identify Synthetic USD as proxy | Focuses on JPY and NZD long/short changes and NPI deltas, then Synthetic USD’s move from 30.37 to 27.28 with proxy caveat; component changes are supported by the source inputs. | PASS |
| No unsupported historical claims or full scorecard repeat | Avoid record/superlative claims; do not restate all eight values | No unsupported superlative; only relevant weekly comparisons are narrated. | PASS |
| TFF bullets | Exactly three 12 pt justified bullets: Dealer, Asset Manager/Institutional, Leveraged Funds | Three rendered bullets name each group and summarize verified JPY/NZD weekly components. | PASS |
| Divider before Chart 3 | Centered, navy #122E59, 200 mm | Rendered vector line x=5–205 mm, 0.7 pt; chart starts below it. | PASS |
| Chart 3 title | `COT Positioning — Current vs Previous Reporting Week`; centered Arial Bold 14 pt #122E59 | Exact centered title visible; generated with installed Arial Bold at 14 pt; raster render confirms title position and size. | PASS |
| Chart 3 coverage/design | Clustered current/previous NPI for all eight; dates, colors, zero line, NPI (%) axis; Synthetic USD marked | Render shows all eight currencies including Synthetic USD, labels Previous: 13 Oct and Current: 20 Oct, muted blue/navy bars, zero line and NPI (%) axis; same values as scorecard. | PASS |
| Divider after chart | Centered, navy #122E59, 200 mm | Rendered below chart x=5–205 mm, 0.7 pt. | PASS |
| Section 4 TFF comparison | One/two concise paragraphs or compact list; <=120 words; relevant agreement/disagreement; no extra scoring weight/independence claim | One 63-word paragraph identifies JPY disagreement and NZD agreement; states TFF is supplementary and not independent; no score adjustment. | PASS |
| Footer | Exact disclaimer and `Page 3 of 6` | Exact footer text/page count visible. | PASS |

## Page 4 — complete 28-pair matrix

| Spec item | Expected | Observed in rendered PDF | Result |
|---|---|---|---|
| Running header/divider | Standard running header and divider | Header and pale-blue rule match the standard positions/color. | PASS |
| Section 5 heading | Exact heading, Arial Bold 16 pt #122E59 | Exact section heading rendered at 16 pt Arial Bold #122E59. | PASS |
| Matrix introduction | One justified 100–120 word paragraph, Arial 12 pt | One 118-word paragraph, Arial 12 pt #122E59. | PASS |
| Four decisive bullets | Four 12 pt justified bullets | Exactly four rendered bullets; the final bullet explicitly defines separation as absolute difference between approved base and quote scores and avoids implying a probability. | PASS |
| Direction/separation explanation | Define absolute score separation and direction from relative component scores once | Bullets state the absolute difference rule and that stronger base means BUY/stronger quote means SELL. | PASS |
| Divider before matrix | Centered 200 mm navy | Rendered x=5–205 mm, 0.7 pt #122E59. | PASS |
| Matrix blocks and columns | All 28 unique pairs, highest-to-lowest, two blocks on same page, six specified columns | Two side-by-side blocks show ranks 1–14 and 15–28 with Pair, component scores, Separation and Implied Direction. All 28 symbols appear once in the table, in descending separation order. | PASS |
| Matrix formatting/highlight | Rank 1 highlighted; 9 pt; readable; no spills | Rank 1 row pale blue; table text 9 pt Arial; no cell text overlaps or spills; both blocks remain inside the page. | PASS |
| Divider before Chart 2 | Centered 200 mm navy | Rendered x=5–205 mm, 0.7 pt. | PASS |
| Chart 2 title | `Leading Currency Pairs — Score Separation`; centered Arial Bold 20 pt #122E59 | Exact centered title visible above chart; generated with installed Arial Bold at 20 pt. | PASS |
| Chart 2 data/design | Top eight sorted by separation; each bar ends with value and BUY/SELL; SELL red, BUY green/blue; legend or labels | Render shows the same top eight as matrix ranks 1–8, labels each bar with two-decimal separation and direction, colors SELL red/BUY green, and shows the exact required axis label. | PASS |
| No repeated top-eight prose | Do not narrate top eight again | No separate top-eight ranking paragraph appears. | PASS |
| Footer | Exact disclaimer and `Page 4 of 6` | Exact footer text/page count visible; chart ends above footer with clear separation. | PASS |

## Page 5 — leading-pair technical analysis and risk

| Spec item | Expected | Observed in rendered PDF | Result |
|---|---|---|---|
| Running header/divider | Standard header and pale-blue rule | Standard header and divider visible at measured common positions. | PASS |
| Section 6 heading | Pair/direction in heading; Arial Bold 16 pt #122E59 | `Section 6. Leading Pair Technical Analysis: SELL NZDJPY`, exact model pair/direction and required typography. | PASS |
| Technical paragraph | One concise 80–100 word justified paragraph, Arial 12 pt | One 86-word paragraph, 12 pt Arial #122E59; includes price/source/timestamp, missing daily/H4 context, lack of verified broker inputs, and no valid entry. | PASS |
| Four decisive bullets | Four 12 pt bullets; final bullet about next-week pair news impact | Four bullets rendered; final bullet identifies RBNZ, BOJ and Tokyo CPI risk and points to the verified schedule. | PASS |
| No unverified levels | Explain structure, entry, invalidation, execution state without inventing levels | Structure, entry, invalidation and execution status are explicitly unavailable/HOLD; no technical level is fabricated. | PASS |
| Divider before Chart 4 area | Centered 200 mm navy | Rendered x=5–205 mm, 0.7 pt #122E59. | PASS |
| Chart 4 title/fallback | Pair-specific chart title, Arial 14 pt; exact unavailable note if OHLC not verifiable | Centered `NZDJPY — Technical Structure & Trade Plan` title; immediately below, exact “Technical chart unavailable — verified OHLC data not obtained” note. No fabricated candle chart. | PASS |
| Structured trade plan table | Three columns; nine specified rows; 10 pt Arial; Specification & Level values bold; reasons concise | Rendered table has all three headers and nine rows; 10 pt Arial; middle-column values bold; all missing levels marked Not assigned; current price is marked indicative/not broker pricing. | PASS |
| Execution caution | Distinguish model bias from live order; no actionable order without checked entry/current relationship | Table says `No order; HOLD` and `No validated entry`; no order is represented as actionable. | PASS |
| Divider before Section 7 | Centered 200 mm navy | Rendered below trade plan table, x=5–205 mm, 0.7 pt. | PASS |
| Section 7 risk example | Arial Bold 16 pt; illustrative USD 10,000 at 1%=USD 100; formula; bullets | Exact illustrative risk amount and sizing formula appear in four bullets; no hardcoded 40-pip stop or unsupported lot size. | PASS |
| Unavailable sizing inputs/disclaimer | Mark exact size Unable to verify; mention spread, commission, slippage, gaps, execution | Stop distance, pip value, contract/conversion inputs unavailable; exact size “Unable to verify”; all execution cost risks stated. | PASS |
| Footer | Exact disclaimer and `Page 5 of 6` | Exact footer text/page count visible below content. | PASS |

## Page 6 — events, weekend protocol and disclosures

| Spec item | Expected | Observed in rendered PDF | Result |
|---|---|---|---|
| Running header/divider | Standard header and pale-blue rule | Standard header and divider visible at measured common positions. | PASS |
| Section 8 heading | Arial Bold 16 pt #122E59 | Exact heading rendered at 16 pt Arial Bold #122E59. | PASS |
| Event introduction | One sentence; approximately 100 words per the user’s explicit clarification | One 111-word sentence explains volatility, spreads, slippage, event timing, the BOJ time uncertainty, and that events are not directional forecasts or formal impact ratings. | PASS — clarified target |
| Divider before event table | Centered 200 mm navy | Rendered between introduction and event table, x=5–205 mm, 0.7 pt. | PASS |
| Verified event coverage | Only material events affecting NZD or JPY; no forced minimum | Three sourced events: RBNZ review/OCR, BOJ statement/Outlook (time undecided), Tokyo-area CPI. Each applies to NZD or JPY. | PASS |
| Event table columns/type | Date, original time/timezone, PKT UTC+5, currency, event, impact, policy; 10 pt Arial | All seven columns present; 10 pt Arial; event/source ratings are not invented. | PASS |
| Time conversion and policy | Correct daylight-saving conversion; blackout once; unknown times remain unknown | RBNZ 14:00 NZDT → 06:00 PKT; Tokyo CPI 08:30 JST → 04:30 PKT; BOJ time marked Undecided. One blackout sentence below the table; event source note included. | PASS |
| Section 9 weekend protocol | One paragraph or three bullets; applicable EDT/EST and computed deadlines | Exactly three bullets; Friday 30 Oct 17:00 EDT → Saturday 31 Oct 02:00 PKT, pending cancellation 23:00 PKT Friday, position closure 01:00 PKT Saturday. User broker/symbol schedule clearly unverified. | PASS |
| Divider before disclosure | Centered 200 mm navy | Rendered between Sections 9 and 10, x=5–205 mm, 0.7 pt. | PASS |
| Section 10 disclosure | One compact 11 pt Arial #122E59 block; include applicable limitations and risks | One disclosure block states delayed COT, synthetic USD proxy, provisional K=20, neutral C3 with 15% retained, non-independent Legacy/TFF, data-quality dependency, leverage/cost/gap risks, no guaranteed stops, educational/non-advisory status. | PASS |
| Footer | Exact disclaimer and `Page 6 of 6` | Exact footer text/page count visible. | PASS |

## Calculation, source and shared-output validation

| Check | Evidence/result | Result |
|---|---|---|
| Fresh input provenance | This run’s source log records the CFTC Legacy/TFF pages, release calendar, final successful retrieval time and source-specific price/calendar attempts. | PASS |
| Input integrity | `source_inputs.json` SHA-256 equals the value in `calculation_validation.json`. | PASS |
| Formula checks | Independently recalculated Legacy NPI, previous NPI reconstructed from published weekly changes, Synthetic USD NPI, Delta, C2 using K=20 and clipping, neutral C3, and 60/25/15 final score. | PASS — all 8 currencies match CSV to two decimals |
| Pair model | Independently recalculated absolute score separations and BUY/SELL base/quote direction; checked ranking order and uniqueness. | PASS — all 28 pairs match CSV to two decimals |
| PDF/CSV consistency | All eight score rows and all 28 pair symbols/values are present in their respective rendered PDF sections and match the current run CSV. | PASS |
| Event/source handling | PKT conversions and official source references are recorded; impact ratings and undecided BOJ time are not guessed. | PASS |
| Market-data limitation | Historical/intraday OHLC and broker-specific price/contract inputs were not verifiable; the PDF uses the required fallback and avoids entry/stop/target/lot-size claims. | PASS |
| PDF build/retrieval timestamps | PDF metadata build time 13:12:24 PKT; official CFTC retrieval time 12:39:48 PKT / 07:39:48 UTC, separately shown on cover. | PASS |

## Independent article note

The run also contains `StockForexHub_Weekly_COT_Outlook_2026-10-23.md` and the shared CSV. The standalone `REPORT PROMPT/4. MD Format.txt` is absent from this project, so this record does not claim acceptance against that separate article specification. The article is 837 words and its ten numbered sections and shared model values were checked; PDF acceptance is based only on the two available controlling files specified for this run.

