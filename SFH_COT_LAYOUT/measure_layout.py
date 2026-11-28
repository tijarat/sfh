"""Measure a rendered report against geometry_spec.json.

Edges are ink edges from a 300 dpi render, not font boxes, because the spec
positions text by its visible cap-top and baseline-bottom. Exits non-zero if
any check is outside page.tolerance_mm.
"""
import json
import re
import os
import sys

import fitz
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
MM = 72.0 / 25.4
DPI = 300
PPM = DPI / 25.4


def load_spec():
    with open(os.path.join(HERE, "geometry_spec.json"), encoding="utf-8") as fh:
        return json.load(fh)


def dark_mask(page):
    pix = page.get_pixmap(dpi=DPI)
    arr = np.frombuffer(pix.samples, dtype=np.uint8).reshape(
        pix.height, pix.width, pix.n)[:, :, :3].astype(np.int32)
    return arr.sum(axis=2) < 720          # anything not near-white


def band(mask, y0, y1, x0=0.0, x1=210.0):
    a = mask[int(y0 * PPM):int(y1 * PPM), int(x0 * PPM):int(x1 * PPM)]
    rows = np.where(a.any(axis=1))[0]
    if not len(rows):
        return None
    return round(rows[0] / PPM + y0, 3), round(rows[-1] / PPM + y0, 3)


def bands(mask, y0, y1, x0=0.0, x1=210.0, gap=0.6):
    """Contiguous ink bands (top, bottom) in mm, splitting on gaps >= `gap`."""
    a = mask[int(y0 * PPM):int(y1 * PPM), int(x0 * PPM):int(x1 * PPM)]
    rows = np.where(a.any(axis=1))[0]
    if not len(rows):
        return []
    out = []
    start = prev = rows[0]
    for r in rows[1:]:
        if (r - prev) / PPM >= gap:
            out.append((start / PPM + y0, prev / PPM + y0))
            start = r
        prev = r
    out.append((start / PPM + y0, prev / PPM + y0))
    return [(round(a_, 3), round(b_, 3)) for a_, b_ in out]


def rules(page):
    out = []
    for d in page.get_drawings():
        r = d["rect"]
        w = r.width / MM
        h = r.height / MM
        if h < 0.6 and w > 100:
            out.append({"y": round(r.y0 / MM, 3), "x0": round(r.x0 / MM, 3),
                        "w": round(w, 3), "color": d.get("color")})
    return out


def boxes(page, min_w):
    """Visible outer extents: the stroked path sits half a stroke inside."""
    out = []
    for d in page.get_drawings():
        r = d["rect"]
        half = (d.get("width") or 0) / 2.0
        w = (r.width + 2 * half) / MM
        h = (r.height + 2 * half) / MM
        if min_w <= w <= 170 and 10 < h < 250:
            out.append({"y": round((r.y0 - half) / MM, 3),
                        "x0": round((r.x0 - half) / MM, 3),
                        "w": round(w, 3), "h": round(h, 3)})
    return out


def text_lines(page):
    """(top_mm, bottom_mm, size, text) for every text line on the page."""
    out = []
    for b in page.get_text("dict")["blocks"]:
        for l in b.get("lines", []):
            t = "".join(s["text"] for s in l["spans"]).strip()
            if not t:
                continue
            out.append((l["bbox"][1] / MM, l["bbox"][3] / MM,
                        l["spans"][0]["size"], t))
    return out


def check(results, name, spec, obs, tol):
    if obs is None:
        results.append((name, spec, None, None, "MISSING"))
        return
    d = obs - spec
    results.append((name, spec, round(obs, 3), round(d, 3),
                    "PASS" if abs(d) <= tol else "FAIL"))


