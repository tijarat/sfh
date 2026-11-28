"""One-time calibration of master_6page.html against geometry_spec.json.

Chromium snaps CSS layout to 0.2646 mm (1 px at 96 dpi), so a `top` value alone
cannot hit every millimetre. Each anchor therefore carries a base `top` plus a
`*-dy` transform nudge, which moves the paint continuously. This script measures
the rendered PDF, adds the residual to each `*-dy`, and repeats until every
anchored edge is inside the spec tolerance.

Run after any CSS change:  python calibrate.py
"""
import io
import os
import re
import sys

import build_pdf
import measure_layout as M

HERE = os.path.dirname(os.path.abspath(__file__))
MASTER = os.path.join(HERE, "master_6page.html")
PROOF = os.path.join(HERE, "build", "cal.pdf")

# measured check name -> CSS variable holding that anchor's fine nudge
ANCHORS = {
    "p1 super-header ink top": "--c-sh-dy",
    "p1 title ink top": "--c-title-dy",
    "p1 subtitle 1 ink top": "--c-sub1-dy",
    "p1 subtitle 2 ink top": "--c-sub2-dy",
    "p1 divider y": "--c-div-dy",
    "p1 metadata box top": "--c-box-dy",
    "p1 callout box top": "--c-callout-dy",
    "p1 prepared-by ink bottom": "--c-prepared-dy",
    "p1 disclaimer ink bottom": "--c-disclaimer-dy",
    "p2 header ink top": "--hdr-dy",
    "p2 header rule y": "--hdr-rule-dy",
    "p2 section-1 heading ink top": "--content-dy",
    "p2 footer ink top": "--ftr-dy",
}
# anchors measured on two edges of the same element: average their residuals
PAIRS = {"--ftr-dy": ["p2 footer ink top", "p2 footer ink bottom"]}


def read_var(text, var):
    m = re.search(r"(%s:%s)(-?[\d.]+)mm" % (re.escape(var), r"\s*"), text)
    return float(m.group(2))


def write_var(text, var, value):
    return re.sub(r"(%s:%s)(-?[\d.]+)mm" % (re.escape(var), r"\s*"),
                  lambda m: m.group(1) + ("%.3f" % value) + "mm", text)


def residuals(results):
    """Signed nudge per CSS variable: how far to move the element (+, down)."""
    obs = {r[0]: r[3] for r in results if r[2] is not None}
    out = {}
    for name, var in ANCHORS.items():
        if var in PAIRS:
            vals = [-obs[n] for n in PAIRS[var] if n in obs]
            out[var] = sum(vals) / len(vals) if vals else None
        else:
            out[var] = -obs[name] if name in obs else None
    return out


def main():
    tokens = __import__("json").loads(io.open(
        os.path.join(HERE, "tokens.json"), encoding="utf-8").read())
    for it in range(1, 6):
        html = build_pdf.build(tokens, filler=True,
                               charts_dir=os.path.join(HERE, "build"))
        os.makedirs(os.path.dirname(PROOF), exist_ok=True)
        build_pdf.render(html, PROOF)
        results, _ = M.measure(PROOF)
        res = residuals(results)
        worst = max(abs(v) for v in res.values() if v is not None)
        print(f"iteration {it}: worst residual {worst:.3f} mm")
        for name, var in ANCHORS.items():
            val = res.get(var)
            print(f"   {name:34} {var:16} {('%.3f' % val) if val is not None else 'n/a':>8}")
        if worst <= 0.09:
            print("converged")
            break
        text = io.open(MASTER, encoding="utf-8").read()
        for var, val in res.items():
            if val is None:
                continue
            text = write_var(text, var, read_var(text, var) + val)
        io.open(MASTER, "w", encoding="utf-8").write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
