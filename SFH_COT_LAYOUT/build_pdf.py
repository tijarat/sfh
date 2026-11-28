"""Fill master_6page.html from tokens.json and render it to PDF with Edge.

The master holds every frozen string and every millimetre position; this file
only substitutes data. Nothing here decides layout.

  python build_pdf.py                     # strict: every prose slot must be filled
  python build_pdf.py --filler --out _proof.pdf   # layout proof, worst-case text
"""
import argparse
import html
import io
import json
import os
import re
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
MASTER = os.path.join(HERE, "master_6page.html")
TOKENS = os.path.join(HERE, "tokens.json")
EDGE_CANDIDATES = [
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
]

ROW_TOKENS = ("SCORECARD_ROWS", "PAIR_ROWS_A", "PAIR_ROWS_B",
              "PLAN_ROWS", "EVENT_ROWS")


def read(path):
    with io.open(path, encoding="utf-8") as fh:
        return fh.read()


def esc(value):
    return html.escape(str(value), quote=False)


def fill(tpl, row):
    def sub(m):
        key = m.group(1)
        if key not in row:
            raise KeyError(f"row token {{{{{key}}}}} has no value in tokens.json")
        return esc(row[key])
    return re.sub(r"\{\{([A-Z0-9_]+)\}\}", sub, tpl)


def clone_rows(master, tpl_id, rows):
    m = re.search(r'<template id="%s">(.*?)</template>' % tpl_id, master, re.S)
    if not m:
        raise SystemExit(f"master is missing <template id=\"{tpl_id}\">")
    tpl = m.group(1)
    return "".join(fill(tpl, r) for r in rows)


def strip_templates(master):
    master = re.sub(r'<template id="[^"]+">.*?</template>\s*', "", master, flags=re.S)
    return re.sub(r"<!--.*?-->\s*", "", master, flags=re.S)


