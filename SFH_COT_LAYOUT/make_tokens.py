"""Step A: build tokens.json (the only file a weekly run edits) from verified data.

Every numeric token is copied from the validated model outputs; nothing is retyped
by hand. The data folder is passed in, never assumed: each run reads only its own
run folder.

  python make_tokens.py --data <run folder>/data [--out tokens.json]
"""
import argparse
import io
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = None

MONTHS = ["January", "February", "March", "April", "May", "June", "July",
          "August", "September", "October", "November", "December"]


def dt(iso):
    y, m, d = (int(x) for x in iso[:10].split("-"))
    import datetime
    wd = datetime.date(y, m, d).strftime("%A")
    return f"{wd}, {d} {MONTHS[m - 1]} {y}"


def load(name):
    if not DATA:
        raise SystemExit("no --data folder supplied")
    path = os.path.join(DATA, name)
    if not os.path.exists(path):
        raise SystemExit(f"missing in data folder: {name}")
    with io.open(path, encoding="utf-8") as fh:
        return json.load(fh)


def us_eastern_label(d):
    """'EDT' or 'EST' for a date, using the US DST rules in force since 2007."""
    import datetime
    year = d.year
    march = datetime.date(year, 3, 8)
    second_sunday = march + datetime.timedelta(days=(6 - march.weekday()) % 7)
    nov = datetime.date(year, 11, 1)
    first_sunday = nov + datetime.timedelta(days=(6 - nov.weekday()) % 7)
    return "EDT" if second_sunday <= d < first_sunday else "EST"


def release_labels(as_of_iso, log=None):
    """CFTC publishes the Tuesday snapshot at 15:30 ET on the third following day,
    or on Monday/next business day when delayed by US federal holidays."""
    import datetime
    if log and log.get("official_release_date"):
        rel_iso = log["official_release_date"]
        d = datetime.date.fromisoformat(rel_iso)
        time_part = log.get("official_release_time_et", f"15:30 {us_eastern_label(d)}")
        if "Delayed" in time_part:
            release = f"{dt(rel_iso)}, {time_part}"
        else:
            release = f"{dt(rel_iso)}, {time_part}"
        
        if log.get("data_retrieved_final_pkt"):
            pkt_parts = log["data_retrieved_final_pkt"].split(", ")
            if len(pkt_parts) >= 2:
                publication = f"{pkt_parts[0]}, {pkt_parts[1]}"
            else:
                publication = dt((d + datetime.timedelta(days=1)).isoformat())
        else:
            publication = dt((d + datetime.timedelta(days=1)).isoformat())
        return release, publication

    d = datetime.date.fromisoformat(as_of_iso) + datetime.timedelta(days=3)
    release = f"{dt(d.isoformat())}, 15:30 {us_eastern_label(d)}"
    publication = dt((d + datetime.timedelta(days=1)).isoformat())
    return release, publication


