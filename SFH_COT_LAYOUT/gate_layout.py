"""Conformance gate: refuse a PDF that drifted from the frozen master or file 3.

Re-runs every geometry check in measure_layout.py, then adds the content checks a
measurement cannot see: leftover tokens, fonts, colours, type sizes, frozen section
headings and per-page header/footer text.

  python gate_layout.py build/report.pdf tokens.json
"""
import json
import os
import re
import sys
from collections import Counter

import fitz

import measure_layout

HERE = os.path.dirname(os.path.abspath(__file__))
PALETTE = {"#122e59", "#ffffff", "#dc2626", "#16a34a",
           "#dbeafe", "#fee2e2", "#64748b", "#000000"}
ALLOWED_FONTS = {"ArialMT", "Arial-BoldMT", "Arial-ItalicMT", "Arial-BoldItalicMT"}
MIN_PT = 7.0
SECTION_HEADINGS = [
    "Section 1. Executive Summary & Market Direction",
    "Section 2. Eight-Currency Strength Scorecard",
    "Section 3. Weekly Institutional Positioning Dynamics",
    "Section 4. TFF Leveraged Funds Comparison",
    "Section 5. Complete 28-Pair Valuation Matrix & Separation Rankings",
    "Section 6. Leading Pair Technical Analysis:",
    "Section 7. Position-Sizing Example",
    "Section 8. Upcoming High-Impact Economic Events",
    "Section 9. Mandatory Weekend-Gap Risk Protocol",
    "Section 10. Methodology Limitations & Risk Disclosure",
]
CHART_TITLE_PREFIX = "Chart "


def spans(doc):
    out = []
    for i, page in enumerate(doc, 1):
        for block in page.get_text("dict")["blocks"]:
            for line in block.get("lines", []):
                for s in line["spans"]:
                    if s["text"].strip():
                        out.append({
                            "page": i, "text": s["text"].strip(), "size": round(s["size"], 1),
                            "font": s["font"].split("+")[-1],
                            "color": "#%06x" % s["color"], "y": s["bbox"][1] / measure_layout.MM,
                        })
    return out


def top(results, name, ok, detail=""):
    results.append((name, "pass", detail if ok else detail, "PASS" if ok else "FAIL"))


def pixel_at(page, x_mm, y_mm, dpi=150):
    pix = page.get_pixmap(dpi=dpi, clip=fitz.Rect(
        x_mm * measure_layout.MM, y_mm * measure_layout.MM,
        (x_mm + 0.5) * measure_layout.MM, (y_mm + 0.5) * measure_layout.MM))
    return pix.pixel(0, 0)[:3]


def is_colour(rgb, target, tol=8):
    return all(abs(a - b) <= tol for a, b in zip(rgb, target))


PALE_BLUE = (219, 234, 254)
PALE_RED = (254, 226, 226)


