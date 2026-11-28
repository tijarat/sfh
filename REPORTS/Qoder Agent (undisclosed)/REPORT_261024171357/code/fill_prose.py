"""Fill the prose slots and fix three generated table cells for this run.

The build reads only tokens.json, so the wording lives here. Values are unchanged:
only the cells whose generated text did not match the data are rewritten (the
unfilled-limit direction, the buffered stop shelf, the duplicated venue/time cell).

  python fill_prose.py --tokens tokens.json
"""
import argparse
import json
import re

S1 = """<p>The eight-currency model ranks the Japanese yen first at +20.23 and the New Zealand dollar last at -44.84 for the 20 October 2026 snapshot, a separation of 65.06 points. That combination mechanically selects SELL NZDJPY as the rank-1 pair, ahead of NZDUSD at 57.35. The yen's score combines a current Legacy net-long imbalance of 21.14% with a positive weekly change; the New Zealand dollar's -57.23% imbalance is the weakest in the panel and deteriorated further over the week.</p>
<p>The decisive weekly move was in sterling, whose imbalance improved 12.18 points to -42.58% on new longs and short covering, but that was not enough to lift it above rank 5. The synthetic USD proxy slipped 3.09 points to 27.28% yet still ranks second at +12.51. Leveraged funds agree with the Legacy reading on New Zealand but not on Japan, so the short leg of the leading pair is confirmed and the long leg is not. NZDJPY is not executable at the 89.399 reference: price sits 16.1 pips below the 89.50-89.62 entry zone, so the plan is a resting limit order. No valid entry is available at the time of analysis; it exists only on a return into that zone.</p>"""

S2 = """<p>The scorecard below carries the model's full eight-currency output; synthetic USD is the equal-weighted proxy described in Section 10.</p>"""

S3 = """<p>New Zealand produced the largest deterioration. Longs fell 2,894 lots to 21,725 while shorts rose 8,254 to 79,874, moving the Legacy NPI to -57.23% from -48.84%. Sterling produced the largest improvement, +12.18 points to -42.58%, with longs up 10,043 and shorts down 16,501. The yen gained 6.03 points as longs rose 8,930 and shorts fell 10,741. The Canadian dollar improved 7.62 points to -26.87%, with longs up 11,667 and shorts down 8,389.</p>
<p>The synthetic USD proxy eased 3.09 points to 27.28%, still net long in model terms but no longer gaining; its scaled change component is -15.44. Those shifts carry the relative-strength picture into the leading pair.</p>
<ul>
<li>Dealer intermediaries hold net long NZD at +57.2% (+6.3 points) and net short JPY at -48.7% (-8.5): the mirror of client flow, not a directional vote.</li>
<li>Asset managers hold net short NZD at -67.9% (-3.3 points) and net long JPY at +35.3% (+6.3), the clearest institutional expression of the same trade.</li>
<li>Leveraged funds hold NZD net short at -41.2% after their net imbalance fell another 16.4 points, the largest leveraged shift of the week; their JPY book is -14.2% but improved 6.3 points.</li>
</ul>"""

S4 = """<p>Legacy and TFF agree on four currencies: NZD (-57.23% against -41.16%), CAD (-26.87% against -61.65%), CHF (-23.26% against -40.25%) and EUR (-22.90% against -21.60%). They disagree on JPY (+21.14% against -14.17%), GBP (-42.58% against +25.38%) and AUD (-39.27% against +41.99%); synthetic USD has no TFF equivalent. For the leading pair the short leg is confirmed and the long leg is not: leveraged funds remain net short yen even after covering 6.3 points. That conflict argues for the resting order and smaller size, not for reversing the Legacy ranking.</p>"""

S5 = """<p>Separation is the absolute difference between two final currency scores, and the implied direction follows their relative scores: the stronger currency is bought against the weaker. All 28 combinations are ranked from the same eight scores. NZDJPY leads at 65.06 points because the weakest and strongest currencies sit at opposite ends of the panel. NZDUSD is second at 57.35, a gap of 7.71 points from rank 1, and that gap, not the technical picture, is what keeps NZDJPY first. Every score uses the same 20 October snapshot, so the ranking is internally consistent but frozen to that date; one week of new positioning can reorder the middle of the table without moving the extremes.</p>
<ul>
<li>The top six pairs are all short-NZD or short-AUD expressions: NZDJPY 65.06, NZDUSD 57.35, AUDJPY 46.20, AUDUSD 38.48, NZDCAD 38.24 and NZDCHF 37.66.</li>
<li>Direction follows the quote convention: NZD is the base and JPY the quote, so the model sells the pair instead of buying yen directly.</li>
<li>Separation ranks positioning divergence, not the probability of a winning trade; a wide gap can still produce a loss.</li>
<li>Next week the pair carries the widest divergence into two high-impact yen releases, so the ranking matters most if those events push the yen's imbalance further from New Zealand's.</li>
</ul>"""