def plan_rows(plan, weekend):
    """Nine trade-plan cells derived from verified levels and the weekend protocol."""
    lv = plan["levels"]
    dbl = lv["entry_zone_h4_double_touch"]
    shelf = lv["stop_shelf_h4"]
    t1 = lv["tp1_h4"]
    t2 = lv.get("tp2_h4")
    is_jpy = plan["pair"].endswith("JPY")
    fmt = "{:.2f}" if is_jpy else "{:.4f}"
    ref_fmt = "{:.3f}" if is_jpy else "{:.4f}"

    def short(iso):
        return f"{int(iso[8:10])} {MONTHS[int(iso[5:7]) - 1][:3]}"

    def touch_span(dates):
        ordered = sorted(set(dates))
        a, b = short(ordered[0]), short(ordered[-1])
        return a if a == b else f"{a}-{b}"

    price_mm = plan["reference_time_utc"][:16].replace("T", " ")
    filled = plan["distance_current_to_entry_pips"] <= 0
    gap = plan["distance_current_to_entry_pips"]
    is_buy = plan["direction"].upper() == "BUY"
    order_word = "buy" if is_buy else "sell"
    gap_dir = "below" if is_buy else "above"
    daily_edge = "Daily low" if is_buy else "Daily high"
    shelf_side = "Below" if is_buy else "Above"
    close_side = "below" if is_buy else "above"
    rows = [
        {"v": f"{plan['direction']} {plan['pair']}",
         "j": f"Rank-1 pair by separation ({plan['score_separation']:.2f} points)."},
        {"v": (ref_fmt + " ({} UTC)").format(plan['reference_price'], price_mm),
         "j": plan["venue"] + "."},
        {"v": (f"Limit {order_word}, filled at the reference price" if filled else
               f"Limit {order_word}, unfilled ({gap:.1f} pips {gap_dir} the zone)"),
         "j": "Executable only on a return into the zone."},
        {"v": (fmt + "-" + fmt).format(*plan["entry_zone"]),
         "j": (f"{daily_edge} {lv['entry_zone_low_daily_high']:.2f}; H4 double touch {dbl['price']:.2f}." if is_jpy else
               f"{daily_edge} {lv['entry_zone_low_daily_high']:.4f}; H4 double touch {dbl['price']:.4f}.")},
        {"v": fmt.format(plan['stop']),
         "j": (f"{shelf_side} H4 shelf {shelf['price']:.2f} ({shelf['touches']} touches)." if is_jpy else
               f"{shelf_side} H4 shelf {shelf['price']:.4f} ({shelf['touches']} touches).")},
        {"v": (fmt + " ({:.1f} pips, RR {:.2f})").format(plan['tp1'], plan['tp1_pips'], plan['rr_tp1']),
         "j": (f"H4 level {t1['price']:.2f}; {t1['touches']} touches, {touch_span(t1['dates'])}." if is_jpy else
               f"H4 level {t1['price']:.4f}; {t1['touches']} touches, {touch_span(t1['dates'])}.")},
        {"v": ((fmt + " ({:.1f} pips, RR {:.2f})").format(plan['tp2'], plan['tp2_pips'], plan['rr_tp2'])
               if plan.get("tp2") else "Not assigned"),
         "j": ((f"H4 level {t2['price']:.2f}; {t2['touches']} touches, {touch_span(t2['dates'])}." if is_jpy else
                f"H4 level {t2['price']:.4f}; {t2['touches']} touches, {touch_span(t2['dates'])}.")
               if plan.get("tp2") else "No defensible structural target verified.")},
        {"v": plan.get("invalidation") or f"Daily close {close_side} " + fmt.format(plan['stop']),
         "j": plan.get("invalidation_rationale") or f"A close {close_side} the stop shelf ends the setup."},
        {"v": plan.get("setup_expiry") or weekend["pending_order_expiry"].split(" = ")[0],
         "j": plan.get("setup_expiry_rationale") or "Weekend-gap protocol: cancel unfilled orders."},
    ]
    return rows