def content_checks(pdf_path, results, tokens):
    doc = fitz.open(pdf_path)
    sp = spans(doc)
    text = [s["text"] for s in sp]
    joined = "\n".join(text)

    leftovers = re.findall(r"\{\{[^}]*\}\}", joined)
    top(results, "no leftover template tokens", not leftovers,
        ", ".join(sorted(set(leftovers))[:3]))

    fonts = Counter(s["font"] for s in sp)
    bad_fonts = {f: n for f, n in fonts.items() if f not in ALLOWED_FONTS}
    top(results, "every span in Arial", not bad_fonts, str(bad_fonts))

    colours = Counter(s["color"] for s in sp)
    bad_colours = {c: n for c, n in colours.items() if c not in PALETTE}
    top(results, "colours inside the approved palette", not bad_colours, str(bad_colours))

    small = [(s["page"], s["text"][:30], s["size"]) for s in sp if s["size"] < MIN_PT]
    top(results, f"no text below {MIN_PT} pt", not small, str(small[:3]))

    missing = [h for h in SECTION_HEADINGS if h not in joined]
    top(results, "all ten section headings present", not missing, "; ".join(missing))

    heads = [s for s in sp if s["size"] == 16.0]
    top(results, "10 headings at 16 pt",
        len(heads) == 10 and all(s["text"].startswith("Section ") for s in heads),
        f"{len(heads)} spans")

    charts = [s for s in sp if s["text"].startswith(CHART_TITLE_PREFIX)]
    ok_charts = len(charts) == 4 and all(s["size"] == 14.0 and s["color"] == "#122e59"
                                         and s["font"] == "Arial-BoldMT" for s in charts)
    top(results, "4 chart titles, Arial Bold 14 pt navy", ok_charts,
        str([(c["text"][:12], c["size"], c["color"], c["font"]) for c in charts]))

    cover = [s for s in sp if s["page"] == 1]
    top(results, "cover super-header 20 pt bold navy",
        any(s["text"].startswith("STOCKFOREXHUB.COM RESEARCH DESK") and s["size"] == 20.0
            and s["font"] == "Arial-BoldMT" and s["color"] == "#122e59" for s in cover),
        "")
    top(results, "cover title 28 pt bold navy",
        any(s["text"].startswith("Weekly Forex COT Outlook") and s["size"] == 28.0
            and s["font"] == "Arial-BoldMT" and s["color"] == "#122e59" for s in cover),
        "")
    top(results, "cover subtitle 14 pt bold black",
        any(s["size"] == 14.0 and s["color"] == "#000000" and s["font"] == "Arial-BoldMT"
            for s in cover), "")
    top(results, "cover disclaimer 8 pt navy",
        any(s["text"].startswith("COT data reflects delayed futures positioning")
            and s["size"] == 8.0 and s["color"] == "#122e59" for s in cover), "")

    body = [s for s in sp if s["size"] == 12.0 and s["page"] > 1]
    top(results, "body copy 12 pt on pages 2-6", len(body) >= 50, f"{len(body)} spans")

    idx = next((i for i, s in enumerate(cover) if s["text"].startswith("(Score Separation:")), None)
    lead_ok = False
    if idx:
        run1, run2 = cover[idx - 1], cover[idx]
        direction = re.match(r"(BUY|SELL) ", run1["text"])
        colour = "#dc2626" if direction and direction.group(1) == "SELL" else "#16a34a"
        lead_ok = (re.fullmatch(r"(BUY|SELL) [A-Z]{6}", run1["text"]) is not None
                   and run1["font"] == "Arial-BoldMT" and run1["color"] == colour
                   and run2["font"] == "ArialMT" and run2["color"] == "#122e59"
                   and re.fullmatch(r"\(Score Separation: \d+\.\d{2} Points\)", run2["text"]))
    top(results, "leading candidate is two runs, direction coloured", lead_ok,
        "" if lead_ok else "missing or malformed pair run")

    s10 = next((s for s in sp if s["page"] == 6 and s["text"].startswith("Section 10.")), None)
    disclosure = [s for s in sp
                  if s["page"] == 6 and s10 and s10["y"] + 2 < s["y"] < 270]
    top(results, "Section 10 disclosure 11 pt",
        bool(disclosure) and any(s["size"] == 11.0 for s in disclosure)
        and not any(s["size"] > 11.5 for s in disclosure),
        str(sorted({s["size"] for s in disclosure})))

    p5 = [s for s in sp if s["page"] == 5]
    plan_head = next(s["y"] for s in p5 if s["text"].startswith("Parameter"))
    next_sec = next(s["y"] for s in p5 if s["text"].startswith("Section 7."))
    doc2 = fitz.open(pdf_path)
    p2, p4 = doc2[1], doc2[3]
    def row_background(page_no, text, target):
        page = doc2[page_no - 1]
        for b in page.get_text("dict")["blocks"]:
            for line in b.get("lines", []):
                for s in line["spans"]:
                    if s["text"].strip() == text:
                        x_mm = s["bbox"][0] / measure_layout.MM - 4.0
                        y_mm = (s["bbox"][1] + s["bbox"][3]) / 2 / measure_layout.MM
                        return is_colour(pixel_at(page, x_mm, y_mm), target)
        return False
    top(results, "scorecard highlights highest in pale blue",
        row_background(2, tokens["scorecard"][0]["currency"], PALE_BLUE), "")
    top(results, "scorecard highlights lowest in pale red",
        row_background(2, tokens["scorecard"][-1]["currency"], PALE_RED), "")
    top(results, "28-pair table highlights rank 1",
        row_background(4, tokens["pairs"][0]["pair"], PALE_BLUE), "")
    doc2.close()

    plans = [s for s in p5 if plan_head <= s["y"] < next_sec]
    top(results, "trade-plan table 10 pt",
        bool(plans) and all(s["size"] == 10.0 for s in plans),
        str(sorted({s["size"] for s in plans})))

    s8 = next((s for s in sp if s["page"] == 6 and s["text"].startswith("Section 8.")), None)
    s9 = next((s for s in sp if s["page"] == 6 and s["text"].startswith("Section 9.")), None)
    head = next((s for s in sp if s["page"] == 6 and s["text"] == "Date"
                 and s8 and s["y"] > s8["y"]), None)
    events = [s for s in sp if s["page"] == 6 and head and s9
              and head["y"] - 3 <= s["y"] < s9["y"] - 2]
    top(results, "events table 10 pt",
        len(events) > 20 and all(s["size"] == 10.0 for s in events),
        str(sorted({s["size"] for s in events})))

    for page in range(2, 7):
        page_text = "\n".join(s["text"] for s in sp if s["page"] == page)
        top(results, f"p{page} header and footer text",
            "STOCKFOREXHUB.COM" in page_text
            and "Financial Research | For Educational & Analytical Purposes Only" in page_text
            and f"Page {page} of 6" in page_text, "")
    cover_text = "\n".join(s["text"] for s in cover)
    top(results, "cover has no footer or page number",
        "Page 1 of 6" not in cover_text and "Financial Research |" not in cover_text, "")
    doc.close()


def gate(pdf_path, tokens):
    if not os.path.exists(pdf_path):
        raise SystemExit(f"no such PDF: {pdf_path}")
    results, checks = measure_layout.measure(pdf_path)
    measure_layout.report(results, checks)
    failures = [c for c in checks if c[-1] != "PASS"] + [r for r in results if r[-1] != "PASS"]

    content = []
    content_checks(pdf_path, content, tokens)
    print("\n" + "-" * 98)
    for name, _, detail, status in content:
        print(f"{name:<60} {status:>6}  {detail[:28]}")
    failures += [c for c in content if c[-1] != "PASS"]

    print("-" * 98)
    print(f"{len(content)} content checks, {len(failures)} failure(s)")
    return 0 if not failures else 1


def main():
    if len(sys.argv) != 3:
        raise SystemExit("usage: python gate_layout.py <report.pdf> <tokens.json>")
    with open(sys.argv[2], encoding="utf-8") as fh:
        tokens = json.load(fh)
    return gate(sys.argv[1], tokens)


if __name__ == "__main__":
    sys.exit(main())