# ---------------------------------------------------------------- filler prose
# Worst-case length per 3. PDF Format.txt word ceilings, so a passing layout
# proof guarantees the real (shorter-or-equal) prose also fits.
FILLER = {
    "s1": (
        "<p>The latest Commitments of Traders snapshot keeps the institutional "
        "positioning picture firmly one-sided. Speculative accounts remain net "
        "long the Japanese yen and net short the New Zealand dollar, and the "
        "model converts that combination into the widest separation of the "
        "twenty-eight pairs in the universe. The dispersion is not a marginal "
        "reading that a single revision could erase; it is the product of two "
        "independently extreme currency scores, which is why the ranking order "
        "has survived several reporting cycles without reversal.</p>"
        "<p>That does not make the trade automatic. Positioning tells us where "
        "the crowd already stands, not when it will be paid. Price is the "
        "arbiter, so the plan is written as a conditional limit order with a "
        "structural invalidation level rather than a market entry. Read the "
        "scorecard for direction, read the technical section for timing, and "
        "size the position from the stop distance rather than from conviction.</p>"
    ),
    "s3": (
        "<p>Dealer intermediaries trimmed exposure in every currency we track, "
        "which is typical of a week when no single macro theme dominated and "
        "hedging desks preferred to wait for clearer data. The reduction is "
        "broad, not concentrated, so it does not by itself change any currency's "
        "ranking.</p>"
        "<p>Asset managers moved in the opposite direction, adding to the yen "
        "and cutting the antipodeans. Their changes are smaller in absolute "
        "terms but more persistent, and they carry the same sign as the model's "
        "leading bias.</p>"
        "<ul>"
        "<li><b>Dealer Intermediary:</b> net exposure reduced across all eight "
        "currencies; the largest cut was in the antipodean complex.</li>"
        "<li><b>Institutional Asset Manager:</b> added yen length for a second "
        "consecutive week and reduced New Zealand dollar exposure.</li>"
        "<li><b>Leveraged Funds:</b> the smallest group change of the week, "
        "with a modest extension of the existing short-antipodean position.</li>"
        "</ul>"
    ),
    "s4": (
        "<p>Leveraged funds disagree with the legacy report on three currencies, "
        "and the disagreement matters because it tells us how crowded each leg "
        "is. For the yen the two reports agree on direction, which strengthens "
        "the reading. For the New Zealand dollar they also agree, and the short "
        "is the most extended of the eight. The conflicts sit in the middle of "
        "the table, where positioning is thin and the model's ranking is least "
        "stable from week to week.</p>"
    ),
    "s5": (
        "<p>Every ordered pair is scored by subtracting the quote currency's "
        "final score from the base currency's final score, so a positive "
        "number means the base is institutionally stronger and the model "
        "favours buying that pair. The matrix below lists all twenty-eight "
        "combinations in descending separation. Only the top eight are carried "
        "forward into the valuation discussion, because separations below that "
        "band have narrowed for several consecutive weeks and no longer clear "
        "the model's threshold for a directional read.</p>"
        "<ul>"
        "<li><b>NZDJPY leads at 65.06 points</b>, the widest separation in the "
        "universe, and the only pair above sixty.</li>"
        "<li><b>NZDCHF and AUDJPY follow</b>, both above forty, both driven by "
        "the same weak antipodean leg.</li>"
        "<li><b>The middle of the table is congested</b>, with sixteen pairs "
        "inside a twenty-point band and no durable order.</li>"
        "<li><b>Next week's impact:</b> the leading pair keeps the same "
        "direction, but a narrower separation would argue for a smaller "
        "position rather than a different pair.</li>"
        "</ul>"
    ),
    "s6": (
        "<p>NZDJPY has been carving a lower-high sequence since the September "
        "peak, and the latest daily candles closed back beneath the prior "
        "swing high that defined the range. The structure is therefore "
        "corrective-to-bearish rather than trendless, and the proposed limit "
        "sits inside the retest zone so that the trade only triggers if price "
        "returns to the level that produced the rejection. The stop is beyond "
        "the structural high that would invalidate the sequence on a closing "
        "basis.</p>"
        "<ul>"
        "<li><b>Structure:</b> lower highs and lower lows on the daily chart, "
        "with the most recent rejection at the 89.90 area.</li>"
        "<li><b>Entry logic:</b> limit sell inside 89.51-89.67, the retest of "
        "the broken support now acting as resistance.</li>"
        "<li><b>Invalidation:</b> a daily close above 90.05 removes the "
        "structural premise and cancels the order.</li>"
        "<li><b>Next week's impact:</b> if the pair opens below the zone the "
        "order expires unfilled and the bias is reassessed on Monday.</li>"
        "</ul>"
    ),
    "s7": (
        "<ul>"
        "<li>Illustrative account: USD 10,000 with maximum planned risk of 1% "
        "(USD 100).</li>"
        "<li>Stop distance = |89.58 - 90.05| = 0.4700 = 47.0 pips.</li>"
        "<li>Pip value for NZDJPY at a standard lot is derived from the "
        "USD/JPY rate: 1,000 JPY per pip / 156.8034 = <b>USD 6.377</b> per lot.</li>"
        "<li>Lots = 100 / (47.0 x 6.377) = 0.334, rounded down to "
        "<b>0.33 lots</b>, risking <b>USD 98.91</b>.</li>"
        "<li>Actual risk can differ from this figure because of slippage, "
        "spread, commission, weekend gaps, and broker contract specifications.</li>"
        "</ul>"
    ),
    "s8": (
        "<p>High-impact releases raise volatility, widen spreads, and increase "
        "slippage exactly when stops are most likely to be tested, so the "
        "calendar below is a trading restriction rather than background "
        "reading. Only verified events that materially affect the yen or the "
        "New Zealand dollar are listed. Where a time could not be confirmed "
        "the row says so instead of guessing, and the thirty-minute blackout "
        "applies before and after every verified high-impact release that "
        "touches either leg of the leading pair.</p>"
    ),
    "s9": (
        "<ul>"
        "<li><b>Close the position:</b> Friday 16:00 EDT = 20:00 UTC = "
        "Saturday 01:00 PKT, before weekend liquidity disappears.</li>"
        "<li><b>Expire pending orders:</b> Friday 14:00 EDT = 18:00 UTC = "
        "Friday 23:00 PKT, so nothing rests over the gap.</li>"
        "<li><b>Reassess on reopen:</b> the plan is re-derived from the "
        "fresh COT release before any new order is placed.</li>"
        "</ul>"
    ),
    "s10": (
        "<p>COT data is a three-day-delayed snapshot of futures positioning "
        "and does not describe spot flows, options exposure, or the intentions "
        "of any single institution. Scores are model outputs, not forecasts, "
        "and a high separation is a statement about crowding, not about the "
        "probability of profit. Technical levels are drawn from verified "
        "daily and H4 OHLC data and can be invalidated by a single session.</p>"
        "<p>Nothing in this report is individual investment advice. Past "
        "positioning does not predict future returns, leverage magnifies both "
        "gains and losses, and readers are responsible for their own risk "
        "decisions.</p>"
    ),
}


