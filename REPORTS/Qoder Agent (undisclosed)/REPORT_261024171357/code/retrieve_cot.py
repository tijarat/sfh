"""Retrieve CFTC Legacy (Futures Only) and TFF (Futures Only) data and score the model.

Sources (downloaded into data/raw/):
  deacot2026.zip      Legacy Futures Only, all markets, annual file
  fut_fin_txt_2026.zip TFF Futures Only, financial markets, annual file

Writes data/model_scores.json in the schema the frozen make_tokens.py expects,
plus the raw counts used, so every number is traceable.
"""
import csv
import io
import json
import os
import zipfile
from statistics import mean

HERE = os.path.dirname(os.path.abspath(__file__))
RUN = os.path.dirname(HERE)
DATA = os.path.join(RUN, "data")
RAW = os.path.join(DATA, "raw")

CURRENT = "2026-10-20"
PREVIOUS = "2026-10-13"

MARKETS = {
    "EUR": "099741",
    "GBP": "096742",
    "JPY": "097741",
    "CHF": "092741",
    "CAD": "090741",
    "AUD": "232741",
    "NZD": "112741",
}

# Standard spot quoting convention: base is the first currency in the ticker.
STANDARD_PAIRS = [
    ("EUR", "USD"), ("EUR", "GBP"), ("EUR", "JPY"), ("EUR", "CHF"), ("EUR", "CAD"),
    ("EUR", "AUD"), ("EUR", "NZD"),
    ("GBP", "USD"), ("GBP", "JPY"), ("GBP", "CHF"), ("GBP", "CAD"), ("GBP", "AUD"),
    ("GBP", "NZD"),
    ("USD", "JPY"), ("USD", "CHF"), ("USD", "CAD"),
    ("AUD", "USD"), ("AUD", "JPY"), ("AUD", "CHF"), ("AUD", "CAD"), ("AUD", "NZD"),
    ("NZD", "USD"), ("NZD", "JPY"), ("NZD", "CHF"), ("NZD", "CAD"),
    ("CAD", "JPY"), ("CAD", "CHF"),
    ("CHF", "JPY"),
]

K = 20.00
W_NPI, W_CHANGE, W_HIST = 0.60, 0.25, 0.15
C3 = 0.00
NEAR_ZERO = 2.00  # NPI percentage points treated as "no clear direction"


def read_zip(name, wanted_codes, wanted_dates):
    path = os.path.join(RAW, name)
    with zipfile.ZipFile(path) as z:
        member = z.namelist()[0]
        with z.open(member) as fh:
            rdr = csv.DictReader(io.TextIOWrapper(fh, encoding="utf-8", errors="replace"))
            out = {}
            for row in rdr:
                code = (row.get("CFTC Contract Market Code")
                        or row.get("CFTC_Contract_Market_Code") or "").strip()
                date = (row.get("As of Date in Form YYYY-MM-DD")
                        or row.get("Report_Date_as_YYYY-MM-DD") or "").strip()
                if code in wanted_codes and date in wanted_dates:
                    out[(code, date)] = row
    return out


def num(row, *names):
    for n in names:
        if n in row:
            return int(str(row[n]).replace(",", "").strip())
    raise SystemExit(f"missing column among {names}")


def npi(longs, shorts):
    total = longs + shorts
    if total <= 0:
        return None
    return (longs - shorts) / total * 100.0


def comparison(legacy_npi, tff_npi):
    if tff_npi is None:
        return "Unavailable"
    if abs(legacy_npi) < NEAR_ZERO or abs(tff_npi) < NEAR_ZERO:
        return "Mixed/weak"
    return "Agreement" if (legacy_npi > 0) == (tff_npi > 0) else "Disagreement"