S6 = """<p>NZDJPY closed the week at 89.399 (23 October 2026, 21:29 UTC, Yahoo Finance composite), 16.1 pips below the 89.50-89.62 entry zone. The zone brackets 89.56, tested at the 19 October high of 89.564 and the 22 October low of 89.560, and the 89.609 daily high. Structure turned lower after the 90.334 rejection on 22 October. A limit sell at 89.56 is executable only on a return into the zone; a daily close above 90.02 invalidates the setup. The 22 October session reversed from that high and closed at 89.057, before Friday closed at 89.399.</p>
<ul>
<li>Entry 89.56, stop 90.02 above the 89.986 H4 shelf, stop distance 46.0 pips.</li>
<li>TP1 88.70 above the 88.699 shelf (four touches, 9-22 October); TP2 88.28 above the 88.275 shelf (six touches, 1-15 October).</li>
<li>Reward-to-risk is 1.87 to TP1 and 2.78 to TP2; the order is unfilled at the reference, so no position exists yet.</li>
<li>Next week a filled short would face two high-impact yen events on 30 October, unemployment and the BoJ decision, which can move the pair faster than the structural levels.</li>
</ul>"""

S7 = """<ul>
<li>Risk budget: 1% of a USD 10,000 account is USD 100.00.</li>
<li>Pip value: 1,000 JPY per pip per standard lot; at USDJPY 156.814 that is USD 6.377.</li>
<li>Size: 100 / (46.0 x 6.377) = 0.34 standard lots; planned risk USD 99.74.</li>
<li>Caveat: the figure assumes the stop fills at 90.02; spread, commission, slippage, gaps and broker rules can raise the loss.</li>
</ul>"""

S8 = """<p>High-impact releases can widen spreads, thin liquidity and cause slippage around the print, so the 30-minute blackout before and after applies to verified high-impact events. Only releases whose date and time were published by the official calendar carry a time; the BoJ decision is not pre-announced, so the table marks it as a stand-aside rather than a timed blackout. Seven releases fall in the coming week, six for the yen and one for the New Zealand dollar, and the risk is concentrated on Friday 30 October. The New Zealand release on Wednesday is the only item before the yen run starts on Thursday.</p>"""

S9 = """<p>Friday 30 October 2026 is still on US daylight time, so the New York close at 17:00 EDT is 02:00 PKT on Saturday 31 October. Cancel unfilled orders three hours earlier, at 23:00 PKT on Friday, and close any open position one hour before the close, at 01:00 PKT on Saturday. US daylight time ends on Sunday 1 November; from the following week the same rules give 00:00 and 02:00 PKT deadlines under standard time, which must be recalculated rather than reused.</p>"""

S10 = """<p>COT positions are delayed and reflect the 20 October 2026 snapshot, not live positioning. Synthetic USD is an equal-weighted model proxy, not an official CFTC USD statistic. K = 20 is a provisional, unvalidated scaling parameter. C3 is fixed at 0.00 because the historical crowding rule is not yet defined and backtested, and its 15% weight is not redistributed. Legacy and TFF classifications are not independent confirmations. Technical levels depend on the quality and timestamp of the Yahoo Finance data. Leverage, spreads, commissions, slippage, broker execution and gaps can increase losses, and stop orders are not guaranteed to fill at the stated level. This report is for analytical and educational purposes and is not individual investment advice. Event dates and times come from the e-Stat release calendar, Stats NZ, and the BoJ Monetary Policy Meetings schedule.</p>"""

PROSE = {"s1": S1, "s2": S2, "s3": S3, "s4": S4, "s5": S5,
         "s6": S6, "s7": S7, "s8": S8, "s9": S9, "s10": S10}


def words(html):
    text = re.sub(r"<[^>]+>", " ", html)
    return len([w for w in re.split(r"\s+", text) if w.strip()])


def prose_only(html):
    text = re.sub(r"<ul>.*?</ul>", " ", html, flags=re.S)
    return words(text)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tokens", required=True)
    args = ap.parse_args()

    with open(args.tokens, encoding="utf-8") as fh:
        tokens = json.load(fh)

    tokens["prose"] = PROSE

    rows = tokens["plan_rows"]
    rows[1]["j"] = "Yahoo Finance NZDJPY=X spot composite close; not a broker quote."
    rows[2]["v"] = "Limit sell, unfilled (16.1 pips below the entry)"
    rows[4]["j"] = "Buffered above the H4 shelf at 89.986 (3 touches)."

    with open(args.tokens, "w", encoding="utf-8") as fh:
        json.dump(tokens, fh, indent=2, ensure_ascii=False)

    for key, html in PROSE.items():
        print(f"{key}: {words(html)} words ({prose_only(html)} outside bullets)")


if __name__ == "__main__":
    main()