def demo_plan_rows():
    return [
        {"v": "NZDJPY, SELL", "j": "Base currency weakest, quote strongest."},
        {"v": "89.399 (23 Oct 2026 21:29 UTC)", "j": "Yahoo Finance composite close."},
        {"v": "Limit sell, not filled", "j": "Price closed below entry zone."},
        {"v": "89.51-89.67", "j": "Retest of broken support."},
        {"v": "90.05", "j": "Above the structural swing high."},
        {"v": "88.66 (92.0 pips, RR 1.96)", "j": "Prior daily swing low."},
        {"v": "87.99 (159.0 pips, RR 3.38)", "j": "September reaction low."},
        {"v": "Daily close above 90.05", "j": "Structural premise removed."},
        {"v": "Mon 26 Oct 2026 open", "j": "Reassess if unfilled."},
    ]


def demo_events(tokens):
    """Split the demo `when_pkt` string into the three table time cells."""
    rows = []
    for e in tokens["events"]:
        words = e.get("when_pkt", "").replace(" PKT", "").split()
        day = " ".join(words[:4]) if len(words) >= 4 else (e.get("when_pkt") or "not verified")
        clock = " ".join(words[4:]) + " PKT" if len(words) > 4 else "not verified"
        rows.append({
            "DATE": e.get("date") or day,
            "ORIG_TIME": e.get("orig") or "not verified",
            "PKT": e.get("pkt") or clock,
            "CCY": e["currency"],
            "EVENT": e["event"],
            "IMPACT": e["impact"],
            "POLICY": e.get("policy") or ("Stand aside 30 min either side"
                                          if e["impact"] == "High" else "No restriction"),
            "VERIFIED": "true" if e.get("verified") else "false",
        })
    return rows


