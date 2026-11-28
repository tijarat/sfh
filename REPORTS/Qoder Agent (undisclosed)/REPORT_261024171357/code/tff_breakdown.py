"""TFF category breakdown for the weekly-positioning prose (this run only).

Reads the already-retrieved CFTC TFF Futures Only file and computes the
Net Positioning Imbalance for Dealer Intermediary, Asset Manager/Institutional
and Leveraged Funds for the current and previous reporting weeks. Same
convention as retrieve_cot.py: Long_All and Short_All, no spread adjustment.

  python tff_breakdown.py --raw data/raw/fut_fin_txt_2026.zip --out data/tff_breakdown.json
"""
import argparse
import io
import json
import os
import zipfile

MARKETS = {
    "EUR": "099741", "GBP": "096742", "JPY": "097741", "CHF": "092741",
    "CAD": "090741", "AUD": "232741", "NZD": "112741",
}
CURRENT = "2026-10-20"
PREVIOUS = "2026-10-13"


def num(value):
    value = value.strip().strip('"')
    try:
        return int(value)
    except ValueError:
        return None


def npi(long_, short_):
    if long_ is None or short_ is None or long_ + short_ == 0:
        return None
    return (long_ - short_) / (long_ + short_) * 100.0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--raw", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    cats = {
        "dealer": ("Dealer_Positions_Long_All", "Dealer_Positions_Short_All"),
        "asset_mgr": ("Asset_Mgr_Positions_Long_All", "Asset_Mgr_Positions_Short_All"),
        "lev_money": ("Lev_Money_Positions_Long_All", "Lev_Money_Positions_Short_All"),
    }
    want = set()
    for codes in MARKETS.values():
        want.add(codes)

    table = {}
    with zipfile.ZipFile(args.raw) as z:
        name = z.namelist()[0]
        with z.open(name) as raw:
            header = raw.readline().decode("latin-1").rstrip("\n").split(",")
            idx = {h.strip('"'): i for i, h in enumerate(header)}
            for line in io.TextIOWrapper(raw, encoding="latin-1"):
                row = line.rstrip("\n").split(",")
                code = row[idx["CFTC_Contract_Market_Code"]].strip().strip('"')
                date = row[idx["Report_Date_as_YYYY-MM-DD"]].strip().strip('"')
                if code not in want or date not in (CURRENT, PREVIOUS):
                    continue
                table[(code, date)] = {c: (num(row[idx[l]]), num(row[idx[s]]))
                                       for c, (l, s) in cats.items()}

    out = {"as_of_date": CURRENT, "previous_as_of_date": PREVIOUS, "currencies": {}}
    for ccy, code in MARKETS.items():
        entry = {}
        for c in cats:
            cur = table.get((code, CURRENT), {}).get(c)
            prev = table.get((code, PREVIOUS), {}).get(c)
            entry[c] = {
                "current_long": cur[0] if cur else None,
                "current_short": cur[1] if cur else None,
                "current_npi": npi(*cur) if cur else None,
                "previous_npi": npi(*prev) if prev else None,
                "delta_npi": (npi(*cur) - npi(*prev)) if cur and prev else None,
            }
        out["currencies"][ccy] = entry

    with io.open(args.out, "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=2)
    print("wrote", args.out)
    for ccy, e in out["currencies"].items():
        print(ccy, " ".join(
            f"{c}:{e[c]['current_npi']:+.1f}({e[c]['delta_npi']:+.1f})"
            if e[c]["current_npi"] is not None else f"{c}:n/a" for c in cats))


if __name__ == "__main__":
    main()
