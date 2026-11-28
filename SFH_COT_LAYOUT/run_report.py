"""One weekly run, start to finish, in the order the spec mandates.

  python run_report.py --model "Qoder Agent (undisclosed)" --new
      create REPORTS/<model>/REPORT_<yyMMddHHmmss>/ and print its path

  python run_report.py --run <that folder>
      draw the four charts, write tokens.json; if any prose slot is empty, stop and
      list what to write. Fill them in <run>/tokens.json and run the same command
      again: it rebuilds, runs the gate, and only on a clean gate writes page_1..6.jpg.

Exit codes: 0 done, 2 waiting for prose, 1 failure (nothing is captured on failure).
"""
import argparse
import datetime as dt
import io
import json
import os
import subprocess
import sys

import pymupdf as fitz
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
REPORTS = os.path.join(ROOT, "REPORTS")
PY = sys.executable

JPG_W, JPG_H = 910, 1287
JPG_DPI = int(round(JPG_W / (210 / 25.4)))


def run_step(cmd, log_path=None):
    proc = subprocess.run(cmd, capture_output=True, text=True)
    text = (proc.stdout or "") + (proc.stderr or "")
    if log_path:
        with open(log_path, "w", encoding="utf-8") as fh:
            fh.write("$ " + " ".join(cmd) + "\n\n" + text)
    return proc.returncode, text


def new_run(model):
    model = model.strip()
    if not model:
        raise SystemExit("--model must be the full model name and version")
    run_dir = os.path.join(REPORTS, model,
                           "REPORT_" + dt.datetime.now().strftime("%y%m%d%H%M%S"))
    os.makedirs(os.path.join(run_dir, "data"), exist_ok=True)
    os.makedirs(os.path.join(run_dir, "charts"), exist_ok=True)
    print(run_dir)
    return run_dir


def prose_state(tokens_path):
    with open(tokens_path, encoding="utf-8") as fh:
        tokens = json.load(fh)
    prose = tokens.get("prose") or {}
    return [k for k, v in prose.items() if not (v or "").strip()]


def capture_jpgs(pdf_path, run_dir):
    doc = fitz.open(pdf_path)
    try:
        if len(doc) != 6:
            raise SystemExit(f"expected 6 pages, found {len(doc)}")
        for i, page in enumerate(doc, start=1):
            pix = page.get_pixmap(matrix=fitz.Matrix(JPG_DPI / 72, JPG_DPI / 72),
                                  alpha=False)
            im = Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGB")
            im = im.resize((JPG_W, JPG_H), Image.LANCZOS)
            out = os.path.join(run_dir, f"page_{i}.jpg")
            im.save(out, quality=92, subsampling=0)
            print("  ", os.path.basename(out), f"{im.size[0]}x{im.size[1]}")
    finally:
        doc.close()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", help="full model name and version (folder name)")
    ap.add_argument("--new", action="store_true", help="create a fresh run folder")
    ap.add_argument("--run", help="existing run folder to continue")
    args = ap.parse_args()

    if args.new:
        if not args.model:
            raise SystemExit("--new needs --model")
        new_run(args.model)
        print("write this run's data into the data/ folder above, then run again "
              "with --run <that folder>", file=sys.stderr)
        return 0

    if not args.run:
        raise SystemExit("pass --new (start a run) or --run <folder>")
    run_dir = os.path.abspath(args.run)
    data = os.path.join(run_dir, "data")
    charts = os.path.join(run_dir, "charts")
    tokens = os.path.join(run_dir, "tokens.json")
    pdf = os.path.join(run_dir, "report.pdf")
    qa = os.path.join(run_dir, "qa")

    if not os.path.isdir(data):
        raise SystemExit(f"no data folder: {data}")
    os.makedirs(charts, exist_ok=True)
    os.makedirs(qa, exist_ok=True)

    print("run:", run_dir)
    rc, text = run_step([PY, os.path.join(HERE, "charts.py"),
                         "--data", data, "--out", charts])
    if rc != 0:
        print(text)
        raise SystemExit("charts failed")
    print(text.strip())

    rc, text = run_step([PY, os.path.join(HERE, "make_tokens.py"),
                         "--data", data, "--out", tokens])
    if rc != 0:
        print(text)
        raise SystemExit("make_tokens failed")

    missing = prose_state(tokens)
    if missing:
        print("WAITING on prose:", ", ".join(missing))
        print("Fill those slots in", tokens, "then run the same command again.")
        return 2

    rc, text = run_step([PY, os.path.join(HERE, "build_pdf.py"),
                         "--tokens", tokens, "--charts-dir", run_dir,
                         "--out", pdf], log_path=os.path.join(qa, "gate_checks.txt"))
    print(text.strip().splitlines()[-1] if text.strip() else "")
    if rc != 0:
        print(text)
        raise SystemExit("build or gate failed - no JPGs written")

    capture_jpgs(pdf, run_dir)
    print("done:", pdf)
    return 0


if __name__ == "__main__":
    sys.exit(main())
