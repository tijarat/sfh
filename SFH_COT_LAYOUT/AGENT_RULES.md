# AGENT RULES — producing the weekly six-page PDF

You are filling a frozen template. The layout already exists and has been measured;
your job is to supply this week's values and this week's analysis. Read `TOKENS.md`
for the token contract before touching anything.

## 1. The one rule

**Edit `tokens.json` only.** `master_6page.html` holds every frozen string, every
font size and every millimetre position. It is not an input to your run. If a value
you need has no token, stop and report the missing token — do not widen a box, add a
row, shrink a font or move a divider to make text fit.

## 1A. Spec lock — instructions and code move together

The five files in `REPORT PROMPT` are the specification; `master_6page.html`,
`make_tokens.py`, `build_pdf.py` and `gate_layout.py` are its implementation. When an
instruction file changes, the code is updated in the **same change**, then the new
state is recorded:

```
python spec_sync.py --accept --note "what the instruction changed and what the code now does"
```

`build_pdf.py` verifies the fingerprint before rendering and refuses to build while
the instruction files differ from the last accepted review, naming the changed files.
Never run `--accept` as a rubber stamp: it records that the code was read against the
new wording. Adding a rule to a prompt file without changing the code is a bug.

## 2. Run order

1. `python run_report.py --new --model "<full model name and version>"` — creates
   `REPORTS\<MODEL>\REPORT_<ts>\` with `data\` and `charts\`, and prints the path.
2. Validate the CFTC data and compute the scores (master prompt rules), writing
   `model_scores.json`, `trade_plan.json`, `events.json`, `retrieval_log.json` and
   `price_data.json` into that run's own `data\`. Each run reads only its own folder.
3. `python run_report.py --run <run folder>` — draws the four charts into that run's
   `charts\` at 1500 × 420 px, Arial, navy `#122E59`, then runs `make_tokens.py
   --data <run>\data`. Empty prose slots stop the run with exit code 2 and the slot
   names; nothing is rendered until they are filled.
4. Write prose slots `s1 … s10` into `<run>\tokens.json` inside `prose_limits`.
5. Run the same `--run` command again. Verify deliverables against the 10 QA gates in
   `5. Institutional Review & QA Checklist.txt`. `make_tokens.py` keeps the prose already
   written, the build renders, and the gate decides whether the run is deliverable.
6. Only a 0 exit means the gate passed and the six 910 × 1287 JPGs were captured. A
   gate failure prints the failed checks into `<run>\qa\gate_checks.txt` and writes
   no JPGs.

`build_pdf.py` stops before rendering if a prose slot, a trade-plan cell, a chart or
`sources_line` is missing, and exits non-zero if the gate finds any deviation. It also
stops when `spec_sync.py` reports that the instruction files changed (see 1A).

## 3. Never

- Never retype a number that `make_tokens.py` derives; read it from the model outputs.
- Never invent a price, level, event time, source or DST offset. Unverified values are
  printed as such (`verified: false` events are muted red, never a scheduled time).
- Never use the PDF build time as the data-retrieval time. `retrieved_label` comes from
  the retrieval log, in PKT and UTC.
- Never change the leading pair, the scores, weights, K, C3 or the risk rules for
  presentation reasons.
- Never add a section, column, row, chart, footnote or logo.
- Never deliver the PDF while the gate reports a failure. Fix the input, not the gate.

## 4. Output

One folder per run, named with the full model name and version:
`REPORTS\<MODEL_NAME_AND_VERSION>\REPORT_YYMMDDHH24MISS\`, created by
`run_report.py --new`, containing `report.pdf`, the six JPGs, `charts/`, `data/` and
`qa/`. A family name alone (`GEMINI`, `QODER`) is not a valid folder.

## 5. If something does not fit

A gate failure is information: either your text exceeds its ceiling, or your data
contains a value the template was not sized for. Report which check failed and what
the value was. A genuine conflict between files 1, 2 and 3 is reported, never resolved
silently.
