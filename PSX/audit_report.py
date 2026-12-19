import os
import re
import sys
import docx

def audit_folder(folder_path, symbol, yymmdd):
    errors = []
    warnings = []

    docx_path = os.path.join(folder_path, f"{symbol}_{yymmdd}.docx")
    pdf_path = os.path.join(folder_path, f"{symbol}_{yymmdd}.pdf")
    html_path = os.path.join(folder_path, f"{symbol}_{yymmdd}.html")
    info_path = os.path.join(folder_path, "info.txt")

    # 1. File existence checks
    for label, p in [("DOCX", docx_path), ("PDF", pdf_path), ("HTML", html_path), ("info.txt", info_path)]:
        if not os.path.exists(p) or os.path.getsize(p) == 0:
            errors.append(f"Missing or empty {label}: {p}")

    # 2. HTML word count & valuation/author checks
    if os.path.exists(html_path):
        with open(html_path, "r", encoding="utf-8") as f:
            html_text = f.read()
        m = re.search(r"<article>(.*?)</article>", html_text, re.DOTALL)
        if not m:
            errors.append("HTML missing <article> tag.")
        else:
            clean = re.sub(r"<[^>]+>", " ", m.group(1))
            wc = len(clean.split())
            print(f"[HTML] <article> word count: {wc}")
            if wc < 2000:
                errors.append(f"HTML <article> word count ({wc}) is below 2000 words.")
        for kw in ["Fair Value", "Discount", "Buy", "about-author", "application/ld+json"]:
            if kw.lower() not in html_text.lower():
                errors.append(f"HTML missing required element/keyword: {kw}")

        # Strict template compliance checks against Format to HMTL Ready Article.html
        if '<div id="titleImage">' not in html_text:
            errors.append('HTML #titleImage must match template exactly (<div id="titleImage"> with no inline style).')
        expected_img_prefix = f"https://raw.githubusercontent.com/tijarat/sfh/main/PSX/{symbol}/{symbol}_{yymmdd}/"
        ti_match = re.search(r'<div id="titleImage">(.*?)</div>', html_text, re.DOTALL)
        if ti_match:
            ti_block = ti_match.group(1)
            if expected_img_prefix not in ti_block or "-title-image.webp" not in ti_block:
                errors.append(f"HTML #titleImage must use {expected_img_prefix}[company-name]-{symbol.lower()}-title-image.webp for both href and src.")
            if 'style=' in ti_block:
                errors.append("HTML #titleImage must not contain inline style attributes.")
            if 'data-original-height="400"' not in ti_block or 'data-original-width="600"' not in ti_block:
                errors.append('HTML #titleImage <img> must keep template dimensions (data-original-height="400" data-original-width="600").')
        expected_pdf = f"{symbol}_{yymmdd}.pdf"
        if expected_pdf not in html_text:
            errors.append(f"HTML PDF download link must use underscore filename: {expected_pdf}")

    # 3. DOCX completeness check (all 23 sections + 14 questions + Fair Value/Discount/Buy)
    if os.path.exists(docx_path):
        d = docx.Document(docx_path)
        full_text = "\n".join(p.text for p in d.paragraphs)
        for t in d.tables:
            for row in t.rows:
                full_text += "\n" + " ".join(c.text for c in row.cells)

        # Check numbered sections 1. through 23.
        missing_secs = []
        for i in range(1, 24):
            if not re.search(rf"(?m)^\s*{i}\.\s+", full_text):
                missing_secs.append(str(i))
        if missing_secs:
            errors.append(f"DOCX missing individual numbered sections: {', '.join(missing_secs)}")

        # Check 14 investor questions
        q_count = len(re.findall(r"(?m)^\s*(?:Q?\d{1,2}\.)\s+.*\?", full_text))
        print(f"[DOCX] Investor questions detected: {q_count}")
        if q_count < 14:
            warnings.append(f"DOCX may have fewer than 14 investor questions detected ({q_count}).")

        for kw in ["Fair Value", "Discount", "Strong Buy", "Starter", "Cost of Equity"]:
            if kw.lower() not in full_text.lower():
                errors.append(f"DOCX missing valuation/buy-zone term: {kw}")

    # 4. info.txt checks
    if os.path.exists(info_path):
        with open(info_path, "r", encoding="utf-8") as f:
            info_text = f.read()
        if "bannner" in info_text:
            errors.append("info.txt contains 'bannner' typo.")
        if "<img href=" in info_text:
            errors.append("info.txt contains invalid '<img href=' instead of '<img src='.")
        if "10. Creator" not in info_text:
            errors.append("info.txt missing '10. Creator : StockForexHub.Com Archive'.")

    # 5. Chart and Banner existence checks
    files = os.listdir(folder_path)
    charts = [f for f in files if f.startswith("chart") and f.endswith(".png")]
    banners = [f for f in files if "title-banner." in f]
    title_imgs = [f for f in files if "title-image." in f]
    print(f"[ASSETS] Charts: {len(charts)}, Banners: {len(banners)}, AI Title Images: {len(title_imgs)}")
    if len(charts) < 4:
        errors.append(f"Expected at least 4 charts, found {len(charts)}")
    if len(banners) < 3:
        errors.append(f"Expected 3 banner formats (.jpg, .png, .webp), found {len(banners)}")
    if len(title_imgs) < 3:
        errors.append(f"Expected 3 AI title-image formats (.jpg, .png, .webp), found {len(title_imgs)}")

    print("\n--- AUDIT RESULT ---")
    if warnings:
        print("WARNINGS:")
        for w in warnings:
            print("  -", w)
    if errors:
        print("FAILED WITH ERRORS:")
        for e in errors:
            print("  -", e)
        sys.exit(1)
    else:
        print("ALL CHECKS PASSED SUCCESSFULLY!")
        sys.exit(0)

if __name__ == "__main__":
    if len(sys.argv) != 4:
        print("Usage: python audit_report.py <folder_path> <SYMBOL> <YYMMDD>")
        sys.exit(2)
    audit_folder(sys.argv[1], sys.argv[2], sys.argv[3])
