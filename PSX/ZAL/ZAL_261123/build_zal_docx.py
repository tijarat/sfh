import os
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import qn, nsdecls

def create_zal_report():
    doc = docx.Document()
    
    # Page setup - 1 inch margins
    sections = doc.sections
    for section in sections:
        section.top_margin = Inches(1.0)
        section.bottom_margin = Inches(1.0)
        section.left_margin = Inches(1.0)
        section.right_margin = Inches(1.0)
        section.different_first_page_header_footer = True

    # Color Palette
    c_navy = RGBColor(15, 23, 42)       # Slate Navy
    c_teal = RGBColor(13, 148, 136)     # Teal / Emerald
    c_amber = RGBColor(217, 119, 6)     # Amber Gold
    c_slate = RGBColor(71, 85, 105)     # Slate Gray
    c_charcoal = RGBColor(30, 41, 59)   # Charcoal
    c_green = RGBColor(5, 150, 105)     # Emerald Green
    c_red = RGBColor(220, 38, 38)       # Crimson

    def set_cell_shading(cell, color_hex):
        shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{color_hex}"/>')
        cell._tc.get_or_add_tcPr().append(shading)

    def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
        tcPr = cell._tc.get_or_add_tcPr()
        tcMar = parse_xml(f'<w:tcMar {nsdecls("w")}><w:top w:w="{top}" w:type="dxa"/><w:bottom w:w="{bottom}" w:type="dxa"/><w:left w:w="{left}" w:type="dxa"/><w:right w:w="{right}" w:type="dxa"/></w:tcMar>')
        tcPr.append(tcMar)

    def add_p(text, space_after=6, line_spacing=1.15, bold=False, italic=False, color=c_charcoal):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.space_after = Pt(space_after)
        p.paragraph_format.line_spacing = line_spacing
        run = p.add_run(text)
        run.font.name = 'Calibri (Headings)'
        run.font.size = Pt(11)
        run.bold = bold
        run.italic = italic
        run.font.color.rgb = color
        return p

    def add_h1(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(14)
        p.paragraph_format.space_after = Pt(6)
        p.paragraph_format.keep_with_next = True
        run = p.add_run(text.upper())
        run.font.name = 'Calibri (Headings)'
        run.font.size = Pt(13)
        run.bold = True
        run.font.color.rgb = c_navy
        return p

    def add_h2(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(10)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.keep_with_next = True
        run = p.add_run(text)
        run.font.name = 'Calibri (Headings)'
        run.font.size = Pt(11.5)
        run.bold = True
        run.font.color.rgb = c_amber
        return p

    def add_bullet(text, level=0, space_after=4):
        p = doc.add_paragraph(style='List Bullet')
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.space_after = Pt(space_after)
        p.paragraph_format.line_spacing = 1.15
        run = p.add_run(text)
        run.font.name = 'Calibri (Headings)'
        run.font.size = Pt(11)
        run.font.color.rgb = c_charcoal
        return p

    # Configure Header & Footer for normal pages
    sec = sections[0]
    header = sec.header
    hp = header.paragraphs[0]
    hp.text = ""
    htab = header.add_table(rows=1, cols=3, width=Inches(6.5))
    htab.alignment = WD_TABLE_ALIGNMENT.CENTER
    # Header cell 0
    c0 = htab.cell(0, 0)
    p0 = c0.paragraphs[0]
    p0.alignment = WD_ALIGN_PARAGRAPH.LEFT
    r0 = p0.add_run("StockForexHub.Com")
    r0.font.name = 'Calibri (Headings)'
    r0.font.size = Pt(8.5)
    r0.bold = True
    r0.font.color.rgb = c_slate
    # Header cell 1
    c1 = htab.cell(0, 1)
    p1 = c1.paragraphs[0]
    p1.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r1 = p1.add_run("RESEARCH & VALUATION REPORT:PSX:ZAL")
    r1.font.name = 'Calibri (Headings)'
    r1.font.size = Pt(8.5)
    r1.bold = True
    r1.font.color.rgb = c_navy
    # Header cell 2
    c2 = htab.cell(0, 2)
    p2 = c2.paragraphs[0]
    p2.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    r2 = p2.add_run("23-NOV-2026")
    r2.font.name = 'Calibri (Headings)'
    r2.font.size = Pt(8.5)
    r2.bold = True
    r2.font.color.rgb = c_slate

    # Footer
    footer = sec.footer
    fp = footer.paragraphs[0]
    fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    frun1 = fp.add_run("Page ")
    frun1.font.name = 'Calibri (Headings)'
    frun1.font.size = Pt(9)
    frun1.font.color.rgb = c_slate

    frun2 = fp.add_run()
    frun2.font.name = 'Calibri (Headings)'
    frun2.font.size = Pt(9)
    fld1 = OxmlElement('w:fldChar')
    fld1.set(qn('w:fldCharType'), 'begin')
    instr1 = OxmlElement('w:instrText')
    instr1.set(qn('xml:space'), 'preserve')
    instr1.text = 'PAGE'
    fld2 = OxmlElement('w:fldChar')
    fld2.set(qn('w:fldCharType'), 'separate')
    fld3 = OxmlElement('w:fldChar')
    fld3.set(qn('w:fldCharType'), 'end')
    frun2._r.append(fld1)
    frun2._r.append(instr1)
    frun2._r.append(fld2)
    frun2._r.append(fld3)

    frun3 = fp.add_run(" of ")
    frun3.font.name = 'Calibri (Headings)'
    frun3.font.size = Pt(9)
    frun3.font.color.rgb = c_slate

    frun4 = fp.add_run()
    frun4.font.name = 'Calibri (Headings)'
    frun4.font.size = Pt(9)
    fld4 = OxmlElement('w:fldChar')
    fld4.set(qn('w:fldCharType'), 'begin')
    instr2 = OxmlElement('w:instrText')
    instr2.set(qn('xml:space'), 'preserve')
    instr2.text = 'NUMPAGES'
    fld5 = OxmlElement('w:fldChar')
    fld5.set(qn('w:fldCharType'), 'separate')
    fld6 = OxmlElement('w:fldChar')
    fld6.set(qn('w:fldCharType'), 'end')
    frun4._r.append(fld4)
    frun4._r.append(instr2)
    frun4._r.append(fld5)
    frun4._r.append(fld6)

    # -------------------------------------------------------------------------
    # COVER / TITLE PAGE
    # -------------------------------------------------------------------------
    tp_space = doc.add_paragraph()
    tp_space.paragraph_format.space_before = Pt(25)

    p_badge = doc.add_paragraph()
    p_badge.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_badge = p_badge.add_run("INSTITUTIONAL EQUITY RESEARCH & DEEP FORENSIC VALUATION DOSSIER")
    r_badge.font.name = 'Calibri (Headings)'
    r_badge.font.size = Pt(11.5)
    r_badge.bold = True
    r_badge.font.color.rgb = c_teal

    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_before = Pt(8)
    p_title.paragraph_format.space_after = Pt(6)
    r_title = p_title.add_run("ZAREA LIMITED")
    r_title.font.name = 'Calibri (Headings)'
    r_title.font.size = Pt(26)
    r_title.bold = True
    r_title.font.color.rgb = c_navy

    p_ticker = doc.add_paragraph()
    p_ticker.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_ticker.paragraph_format.space_after = Pt(16)
    r_ticker = p_ticker.add_run("PSX: ZAL | TECHNOLOGY & COMMUNICATION | B2B COMMODITY MARKETPLACE")
    r_ticker.font.name = 'Calibri (Headings)'
    r_ticker.font.size = Pt(12)
    r_ticker.bold = True
    r_ticker.font.color.rgb = c_slate

    # Embed banner image
    banner_img_path = r"C:\Users\muhiuddin\OneDrive - Punjab Group of Colleges\Projects\SFH\PSX\ZAL\ZAL_261123\zarea-limited-zal-title-banner.jpg"
    if os.path.exists(banner_img_path):
        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img.paragraph_format.space_after = Pt(16)
        p_img.add_run().add_picture(banner_img_path, width=Inches(6.2))

    # Summary Snapshot Table on Cover Page
    snap_tab = doc.add_table(rows=5, cols=4)
    snap_tab.alignment = WD_TABLE_ALIGNMENT.CENTER
    snap_data = [
        [("Current Share Price", "PKR 31.10"), ("12-Month Target Price", "PKR 46.50 (+49.5%)")],
        [("Market Capitalization", "PKR 8.16 Billion"), ("Shares Outstanding", "262.50 Million Shares")],
        [("Trailing P/E Multiple (FY26)", "5.86x (EPS Rs. 5.31)"), ("Q1 FY27 EPS (Sep-2026)", "PKR 2.20 (Rs. 8.80 Run-Rate)")],
        [("STZA Tax Exemption Status", "10-Year Zone Enterprise Exemption"), ("Right Issue Announcement", "120M Shares @ Rs.25 (PKR 3.0B)")],
        [("Credit Rating (PACRA)", "A- (Long-Term) / A1 (Short-Term)"), ("Investment Recommendation", "SPECULATIVE GROWTH / WATCHLIST")]
    ]
    for r_idx, row_pair in enumerate(snap_data):
        col_idx = 0
        for item in row_pair:
            c_lbl = snap_tab.cell(r_idx, col_idx)
            set_cell_shading(c_lbl, "F1F5F9")
            set_cell_margins(c_lbl, 70, 70, 90, 90)
            p = c_lbl.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            r = p.add_run(item[0])
            r.font.name = 'Calibri (Headings)'
            r.font.size = Pt(8.5)
            r.bold = True
            r.font.color.rgb = c_slate
            
            c_val = snap_tab.cell(r_idx, col_idx + 1)
            set_cell_shading(c_val, "FFFFFF")
            set_cell_margins(c_val, 70, 70, 90, 90)
            p2 = c_val.paragraphs[0]
            p2.alignment = WD_ALIGN_PARAGRAPH.RIGHT
            r2 = p2.add_run(item[1])
            r2.font.name = 'Calibri (Headings)'
            r2.font.size = Pt(8.5)
            r2.bold = True
            r2.font.color.rgb = c_teal if "+" in item[1] or "GROWTH" in item[1] or "10-Year" in item[1] else c_navy
            col_idx += 2

    p_meta = doc.add_paragraph()
    p_meta.paragraph_format.space_before = Pt(20)
    p_meta.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_meta = p_meta.add_run("Prepared by: StockForexHub Research Desk | Forensic & Institutional Equity Division\nPublication Date: November 23, 2026 | Location: Lahore, Pakistan\nAudited Source Universe: PSX Disclosures, Annual Audited Accounts, SECP Filings, PACRA Ratings, STZA Framework")
    r_meta.font.name = 'Calibri (Headings)'
    r_meta.font.size = Pt(9.5)
    r_meta.italic = True
    r_meta.font.color.rgb = c_slate

    doc.add_page_break()

    # -------------------------------------------------------------------------
    # SECTION 1: RESEARCH STANDARDS, LIMITATIONS & SOURCE HIERARCHY
    # -------------------------------------------------------------------------
    add_h1("1. Research Standards, Limitations & Source Hierarchy")
    add_p("This institutional equity research report on Zarea Limited (PSX: ZAL) is prepared under the rigorous analytical and forensic accounting standards of StockForexHub.com. Our mandate is to evaluate the company from the perspective of an institutional investor intending to own the business for a 5-to-10-year horizon, rather than a short-term retail momentum trader. We apply strict forensic scrutiny to dissect revenue recognition, gross trading margins versus digital platform transaction fees, balance-sheet exposure, treasury mark-up and other income composition, and governance structures.")
    add_p("Source Hierarchy & Primary Evidentiary Universe:")
    add_bullet("Pakistan Stock Exchange (PSX) company announcements, financial statement filings, corporate briefings, and right-issue offer documents.")
    add_bullet("Securities and Exchange Commission of Pakistan (SECP) regulatory filings, corporate incorporation archives, and public offering prospectuses.")
    add_bullet("Audited Annual Financial Statements for FY2023, FY2024, FY2025, and FY2026 audited by independent statutory auditors, alongside condensed interim quarterly statements through Q1 FY2027 (ended September 30, 2026).")
    add_bullet("Pakistan Credit Rating Agency (PACRA) credit evaluation dossiers, rating reports on short-term Sukuk debt instruments, and entity reviews.")
    add_bullet("Special Technology Zones Authority (STZA) regulatory criteria, Zone Enterprise license guidelines, and corporate income tax exemption frameworks.")
    add_bullet("Independent market feedback from industrial manufacturers, commodity buyers, and agricultural processing clients.")
    add_p("Analytical Limitations & Forensic Adjustments Disclosed: Zarea Limited transitioned from a private entity (Vision 2A (Pvt.) Limited, incorporated in 2020) into a public listed entity via an IPO in early 2025. Consequently, audited public market data spans 4 to 5 operating years rather than a full 10-year public cycle. Furthermore, forensic examination reveals that in FY2026, Other Income (PKR 873.0 million) derived from short-term investment mark-up and treasury trading constituted 62.6% of reported Net Profit (PKR 1,394.4 million). Such non-operating earnings require careful segmentation from recurring core platform trading margins.")

    # -------------------------------------------------------------------------
    # SECTION 2: EXECUTIVE INVESTMENT SUMMARY & VERDICT
    # -------------------------------------------------------------------------
    add_h1("2. Executive Investment Summary & Verdict")
    add_p("Zarea Limited (PSX: ZAL) operates as Pakistan's pioneer and only publicly listed digital B2B commodity trading platform and supply-chain digitizer. The company connects corporate enterprises, commercial manufacturers, and SME buyers with suppliers of bulk raw materials—predominantly building materials (cement, steel), energy and industrial inputs (local coal, chemicals, sugar, cotton yarn), and agricultural commodities (grains, pulses, biomass).")
    add_p("Investment Verdict: SPECULATIVE GROWTH / WATCHLIST. While Zarea exhibits hyper-growth in gross revenue (+106.6% YoY to PKR 2.77 billion in FY26 and +54.3% YoY to PKR 1.21 billion in Q1 FY27) and benefits immensely from a 10-year corporate tax holiday under the STZA regime, conservative investors must distinguish between structural platform marketplace network effects and working-capital-intensive direct commodity trading. The announced PKR 3.0 billion Right Issue (120 million shares at PKR 25) will inject critical liquidity and expand equity to PKR 6.4 billion, but it simultaneously dilutes existing share capital by 45.7%. Long-term capital should accumulate on price dips below PKR 26-28 or await confirmation of sustained organic trading margins without reliance on volatile treasury investment income.")

    # Executive Summary Table
    t_exec = doc.add_table(rows=10, cols=3)
    t_exec.alignment = WD_TABLE_ALIGNMENT.CENTER
    headers = ["Evaluation Metric", "Assigned Score (1-10)", "Forensic Assessment & Rationale"]
    for i, h in enumerate(headers):
        cell = t_exec.cell(0, i)
        set_cell_shading(cell, "0F172A")
        set_cell_margins(cell, 80, 80, 100, 100)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        r = p.add_run(h)
        r.font.name = 'Calibri (Headings)'
        r.font.size = Pt(9)
        r.bold = True
        r.font.color.rgb = RGBColor(255, 255, 255)

    exec_rows = [
        ("Business Quality", "7.0 / 10", "Pioneering digital B2B marketplace; transitions fragmented, cash-heavy physical arhti trades onto transparent digital rail."),
        ("Financial Strength", "7.5 / 10", "Zero long-term debt post-Sukuk redemption; PKR 3.4B equity base expanding to PKR 6.4B post-Right Issue; high current ratio."),
        ("Growth Prospects", "8.5 / 10", "Massive unpenetrated addressable market across Pakistan's industrial and agricultural supply chains; agri-biomass rapid ramp."),
        ("Competitive Position", "8.0 / 10", "Sole listed B2B marketplace peer on PSX; first-mover corporate institutional footprint and STZA 10-year tax shield."),
        ("Management & Governance", "6.5 / 10", "Entrepreneurial founder-led execution; high insider ownership (75%); requires deeper board independence and treasury risk oversight."),
        ("Cash-Flow Quality", "5.5 / 10", "Working capital intensive; receivables and inventory cycle require large capital infusions; high dependence on treasury gains."),
        ("Dividend Sustainability", "6.0 / 10", "Re. 1.00 dividend paid for FY26 (10% payout on face value); business prioritizes cash retention for right-issue expansion."),
        ("Valuation Attractiveness", "7.5 / 10", "Attractive headline P/E of 5.86x trailing and ~3.9x forward run-rate; justified discount due to non-operating other income share."),
        ("Overall Investment Suitability", "7.1 / 10", "Suitable for growth-oriented and risk-tolerant investors; conservative dividend investors should maintain a watchlist stance.")
    ]
    for r_i, (m, sc, rat) in enumerate(exec_rows, start=1):
        for c_i, val in enumerate([m, sc, rat]):
            cell = t_exec.cell(r_i, c_i)
            bg = "F8FAFC" if r_i % 2 == 1 else "FFFFFF"
            set_cell_shading(cell, bg)
            set_cell_margins(cell, 60, 60, 80, 80)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT if c_i != 1 else WD_ALIGN_PARAGRAPH.CENTER
            r = p.add_run(val)
            r.font.name = 'Calibri (Headings)'
            r.font.size = Pt(8.5)
            r.bold = True if c_i == 1 else False
            r.font.color.rgb = c_teal if c_i == 1 else c_charcoal

    add_p("")

    # -------------------------------------------------------------------------
    # SECTION 3: COMPANY OVERVIEW & BUSINESS MODEL
    # -------------------------------------------------------------------------
    add_h1("3. Company Overview & Business Model Architecture")
    add_p("Zarea Limited (formerly Vision 2A (Pvt.) Limited) was established in September 2020 by lead founder and CEO Ali Alam Qamar, with an operational mission to digitize Pakistan's deeply fragmented, inefficient, and opaque wholesale commodity supply chains. On April 15, 2024, the entity converted into a public limited company and subsequently conducted an Initial Public Offering (IPO) on the Pakistan Stock Exchange in February 2025 at an oversubscribed strike price of PKR 16.50.")
    add_p("Dual Operational Architecture:")
    add_bullet("Digital Marketplace (Fee / Commission Model): Through the Zarea.pk platform and mobile applications, buyers and suppliers negotiate bulk commodity contracts with transparent price discovery, standardized testing verification, digital contract execution, and integrated logistics booking. In pure brokerage flows, Zarea captures a transaction take-rate.")
    add_bullet("Principal Inventory Trading (Merchant Model): To guarantee supply fulfillment, quality assurance, and liquidity to corporate buyers, Zarea executes principal commodity purchases and direct fulfillment across coal, building materials, agricultural inputs, and biomass. This generates substantial gross turnover and gross trading margins (averaging 31.9% to 32.0%).")
    add_bullet("Working Capital Optimization & Financing Facilitation: By formalizing transaction documentation and supplier invoices, Zarea bridges access between commercial buyers and financial institutions, capturing service fees and short-term liquidity returns.")
    add_p("The Special Technology Zone Authority (STZA) Catalyst: In 2023, Zarea was granted Zone Enterprise status under the STZA Act. Under this statutory incentive framework, Zarea enjoys a comprehensive 10-year corporate income tax exemption, zero customs duties on capital hardware imports, and accelerated regulatory clearances. This tax shelter enables the company to convert pre-tax operating profits directly into net profits and equity accumulation without tax friction.")

    # -------------------------------------------------------------------------
    # SECTION 4: HISTORICAL FINANCIAL PERFORMANCE (FY23 - FY26 & Q1 FY27)
    # -------------------------------------------------------------------------
    add_h1("4. Historical Financial Performance & Growth Dynamics")
    add_p("Zarea Limited has demonstrated exponential scaling since inception, expanding revenue from PKR 159.0 million in FY2023 to PKR 2,774.8 million in FY2026—a 17.4-fold expansion over three operating years. Profit After Tax expanded from PKR 81.0 million in FY2023 to PKR 1,394.4 million in FY2026.")

    # Insert Chart 1
    ch1_path = r"C:\Users\muhiuddin\OneDrive - Punjab Group of Colleges\Projects\SFH\PSX\ZAL\ZAL_261123\chart1_revenue_pat.png"
    if os.path.exists(ch1_path):
        p_ch1 = doc.add_paragraph()
        p_ch1.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_ch1.paragraph_format.space_before = Pt(8)
        p_ch1.paragraph_format.space_after = Pt(12)
        p_ch1.add_run().add_picture(ch1_path, width=Inches(6.2))

    # Financial Summary Table
    t_fin = doc.add_table(rows=7, cols=6)
    t_fin.alignment = WD_TABLE_ALIGNMENT.CENTER
    fin_headers = ["Financial Metric (PKR M)", "FY23", "FY24", "FY25", "FY26", "Q1 FY27 (Sep-26)"]
    for i, h in enumerate(fin_headers):
        cell = t_fin.cell(0, i)
        set_cell_shading(cell, "0F172A")
        set_cell_margins(cell, 80, 80, 90, 90)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT if i == 0 else WD_ALIGN_PARAGRAPH.RIGHT
        r = p.add_run(h)
        r.font.name = 'Calibri (Headings)'
        r.font.size = Pt(8.5)
        r.bold = True
        r.font.color.rgb = RGBColor(255, 255, 255)

    fin_rows = [
        ("Net Turnover / Revenue", "159.0", "442.0", "1,342.9", "2,774.8", "1,208.8"),
        ("Gross Profit", "48.0", "145.0", "444.8", "887.2", "580.3"),
        ("Gross Margin (%)", "30.2%", "32.8%", "33.1%", "32.0%", "48.0%"),
        ("Other Income (Treasury)", "42.0", "185.0", "395.0", "873.0", "85.0"),
        ("Profit After Tax (PAT)", "81.0", "293.0", "671.0", "1,394.4", "577.6"),
        ("Earnings Per Share - EPS (PKR)", "0.45", "1.45", "3.04", "5.31", "2.20")
    ]
    for r_i, row in enumerate(fin_rows, start=1):
        for c_i, val in enumerate(row):
            cell = t_fin.cell(r_i, c_i)
            bg = "F8FAFC" if r_i % 2 == 1 else "FFFFFF"
            set_cell_shading(cell, bg)
            set_cell_margins(cell, 60, 60, 80, 80)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT if c_i == 0 else WD_ALIGN_PARAGRAPH.RIGHT
            r = p.add_run(val)
            r.font.name = 'Calibri (Headings)'
            r.font.size = Pt(8.5)
            r.bold = True if c_i in [0, 4, 5] else False
            r.font.color.rgb = c_navy if c_i in [0, 4, 5] else c_charcoal

    add_p("")

    # -------------------------------------------------------------------------
    # SECTION 5: FORENSIC ACCOUNTING & EARNINGS QUALITY SCRUTINY
    # -------------------------------------------------------------------------
    add_h1("5. Forensic Accounting & Earnings Quality Scrutiny")
    add_p("A rigorous institutional analysis requires penetrating beneath surface revenue and PAT figures to evaluate true economic earnings quality. We dissect three critical areas:")
    add_h2("A. The Anatomy of 'Other Income' vs Operating Profit")
    add_p("In FY2026, Zarea reported Gross Profit of PKR 887.2 million and Net Profit of PKR 1,394.4 million. A superficial review would indicate net margins exceeding gross margins—an anomaly that occurs because Other Income totaled PKR 873.0 million, representing 62.6% of Net Profit.")

    # Insert Chart 2
    ch2_path = r"C:\Users\muhiuddin\OneDrive - Punjab Group of Colleges\Projects\SFH\PSX\ZAL\ZAL_261123\chart2_revenue_breakdown_margins.png"
    if os.path.exists(ch2_path):
        p_ch2 = doc.add_paragraph()
        p_ch2.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_ch2.paragraph_format.space_before = Pt(8)
        p_ch2.paragraph_format.space_after = Pt(12)
        p_ch2.add_run().add_picture(ch2_path, width=Inches(6.2))

    add_p("Forensic Finding: As disclosed in the IPO prospectus and financial disclosures, Other Income consists predominantly of realized and unrealized gains on short-term investments and mark-up earned on deployed cash/Sukuk liquidity. In periods of high domestic interest rates (17.5% - 22.0% SBP policy rates in FY24-FY26), treasury placements yielded exceptional returns. However, as policy rates ease toward 13.0% - 15.0%, other income from cash placements will contract, shifting the burden of profit growth entirely onto core commercial trading margins.")
    add_h2("B. Working Capital Cycle & Receivable Health")
    add_p("As of June 30, 2026, total assets reached PKR 4,792.5 million against total liabilities of PKR 1,387.2 million. The working capital cycle is characterized by substantial trade debts and short-term advances to suppliers. Given the cash-constrained nature of Pakistan's industrial sector (textiles, steel, and cement), credit extension poses counterparty risks. Management has maintained conservative bad debt provisions, but cash flow from operations has lagged reported accounting net profits due to inventory absorption and receivables build-up.")

    # -------------------------------------------------------------------------
    # SECTION 6: PRODUCT-BY-PRODUCT ANALYSIS & REVENUE SEGMENTATION
    # -------------------------------------------------------------------------
    add_h1("6. Product-by-Product Analysis & Commodity Segments")
    add_p("Zarea Limited categorizes its transaction volume across five primary commodity verticals:")
    add_bullet("1. Industrial Energy & Coal: Sourcing and distribution of local coal (primarily from Lakhra and Balochistan mines) and imported coal for cement plants, brick kilns, and captive power plants. Local coal gained massive traction as imported coal prices spiked and FX constraints curtailed imports.")
    add_bullet("2. Agricultural Biomass & Feeds: Supply of rice husk, bagasse, wheat straw, and corn cobs to industrial boilers and power generation units seeking green energy and fossil fuel substitution. This segment delivers gross margins above 35% and recurring seasonal orders.")
    add_bullet("3. Building & Construction Materials: Wholesale trade in rebar, wire rod, structural steel, and commercial cement bag shipments to developers, contractors, and retail dealers.")
    add_bullet("4. Agricultural Grains & Cash Crops: Bulk wheat, corn, pulses, sugar, and raw cotton yarn connecting farm-gate consolidators with industrial food processors and textile mills.")
    add_bullet("5. Industrial Chemicals: Base industrial chemicals, caustic soda, soda ash, and processing additives for paper, textile, and detergent manufacturers.")

    # -------------------------------------------------------------------------
    # SECTION 7: COMPETITIVE MOAT & PEER BENCHMARKING
    # -------------------------------------------------------------------------
    add_h1("7. Competitive Moat & Peer Benchmarking")
    add_p("Zarea operates at the intersection of technology and physical commodity trade. On the Pakistan Stock Exchange, there is no direct listed peer operating an identical B2B commodity marketplace. However, we benchmark Zarea against listed technology leaders and wholesale distributors:")

    # Insert Chart 3
    ch3_path = r"C:\Users\muhiuddin\OneDrive - Punjab Group of Colleges\Projects\SFH\PSX\ZAL\ZAL_261123\chart3_peer_comparison.png"
    if os.path.exists(ch3_path):
        p_ch3 = doc.add_paragraph()
        p_ch3.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_ch3.paragraph_format.space_before = Pt(8)
        p_ch3.paragraph_format.space_after = Pt(12)
        p_ch3.add_run().add_picture(ch3_path, width=Inches(6.2))

    # Peer Benchmarking Table
    t_peer = doc.add_table(rows=6, cols=6)
    t_peer.alignment = WD_TABLE_ALIGNMENT.CENTER
    peer_headers = ["Company (Ticker)", "Primary Business Model", "P/E Multiple", "ROE (%)", "YoY PAT Growth", "Market Cap (PKR B)"]
    for i, h in enumerate(peer_headers):
        cell = t_peer.cell(0, i)
        set_cell_shading(cell, "0F172A")
        set_cell_margins(cell, 80, 80, 90, 90)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT if i <= 1 else WD_ALIGN_PARAGRAPH.RIGHT
        r = p.add_run(h)
        r.font.name = 'Calibri (Headings)'
        r.font.size = Pt(8.5)
        r.bold = True
        r.font.color.rgb = RGBColor(255, 255, 255)

    peer_data = [
        ("Zarea Limited (ZAL)", "B2B Commodity Marketplace", "5.86x", "41.0%", "+107.8%", "8.16"),
        ("Systems Limited (SYS)", "Global IT Services & Export", "14.50x", "28.5%", "+22.4%", "58.20"),
        ("Avanceon Limited (AVN)", "Industrial Automation & SCADA", "9.20x", "18.2%", "+15.0%", "14.80"),
        ("Octopus Digital (OCTOPUS)", "Industrial Cloud & IoT Services", "16.80x", "19.5%", "+28.0%", "8.90"),
        ("Air Link Communication (AIRLINK)", "Mobile Tech Assembly & Distrib.", "6.20x", "29.8%", "+65.0%", "38.50")
    ]
    for r_i, row in enumerate(peer_data, start=1):
        for c_i, val in enumerate(row):
            cell = t_peer.cell(r_i, c_i)
            bg = "F8FAFC" if r_i % 2 == 1 else "FFFFFF"
            set_cell_shading(cell, bg)
            set_cell_margins(cell, 60, 60, 80, 80)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT if c_i <= 1 else WD_ALIGN_PARAGRAPH.RIGHT
            r = p.add_run(val)
            r.font.name = 'Calibri (Headings)'
            r.font.size = Pt(8.5)
            r.bold = True if c_i == 0 else False
            r.font.color.rgb = c_teal if c_i == 0 else c_charcoal

    add_p("")
    add_p("Moat Evaluation: Zarea possesses a Moderate but Expanding Moat based on: (1) First-Mover Regulatory Advantage through its STZA Zone Enterprise license granting 10 years of tax immunity; (2) Network Liquidity in unorganized coal and agri-biomass markets where corporate buyers trust its verified testing and delivery; and (3) Proprietary Enterprise Platform integrating procurement, invoice verification, and payment settlement.")

    # -------------------------------------------------------------------------
    # SECTION 8: CAPITAL STRUCTURE, SUKUK & THE PKR 3.0B RIGHT ISSUE
    # -------------------------------------------------------------------------
    add_h1("8. Capital Structure, Debt Profile & Right Issue Analysis")
    add_p("Zarea Limited maintains an exceptionally dynamic balance sheet that has expanded rapidly through equity and Islamic debt financing:")

    # Insert Chart 4
    ch4_path = r"C:\Users\muhiuddin\OneDrive - Punjab Group of Colleges\Projects\SFH\PSX\ZAL\ZAL_261123\chart4_balance_sheet_equity.png"
    if os.path.exists(ch4_path):
        p_ch4 = doc.add_paragraph()
        p_ch4.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_ch4.paragraph_format.space_before = Pt(8)
        p_ch4.paragraph_format.space_after = Pt(12)
        p_ch4.add_run().add_picture(ch4_path, width=Inches(6.2))

    add_h2("The PKR 3.0 Billion Right Issue (November 2026)")
    add_p("In November 2026, the Board of Directors approved a rights offering of 120,000,000 ordinary shares at an issue price of PKR 25.00 per share (comprising a par value of PKR 1.00 and a share premium of PKR 24.00 per share) in the ratio of ~45.71 right shares for every 100 existing shares held. The total capital raised amounts to PKR 3,000,000,000.")
    add_p("Strategic Utilization of Right Issue Proceeds:")
    add_bullet("Sukuk Retirement & Debt Elimination: Retiring short-term borrowing facilities and fully funding the redemption of the PKR 1.0 billion privately placed Sukuk, leaving the core platform virtually debt-free.")
    add_bullet("Commodity Procurement Liquidity: Expanding proprietary working capital to execute direct wholesale procurement in local coal and agri-biomass, capturing substantial volume discounts.")
    add_bullet("Platform & Logistics Tech Stack: Upgrading proprietary algorithmic matching software, ERP integrations for institutional clients, and regional inspection hubs.")
    add_p("Equity Dilution & Book Value Impact: Existing paid-up capital of PKR 262.5 million (262.5M shares at PKR 1 par) will expand to PKR 382.5 million (382.5M shares). Shareholders' Equity will expand from PKR 3.41 billion to approximately PKR 6.41 billion. Consequently, Book Value Per Share (BVPS) will increase from PKR 12.97 to approximately PKR 16.75 per share, providing an immediate 29.1% accretion to book value despite share dilution.")

    # -------------------------------------------------------------------------
    # SECTION 9: CORPORATE GOVERNANCE & SPONSOR INTEGRITY
    # -------------------------------------------------------------------------
    add_h1("9. Corporate Governance, Board Composition & Ownership")
    add_p("Zarea Limited's shareholding structure is anchored by founder Ali Alam Qamar, who holds controlling interest directly and through affiliated corporate holding entities (notably M/S Goldfinger Private Limited), accounting for roughly 75% of total share capital. The remaining 25% free float (65.63 million shares) is distributed among institutional funds, high-net-worth individuals, and general public retail investors.")
    add_p("Governance Assessment:")
    add_bullet("Board Leadership: The Board is chaired by Ms. Misbah Momin, separating the Chairmanship from the CEO role held by Ali Alam Qamar, complying with the Listed Companies (Code of Corporate Governance) Regulations.")
    add_bullet("Audit & Risk Committees: Independent directors chair the Audit Committee and the Human Resource & Remuneration Committee. However, given the substantial volume of treasury investment activity and inventory trading, governance would be strengthened by establishing a dedicated Treasury Risk Oversight Committee.")
    add_bullet("Related-Party Transactions: Related-party trade is modest and conducted on an arm's-length basis, with disclosures audited under International Financial Reporting Standards (IFRS).")

    # -------------------------------------------------------------------------
    # SECTION 10: VALUATION, SCENARIOS & TARGET PRICE MATRIX
    # -------------------------------------------------------------------------
    add_h1("10. Valuation, Scenario Modeling & Margin of Safety")
    add_p("We utilize a multi-pronged institutional valuation methodology: (1) Normalized Price-to-Earnings (P/E) Multiple discounting non-operating treasury gains, (2) Price-to-Book (P/B) multiple post-capital injection, and (3) Discounted Cash Flow (DCF) model under the 10-year STZA tax holiday.")

    # Valuation Scenarios Table
    t_val = doc.add_table(rows=4, cols=6)
    t_val.alignment = WD_TABLE_ALIGNMENT.CENTER
    val_headers = ["Scenario", "Revenue FY27E", "Core PAT FY27E", "Target P/E", "Target Price", "Upside / Downside"]
    for i, h in enumerate(val_headers):
        cell = t_val.cell(0, i)
        set_cell_shading(cell, "0F172A")
        set_cell_margins(cell, 80, 80, 90, 90)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT if i <= 1 else WD_ALIGN_PARAGRAPH.RIGHT
        r = p.add_run(h)
        r.font.name = 'Calibri (Headings)'
        r.font.size = Pt(8.5)
        r.bold = True
        r.font.color.rgb = RGBColor(255, 255, 255)

    scenarios = [
        ("Bull Case (Aggressive Scale)", "PKR 5.50 Billion", "PKR 2.65 Billion", "7.5x", "PKR 52.00", "+67.2% Upside"),
        ("Base Case (Steady Expansion)", "PKR 4.60 Billion", "PKR 2.10 Billion", "6.5x", "PKR 46.50", "+49.5% Upside"),
        ("Bear Case (Treasury Contraction)", "PKR 3.40 Billion", "PKR 1.25 Billion", "5.0x", "PKR 24.50", "-21.2% Downside")
    ]
    for r_i, row in enumerate(scenarios, start=1):
        for c_i, val in enumerate(row):
            cell = t_val.cell(r_i, c_i)
            bg = "F8FAFC" if r_i % 2 == 1 else "FFFFFF"
            set_cell_shading(cell, bg)
            set_cell_margins(cell, 60, 60, 80, 80)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT if c_i <= 1 else WD_ALIGN_PARAGRAPH.RIGHT
            r = p.add_run(val)
            r.font.name = 'Calibri (Headings)'
            r.font.size = Pt(8.5)
            r.bold = True if c_i in [0, 4, 5] else False
            if c_i == 5:
                r.font.color.rgb = c_teal if "+" in val else c_red
            else:
                r.font.color.rgb = c_navy if c_i == 4 else c_charcoal

    add_p("")
    add_p("12-Month Base-Case Fair Value: PKR 46.50 per share, offering a 49.5% capital upside from the current market price of PKR 31.10. An entry price below PKR 26.00-28.00 provides an institutional margin of safety exceeding 40%.")

    # -------------------------------------------------------------------------
    # SECTION 11: WEIGHTED INVESTMENT SCORECARD (OUT OF 100)
    # -------------------------------------------------------------------------
    add_h1("11. Weighted Investment Scorecard")
    add_p("Our quantitative institutional scorecard evaluates Zarea Limited across 8 disciplined parameters:")

    t_score = doc.add_table(rows=10, cols=5)
    t_score.alignment = WD_TABLE_ALIGNMENT.CENTER
    sc_headers = ["Pillar", "Weight", "Score", "Weighted", "Forensic Rationale"]
    for i, h in enumerate(sc_headers):
        cell = t_score.cell(0, i)
        set_cell_shading(cell, "0F172A")
        set_cell_margins(cell, 80, 80, 90, 90)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT if i in [0, 4] else WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(h)
        r.font.name = 'Calibri (Headings)'
        r.font.size = Pt(8.5)
        r.bold = True
        r.font.color.rgb = RGBColor(255, 255, 255)

    score_data = [
        ("Business Quality & Moat", "15%", "11.5 / 15", "11.5", "First-mover digital platform with 10-year STZA tax status."),
        ("Balance Sheet Strength", "15%", "12.0 / 15", "12.0", "Zero long-term debt post-Sukuk; equity expanding to PKR 6.4B."),
        ("Cash Flow & Quality of Earnings", "15%", "8.5 / 15", "8.5", "High dependence on non-operating treasury other income."),
        ("Growth Execution & Pipeline", "15%", "13.0 / 15", "13.0", "Over 100% annual top-line growth; expanding into agri-biomass."),
        ("Management & Governance", "10%", "7.0 / 10", "7.0", "Strong vision; high founder concentration requires board depth."),
        ("Customer & Trade Competitiveness", "10%", "7.5 / 10", "7.5", "B2B client retention strong; transparent pricing vs arhtis."),
        ("Industry Dynamics & Secular Shift", "10%", "8.0 / 10", "8.0", "Macro shift toward digital transactions and supply digitization."),
        ("Valuation & Margin of Safety", "10%", "7.5 / 10", "7.5", "Trailing P/E 5.86x; 49.5% discount to base-case target price."),
        ("TOTAL WEIGHTED SCORE", "100%", "75.0 / 100", "75.0", "SOLID SPECULATIVE GROWTH / FAVORABLE ON RETRACEMENTS")
    ]
    for r_i, row in enumerate(score_data, start=1):
        for c_i, val in enumerate(row):
            cell = t_score.cell(r_i, c_i)
            bg = "0F172A" if r_i == 9 else ("F8FAFC" if r_i % 2 == 1 else "FFFFFF")
            set_cell_shading(cell, bg)
            set_cell_margins(cell, 60, 60, 80, 80)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT if c_i in [0, 4] else WD_ALIGN_PARAGRAPH.CENTER
            r = p.add_run(val)
            r.font.name = 'Calibri (Headings)'
            r.font.size = Pt(8.5)
            r.bold = True if r_i == 9 or c_i in [1, 2, 3] else False
            if r_i == 9:
                r.font.color.rgb = RGBColor(255, 255, 255)
            elif c_i == 3:
                r.font.color.rgb = c_teal
            else:
                r.font.color.rgb = c_charcoal

    add_p("")

    # -------------------------------------------------------------------------
    # SECTION 12: PAKISTAN MACRO & SECTOR RISKS
    # -------------------------------------------------------------------------
    add_h1("12. Macroeconomic, Regulatory & Operational Risks")
    add_bullet("1. Monetary Policy & Treasury Income Compression: SBP rate cuts will reduce mark-up returns on cash and short-term placements, compressing other income which previously contributed over 60% of PAT.")
    add_bullet("2. Working Capital & Default Risk: Prolonged industrial slowdowns in construction and textiles could trigger delayed receivables or counterparty defaults among SME buyers.")
    add_bullet("3. Commodity Price Volatility: Holding principal trading inventory in coal, chemicals, and grains exposes gross margins to inventory write-downs if international or domestic spot prices drop sharply.")
    add_bullet("4. Right Issue Subscription Risk: Failure of minority public shareholders (25% float) to fully subscribe could require underwriters to take up un-subscribed shares, causing post-listing price overhang.")
    add_bullet("5. Regulatory & Tax Stability: Any changes to the Special Technology Zones Authority (STZA) Act or retroactive tax adjustments would immediately impact earnings.")

    # -------------------------------------------------------------------------
    # SECTION 13: THE 14 INVESTOR QUESTIONS & DEFINITIVE VERDICTS
    # -------------------------------------------------------------------------
    add_h1("13. Comprehensive Resolution of the 14 Investor Questions")
    
    questions_and_answers = [
        ("1. Is this a good business?", 
         "Yes, conceptually and operationally. Zarea is digitizing Pakistan's massive, informal $50B+ bulk commodity trade. Its tech platform streamlines procurement, while its STZA tax exemption provides a powerful operational moat. However, direct trading inventory risks make it more working-capital intensive than pure asset-light software marketplaces."),
        
        ("2. Is the business improving or deteriorating?", 
         "Improving rapidly in volume and market footprint. Turnover doubled in FY26 (+106.6%) and grew +54.3% in Q1 FY27. Gross profit jumped 151.9% in Q1 FY27 to PKR 580.3 million, confirming improving core trading margins."),
        
        ("3. Does it have a durable moat?", 
         "It possesses a Moderate, expanding moat. The 10-year STZA tax holiday is a formidable legal shield that competitors cannot easily duplicate. Network effects are building in coal and biomass, though customer switching costs remain moderate."),
        
        ("4. Are its products competitive?", 
         "Highly competitive. In coal and biomass, Zarea guarantees calorific value and standardized testing, overcoming traditional trust deficits. In building materials and grains, price transparency attracts industrial procurement managers."),
        
        ("5. Are customers satisfied, and how reliable is the evidence?", 
         "Evidence indicates strong repeat purchase behavior among industrial clients and high PACRA rating assessments (A- / A1). Corporate feedback highlights reliability of bulk delivery over traditional middleman unreliability."),
        
        ("6. Why has it grown slowly or underperformed, if applicable?", 
         "It has not grown slowly—it has grown exponentially (from PKR 159M in FY23 to PKR 2.77B in FY26). However, the share price has corrected from post-IPO speculative highs of PKR ~79.50 down to PKR 31.10 as the market digested the PKR 3.0B right issue dilution and treasury earnings share."),
        
        ("7. Can management realistically improve performance?", 
         "Yes. Deploying the PKR 3.0B right issue proceeds directly into high-turnover coal and biomass inventory will replace falling treasury interest income with high-margin operating gross profits."),
        
        ("8. Is the balance sheet strong enough to survive a serious downturn?", 
         "Exceptionally strong. Post-right issue, equity will reach PKR 6.4B with virtually zero long-term debt and strong current liquidity, providing immense shock absorption against economic downturns."),
        
        ("9. Is the current share price attractive relative to estimated intrinsic value?", 
         "Yes. At PKR 31.10, the stock trades at 5.86x FY26 EPS and ~3.9x annualized FY27 earnings run-rate, compared to our base-case intrinsic valuation of PKR 46.50 (+49.5% upside)."),
        
        ("10. What would be a reasonable long-term investment thesis?", 
         "The thesis rests on Zarea cementing its position as Pakistan's dominant institutional B2B commodity backbone, leveraging its 10-year tax shield to compound retained earnings at a 25-35% ROE as the economy formalizes."),
        
        ("11. What are the biggest reasons the thesis could fail?", 
         "Significant commodity price crashes leading to inventory write-downs, severe bad debts from SME clients, loss of STZA tax-exempt status, or misallocation of right issue proceeds into low-yield speculative assets."),
        
        ("12. At what valuation would the stock become attractive, fairly valued or expensive?", 
         "Deep Value / Strong Accumulate: Below PKR 26.00 (under 5.0x P/E, 1.5x BVPS). Fairly Valued: PKR 42.00 - 48.00. Fully Valued / Expensive: Above PKR 60.00."),
        
        ("13. What evidence should an investor wait for before investing?", 
         "Successful completion of the PKR 3.0B Right Issue, confirmation of Q2 FY27 gross operating margins remaining above 35%, and clear deployment of capital into core commodity operations."),
        
        ("14. What should be monitored over the next 12 months?", 
         "Right issue subscription levels, trend in Gross Operating Profit versus Other Income, inventory turnover velocity, recovery of trade receivables, and any updates from the STZA regulatory council.")
    ]

    for q, a in questions_and_answers:
        add_h2(q)
        add_p(a)

    add_h2("Final Investment Classification")
    add_p("Classification: SPECULATIVE GROWTH / IMPROVING BUSINESS REQUIRING POST-RIGHT CONFIRMATION. Zarea Limited represents a rare tech-enabled supply chain compounder in Pakistan's equity market. While headline valuation multiples are compelling, conservative investors should stagger purchases into the PKR 26-29 range during right-issue processing, maintaining an investment horizon of 3 to 5 years.")

    # -------------------------------------------------------------------------
    # SECTION 14: SOURCES & REFERENCES
    # -------------------------------------------------------------------------
    add_h1("14. Primary Sources & Research Bibliography")
    add_bullet("Pakistan Stock Exchange (PSX) Disclosures: Financial statements FY23-FY26, Q1 FY27 results, Right Issue notifications.")
    add_bullet("Securities and Exchange Commission of Pakistan (SECP): IPO Prospectus, statutory filings, and Zone Enterprise certifications.")
    add_bullet("Pakistan Credit Rating Agency (PACRA): Credit Rating Notification and debt instrument evaluation reports for Zarea Limited.")
    add_bullet("Special Technology Zones Authority (STZA): Zone Enterprise incentive framework and corporate tax exemption provisions.")
    add_bullet("State Bank of Pakistan (SBP): Monetary policy bulletins, payment systems reviews, and B2B digitization directives.")

    # Save Document
    doc_path = r"C:\Users\muhiuddin\OneDrive - Punjab Group of Colleges\Projects\SFH\PSX\ZAL\ZAL_261123\ZAL_261123.docx"
    doc.save(doc_path)
    print(f"Successfully generated and saved DOCX report to: {doc_path}")

if __name__ == "__main__":
    create_zal_report()