def build(tokens, filler=False, charts_dir=None):
    master = read(MASTER)
    labels = json.loads(re.search(
        r'<script type="application/json" id="plan-labels">(.*?)</script>',
        master, re.S).group(1))

    prose = tokens.get("prose", {})
    used = sorted({int(n) for n in re.findall(r"\{\{S(\d+)_HTML\}\}", master)})
    empty = [f"s{n}" for n in used if not (prose.get(f"s{n}") or "").strip()]
    if empty and not filler:
        raise SystemExit("prose slots empty: " + ", ".join(empty)
                         + "\nFill tokens.json, or run with --filler for a layout proof.")

    values = {}
    m = tokens["meta"]
    values.update({
        "META_PUB_DATE": m["publication_date"],
        "META_AS_OF": m["as_of_label"],
        "META_RELEASE": m["release_label"],
        "META_RETRIEVED": m["retrieved_label"],
        "META_ANALYSTS": m["analysts"],
        "META_UNIVERSE": m["universe"],
        "META_STRONGEST": m["strongest"],
        "META_STRONGEST_SCORE": m["strongest_score"],
        "META_WEAKEST": m["weakest"],
        "META_WEAKEST_SCORE": m["weakest_score"],
        "META_LEAD_SEP": m["lead_separation"],
        "LEAD_RUN1": f"{m['lead_direction']} {m['lead_pair']}",
        "LEAD_PAIR": m["lead_pair"],
        "CARD_STRONG_NOTE": "Highest final score in the eight-currency model.",
        "CARD_WEAK_NOTE": "Lowest final score; the short leg of the leading pair.",
        "CARD_ENTRY_STATE": tokens["plan"]["entry_state"],
        "AS_OF_NOTE": "As of " + m["as_of_label"].split(" (")[0],
        "SOURCES_LINE": tokens.get("sources_line", ""),
        "CHART4_CAPTION": "",
    })
    values["LEAD_CLASS"] = "lead-sell" if m["lead_direction"] == "SELL" else "lead-buy"
    values["LEAD_RUN2"] = (f"(Score Separation: {m['lead_separation']} Points)")
    p = tokens["plan"]
    if not values["SOURCES_LINE"].strip():
        if not filler:
            raise SystemExit("tokens.json has no sources_line (Section 10 source line)")
        values["SOURCES_LINE"] = "LAYOUT PROOF - source line supplied by the weekly run."
    for n in (1, 2, 3, 4):
        rel = tokens["charts"][f"chart{n}"]
        path = rel if os.path.isabs(rel) else os.path.join(charts_dir or HERE, rel)
        if not os.path.exists(path):
            raise SystemExit(f"chart missing: {path}")
        values[f"CHART{n}"] = "file:///" + os.path.abspath(path).replace(
            "\\", "/").replace(" ", "%20")
    values["CHART4_CAPTION"] = (
        f"{m['lead_pair']} · Yahoo Finance composite · daily candles · "
        f"latest completed {p['price_time']} · levels from the plan table")
    for n in used:
        text = (prose.get(f"s{n}") or "").strip()
        values[f"S{n}_HTML"] = text if text else FILLER[f"s{n}"]

    last_rank = max(r["rank"] for r in tokens["scorecard"])
    score_rows = [{
        "RANK": r["rank"], "LABEL": r["label"],
        "ROWCLASS": ("top" if r["rank"] == 1 else
                     "bottom" if r["rank"] == last_rank else ""),
        "LEGACY_LONG": r["legacy_long"], "LEGACY_SHORT": r["legacy_short"],
        "CURRENT_NPI": r["current_npi"], "PREVIOUS_NPI": r["previous_npi"],
        "DELTA_NPI": r["delta_npi"], "C2": r["c2"], "FINAL": r["final"],
        "TFF_NPI": r["tff_npi"], "TFF_CMP": r["tff_cmp"],
    } for r in tokens["scorecard"]]

    pair_rows = [{
        "RANK": r["rank"], "PAIR": r["pair"], "BASE": r["base"],
        "ROWCLASS": "rank1" if r["rank"] == 1 else "",
        "QUOTE": r["quote"], "SEP": r["sep"], "DIR": r["dir"],
        "DIRCLASS": "sell" if r["dir"] == "SELL" else "buy",
    } for r in tokens["pairs"]]

    plan_rows = tokens.get("plan_rows")
    if not plan_rows:
        if not filler:
            raise SystemExit("tokens.json has no plan_rows (9 entries: v, j)")
        plan_rows = demo_plan_rows()
    if len(plan_rows) != len(labels):
        raise SystemExit(f"plan_rows must have {len(labels)} entries")
    blank = [lab for lab, r in zip(labels, plan_rows)
             if not (r.get("v") or "").strip() or not (r.get("j") or "").strip()]
    if blank and not filler:
        raise SystemExit("trade-plan rows empty: " + "; ".join(blank))
    plan_cells = [{"P": lab, "V": r["v"], "J": r["j"]}
                  for lab, r in zip(labels, plan_rows)]

    events = tokens.get("events", [])
    event_cells = ([{**e, "DATE": e.get("date", ""), "ORIG_TIME": e.get("orig", ""),
                     "PKT": e.get("pkt", e.get("when_pkt", "")),
                     "CCY": e["currency"], "EVENT": e["event"],
                     "IMPACT": e["impact"], "POLICY": e.get("policy", ""),
                     "VERIFIED": "true" if e.get("verified") else "false"}
                    for e in events]
                   if events and "date" in events[0] else demo_events(tokens))

    rows = {
        "SCORECARD_ROWS": clone_rows(master, "tpl-scorecard-row", score_rows),
        "PAIR_ROWS_A": clone_rows(master, "tpl-pair-row", pair_rows[:14]),
        "PAIR_ROWS_B": clone_rows(master, "tpl-pair-row", pair_rows[14:]),
        "PLAN_ROWS": clone_rows(master, "tpl-plan-row", plan_cells),
        "EVENT_ROWS": clone_rows(master, "tpl-event-row", event_cells),
    }
    for key, chunk in rows.items():
        if "{{" in chunk:
            raise SystemExit(f"unfilled token inside {key}")
        values[key] = chunk

    out = strip_templates(master)
    for key, val in values.items():
        out = out.replace("{{%s}}" % key, val if key.endswith("_HTML") or key in ROW_TOKENS else esc(val))

    body = out[out.index("<body>"):]
    left = re.findall(r"\{\{[A-Z0-9_]+\}\}", body)
    if left:
        raise SystemExit("tokens not supplied: " + ", ".join(sorted(set(left))))
    return out


