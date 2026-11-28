# Repeatable COT Report Run Checklist

Use this sequence for each new report. Keep all generated files inside that run's report folder.

1. **Start a new run folder.** Record the full model identity. If the runtime does not expose its tier or effort, write `unreported`; do not infer it. Never use a prior report as a source dataset.
2. **Retrieve current sources once.** Check the current and previous comparable CFTC Legacy Futures Only and TFF snapshots, release schedule, and source timestamps. Retrieve the selected pair's required price history and the coming week's event calendar. Record real retrieval time in PKT and UTC.
3. **Freeze the inputs.** Save the source snapshots and URLs in `source_inputs.json` and the data log. Hash the input file. Any corrected source value starts a new validation pass against that frozen input.
4. **Calculate once, reuse everywhere.** Run independent formula checks for seven foreign NPIs, Synthetic USD, weekly changes, K=20, C3=0, 60/25/15 weights, eight ranks, and all 28 pair separations. Write the validated common outputs to one CSV; generate the PDF and Markdown from those outputs.
5. **Check cross-file parity automatically.** Compare COT dates, retrieval timestamps, eight scores, 28 ranked pairs, leader/direction, quote data, trade status, event names/times, and weekend deadlines across CSV, PDF, and article. Fail on missing or conflicting values.
6. **Render once, inspect the saved PDF.** Check six A4 pages, every page's text/position/style/layout requirements against the rendered PDF, chart/table values, page numbering, clipping, and overlap. Record expected and observed evidence, with PASS/FAIL, in the conformance record. Fix and rerender only if a check fails.
7. **Apply acceptance gates.** Do not claim acceptance while any item is failed, unavailable, ambiguous, or unverified. Record limitations honestly and keep the report on HOLD where required.
8. **Export JPGs last.** Only after all applicable gates pass, render each final PDF page to 910 × 1287 JPG, then verify all six image dimensions and inspect the outputs.

This sequence avoids repeated source retrievals and recalculation while preserving independent verification, frozen provenance, and the final rendered-PDF gate.
