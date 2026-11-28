"""Build the weekly CSV scorecard from the validated model output.

  python make_csv.py --data ../data --out ../../StockForexHub_Weekly_COT_Outlook_2026-10-24.csv
"""
import argparse
import csv
import json

FIELDS = [
    "Record", "Rank", "Currency_or_Pair", "Base_Currency", "Base_Score",
    "Quote_Currency", "Quote_Score", "Legacy_Long", "Legacy_Short",
    "Current_NPI", "Previous_NPI", "Delta_NPI", "C2_Scaled", "C3",
    "Final_Score", "TFF_NPI", "TFF_Comparison", "Separation",
    "Implied_Direction", "Note",
]


def fmt(value, places=2):
    if value is None:
        return "N/A"
    return f"{value:.{places}f}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    with open(f"{args.data}/model_scores.json", encoding="utf-8") as fh:
        model = json.load(fh)

    rows = []
    for r in sorted(model["scorecard"], key=lambda x: x["rank"]):
        rows.append({
            "Record": "Currency",
            "Rank": r["rank"],
            "Currency_or_Pair": r["currency"],
            "Base_Currency": "", "Base_Score": "", "Quote_Currency": "",
            "Quote_Score": "",
            "Legacy_Long": r["legacy_long"] if r["legacy_long"] is not None else "N/A",
            "Legacy_Short": r["legacy_short"] if r["legacy_short"] is not None else "N/A",
            "Current_NPI": fmt(r["current_npi"]),
            "Previous_NPI": fmt(r["previous_npi"]),
            "Delta_NPI": fmt(r["delta_npi"]),
            "C2_Scaled": fmt(r["c2_scaled"]),
            "C3": fmt(r["c3"]),
            "Final_Score": fmt(r["final_score"]),
            "TFF_NPI": fmt(r["tff_npi"]),
            "TFF_Comparison": r["tff_comparison"],
            "Separation": "", "Implied_Direction": "",
            "Note": ("Synthetic USD proxy, Method 1A equal-weighted; no CFTC USD contract"
                     if r.get("synthetic") else "Legacy Futures-Only Non-Commercial"),
        })
    for p in sorted(model["pairs"], key=lambda x: x["rank"]):
        rows.append({
            "Record": "Pair", "Rank": p["rank"], "Currency_or_Pair": p["pair"],
            "Base_Currency": p["base"], "Base_Score": fmt(p["base_score"]),
            "Quote_Currency": p["quote"], "Quote_Score": fmt(p["quote_score"]),
            "Legacy_Long": "", "Legacy_Short": "", "Current_NPI": "",
            "Previous_NPI": "", "Delta_NPI": "", "C2_Scaled": "", "C3": "",
            "Final_Score": "", "TFF_NPI": "", "TFF_Comparison": "",
            "Separation": fmt(p["separation"]),
            "Implied_Direction": p["implied_direction"],
            "Note": "Buy the stronger currency against the weaker",
        })

    with open(args.out, "w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)

    cur = [r for r in rows if r["Record"] == "Currency"]
    prs = [r for r in rows if r["Record"] == "Pair"]
    assert len(cur) == 8 and len(prs) == 28
    assert len({r["Currency_or_Pair"] for r in prs}) == 28
    assert prs[0]["Currency_or_Pair"] == "NZDJPY"
    print(f"wrote {args.out}: {len(cur)} currencies, {len(prs)} pairs")


if __name__ == "__main__":
    main()