def main():
    legacy = read_zip("deacot2026.zip", set(MARKETS.values()), {CURRENT, PREVIOUS})
    tff = read_zip("fut_fin_txt_2026.zip", set(MARKETS.values()), {CURRENT, PREVIOUS})

    rows = {}
    for ccy, code in MARKETS.items():
        cur = legacy[(code, CURRENT)]
        prev = legacy[(code, PREVIOUS)]
        cur_l, cur_s = (num(cur, "Noncommercial Positions-Long (All)"),
                        num(cur, "Noncommercial Positions-Short (All)"))
        prev_l, prev_s = (num(prev, "Noncommercial Positions-Long (All)"),
                          num(prev, "Noncommercial Positions-Short (All)"))
        t = tff.get((code, CURRENT))
        tff_l = num(t, "Lev_Money_Positions_Long_All") if t else None
        tff_s = num(t, "Lev_Money_Positions_Short_All") if t else None
        rows[ccy] = {
            "market": cur.get("Market and Exchange Names")
                      or cur.get("Market_and_Exchange_Names"),
            "code": code,
            "legacy_long": cur_l, "legacy_short": cur_s,
            "previous_long": prev_l, "previous_short": prev_s,
            "npi": npi(cur_l, cur_s),
            "previous_npi": npi(prev_l, prev_s),
            "tff_long": tff_l, "tff_short": tff_s,
            "tff_npi": npi(tff_l, tff_s) if tff_l is not None else None,
        }
        if rows[ccy]["npi"] is None or rows[ccy]["previous_npi"] is None:
            raise SystemExit(f"{ccy}: NPI undefined (zero or invalid contract totals)")

    foreign = list(MARKETS)
    usd_npi = -mean(rows[c]["npi"] for c in foreign)
    usd_prev = -mean(rows[c]["previous_npi"] for c in foreign)
    rows["USD"] = {"market": "Synthetic USD (Method 1A)", "code": "synthetic",
                   "legacy_long": None, "legacy_short": None,
                   "previous_long": None, "previous_short": None,
                   "npi": usd_npi, "previous_npi": usd_prev,
                   "tff_long": None, "tff_short": None, "tff_npi": None}

    scorecard = []
    for ccy, r in rows.items():
        delta = r["npi"] - r["previous_npi"]
        c2 = max(-100.0, min(100.0, delta / K * 100.0))
        final = W_NPI * r["npi"] + W_CHANGE * c2 + W_HIST * C3
        scorecard.append({
            "currency": ccy,
            "synthetic": ccy == "USD",
            "market": r["market"],
            "cftc_code": r["code"],
            "legacy_long": r["legacy_long"],
            "legacy_short": r["legacy_short"],
            "previous_long": r["previous_long"],
            "previous_short": r["previous_short"],
            "current_npi": r["npi"],
            "previous_npi": r["previous_npi"],
            "delta_npi": delta,
            "c2_scaled": c2,
            "c3": C3,
            "final_score": final,
            "tff_long": r["tff_long"],
            "tff_short": r["tff_short"],
            "tff_npi": r["tff_npi"],
            "tff_comparison": "N/A" if ccy == "USD"
                              else comparison(r["npi"], r["tff_npi"]),
        })
    scorecard.sort(key=lambda r: -r["final_score"])
    for i, r in enumerate(scorecard, 1):
        r["rank"] = i

    scores = {r["currency"]: r["final_score"] for r in scorecard}
    pairs = []
    for base, quote in STANDARD_PAIRS:
        sep = abs(scores[base] - scores[quote])
        pairs.append({
            "pair": base + quote,
            "base": base, "quote": quote,
            "base_score": scores[base], "quote_score": scores[quote],
            "separation": sep,
            "implied_direction": "BUY" if scores[base] > scores[quote] else "SELL",
        })
    pairs.sort(key=lambda p: -p["separation"])
    for i, p in enumerate(pairs, 1):
        p["rank"] = i

    strongest = scorecard[0]["currency"]
    weakest = scorecard[-1]["currency"]
    lead = next(p for p in pairs if {p["base"], p["quote"]} == {strongest, weakest})
    assert lead["rank"] == 1, "max separation must be the strongest-weakest pair"
    assert abs(lead["separation"] - (scores[strongest] - scores[weakest])) < 1e-9

    out = {
        "as_of_date": CURRENT,
        "previous_as_of_date": PREVIOUS,
        "report_types": {
            "primary": "CFTC Legacy, Futures Only, Non-Commercial, all (long/short)",
            "comparison": "CFTC TFF, Futures Only, Leveraged Funds, all (long/short)",
        },
        "constants": {"K": K, "weights": [W_NPI, W_CHANGE, W_HIST], "C3": C3},
        "scorecard": scorecard,
        "pairs": pairs,
        "strongest": strongest,
        "weakest": weakest,
        "leading_pair": {
            "pair": lead["pair"],
            "implied_direction": lead["implied_direction"],
            "separation": lead["separation"],
            "base_score": lead["base_score"],
            "quote_score": lead["quote_score"],
        },
        "checks": {
            "npi_uses_legacy_noncommercial_only": True,
            "same_reporting_dates": True,
            "synthetic_usd_inputs": len(foreign),
            "pairs_count": len(pairs),
            "pair_rank1_equals_strongest_weakest": True,
        },
    }
    path = os.path.join(DATA, "model_scores.json")
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=2, ensure_ascii=False)

    for r in scorecard:
        print(f"{r['rank']} {r['currency']:4} C1={r['current_npi']:8.2f} "
              f"prev={r['previous_npi']:8.2f} d={r['delta_npi']:+6.2f} "
              f"C2={r['c2_scaled']:7.2f} final={r['final_score']:7.2f} "
              f"TFF={r['tff_npi'] if r['tff_npi'] is not None else 'N/A':>7} "
              f"{r['tff_comparison']}")
    print("leading pair:", lead["pair"], lead["implied_direction"],
          f"{lead['separation']:.2f}")
    print("wrote", path, "| pairs:", len(pairs))


if __name__ == "__main__":
    main()