def render(html_text, pdf_path):
    edge = next((p for p in EDGE_CANDIDATES if os.path.exists(p)), None)
    if not edge:
        raise SystemExit("Microsoft Edge not found")
    html_path = os.path.splitext(pdf_path)[0] + ".html"
    with io.open(html_path, "w", encoding="utf-8") as fh:
        fh.write(html_text)
    profile = os.path.join(tempfile.gettempdir(), "sfh_edge_profile")
    cmd = [edge, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
           "--no-first-run", "--disable-extensions",
           f"--user-data-dir={profile}",
           f"--print-to-pdf={os.path.abspath(pdf_path)}",
           "file:///" + os.path.abspath(html_path).replace("\\", "/").replace(" ", "%20")]
    proc = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
    if not os.path.exists(pdf_path):
        raise SystemExit("Edge produced no PDF\n" + proc.stderr[-2000:])
    return pdf_path


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tokens", default=TOKENS)
    ap.add_argument("--out", default=os.path.join(HERE, "build", "report.pdf"))
    ap.add_argument("--charts-dir", default=None,
                    help="directory holding charts/ (default: this folder)")
    ap.add_argument("--filler", action="store_true",
                    help="use worst-case placeholder prose (layout proof only)")
    ap.add_argument("--no-gate", action="store_true",
                    help="render without running the conformance gate")
    args = ap.parse_args()
    import spec_sync
    if spec_sync.verify() != 0:
        raise SystemExit("build stopped: instruction files and code are out of sync")
    tokens = json.loads(read(args.tokens))
    html_text = build(tokens, filler=args.filler, charts_dir=args.charts_dir)
    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    render(html_text, args.out)
    print("wrote", args.out)
    if args.filler:
        print("LAYOUT PROOF: prose slots used worst-case filler, not final analysis")
    if not args.no_gate:
        import gate_layout
        sys.exit(gate_layout.gate(args.out, tokens))


if __name__ == "__main__":
    main()
