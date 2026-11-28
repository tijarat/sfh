# Final QA Release Record

**Disposition: ACCEPTED PDF; final page images verified.** The completed PDF passed the mandatory rendered-PDF conformance gate in `PDF_Conformance_Record.md`. Six JPG page images were produced only after that gate passed, and each was reopened and verified as exactly 910 × 1287 pixels.

## Run identity and dates

- Model identifier available to this runtime: GPT-6 (Codex). More specific model version and reasoning tier/effort are not exposed; these values are marked unavailable rather than guessed.
- Report folder: `REPORTS/GPT-6_Codex_Version-and-Effort-Unavailable/REPORT_261024121337/`.
- Publication date: Saturday, 24 October 2026.
- COT snapshot: Tuesday, 20 October 2026; official release: Friday, 23 October 2026 at 15:30 EDT.
- Official CFTC source retrieval verified: 24 October 2026, 12:39:48 PKT / 07:39:48 UTC. PDF build time is separate: 24 October 2026, 13:12:24 PKT.
- Trading week covered: 26–30 October 2026.

## Validated model outputs

- 8 currencies and 28 unique pair comparisons were independently recalculated from this run’s input file and match the CSV and PDF to two decimal places.
- JPY is strongest at 20.23; Synthetic USD is 12.51; NZD is weakest at −44.84.
- Model leader: SELL NZDJPY, score separation 65.06.
- Approved 60/25/15 weights, K=20 scaling and neutral C3=0.00 were retained. No entry, stop, targets, risk/reward or exact lot size were invented.

## Delivery files

- PDF: `Weekly_Forex_COT_Outlook_2026-10-24.pdf` — six A4 pages, rendered and inspected.
- Page images: `Page_1.jpg` through `Page_6.jpg` — JPEG, each 910 × 1287.
- `PDF_Conformance_Record.md` — page-by-page specification/evidence record.
- CSV and editable Markdown article are included for shared output consistency. The standalone `REPORT PROMPT/4. MD Format.txt` is absent, so the article is not claimed as accepted against that separate article specification; its 837-word count and shared model values were checked.
- `Sources_and_Data_Log.md` — provenance, retrieval time and data limitations.
- `Run_Checklist.md` — reusable efficient cycle checklist.

The report is analytical and non-executable: the required price history, completed H4 candles, and broker-specific execution/contract inputs could not be verified in this run. The PDF discloses that limitation and uses the required technical-chart fallback.