def event_rows(events):
    rows = []
    for e in events["events"]:
        verified = bool(e.get("verified"))
        if e.get("impact") == "High":
            policy = "No trading 30 min before/after" if verified else "Stand aside until time verified"
        else:
            policy = "No restriction" if verified else "No new orders until time verified"
        local = e.get("time_local") or "not published"
        orig = f"{local} ({e['local_tz']})" if e.get("local_tz") else local
        pkt_words = (e.get("pkt") or "").split()
        pkt = (pkt_words[4] + " PKT") if len(pkt_words) > 4 else "not published"
        rows.append({
            "date": e.get("date", ""),
            "orig": orig,
            "pkt": pkt,
            "event": e["event"],
            "currency": e["currency"],
            "impact": e["impact"],
            "policy": policy,
            "verified": verified,
            "source": e.get("source", ""),
        })
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True,
                    help="this run's data folder (REPORT_<ts>/data)")
    ap.add_argument("--out", default=os.path.join(HERE, "tokens.json"))
    args = ap.parse_args()

    global DATA
    DATA = os.path.abspath(args.data)
    if not os.path.isdir(DATA):
        raise SystemExit(f"data folder not found: {DATA}")

    scores = load("model_scores.json")
    plan = load("trade_plan.json")
    events = load("events.json")
    log = load("retrieval_log.json")

    score_rows = []
    for r in sorted(scores["scorecard"], key=lambda x: x["rank"]):
        score_rows.append({
            "rank": r["rank"],
            "currency": r["currency"],
            "label": "Synthetic USD" if r.get("synthetic") else r["currency"],
            "legacy_long": ("N/A" if r.get("synthetic")
                            else f"{r['legacy_long']:,}"),
            "legacy_short": ("N/A" if r.get("synthetic")
                             else f"{r['legacy_short']:,}"),
            "current_npi": f"{r['current_npi']:.2f}",
            "previous_npi": f"{r['previous_npi']:.2f}",
            "delta_npi": f"{r['delta_npi']:+.2f}",
            "c2": f"{r['c2_scaled']:.2f}",
            "final": f"{r['final_score']:.2f}",
            "tff_npi": ("N/A" if r.get("synthetic") else f"{r['tff_npi']:.2f}"),
            "tff_cmp": "N/A" if r.get("synthetic") else r["tff_comparison"],
        })

    pair_rows = []
    for p in sorted(scores["pairs"], key=lambda x: x["rank"]):
        pair_rows.append({
            "rank": p["rank"],
            "pair": p["pair"],
            "base": f"{p['base']} ({p['base_score']:.2f})",
            "quote": f"{p['quote']} ({p['quote_score']:.2f})",
            "sep": f"{p['separation']:.2f}",
            "dir": p["implied_direction"],
        })

    lead = scores["leading_pair"]
    sz = plan["sizing"]
    release_label, publication_date = release_labels(scores["as_of_date"], log)
    ref = plan["reference_time_utc"]
    price_time = (f"{int(ref[8:10])} {MONTHS[int(ref[5:7]) - 1][:3]} "
                  f"{ref[:4]} {ref[11:16]} UTC")
    is_jpy = plan["pair"].endswith("JPY")
    fmt = "{:.2f}" if is_jpy else "{:.4f}"
    ref_fmt = "{:.3f}" if is_jpy else "{:.4f}"
    zone = (fmt + "-" + fmt).format(*plan["entry_zone"])
    filled = plan["distance_current_to_entry_pips"] <= 0
    entry_state = "limit order, filled" if filled else "limit order, not filled"
    as_of_weekday = __import__("datetime").date.fromisoformat(scores["as_of_date"]).strftime("%A")
    tokens = {
        "_note": "Weekly run: replace every value below from the validated model outputs. Never edit master_6page.html.",
        "meta": {
            "publication_date": publication_date,
            "as_of_label": f"{int(scores['as_of_date'][8:10])} {MONTHS[int(scores['as_of_date'][5:7]) - 1]} {scores['as_of_date'][:4]} ({as_of_weekday} Snapshot)",
            "as_of_iso": scores["as_of_date"],
            "previous_as_of_iso": scores["previous_as_of_date"],
            "release_label": release_label,
            "retrieved_label": (log["data_retrieved_final_pkt"] + " ("
                                + log["data_retrieved_final_utc"].split(", ")[-1]
                                + ")"),
            "analysts": "Naveed Najum, Muhiuddin, Nabi Ahmad Khan",
            "universe": "Eight Currencies (USD, EUR, GBP, JPY, CHF, CAD, AUD, NZD) & 28 Pairs",
            "lead_direction": lead["implied_direction"],
            "lead_pair": lead["pair"],
            "lead_separation": f"{lead['separation']:.2f}",
            "strongest": scores["strongest"],
            "strongest_score": f"{max(r['final_score'] for r in scores['scorecard']):.2f}",
            "weakest": scores["weakest"],
            "weakest_score": f"{min(r['final_score'] for r in scores['scorecard']):.2f}",
        },
        "scorecard": score_rows,
        "pairs": pair_rows,
        "plan": {
            "pair": plan["pair"],
            "direction": plan["direction"],
            "price": ref_fmt.format(plan["reference_price"]),
            "price_time": price_time,
            "venue": plan["venue"],
            "order_type": (f"Limit {plan['direction'].lower()} order, entry zone {zone}; "
                           + ("filled" if filled else f"not filled at the {price_time} reference")),
            "entry_state": entry_state,
            "entry_zone": zone,
            "entry": fmt.format(plan["entry"]),
            "stop": fmt.format(plan["stop"]),
            "tp1": fmt.format(plan["tp1"]),
            "tp2": fmt.format(plan["tp2"]) if plan.get("tp2") else "",
            "stop_pips": f"{plan['stop_pips']:.1f}",
            "tp1_pips": f"{plan['tp1_pips']:.1f}",
            "tp2_pips": f"{plan['tp2_pips']:.1f}",
            "rr1": f"{plan['rr_tp1']:.2f}",
            "rr2": f"{plan['rr_tp2']:.2f}",
            "account": f"USD {sz['account_usd']:,.0f}",
            "risk_pct": f"{sz['risk_pct'] * 100:.0f}%",
            "risk_budget": f"USD {sz['risk_budget_usd']:.2f}",
            "pip_value": f"USD {sz['pip_value_usd_per_lot']:.3f}",
            "lots": f"{sz['rounded_lots']:.2f}",
            "risk_actual": f"USD {sz['planned_risk_usd']:.2f}",
            "usd_jpy": f"{sz['usd_jpy_derived']:.4f}",
        },
        "sources_line": (
            "CFTC Commitments of Traders (Legacy and TFF), as of "
            f"{int(scores['as_of_date'][8:10])} "
            f"{MONTHS[int(scores['as_of_date'][5:7]) - 1]} {scores['as_of_date'][:4]}; "
            f"prices: {plan['venue'].split(';')[0]} for {plan['pair']}; "
            "calendar: " + ", ".join(sorted({
                e["source"].split()[0] for e in events["events"]
                if e.get("verified") and e.get("source")
                and not e["source"].startswith("UNAVAILABLE")})) + " schedules."),
        "events": event_rows(events),
        "plan_rows": plan_rows(plan, events["weekend_deadlines"]),
        "weekend": events["weekend_deadlines"],
        "charts": {
            "chart1": "charts/chart1_currency_strength.png",
            "chart2": "charts/chart2_cot_npi_comparison.png",
            "chart3": "charts/chart3_pair_separation.png",
            "chart4": "charts/chart4_technical_trade_plan.png",
        },
        "prose": {f"s{n}": "" for n in range(1, 11)},
        "prose_limits": {
            "s1": "180-220 words, max 2 paragraphs",
            "s3": "100-120 words in 2 paragraphs plus 3 bullets (Dealer Intermediary / Institutional-AM / Leveraged funds)",
            "s4": "max 120 words, or a compact key-conflicts list",
            "s5_intro": "100-120 words",
            "s5_bullets": "exactly 4 decisive notes, last one: the pair's new impact on next week",
            "s6": "80-100 words",
            "s6_bullets": "exactly 4 decisive notes, last one: the pair's new impact on next week",
            "s7": "brief; formula, stop distance, pip value, lot size, caveat",
            "s9": "one compact paragraph or three bullets",
            "s10": "one compact disclosure block plus one source line"
        },
        "_prose_note": "Fill every prose slot for the weekly run. Empty slots are a build error: build_pdf.py refuses to render.",
    }

    out = args.out
    if os.path.exists(out):
        try:
            with io.open(out, encoding="utf-8") as fh:
                prev = json.load(fh)
        except (ValueError, OSError):
            prev = {}
        for k, v in (prev.get("prose") or {}).items():
            if k in tokens["prose"] and isinstance(v, str) and v.strip():
                tokens["prose"][k] = v
    with io.open(out, "w", encoding="utf-8") as fh:
        json.dump(tokens, fh, indent=2, ensure_ascii=False)
    print("wrote", out)
    print("scorecard rows:", len(score_rows), "pair rows:", len(pair_rows),
          "prose sections:", len(tokens["prose"]))
    for k, v in tokens["meta"].items():
        print(f"  {k}: {v}")
    print("  plan:", {k: tokens['plan'][k] for k in
                      ('pair', 'direction', 'entry', 'stop', 'tp1', 'tp2')})


if __name__ == "__main__":
    main()