def measure(pdf_path, gap_mm=2.0):
    spec = load_spec()
    tol = spec["page"]["tolerance_mm"]
    doc = fitz.open(pdf_path)
    results = []
    checks = []

    n = doc.page_count
    checks.append(("page count", 6, n, n - 6, "PASS" if n == 6 else "FAIL"))

    # ---------------- page 1
    p1 = doc[0]
    size = (p1.rect.width / MM, p1.rect.height / MM)
    checks.append(("page width mm", 210.0, round(size[0], 2),
                   round(size[0] - 210.0, 3),
                   "PASS" if abs(size[0] - 210.0) <= tol else "FAIL"))
    checks.append(("page height mm", 297.0, round(size[1], 2),
                   round(size[1] - 297.0, 3),
                   "PASS" if abs(size[1] - 297.0) <= tol else "FAIL"))
    m = dark_mask(p1)
    c = spec["cover"]

    check(results, "p1 super-header ink top", c["super_header"]["ink_top_mm"],
          (band(m, 10, 23, 20, 190) or (None,))[0], tol)
    check(results, "p1 title ink top", c["title"]["ink_top_mm"],
          (band(m, 56, 74, 20, 190) or (None,))[0], tol)
    subs = bands(m, 74.6, 90, 20, 190)
    check(results, "p1 subtitle 1 ink top", c["subtitle"]["ink_top_line1_mm"],
          subs[0][0] if len(subs) > 0 else None, tol)
    check(results, "p1 subtitle 2 ink top", c["subtitle"]["ink_top_line2_mm"],
          subs[1][0] if len(subs) > 1 else None, tol)

    r1 = [r for r in rules(p1) if r["w"] < 160]
    check(results, "p1 divider y", c["divider"]["line_top_mm"],
          r1[0]["y"] if r1 else None, tol)
    if r1:
        checks.append(("p1 divider x0", 30.0, r1[0]["x0"],
                       round(r1[0]["x0"] - 30.0, 3),
                       "PASS" if abs(r1[0]["x0"] - 30.0) <= tol else "FAIL"))
        checks.append(("p1 divider width", 150.0, r1[0]["w"],
                       round(r1[0]["w"] - 150.0, 3),
                       "PASS" if abs(r1[0]["w"] - 150.0) <= tol else "FAIL"))

    bx = sorted(boxes(p1, 160), key=lambda b: b["y"])
    check(results, "p1 metadata box top", c["metadata_box"]["top_mm"],
          bx[0]["y"] if bx else None, tol)
    check(results, "p1 callout box top", c["callout_box"]["top_mm"],
          bx[1]["y"] if len(bx) > 1 else None, tol)
    for i, b in enumerate(bx[:2]):
        checks.append((f"p1 box{i+1} width", 165.0, b["w"],
                       round(b["w"] - 165.0, 3),
                       "PASS" if abs(b["w"] - 165.0) <= tol else "FAIL"))

    prep = band(m, 258, 276, 20, 190)
    check(results, "p1 prepared-by ink bottom", 297.0 - c["prepared_by"]["ink_bottom_from_bottom_mm"],
          prep[1] if prep else None, tol)
    disc = band(m, 276, 296, 10, 200)
    check(results, "p1 disclaimer ink bottom", 297.0 - c["disclaimer"]["ink_bottom_from_bottom_mm"],
          disc[1] if disc else None, tol)

    # ---------------- pages 2-6
    g = spec["pages_2_to_6"]
    for idx in range(1, n):
        page = doc[idx]
        tag = f"p{idx+1}"
        mm = dark_mask(page)
        hdr = band(mm, 10, 22.5, 9, 201)
        check(results, f"{tag} header ink top", g["header"]["ink_top_mm"],
              hdr[0] if hdr else None, tol)
        ft = band(mm, 275, 292, 9, 201)
        merged = ft is not None and (ft[1] - ft[0]) > 5.0
        check(results, f"{tag} footer ink top", g["footer"]["ink_top_mm"],
              None if merged else ft[0], tol)
        check(results, f"{tag} footer ink bottom", g["footer"]["ink_bottom_mm"],
              None if merged else ft[1], tol)

        rr = rules(page)
        head = [r for r in rr if abs(r["w"] - 190.24) < 1.0]
        check(results, f"{tag} header rule y", g["header"]["rule_below"]["y_mm"],
              head[0]["y"] if head else None, tol)
        if head:
            checks.append((f"{tag} header rule x0", g["margin_left_mm"], head[0]["x0"],
                           round(head[0]["x0"] - g["margin_left_mm"], 3),
                           "PASS" if abs(head[0]["x0"] - g["margin_left_mm"]) <= tol else "FAIL"))
        big = [r for r in rr if abs(r["w"] - 200.0) < 1.0]
        for i, r in enumerate(big):
            checks.append((f"{tag} divider{i+1} x0", 5.0, r["x0"],
                           round(r["x0"] - 5.0, 3),
                           "PASS" if abs(r["x0"] - 5.0) <= tol else "FAIL"))

        first = band(mm, 24.5, 32, 9, 201)
        if idx == 1:
            check(results, f"{tag} section-1 heading ink top",
                  g["section_heading"]["ink_top_first_mm"],
                  first[0] if first else None, tol)

        # overflow: the last body line must clear the footer
        body = [b for _, b, _, tx in text_lines(page)
                if not tx.startswith("Financial Research")
                and not re.match(r"^Page \d of 6$", tx)]
        if body:
            gap = g["footer"]["ink_top_mm"] - max(body)
            checks.append((f"{tag} content bottom clearance mm", f">= {gap_mm:.1f}",
                           round(gap, 3), round(gap - gap_mm, 3),
                           "PASS" if gap >= gap_mm else "FAIL"))

        # charts
        for info in page.get_image_info():
            b = fitz.Rect(info["bbox"])
            w = b.width / MM
            h = b.height / MM
            cw, ch = g["chart_box"]["width_mm"], g["chart_box"]["height_mm"]
            checks.append((f"{tag} chart box {w:.1f}x{h:.1f}", f"{cw:.1f}x{ch:.1f}",
                           f"{w:.2f}x{h:.2f}",
                           round(max(abs(w - cw), abs(h - ch)), 3),
                           "PASS" if abs(w - cw) <= 1.0 and abs(h - ch) <= 1.0 else "FAIL"))

    doc.close()
    return results, checks


def report(results, checks):
    bad = 0
    print(f"{'check':46} {'spec':>14} {'observed':>14} {'delta':>8}  status")
    print("-" * 98)
    for row in results:
        name, sp, ob, d, st = row
        if st in ("FAIL", "MISSING"):
            bad += 1
        print(f"{name:46} {str(sp):>14} {str(ob):>14} {str(d):>8}  {st}")
    print("-" * 98)
    for name, sp, ob, d, st in checks:
        if st == "FAIL":
            bad += 1
        print(f"{name:46} {str(sp):>14} {str(ob):>14} {str(d):>8}  {st}")
    print(f"\n{bad} failing check(s)")
    return bad


def main(pdf_path):
    return 1 if report(*measure(pdf_path)) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else
                  os.path.join(HERE, "build", "proof.pdf")))
