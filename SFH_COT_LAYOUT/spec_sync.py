"""Spec lock: the instruction files and the code that implements them move together.

build_pdf.py calls verify() before rendering, so a run cannot proceed after an
instruction file changed until someone has reviewed the code against it and recorded
the new state:

  python spec_sync.py                  # check (also run by build_pdf.py)
  python spec_sync.py --accept --note "what changed in the code to match"
"""
import argparse
import datetime
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PROMPT_DIR = os.path.join(HERE, "..", "REPORT PROMPT")
FILES = ["1. COT Weekly Prompt.txt", "2. Instructions.txt",
         "3. PDF Format.txt", "4. MD Format.txt",
         "5. Institutional Review & QA Checklist.txt",
         "6. MD Format to HMTL Ready Article.html",
         "7. Info.txt"]
RECORD = os.path.join(HERE, "spec_fingerprint.json")


def digest(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def current():
    missing = [n for n in FILES if not os.path.exists(os.path.join(PROMPT_DIR, n))]
    if missing:
        raise SystemExit("instruction file missing: " + ", ".join(missing))
    return {n: digest(os.path.join(PROMPT_DIR, n)) for n in FILES}


def verify(verbose=True):
    if not os.path.exists(RECORD):
        print("SPEC LOCK: no spec_fingerprint.json yet. Review the code against the "
              "instruction files, then run: python spec_sync.py --accept --note \"...\"")
        return 1
    with open(RECORD, encoding="utf-8") as fh:
        rec = json.load(fh)
    cur = current()
    changed = [n for n in FILES if rec["files"].get(n) != cur[n]]
    if changed:
        print("SPEC LOCK FAILED - instruction files changed since the last code review:")
        for n in changed:
            print("  -", n)
        print("  Review master_6page.html / make_tokens.py / build_pdf.py / gate_layout.py")
        print("  against the new wording, update what the change requires, then run:")
        print("    python spec_sync.py --accept --note \"<what you changed>\"")
        return 1
    if verbose:
        print(f"spec lock OK ({len(FILES)} files, accepted {rec['accepted_utc']})")
    return 0


def accept(note):
    if not note.strip():
        raise SystemExit("--accept needs --note describing the code review")
    rec = {
        "files": current(),
        "accepted_utc": datetime.datetime.now(datetime.timezone.utc)
                        .strftime("%Y-%m-%d %H:%M:%S UTC"),
        "note": note.strip(),
    }
    with open(RECORD, "w", encoding="utf-8") as fh:
        json.dump(rec, fh, indent=2, ensure_ascii=True)
        fh.write("\n")
    print("spec lock accepted:", RECORD)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--accept", action="store_true")
    ap.add_argument("--note", default="")
    args = ap.parse_args()
    if args.accept:
        accept(args.note)
        return 0
    return verify()


if __name__ == "__main__":
    sys.exit(main())
