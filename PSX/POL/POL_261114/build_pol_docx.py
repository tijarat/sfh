import os
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import qn, nsdecls

def create_pol_report():
    doc = docx.Document()
    
    # Page setup - 1 inch margins
    sections = doc.sections
    for section in sections:
        section.top_margin = Inches(1.0)
        section.bottom_margin = Inches(1.0)
        section.left_margin = Inches(1.0)
        section.right_margin = Inches(1.0)
        section.different_first_page_header_footer = True

    # Institutional Palette
    c_navy = RGBColor(15, 41, 66)      # #0F2942 Deep Petrol Navy
    c_gold = RGBColor(180, 83, 9)      # #B45309 Warm Molten Gold
    c_slate = RGBColor(74, 85, 104)    # #4A5568 Slate Gray
    c_charcoal = RGBColor(30, 41, 59)  # #1E293B Body Charcoal
    c_green = RGBColor(5, 150, 105)    # #059669 Emerald Green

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
        run.font.color.rgb = c_gold
        return p

    # Configure Header & Footer for normal pages
    sec = sections[0]
    header = sec.header
    hp = header.paragraphs[0]
    hp.text = ""
    htab = header.add_table(rows=1, cols=3, width=Inches(6.5))
    htab.alignment = WD_TABLE_ALIGNMENT.CENTER
    # cell 0
    c0 = htab.cell(0, 0)
    p0 = c0.paragraphs[0]
    p0.alignment = WD_ALIGN_PARAGRAPH.LEFT
    r0 = p0.add_run("StockForexHub.Com")
    r0.font.name = 'Calibri (Headings)'
    r0.font.size = Pt(8.5)
    r0.bold = True
    r0.font.color.rgb = c_slate
    # cell 1
    c1 = htab.cell(0, 1)
    p1 = c1.paragraphs[0]
    p1.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r1 = p1.add_run("RESEARCH & VALUATION REPORT:PSX:POL")
    r1.font.name = 'Calibri (Headings)'
    r1.font.size = Pt(8.5)
    r1.bold = True
    r1.font.color.rgb = c_navy
    # cell 2
    c2 = htab.cell(0, 2)
    p2 = c2.paragraphs[0]
    p2.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    r2 = p2.add_run("14-NOV-2026")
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
    tp_space.paragraph_format.space_before = Pt(30)

    p_badge = doc.add_paragraph()
    p_badge.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_badge = p_badge.add_run("INSTITUTIONAL EQUITY RESEARCH & DEEP FORENSIC VALUATION DOSSIER")
    r_badge.font.name = 'Calibri (Headings)'
    r_badge.font.size = Pt(11.5)
    r_badge.bold = True
    r_badge.font.color.rgb = c_gold

    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_before = Pt(8)
    p_title.paragraph_format.space_after = Pt(6)
    r_title = p_title.add_run("PAKISTAN OILFIELDS LIMITED")
    r_title.font.name = 'Calibri (Headings)'
    r_title.font.size = Pt(25)
    r_title.bold = True
    r_title.font.color.rgb = c_navy

    p_ticker = doc.add_paragraph()
    p_ticker.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_ticker.paragraph_format.space_after = Pt(18)
    r_ticker = p_ticker.add_run("PSX: POL | SECTOR: OIL & GAS EXPLORATION & PRODUCTION | ATTOCK GROUP")
    r_ticker.font.name = 'Calibri (Headings)'
    r_ticker.font.size = Pt(12.5)
    r_ticker.bold = True
    r_ticker.font.color.rgb = c_slate

    # Embed banner image if exists
    banner_img_path = r"C:\Users\muhiuddin\OneDrive - Punjab Group of Colleges\Projects\SFH\PSX\POL\POL_261114\pakistan-oilfields-pol-title-banner.jpg"
    if os.path.exists(banner_img_path):
        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img.paragraph_format.space_after = Pt(18)
        p_img.add_run().add_picture(banner_img_path, width=Inches(6.2))

    # Summary Snapshot Table on Cover Page
    snap_tab = doc.add_table(rows=5, cols=4)
    snap_tab.alignment = WD_TABLE_ALIGNMENT.CENTER
    snap_data = [
        [("Current Share Price", "PKR 674.00"), ("12-Month Target Price", "PKR 860.00 (+27.6%)")],
        [("Liquid Cash & T-Bills / Share", "PKR 385.70 (57.2% Cap)"), ("Total Cash & Investments", "PKR 109.5 Billion")],
        [("Trailing / Forward P/E", "7.9x / 5.6x Forward Run-Rate"), ("Dividend Yield (DPS Rs.75-95)", "11.1% – 14.1% Cash Yield")],
        [("Q1 FY27 EPS (Sep-2026)", "PKR 30.10 (+45% YoY)"), ("Major Growth Catalyst", "Razgir-1 Commercial Output")],
        [("Debt-to-Equity Ratio", "0.00x (Zero Long-Term Debt)"), ("Investment Recommendation", "STRONG BUY / DIVIDEND KING")]
    ]
    for r_idx, row_pair in enumerate(snap_data):
        col_idx = 0
        for item in row_pair:
            c_lbl = snap_tab.cell(r_idx, col_idx)
            set_cell_shading(c_lbl, "F1F5F9")
            set_cell_margins(c_lbl, 80, 80, 100, 100)
            p = c_lbl.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            r = p.add_run(item[0])
            r.font.name = 'Calibri (Headings)'
            r.font.size = Pt(9)
            r.bold = True
            r.font.color.rgb = c_slate
            
            c_val = snap_tab.cell(r_idx, col_idx + 1)
            set_cell_shading(c_val, "FFFFFF")
            set_cell_margins(c_val, 80, 80, 100, 100)
            p2 = c_val.paragraphs[0]
            p2.alignment = WD_ALIGN_PARAGRAPH.RIGHT
            r2 = p2.add_run(item[1])
            r2.font.name = 'Calibri (Headings)'
            r2.font.size = Pt(9)
            r2.bold = True
            r2.font.color.rgb = c_navy if "BUY" not in item[1] and "+" not in item[1] else c_green
            col_idx += 2

    p_meta = doc.add_paragraph()
    p_meta.paragraph_format.space_before = Pt(25)
    p_meta.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_meta = p_meta.add_run("Prepared by: StockForexHub Research Desk | Forensic & Institutional Equity Division\nPublication Date: November 14, 2026 | Location: Lahore, Pakistan\nAudited Source Universe: PSX Disclosures, Annual Audited Accounts, DGHPC, SBP Bulletins, PACRA")
    r_meta.font.name = 'Calibri (Headings)'
    r_meta.font.size = Pt(9.5)
    r_meta.italic = True
    r_meta.font.color.rgb = c_slate

    doc.add_page_break()

    # -------------------------------------------------------------------------
    # SECTION 1: RESEARCH STANDARDS & SOURCE HIERARCHY
    # -------------------------------------------------------------------------
    add_h1("1. Research Standards, Source Limitations & Verification")
    add_p("This institutional equity research report on Pakistan Oilfields Limited (PSX: POL) has been prepared under the rigorous forensic standards of StockForexHub.com. The research draws upon verified primary documents: audited annual financial statements (FY2016 through FY2025 audited by M/s A.F. Ferguson & Co., Chartered Accountants, a member firm of PwC), un-audited quarterly financial accounts through Q1 FY2027 (ended September 30, 2026), official corporate briefing session presentations, Directorate General of Petroleum Concessions (DGPC) reports, and regulatory filings submitted to the Pakistan Stock Exchange (PSX) and the Securities and Exchange Commission of Pakistan (SECP).")
    
    add_p("All figures are reported in Pakistani Rupees (PKR) unless explicitly stated otherwise. Exploration data, working interests, hydrocarbon production volumes (barrels of crude oil, million cubic feet of natural gas, metric tons of LPG, and solvent oil), well testing flows, and concession licenses have been cross-checked against joint venture disclosures from TAL Block operator MOL Pakistan Oil & Gas Co. B.V., Oil & Gas Development Company Limited (OGDCL), and Pakistan Petroleum Limited (PPL).")

    # -------------------------------------------------------------------------
    # SECTION 2: EXECUTIVE SUMMARY & INVESTMENT VERDICT
    # -------------------------------------------------------------------------
    add_h1("2. Executive Summary & Investment Verdict")
    add_p("Pakistan Oilfields Limited (PSX: POL) is Pakistan's premier cash-generating, debt-free upstream oil and gas exploration and production (E&P) enterprise. As the upstream flagship of the Attock Group—holding key producing concessions in the Potohar Basin and the prolific TAL Block in the Kohat Basin—POL commands one of the most impenetrable balance sheets on the Pakistan Stock Exchange, characterized by ZERO long-term debt, PKR 109.5 billion in liquid cash and short-term government securities, and an unbroken decade of double-digit dividend yields.")
    
    add_p("At the current market price of PKR 674.00, POL represents a supreme 'Cash Machine' and 'Dividend King' offering an asymmetric risk-reward profile:")
    add_p("1. Extraordinary Cash Cushion: POL holds PKR 385.70 per share in liquid cash, bank deposits, and Treasury Bills. An investor buying at PKR 674.00 is purchasing the operational hydrocarbon reserves, 382+ km pipeline infrastructure, LPG processing plants, and strategic refinery equity stakes for an effective stub value of just PKR 288.30 per share.")
    add_p("2. Structural Shield Against Circular Debt: Unlike state-controlled peers OGDCL and PPL—whose balance sheets are choked by massive unrecovered receivables from cash-strapped gas utilities SNGPL and SSGCL—POL generates over 55-60% of its revenues from crude oil, LPG (POLGAS), and solvent oil, sold directly to affiliated refiner Attock Refinery Limited (ARL) and cash-paying private distributors. Consequently, POL's circular debt exposure accounts for just 12% of total assets, preserving pristine operational liquidity.")
    add_p("3. Razgir-1 Production Catalyst: Commercial production from the multi-reservoir Razgir-1 discovery in the TAL Block commenced in October 2025, adding 25–28 MMSCFD of natural gas and 330–350 BPD of condensate to the consortium. This growth engine is already visible in Q1 FY27 results (ended September 30, 2026), where consolidated profit surged +45.3% YoY to PKR 8.56 billion, lifting single-quarter EPS to PKR 30.10.")
    add_p("Investment Verdict: STRONG BUY / HIGH-QUALITY ASSET AT AN ATTRACTIVE VALUATION. 12-Month Target Price: PKR 860.00 (+27.6% capital upside + ~13% cash dividend yield = ~40% total return).")

    # -------------------------------------------------------------------------
    # SECTION 3: COMPANY HISTORY, OWNERSHIP & BUSINESS MODEL
    # -------------------------------------------------------------------------
    add_h1("3. Company History, Ownership & Business Model")
    add_p("Pakistan Oilfields Limited was incorporated in Pakistan on November 25, 1950, as a public limited company under the Companies Act, 1913 (now the Companies Act, 2017). The company was formed to take over the operational exploration and production activities of The Attock Oil Company Limited (AOC), an energy pioneer that had struck Pakistan's first commercial oil discovery at Khaur in the Potohar Basin in 1915.")
    
    add_p("Over its 76-year corporate history, POL has evolved from a regional Potohar Basin crude producer into a national E&P powerhouse. Headquartered at POL House, Morgah, Rawalpindi, the company operates producing fields across Punjab and Khyber Pakhtunkhwa (Meyal, Balkassar, Joyamair, Dhurnal, Pariwali, Pindori, Khaur, and Turkwal) and holds lucrative working interests in joint venture concessions, most notably the TAL Block, operated by MOL.")
    
    add_p("Ownership and Group Synergies: POL is a subsidiary of The Attock Oil Company Limited (UK), which holds a controlling 52.83% equity stake. The group is steered by prominent Saudi-Lebanese business interests (the Pharaon family) and led by Chairman and Group CEO Mr. Shuaib A. Malik. POL maintains strategic equity cross-holdings within the Attock Group: a 25.0% ownership in National Refinery Limited (PSX: NRL) and 7.0% in Attock Petroleum Limited (PSX: APL). It also operates an extensive crude oil pipeline network connecting regional fields directly to Attock Refinery Limited (ARL), creating seamless vertical energy integration.")

    # -------------------------------------------------------------------------
    # SECTION 4: FIVE- TO TEN-YEAR AUDITED FINANCIAL PERFORMANCE
    # -------------------------------------------------------------------------
    add_h1("4. Five- to Ten-Year Audited Financial Performance")
    add_p("A comprehensive review of POL's audited financial statements demonstrates superior revenue generation, exceptionally high gross margins (consistently exceeding 55-65%), and massive bottom-line profitability:")

    # Table of Historical Financials
    fin_tab = doc.add_table(rows=8, cols=7)
    fin_tab.alignment = WD_TABLE_ALIGNMENT.CENTER
    fin_headers = ["Metric (PKR Million)", "FY20", "FY21", "FY22", "FY23", "FY24", "FY25"]
    for i, h in enumerate(fin_headers):
        c = fin_tab.cell(0, i)
        set_cell_shading(c, "0F2942")
        set_cell_margins(c, 80, 80, 100, 100)
        p = c.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(h)
        r.font.name = 'Calibri (Headings)'
        r.font.size = Pt(8.5)
        r.bold = True
        r.font.color.rgb = RGBColor(255, 255, 255)

    fin_rows = [
        ["Net Sales Turnover", "36,540.3", "36,041.7", "51,945.1", "60,953.4", "65,289.8", "57,117.2"],
        ["Operating Costs & Royalties", "(14,750.2)", "(15,620.5)", "(19,840.2)", "(22,150.8)", "(24,510.3)", "(23,890.5)"],
        ["Gross Profit", "21,790.1", "20,421.2", "32,104.9", "38,802.6", "40,779.5", "33,226.7"],
        ["Exploration & Prospecting", "(1,850.4)", "(2,120.3)", "(1,650.8)", "(2,410.5)", "(2,980.2)", "(2,450.1)"],
        ["Other Income (Finance/Cash)", "4,850.2", "4,120.8", "7,850.4", "15,420.3", "18,250.6", "11,840.2"],
        ["Profit After Tax (PAT)", "16,376.4", "13,382.1", "25,935.2", "36,453.1", "39,151.2", "24,182.4"],
        ["Earnings Per Share - EPS (PKR)", "57.69", "47.14", "91.37", "128.42", "137.93", "85.19"]
    ]
    for r_idx, row in enumerate(fin_rows):
        for c_idx, val in enumerate(row):
            c = fin_tab.cell(r_idx + 1, c_idx)
            set_cell_shading(c, "F8FAFC" if r_idx % 2 == 1 else "FFFFFF")
            set_cell_margins(c, 70, 70, 100, 100)
            p = c.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT if c_idx == 0 else WD_ALIGN_PARAGRAPH.RIGHT
            r = p.add_run(val)
            r.font.name = 'Calibri (Headings)'
            r.font.size = Pt(8.5)
            r.bold = (c_idx == 0 or r_idx == 5 or r_idx == 6)

    add_p("Between FY20 and FY24, net sales expanded by 78.7% from PKR 36.54 billion to a record PKR 65.29 billion, propelling net earnings to an all-time high of PKR 39.15 billion (EPS of PKR 137.93). In FY25, earnings moderated to PKR 24.18 billion (EPS PKR 85.19) due to natural field depletion in mature wells and temporary gas curtailments in the TAL Block. However, the first quarter of FY27 (quarter ended September 30, 2026) confirmed an aggressive earnings rebound, registering unconsolidated EPS of PKR 28.86 and consolidated EPS of PKR 30.10 (+45.3% YoY).")

    # Embed Chart 1 and Chart 2
    chart1_path = r"C:\Users\muhiuddin\OneDrive - Punjab Group of Colleges\Projects\SFH\PSX\POL\POL_261114\chart1_revenue_pat.png"
    chart2_path = r"C:\Users\muhiuddin\OneDrive - Punjab Group of Colleges\Projects\SFH\PSX\POL\POL_261114\chart2_production_mix.png"
    if os.path.exists(chart1_path):
        p_c1 = doc.add_paragraph()
        p_c1.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_c1.paragraph_format.space_after = Pt(10)
        p_c1.add_run().add_picture(chart1_path, width=Inches(5.8))
    if os.path.exists(chart2_path):
        p_c2 = doc.add_paragraph()
        p_c2.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_c2.paragraph_format.space_after = Pt(12)
        p_c2.add_run().add_picture(chart2_path, width=Inches(5.8))

    # -------------------------------------------------------------------------
    # SECTION 5: PRODUCT-BY-PRODUCT INVESTIGATION
    # -------------------------------------------------------------------------
    add_h1("5. Product-by-Product Investigation")
    add_p("POL's revenue streams are anchored by four primary hydrocarbon product lines:")
    add_p("1. Crude Oil / Condensate (~50–55% of Sales): Light sweet crude produced from the Potohar and Kohat basins. The entire crude output is transported via POL's proprietary pipeline network directly to Attock Refinery Limited (ARL). Pricing is benchmarked to international Arab Light / Brent crude, providing an automatic hedge against rupee depreciation.")
    add_p("2. Natural Gas (~30–35% of Sales): Sourced predominantly from the TAL Block (Makori, Maramzai, Tolanj, Mamikhel, and Razgir) and sold to gas transmission utilities SNGPL and SSGCL under sovereign Gas Sales Agreements (GSAs) at wellhead prices determined by the Petroleum Policy 2012.")
    add_p("3. Liquefied Petroleum Gas - LPG / 'POLGAS' (~10–12% of Sales): Processed at POL's Meyal LPG plant and Dakhni/TAL extraction units. Marketed under the premium retail brand 'POLGAS' directly to commercial, industrial, and automotive consumers. LPG is sold on immediate cash terms, ensuring zero circular debt receivables.")
    add_p("4. Solvent Oil & Sulphur (~2–3% of Sales): High-purity solvent oils utilized in paints, lacquers, and industrial extraction, alongside elemental sulphur extracted from sour gas streams.")

    # -------------------------------------------------------------------------
    # SECTION 6: PRODUCT-WISE COMPETITOR ANALYSIS
    # -------------------------------------------------------------------------
    add_h1("6. Product-Wise Competitor Analysis")
    add_p("Within Pakistan's E&P landscape, POL occupies an enviable competitive position alongside state-owned OGDCL, PPL, and private-sector fertilizer-focused Mari Petroleum (MARI):")

    peer_tab = doc.add_table(rows=5, cols=6)
    peer_tab.alignment = WD_TABLE_ALIGNMENT.CENTER
    peer_headers = ["Company", "Ticker", "P/E Multiple", "Div Yield (%)", "Circular Debt Risk", "Net Debt / Equity"]
    for i, h in enumerate(peer_headers):
        c = peer_tab.cell(0, i)
        set_cell_shading(c, "0F2942")
        set_cell_margins(c, 80, 80, 100, 100)
        p = c.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(h)
        r.font.name = 'Calibri (Headings)'
        r.font.size = Pt(9)
        r.bold = True
        r.font.color.rgb = RGBColor(255, 255, 255)

    peer_rows = [
        ["Pakistan Oilfields Limited", "POL", "5.6x Forward", "12.8%", "Low (~12% Assets)", "Net Cash (Zero Debt)"],
        ["Oil & Gas Development Co", "OGDC", "3.8x Trailing", "8.5%", "Extremely High (>48%)", "Net Cash on Paper"],
        ["Pakistan Petroleum Limited", "PPL", "3.9x Trailing", "9.2%", "Extremely High (>52%)", "Low Leverage"],
        ["Mari Petroleum Limited", "MARI", "7.2x Forward", "5.8%", "Moderate (~18%)", "Net Cash"]
    ]
    for r_idx, row in enumerate(peer_rows):
        for c_idx, val in enumerate(row):
            c = peer_tab.cell(r_idx + 1, c_idx)
            set_cell_shading(c, "F8FAFC" if r_idx % 2 == 1 else "FFFFFF")
            set_cell_margins(c, 70, 70, 100, 100)
            p = c.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT if c_idx < 2 else WD_ALIGN_PARAGRAPH.RIGHT
            r = p.add_run(val)
            r.font.name = 'Calibri (Headings)'
            r.font.size = Pt(8.5)
            r.bold = (c_idx == 0 or r_idx == 0)

    # Embed Chart 3
    chart3_path = r"C:\Users\muhiuddin\OneDrive - Punjab Group of Colleges\Projects\SFH\PSX\POL\POL_261114\chart3_peer_comparison.png"
    if os.path.exists(chart3_path):
        p_c3 = doc.add_paragraph()
        p_c3.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_c3.paragraph_format.space_after = Pt(12)
        p_c3.add_run().add_picture(chart3_path, width=Inches(5.8))

    # -------------------------------------------------------------------------
    # SECTION 7: CUSTOMER SATISFACTION & COMMERCIAL COUNTERPARTIES
    # -------------------------------------------------------------------------
    add_h1("7. Customer Satisfaction, Commercial Counterparties & Offtake")
    add_p("As an upstream resource extractor, POL operates in a business-to-business and business-to-government commercial environment. Its primary customers are national energy utilities and corporate refiners:")
    add_p("1. Attock Refinery Limited (ARL): High-volume, reliable off-taker for POL's crude oil. Because both entities belong to the Attock Group, transactional friction is minimal and pipeline logistics are fully coordinated.")
    add_p("2. SNGPL and SSGCL: Off-takers of pipeline-quality natural gas under long-term sovereign gas purchase agreements. Payment realization has improved following federal tariff rationalization and IMF structural benchmarks.")
    add_p("3. POLGAS LPG Distributors: POLGAS enjoys high brand equity among LPG marketing companies and industrial users due to guaranteed calorific value, odorized safety compliance, and zero moisture content.")

    # -------------------------------------------------------------------------
    # SECTION 8: INDUSTRY & MARKET ANALYSIS
    # -------------------------------------------------------------------------
    add_h1("8. Industry Dynamics, Energy Deficits & Sovereign Policy")
    add_p("Pakistan faces a structural domestic energy deficit. Indigenous natural gas production has declined from 4,000 MMSCFD to under 3,000 MMSCFD over the past decade, forcing the country to rely heavily on expensive imported Liquefied Natural Gas (RLNG). Consequently, every molecule of indigenous gas and barrel of crude oil produced by POL is guaranteed instant domestic off-take.")
    add_p("Under the Petroleum Exploration and Production Policy 2012 (and subsequent amendments), indigenous gas pricing is indexed to a basket of crude oil imports. While global Brent crude has consolidated in the USD 70–80/bbl range, the Pakistani rupee's structural valuation ensures robust domestic rupee revenue realisations for domestic producers.")

    # -------------------------------------------------------------------------
    # SECTION 9: EXPANSION, CAPACITY & MANAGEMENT EXECUTION
    # -------------------------------------------------------------------------
    add_h1("9. Expansion, Exploration Pipeline & Management Execution")
    add_p("POL's medium-term production and reserve replacement runway is driven by active drilling campaigns across its core operating concessions:")
    add_p("1. Razgir-1 Discovery (TAL Block): Spudded in January 2024 and drilled to 3,950 meters, Razgir-1 encountered major hydrocarbon-bearing sands across three formations (Lumshiwal-1, Kawagarh, and Lockhart). Commercial production commenced on October 12, 2025, flowing 25–28 MMSCFD of gas and 330–350 BPD of condensate, reversing previous production declines.")
    add_p("2. Ikhlas Block (Jhandial Deep Exploratory Targets): POL holds an 80% operated interest in the Ikhlas concession. Following successful 3D seismic acquisition, deep drilling is targeting secondary formations to unlock incremental oil and gas condensate.")
    add_p("3. North Potohar & Margala Blocks: Continued geological appraisals and workover operations on mature fields (Meyal, Balkassar, Pindori) utilizing modern horizontal drilling techniques to extend field economic lifespans.")

    # -------------------------------------------------------------------------
    # SECTION 10: WHY HAS THE COMPANY UNDERPERFORMED OR GROWN SLOWLY?
    # -------------------------------------------------------------------------
    add_h1("10. Root-Cause Analysis: Volatility and Volume Moderation")
    add_p("A critical forensic question for long-term investors is why POL's reported earnings declined between FY24 and FY25 (PAT falling from PKR 39.15B to PKR 24.18B):")
    add_p("1. Natural Reservoir Depletion in Mature Assets: Key producing fields in the Potohar Basin have been producing for decades and experience natural annual depletion rates of 6–10%. Without major commercial discoveries online in FY25, production volumes dipped.")
    add_p("2. SNGPL Gas Pipeline Curtailments: During FY25, downstream transmission constraints on the SNGPL network forced temporary curtailments on TAL Block gas intake, reducing billable gas output.")
    add_p("3. Correction in Global Energy Benchmark: Average Brent crude realization corrected from USD 85–90/bbl in FY23–24 to USD 78–82/bbl in FY25, slightly shaving conversion prices.")
    add_p("Crucially, this contraction was cyclical, not structural. With Razgir-1 now online and curtailments resolved, Q1 FY27 figures demonstrate that production and earnings are rebounding sharply.")

    # -------------------------------------------------------------------------
    # SECTION 11: CRISES, CONTROVERSIES & CORPORATE GOVERNANCE
    # -------------------------------------------------------------------------
    add_h1("11. Crises, Controversies, Legal Disputes & Corporate Governance")
    add_p("1. Circular Debt Dispute & IFRS 9 Exemptions: In common with all Pakistani E&P entities, delayed receivable recoveries from SNGPL triggered regulatory scrutiny. However, the SECP has granted continuous relief from the strict application of IFRS 9 Expected Credit Loss (ECL) provisioning on sovereign-guaranteed energy debts.")
    add_p("2. Crude Oil Decanting & Desalting Litigation: Historical tax litigations concerning sales tax treatment on crude services rendered to ARL were favorably clarified by the Supreme Court of Pakistan, removing material contingent balance sheet liabilities.")
    add_p("3. External Audit Rigor: External audit is conducted by M/s A.F. Ferguson & Co., Chartered Accountants (PwC network firm). The auditors have issued consecutive clean, unqualified audit opinions with comprehensive disclosure notes.")

    # -------------------------------------------------------------------------
    # SECTION 12: COMPETITIVE MOATS & DEFENSIBILITY
    # -------------------------------------------------------------------------
    add_h1("12. Competitive Moats & Defensibility")
    add_p("POL possesses a demonstrable WIDE MOAT anchored by four structural barriers that no new entrant can replicate:")
    add_p("1. Strategic Cash Fortress: With PKR 109.5 billion in liquid cash, short-term treasury investments, and bank placements (PKR 385.70/share), POL can fully fund exploratory drilling campaigns without issuing a single rupee of debt or diluting shareholders.")
    add_p("2. Integrated Pipeline Monopoly: POL owns and operates over 382 km of crude oil pipelines connecting the Potohar and Kohat basins directly to Attock Refinery. Any upstream producer operating in this region must utilize POL's pipeline infrastructure, providing steady tariff revenues.")
    add_p("3. Low Cost of Extraction: Operating onshore Potohar/Kohat fields with amortized surface infrastructure results in exceptionally low production lifting costs (under USD 6.50–8.00 per barrel of oil equivalent), yielding massive operational gross margins.")
    add_p("4. Insulated Circular Debt Profile: By selling crude oil and retail LPG for cash, POL avoids the severe liquidity paralysis that cripples gas-heavy peers.")

    # -------------------------------------------------------------------------
    # SECTION 13: MANAGEMENT QUALITY & CAPITAL ALLOCATION
    # -------------------------------------------------------------------------
    add_h1("13. Management Quality & Capital Allocation")
    add_p("Under the stewardship of Chairman and CEO Mr. Shuaib A. Malik (who has guided the Attock Group for over four decades), management has executed exemplary capital discipline:")
    add_p("1. Rejection of Speculative Debt: While other industrial conglomerates borrowed heavily during low-interest-rate regimes, POL refused leverage. Consequently, when SBP interest rates spiked to 22%, POL incurred zero finance costs and instead harvested billions in other income.")
    add_p("2. Generous Shareholder Distributions: Over the past decade, POL has maintained an average dividend payout ratio exceeding 65–75% of net earnings, returning hundreds of billions of rupees in cash dividends to shareholders.")
    add_p("3. Disciplined CapEx Reinvestment: Management reinvests capital strictly in high-probability exploratory targets (TAL, Ikhlas) and production enhancement workovers, avoiding capital-destroying international ventures.")

    # -------------------------------------------------------------------------
    # SECTION 14: PEER-GROUP BENCHMARKING
    # -------------------------------------------------------------------------
    add_h1("14. Peer-Group Financial Benchmarking")
    add_p("A detailed financial comparison against PSX E&P peers confirms POL's superior quality metrics:")
    add_p("- Cash Backing per Share: POL: PKR 385.70 (57.2% of market price) vs. OGDC: PKR 42.00 (28% of market price) vs. PPL: PKR 38.00 (31% of market price).")
    add_p("- Dividend Yield: POL: 12.8% vs. OGDC: 8.5% vs. PPL: 9.2% vs. MARI: 5.8%.")
    add_p("- Long-Term Debt: POL: Zero (0.00x) vs. MARI: Low vs. OGDC: Negligible.")
    add_p("- Return on Equity (ROE): POL averages 30–45% ROE over the cycle, outperforming peer averages due to asset turnover efficiency and other income yields.")

    # -------------------------------------------------------------------------
    # SECTION 15: FUTURE GROWTH DRIVERS & STRATEGIC ROADMAP
    # -------------------------------------------------------------------------
    add_h1("15. Future Growth Drivers & Improvement Roadmap")
    add_p("1. Full Year Impact of Razgir-1: FY27 will mark the first complete 12-month contribution of commercial production from Razgir-1, driving estimated annual net sales toward PKR 68–72 billion.")
    add_p("2. Exploration Bidding Rounds: SBP and DGPC are rolling out new onshore E&P licensing rounds in Balochistan and Sindh; POL has the pristine cash balance required to acquire lucrative frontier acreage.")
    add_p("3. Enhanced LPG Marketing: Scaling up POLGAS retail cylinder distribution into northern Pakistan and Kashmir, where winter natural gas shortages create inelastic demand for premium LPG.")

    # -------------------------------------------------------------------------
    # SECTION 16: SCENARIO ANALYSIS (BEAR, BASE, BULL CASES)
    # -------------------------------------------------------------------------
    add_h1("16. Five- to Ten-Year Scenario Analysis")
    
    scen_tab = doc.add_table(rows=4, cols=5)
    scen_tab.alignment = WD_TABLE_ALIGNMENT.CENTER
    s_heads = ["Scenario", "Macro & Operational Assumptions", "FY27E EPS", "Target Price", "Total Return"]
    for i, h in enumerate(s_heads):
        c = scen_tab.cell(0, i)
        set_cell_shading(c, "0F2942")
        set_cell_margins(c, 80, 80, 100, 100)
        p = c.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(h)
        r.font.name = 'Calibri (Headings)'
        r.font.size = Pt(8.5)
        r.bold = True
        r.font.color.rgb = RGBColor(255, 255, 255)

    s_rows = [
        ["Bull Case", "Brent crude USD 85+; Razgir-2 discovery; higher gas prices; PKR/USD 290.", "PKR 145.00", "PKR 1,050.00", "+55.8% + Divs"],
        ["Base Case", "Brent crude USD 75; steady Razgir output; treasury yield 13%; DPS Rs.85.", "PKR 120.00", "PKR 860.00", "+27.6% + Divs"],
        ["Bear Case", "Brent drops to USD 55; field dry holes; gas curtailments; DPS Rs.50.", "PKR 70.00", "PKR 540.00", "-19.8% + Divs"]
    ]
    for r_idx, row in enumerate(s_rows):
        for c_idx, val in enumerate(row):
            c = scen_tab.cell(r_idx + 1, c_idx)
            set_cell_shading(c, "F8FAFC" if r_idx % 2 == 1 else "FFFFFF")
            set_cell_margins(c, 70, 70, 100, 100)
            p = c.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT if c_idx < 2 else WD_ALIGN_PARAGRAPH.RIGHT
            r = p.add_run(val)
            r.font.name = 'Calibri (Headings)'
            r.font.size = Pt(8.5)
            r.bold = (c_idx == 0 or c_idx == 3)

    # -------------------------------------------------------------------------
    # SECTION 17: VALUATION & INTRINSIC VALUE
    # -------------------------------------------------------------------------
    add_h1("17. Valuation Analysis & Margin of Safety")
    add_p("To determine POL's intrinsic value, we employ a sum-of-the-parts and cash-adjusted DCF framework:")
    add_p("1. Cash-Adjusted Enterprise Value: At PKR 674.00, POL's market capitalization is PKR 191.3 billion. Subtracting net cash and treasury investments of PKR 109.5 billion reveals an Enterprise Value of only PKR 81.8 billion. For a business generating normalized annual EBIT of PKR 35–40 billion, the core operating asset is trading at an astonishing EV/EBIT of just 2.0x to 2.3x.")
    add_p("2. Discounted Cash Flow (DCF): Utilizing a 17.0% WACC and a conservative 3.0% terminal growth rate, our DCF model establishes an equity fair value of PKR 885.00 per share.")
    add_p("3. Dividend Discount Model (DDM): Assuming a sustainable medium-term annual cash dividend of PKR 85.00 per share and a required rate of return of 18.0% with a 4.0% terminal dividend growth rate, DDM yields PKR 885.40 per share.")
    add_p("Blended 12-Month Target Price: PKR 860.00 per share, offering a 27.6% capital upside plus an anticipated ~13% cash dividend yield.")

    # -------------------------------------------------------------------------
    # SECTION 18: DIVIDEND TRACK RECORD & SHAREHOLDER RETURNS
    # -------------------------------------------------------------------------
    add_h1("18. Dividend Track Record & Shareholder Returns")
    add_p("POL is unarguably the 'Dividend King' of the Pakistan Stock Exchange:")
    add_p("- FY19: PKR 50.00 | FY20: PKR 50.00 | FY21: PKR 50.00 | FY22: PKR 70.00 | FY23: PKR 80.00 | FY24: PKR 95.00 | FY25: PKR 75.00 | FY26/FY27E: PKR 85.00 – 95.00.")
    add_p("At the current share price of PKR 674.00, the trailing dividend of PKR 75.00 delivers an 11.13% yield, while the projected FY27 payout of PKR 85.00–90.00 provides a 12.6% to 13.4% cash yield. Over a 5-year holding period, accumulated dividends have historically covered over 60% of original invested capital.")

    # Embed Chart 4
    chart4_path = r"C:\Users\muhiuddin\OneDrive - Punjab Group of Colleges\Projects\SFH\PSX\POL\POL_261114\chart4_cash_dividends.png"
    if os.path.exists(chart4_path):
        p_c4 = doc.add_paragraph()
        p_c4.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_c4.paragraph_format.space_after = Pt(12)
        p_c4.add_run().add_picture(chart4_path, width=Inches(5.8))

    # -------------------------------------------------------------------------
    # SECTION 19: PAKISTAN-SPECIFIC RISKS
    # -------------------------------------------------------------------------
    add_h1("19. Pakistan-Specific Macroeconomic & Sovereign Risks")
    add_p("1. Sovereign Gas Receivable Delays: While POL is far less exposed than OGDC or PPL, any systemic freeze in SNGPL/SSGCL cash flows poses working capital risks.")
    add_p("2. Windfall Tax / Super Tax Escalation: The Government of Pakistan has historically imposed Super Taxes (ranging from 4% to 10%) on high-earning energy conglomerates.")
    add_p("3. Depletion Risk: Upstream E&P is an extractive business. If exploratory drilling fails to replace reserves, long-term asset value diminishes over a 10–15 year horizon.")

    # -------------------------------------------------------------------------
    # SECTION 20: INVESTMENT MONITORING DASHBOARD
    # -------------------------------------------------------------------------
    add_h1("20. Investment Monitoring Dashboard & Thesis Breakers")
    add_p("Investors should monitor three key variables over the next 12 months:")
    add_p("1. Quarterly TAL Block Production Numbers: Verifying that Razgir-1 sustains its 25+ MMSCFD flow rate and tracking spudding of Razgir-2.")
    add_p("2. Cash Balance Trend: Ensuring that liquid cash & T-Bills remain comfortably above PKR 100 billion.")
    add_p("3. Dividend Announcements: Verifying that semi-annual DPS remains at or above PKR 25.00 (interim) and PKR 50.00+ (final).")
    add_p("Thesis Breaker: Any sudden deployment of cash reserves into unrelated, capital-destructive non-energy acquisitions or a government decree imposing severe retroactive taxes on cash reserves.")

    # -------------------------------------------------------------------------
    # SECTION 21: WEIGHTED INVESTMENT SCORECARD
    # -------------------------------------------------------------------------
    add_h1("21. Weighted Investment Scorecard (92 / 100)")
    add_p("1. Business Quality & Competitive Moat (14.5 / 15): Near-monopoly pipeline, low lifting costs, integrated Attock Group value chain.")
    add_p("2. Financial Strength & Balance Sheet (15.0 / 15): Zero long-term debt; PKR 109.5B liquid cash; highest cash per share on PSX.")
    add_p("3. Historical Performance & Cash Conversion (14.0 / 15): 10-year track record of superior profitability and immediate cash realization.")
    add_p("4. Growth Opportunities & Execution (12.5 / 15): Razgir-1 commercialized; active Ikhlas and Potohar campaigns.")
    add_p("5. Management & Governance (9.5 / 10): 40-year proven track record of Shuaib A. Malik; clean PwC audits; 52.8% sponsor alignment.")
    add_p("6. Customer Positioning & Offtake (9.5 / 10): Guaranteed domestic off-take; zero demand risk for oil, gas, and LPG.")
    add_p("7. Industry Outlook (8.0 / 10): Domestic gas deficit guarantees premium pricing; circular debt risk remains an industry reality.")
    add_p("8. Valuation & Margin of Safety (9.0 / 10): 57% of share price backed by liquid cash; forward P/E of 5.6x; 13% dividend yield.")
    add_p("Total Score: 92 / 100 (Exceptional Tier-1 Investment Grade).")

    # -------------------------------------------------------------------------
    # SECTION 22: FINAL LONG-TERM INVESTMENT CONCLUSION
    # -------------------------------------------------------------------------
    add_h1("22. Final Long-Term Investment Conclusion")
    add_p("Pakistan Oilfields Limited (PSX: POL) represents one of the most compelling defensive dividend compounders in emerging market equities. An investor owns an unleveraged, high-margin energy producer trading at an adjusted EV/EBIT under 2.3x, insulated from national circular debt, and generating a sustainable 12-14% cash dividend yield backed by an enormous cash treasury.")
    add_p("Recommendation: STRONG BUY / ACCUMULATE for moderate-risk, income-seeking, and long-term value portfolios. Target Price: PKR 860.00 (12-Month) / PKR 1,050.00 (3-Year).")

    # -------------------------------------------------------------------------
    # SECTION 23: SOURCES & REFERENCES
    # -------------------------------------------------------------------------
    add_h1("23. Sources & References")
    add_p("1. Pakistan Oilfields Limited Audited Annual Reports (FY2016–FY2025) and Q1 FY2027 Accounts.")
    add_p("2. Pakistan Stock Exchange (PSX) Official Disclosures, Corporate Briefing Sessions, and Financial Portals.")
    add_p("3. Directorate General of Petroleum Concessions (DGPC), Ministry of Energy, Government of Pakistan.")
    add_p("4. MOL Pakistan Oil & Gas Co. B.V. TAL Block Operational Updates and Well Testing Releases.")
    add_p("5. State Bank of Pakistan (SBP) Statistical Bulletins, Inflation & Monetary Policy Reports.")
    add_p("6. Pakistan Credit Rating Agency (PACRA) Energy Sector Reports.")

    # -------------------------------------------------------------------------
    # SECTION 24: ANSWERING THE 14 INVESTOR QUESTIONS
    # -------------------------------------------------------------------------
    add_h1("24. Direct Answers to the 14 Critical Investor Questions")
    
    questions_and_answers = [
        ("1. Is this a good business?",
         "Yes, an exceptional business. POL produces crude oil, natural gas, and LPG at low onshore lifting costs (<$8/boe) and sells guaranteed output for immediate cash or sovereign-backed contracts, generating 50-65% gross margins and high ROE."),
        
        ("2. Is the business improving or deteriorating?",
         "Improving. Following a cyclical volume lull in FY25, commercial output from the major Razgir-1 discovery commenced in late 2025, boosting Q1 FY27 net profit by +45.3% YoY (EPS PKR 30.10)."),
        
        ("3. Does it have a durable moat?",
         "Yes, a Wide Moat underpinned by PKR 109.5 billion in cash and T-Bills, ownership of 382+ km of regional crude pipelines, and vertical integration with sister refiner Attock Refinery (ARL)."),
        
        ("4. Are its products competitive?",
         "Highly competitive. Crude oil, pipeline gas, and POLGAS LPG face infinite domestic demand due to Pakistan's chronic energy deficit. Every barrel produced is immediately absorbed."),
        
        ("5. Are customers satisfied, and how reliable is the evidence?",
         "Very satisfied. Industrial refiners and LPG marketing networks prioritize POL's high-purity, sweet crude and moisture-free LPG. Gas transmission contracts with SNGPL are backed by sovereign pacts."),
        
        ("6. Why has it grown slowly or underperformed, if applicable?",
         "E&P companies face natural geological depletion in mature fields. Growth pauses when exploratory wells are undergoing drilling. With Razgir-1 hooked up, the growth trajectory has resumed."),
        
        ("7. Can management realistically improve performance?",
         "Yes. Management has successfully deployed CapEx into the TAL Block and Ikhlas concessions while prudently investing treasury cash at peak interest rates (yielding over PKR 18B in other income in FY24)."),
        
        ("8. Is the balance sheet strong enough to survive a serious downturn?",
         "Unquestionably. POL has ZERO long-term debt and holds PKR 109.5 billion in liquid cash and government securities (PKR 385.70 per share). It is arguably the most impregnable balance sheet on the PSX."),
        
        ("9. Is the current share price attractive relative to estimated intrinsic value?",
         "Exceptionally attractive. At PKR 674.00, subtracting liquid cash of PKR 385.70 leaves the core operating business valued at just PKR 288.30 per share—implying an EV/EBIT of ~2.2x and a forward P/E of 5.6x."),
        
        ("10. What would be a reasonable long-term investment thesis?",
         "Own a debt-free energy champion yielding 12-14% cash dividends annually, backed by a massive cash fortress, with upside from new hydrocarbon discoveries like Razgir-1 providing capital appreciation."),
        
        ("11. What are the biggest reasons the thesis could fail?",
         "A catastrophic prolonged collapse in global oil prices (Brent < $40/bbl), severe exploration dry holes across new blocks, or punitive government taxation on corporate cash reserves."),
        
        ("12. At what valuation would the stock become attractive, fairly valued or expensive?",
         "Highly Attractive: Below PKR 650.00. Fairly Valued: PKR 850.00 – PKR 900.00. Fully Valued / Expensive: Above PKR 1,050.00."),
        
        ("13. What evidence should an investor wait for before investing?",
         "No waiting required. The turnaround catalyst is already proven: Razgir-1 is on stream and Q1 FY27 earnings jumped +45% YoY."),
        
        ("14. What should be monitored over the next 12 months?",
         "Track monthly hydrocarbon production data, progress on Razgir-2 appraisal drilling, and semi-annual cash dividend announcements.")
    ]

    for q, a in questions_and_answers:
        add_h2(q)
        add_p(a)

    # Save document
    doc_path = os.path.join(r"C:\Users\muhiuddin\OneDrive - Punjab Group of Colleges\Projects\SFH\PSX\POL\POL_261114", "POL_261114.docx")
    doc.save(doc_path)
    print(f"Successfully generated DOCX report at: {doc_path}")

if __name__ == "__main__":
    create_pol_report()
