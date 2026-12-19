import os
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls

def create_ilp_report():
    doc = docx.Document()
    
    for section in doc.sections:
        section.top_margin = Inches(1.0)
        section.bottom_margin = Inches(1.0)
        section.left_margin = Inches(1.0)
        section.right_margin = Inches(1.0)
        section.different_first_page_header_footer = True

    c_navy = RGBColor(15, 23, 42)
    c_emerald = RGBColor(5, 150, 105)
    c_amber = RGBColor(217, 119, 6)
    c_slate = RGBColor(71, 85, 105)
    c_charcoal = RGBColor(30, 41, 59)

    def set_cell_shading(cell, color_hex):
        cell._tc.get_or_add_tcPr().append(parse_xml(f'<w:shd {nsdecls("w")} w:fill="{color_hex}"/>'))

    def set_cell_margins(cell, top=80, bottom=80, left=120, right=120):
        cell._tc.get_or_add_tcPr().append(parse_xml(f'<w:tcMar {nsdecls("w")}><w:top w:w="{top}" w:type="dxa"/><w:bottom w:w="{bottom}" w:type="dxa"/><w:left w:w="{left}" w:type="dxa"/><w:right w:w="{right}" w:type="dxa"/></w:tcMar>'))

    def add_p(text, space_after=6, line_spacing=1.15, bold=False, color=c_charcoal):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.space_after = Pt(space_after)
        p.paragraph_format.line_spacing = line_spacing
        r = p.add_run(text)
        r.font.name = 'Calibri (Headings)'; r.font.size = Pt(11); r.bold = bold; r.font.color.rgb = color
        return p

    def add_h1(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(14); p.paragraph_format.space_after = Pt(6); p.paragraph_format.keep_with_next = True
        r = p.add_run(text.upper())
        r.font.name = 'Calibri (Headings)'; r.font.size = Pt(13); r.bold = True; r.font.color.rgb = c_navy
        return p

    def add_h2(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(10); p.paragraph_format.space_after = Pt(4); p.paragraph_format.keep_with_next = True
        r = p.add_run(text)
        r.font.name = 'Calibri (Headings)'; r.font.size = Pt(11.5); r.bold = True; r.font.color.rgb = c_amber
        return p

    def add_styled_table(headers, rows):
        table = doc.add_table(rows=len(rows)+1, cols=len(headers))
        table.alignment = WD_TABLE_ALIGNMENT.CENTER; table.style = 'Table Grid'
        for i, h_text in enumerate(headers):
            set_cell_shading(table.rows[0].cells[i], "0F172A"); set_cell_margins(table.rows[0].cells[i])
            p = table.rows[0].cells[i].paragraphs[0]; p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            r = p.add_run(h_text); r.font.name = 'Calibri (Headings)'; r.font.size = Pt(9); r.bold = True; r.font.color.rgb = RGBColor(255, 255, 255)
        for r_idx, row_data in enumerate(rows):
            bg = "F8FAFC" if r_idx % 2 == 1 else "FFFFFF"
            for c_idx, val in enumerate(row_data):
                cell = table.rows[r_idx+1].cells[c_idx]
                set_cell_shading(cell, bg); set_cell_margins(cell)
                p = cell.paragraphs[0]; p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
                r = p.add_run(str(val)); r.font.name = 'Calibri (Headings)'; r.font.size = Pt(9); r.font.color.rgb = c_charcoal
                if c_idx == 0: r.bold = True
        doc.add_paragraph()

    # Header & Footer
    sec = doc.sections[0]
    hp = sec.header.paragraphs[0]; hp.text = ""
    htab = sec.header.add_table(rows=1, cols=3, width=Inches(6.5)); htab.alignment = WD_TABLE_ALIGNMENT.CENTER
    for idx, (txt, align, col) in enumerate([
        ("StockForexHub.Com", WD_ALIGN_PARAGRAPH.LEFT, c_slate),
        ("RESEARCH & VALUATION REPORT:PSX:ILP", WD_ALIGN_PARAGRAPH.CENTER, c_navy),
        ("19-DEC-2026", WD_ALIGN_PARAGRAPH.RIGHT, c_slate)
    ]):
        p = htab.cell(0, idx).paragraphs[0]; p.alignment = align
        r = p.add_run(txt); r.font.name = 'Calibri (Headings)'; r.font.size = Pt(8.5); r.bold = True; r.font.color.rgb = col

    fp = sec.footer.paragraphs[0]; fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    def add_field(p, field_name):
        run = p.add_run(); run.font.name = 'Calibri (Headings)'; run.font.size = Pt(8.5); run.font.color.rgb = c_slate
        run._r.append(parse_xml(r'<w:fldChar %s w:fldCharType="begin"/>' % nsdecls('w')))
        run._r.append(parse_xml(r'<w:instrText %s xml:space="preserve"> %s </w:instrText>' % (nsdecls('w'), field_name)))
        run._r.append(parse_xml(r'<w:fldChar %s w:fldCharType="separate"/>' % nsdecls('w')))
        run._r.append(parse_xml(r'<w:fldChar %s w:fldCharType="end"/>' % nsdecls('w')))
    rp = fp.add_run("Page "); rp.font.name = 'Calibri (Headings)'; rp.font.size = Pt(8.5); rp.font.color.rgb = c_slate
    add_field(fp, "PAGE")
    rm = fp.add_run(" of "); rm.font.name = 'Calibri (Headings)'; rm.font.size = Pt(8.5); rm.font.color.rgb = c_slate
    add_field(fp, "NUMPAGES")

    # TITLE PAGE
    base_dir = r"C:\Users\muhiuddin\OneDrive - Punjab Group of Colleges\Projects\SFH\PSX\ILP\ILP_261219"
    banner_path = os.path.join(base_dir, "interloop-ilp-title-banner.jpg")
    if os.path.exists(banner_path):
        p_img = doc.add_paragraph(); p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img.add_run().add_picture(banner_path, width=Inches(6.4))

    p_title = doc.add_paragraph(); p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER; p_title.paragraph_format.space_before = Pt(16)
    rt = p_title.add_run("INTERLOOP LIMITED (PSX: ILP)\nINSTITUTIONAL EQUITY RESEARCH & FORENSIC VALUATION REPORT")
    rt.font.name = 'Calibri (Headings)'; rt.font.size = Pt(18); rt.bold = True; rt.font.color.rgb = c_navy

    p_sub = doc.add_paragraph(); p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    rs = p_sub.add_run("5-10 Year Long-Term Investment Guide | Textile Composite Sector | Pakistan Stock Exchange\nResearch Date: 19-DEC-2026 | Author: Muhiuddin, Certified Technical Market Analyst | StockForexHub.Com")
    rs.font.name = 'Calibri (Headings)'; rs.font.size = Pt(10.5); rs.font.color.rgb = c_emerald

    add_styled_table(
        ["Key Valuation Metric", "Verified Value (Dec 19, 2026)", "Operational & Growth Metric", "Verified Value (FY26 / Q1 FY27)"],
        [
            ["Current Market Price", "PKR 100.50 (52W: 68.16 - 110.50)", "FY26 Consolidated Revenue", "PKR 187.70 Billion (+4.6% YoY)"],
            ["12-Month Fair Value", "PKR 119.00 (15.5% Discount)", "Q1 FY27 Revenue / PAT", "PKR 50.75B / 4.25B (+52-54% YoY)"],
            ["Buy Range / Max Entry", "89-101 (50%) | <89 (50%) | Up to 112", "Hosiery / Denim Capacity", "~1B Pairs / 12M+ Pcs (to 18M)"],
            ["Trailing P/E & P/B", "9.93x P/E | 2.05x P/B (MCap 140.9B)", "FY26 Finance Costs", "PKR 6.20 Billion (-35% YoY)"],
            ["Cash Dividend Yield", "~4.0% (FY26 Paid: PKR 4.00/sh)", "Return on Equity (ROE)", "20.38% (vs. 9.74% in FY25)"]
        ]
    )
    doc.add_page_break()

    # ALL 23 NUMBERED SECTIONS
    add_h1("1. Research Date and Source Limitations")
    add_p("Research Date: December 19, 2026 (19-DEC-2026). Primary evidence is drawn from Pakistan Stock Exchange (PSX) disclosures, Interloop Limited's audited FY22-FY26 annual reports (June 30 year-end), unaudited Q1 FY27 accounts (ended September 30, 2026), corporate briefings, sustainability disclosures (IFRS S1/S2), and peer filings. Note: Product-level net profit margins are not separately published by Interloop and are evaluated qualitatively.")

    add_h1("2. Executive Summary and Investment Verdict")
    add_p("Interloop Limited (PSX: ILP) is Pakistan's largest listed textile composite exporter (~PKR 140.87B market cap) and a premier global supplier of hosiery (~1B pairs/year), denim, and knitted apparel to Nike and Adidas. Following a cyclical FY25 trough (PAT PKR 5.38B), ILP staged a powerful turnaround in FY26 (consolidated PAT +120.5% YoY to PKR 12.45B; EPS PKR 9.06; DPS PKR 4.00) and accelerated in Q1 FY27 (PAT +52%-54% YoY to ~PKR 4.25B; EPS ~PKR 3.04).")
    add_p("At PKR 100.50 (9.93x TTM P/E, 20.4% ROE, ~4.0% yield), ILP trades at a 15.5% discount to our 12-month Fair Value of PKR 119.00. Verdict: Attractive for further long-term investment consideration for moderate-risk investors.")

    add_h1("3. Company Overview and Business Model")
    add_p("Co-founded by Chairman Musadaq Zulqarnain, CEO Navid Fazil, and Jahanzeb Khan Banth, Interloop maintains ~70% sponsor/family ownership and a 20.0% free float (~280.34M of 1,401.71M shares). Vertically integrated across hosiery, denim, knitted apparel, seamless activewear, and yarn spinning, Interloop operates major LEED-certified campuses in Faisalabad plus extensions in Sri Lanka, Bangladesh, China, and an upcoming hub in Egypt's Suez Canal Economic Zone.")

    add_h1("4. Five- to Ten-Year Financial History")
    add_p("Consolidated financial performance (June 30 year-end; PKR Million except per-share metrics):")
    add_styled_table(
        ["Consolidated Metric", "FY2022", "FY2023", "FY2024", "FY2025", "FY2026", "Q1 FY2027"],
        [
            ["Net Sales (PKR M)", "90,894", "119,200", "156,129", "173,382", "187,698", "50,750"],
            ["Gross Profit Margin (%)", "28.68%", "33.45%", "27.89%", "20.29%", "22.98%", "Expanding"],
            ["Profit After Tax (PKR M)", "12,359", "20,172", "15,771", "5,377", "12,451", "4,250"],
            ["Basic EPS (PKR)", "8.80", "14.39", "11.25", "3.96", "9.06", "3.04"],
            ["ROE (%)", "48.99%", "54.71%", "29.46%", "9.74%", "20.38%", "~21%+ TTM"],
            ["Cash Dividend (PKR/sh)", "2.00", "4.50", "1.00", "1.00", "4.00", "Nil (Q1)"]
        ]
    )
    for chart_name in ["chart1_revenue_pat.png", "chart2_segments_capacity.png"]:
        cp = os.path.join(base_dir, chart_name)
        if os.path.exists(cp):
            pc = doc.add_paragraph(); pc.alignment = WD_ALIGN_PARAGRAPH.CENTER; pc.add_run().add_picture(cp, width=Inches(6.2))

    add_h1("5. Product-by-Product Analysis")
    add_p("1) Hosiery (~1B pairs/yr capacity): Core cash generator; completed a 25% capacity expansion bringing outsourced steps in-house. 2) Apparel Park (Knitted Apparel): Ramping near 50% utilization, generating >USD 100M/year revenue and turning EBITDA-positive. 3) Denim (12M+ pcs/yr, 65%-68% utilized, target 18M): High-ESG low-water jeans line. 4) Seamless Activewear & Yarn Spinning: Supports vertical cost control and product bundling for global brands.")

    add_h1("6. Product-Wise Competitor Comparison")
    add_styled_table(
        ["Category", "Interloop (ILP)", "Key Peers", "Competitive Advantage"],
        [
            ["Hosiery / Socks", "~1B Pairs/Yr; Nike Council", "Regional China/Turkey mills", "Top global scale & AWS Gold water stewardship."],
            ["Knitted Apparel", "Apparel Park (Adidas)", "GATM, NML Apparel", "LEED Platinum green plant & bundled supply."],
            ["Denim Garments", "12M+ pcs (target 18M)", "Soorty, Artistic, NML", "Low-water recycling & sustainable cotton."],
            ["Home Textiles / Yarn", "Supporting vertical spin", "FML (towels), NML, NCL", "Higher value-added garment focus vs. commodity yarn."]
        ]
    )

    add_h1("7. Customer Satisfaction and Independent Feedback")
    add_p("Interloop holds a seat on Nike's exclusive 15-member Supplier Sustainability Council (out of 200+ global suppliers) and won the Environmental Excellence Award at the Adidas ESG Summit. Employee reviews on Indeed average 4.3-4.5 stars, citing structured governance, overtime pay, and job security, alongside normal high-pressure manufacturing workloads.")

    add_h1("8. Industry and Market Analysis")
    add_p("Global athletic and retail brands are actively diversifying sourcing beyond China while demanding strict ESG traceability. Pakistan's textile sector faces high local energy tariffs and fluctuating cotton crops, favoring vertically integrated, solar-powered, LEED-certified exporters like Interloop over smaller unorganized mills.")

    add_h1("9. Expansion and Management Execution")
    add_p("Management completed a 25% hosiery expansion, brought Apparel Park to EBITDA breakeven/profit (>USD 100M revenue), expanded onsite solar to ~20.8-21 MW, authorized PKR 6.5B (~USD 23.5M) in new modernization CapEx, and initiated an Egypt Suez Canal Economic Zone hub to capture tariff-advantaged U.S./EU exports.")

    add_h1("10. Reasons for Underperformance")
    add_p("Interloop's sharp FY25 earnings dip (PAT PKR 5.38B) was cyclical—caused by peak 22% SBP interest rates pushing finance costs near PKR 10B, high energy tariffs, and startup drag at Apparel Park. In FY26 and Q1 FY27, lower rates (finance costs -35% to PKR 6.20B) and higher utilization drove a powerful recovery.")

    add_h1("11. Crises and Corporate Governance")
    add_p("Interloop maintains a clean regulatory and audit record on the PSX, voluntarily adopts IFRS S1/S2 sustainability reporting standards, and publishes independent GRI-aligned sustainability reports with zero major governance scandals or going-concern warnings.")

    add_h1("12. Competitive Moat Assessment")
    add_p("Strong Moat: (1) Global Scale (~1B pairs/yr hosiery); (2) High Switching Costs via ESG Compliance (LEED Platinum/Gold, AWS Gold, Nike Council); and (3) Multi-Category Bundling ('Full Family Clothing Partner' for Adidas & Nike).")

    add_h1("13. Management and Capital Allocation")
    add_p("Founders/sponsors hold ~70% equity, aligning strongly with minority shareholders. Dividends scaled back up quickly from PKR 1.00 (FY24-FY25) to PKR 4.00 (FY26) once earnings rebounded, while excess cash funds high-ROIC vertical expansions.")

    add_h1("14. Peer-Group Financial Benchmarking")
    add_styled_table(
        ["PSX Peer Metric (Dec 2026)", "ILP", "NML", "GATM", "FML", "NCL"],
        [
            ["Market Cap (PKR B)", "~140.9", "~44.1", "~16.2", "~15.7", "~11.0"],
            ["P/E Ratio", "9.93x (TTM)", "~2.8-2.9x", "~17.5x", "~19.5x", "~7.0x"],
            ["P/B Ratio", "2.05x", "~0.24x", "~0.32x", "~0.45x", "~0.41x"],
            ["ROE (%)", "20.4%", "~8.5-8.8%", "~1.8%", "~2.3-2.5%", "~7.0%"],
            ["Dividend Yield", "~4.0%", "~1.6%", "0.0%", "0.0%", "~8.8-8.9%"]
        ]
    )
    for chart_name in ["chart3_peer_comparison.png", "chart4_valuation_dividends.png"]:
        cp = os.path.join(base_dir, chart_name)
        if os.path.exists(cp):
            pc = doc.add_paragraph(); pc.alignment = WD_ALIGN_PARAGRAPH.CENTER; pc.add_run().add_picture(cp, width=Inches(6.2))

    add_h1("15. Future Growth and Improvement Opportunities")
    add_p("1) Ramp Apparel Park from ~50% toward 80%+ utilization. 2) Scale Denim from 12M to 18M pieces/yr. 3) Commission the Egypt Suez Canal hub for EU/U.S. tariff access. 4) Expand onsite solar beyond 21 MW to lower energy cost per unit.")

    add_h1("16. Bear, Base and Bull Business Scenarios")
    add_styled_table(
        ["Scenario", "FY27E PAT", "FY27E EPS", "Target Multiple", "12-Month Target", "Return vs. PKR 100.50"],
        [
            ["Bull Case (Full Ramp)", "PKR 17.5 B", "PKR 12.50", "11.2x P/E", "PKR 140.00", "+39.3% + 4.0% Div"],
            ["Base Case (Steady Recovery)", "PKR 16.0 B", "PKR 11.40", "10.5x P/E", "PKR 119.00", "+18.4% + 4.0% Div"],
            ["Bear Case (Energy/Tariff Hit)", "PKR 11.9 B", "PKR 8.50", "9.2x P/E", "PKR 78.00", "-22.4% + 2.5% Div"]
        ]
    )

    add_h1("17. Valuation, Margin of Safety & 5-10 Year Buy/Hold Plan")
    add_p("Fair Value: PKR 119.00/share — derived at Cost of Equity (Ke) = 17.0% and Terminal Growth (g) = 8.0%: Forward P/E (10.5x on FY27E EPS PKR 11.40) = PKR 119.70; Justified P/B / Residual Income (~2.35x on PKR 49.00 BVPS) = PKR 115.15; Sum-of-Parts EV/EBITDA = PKR 121.00. At PKR 100.50, ILP trades at a 15.5% discount (PKR 18.50/share below Fair Value).")
    add_styled_table(
        ["Price Zone (PKR)", "Action", "Brief Rule for 5-10 Year Investors"],
        [
            ["Below PKR 89.00", "BEST BUY (Add Remaining 50%)", "25%+ discount to Fair Value. Deploy remaining 50% budget on sector-wide dips."],
            ["PKR 89.00 - PKR 101.00", "STRONG BUY (Start Accumulating 50%)", "Current price (PKR 100.50, 15.5% discount) sits here. Accumulate first 50% position now."],
            ["PKR 101.01 - PKR 112.00", "BUY UP TO PKR 112 (Max Entry)", "Maximum buy-up-to rate (~6%-15% discount). Small adds only; if already bought lower, hold."],
            ["Above PKR 112.00", "HOLD & COLLECT DIVIDENDS", "Stop adding new cash. Hold 5-10 years for apparel growth & rising dividends; sell only on Thesis Breakers."]
        ]
    )

    add_h1("18. Dividend and Shareholder Returns")
    add_p("ILP paid PKR 4.00/share for FY26 (PKR 2.00 interim + PKR 2.00 final; ~4.0% yield at PKR 100.50), rebounding from PKR 1.00 in FY24-FY25 during peak expansion. Payout ratio (~44% of FY26 EPS) balances shareholder income with ongoing CapEx needs.")

    add_h1("19. Pakistan-Specific Risks")
    add_p("1) Industrial electricity & gas tariff escalations. 2) Prolonged PKR stability compressing rupee-translated margins. 3) Cotton crop volatility and import duties. 4) Global tariff/trade policy shifts in U.S. and EU export markets.")

    add_h1("20. Monitoring Dashboard and Investment Thesis Breakers")
    add_p("Buy/Add: Price <= PKR 112 (max entry) with quarterly sales growing >= 10% YoY and gross margin >= 22%. Hold: Apparel Park utilization rising and finance costs < PKR 6.5B/yr. Sell / Thesis Breakers: Loss of Nike or Adidas core contracts, gross margin < 18% permanently, or Net Debt/EBITDA > 4.0x.")

    add_h1("21. Weighted Investment Scorecard")
    add_styled_table(
        ["Scorecard Pillar", "Weight", "Score", "Evaluation Rationale"],
        [
            ["Business Quality & ESG Moat", "15%", "14.0 / 15", "~1B-pair hosiery leader, Nike Council, LEED Platinum & AWS Gold."],
            ["Balance Sheet & Debt Resilience", "15%", "11.5 / 15", "Finance costs -35% & 46.6B unused limits, tempered by CapEx debt."],
            ["Historical Earnings & ROE", "15%", "13.0 / 15", "FY26 PAT +120% & Q1 FY27 +54%; 20.4% ROE (FY25 dip cyclical)."],
            ["Growth Pipeline & Execution", "15%", "13.5 / 15", "Apparel Park profitable, Denim scaling, Egypt hub & 6.5B CapEx."],
            ["Management & Governance", "10%", "8.5 / 10", "~70% sponsor alignment, IFRS S1/S2 sustainability reporting."],
            ["Client & Employee Satisfaction", "10%", "9.0 / 10", "Tier-1 Nike/Adidas retention & 4.3-4.5 star Indeed ratings."],
            ["Industry & Macro Positioning", "10%", "8.0 / 10", "USD export hedge vs. Pakistan energy/tariff risks."],
            ["Valuation & Margin of Safety", "10%", "8.5 / 10", "9.93x TTM P/E, 4.0% yield, 15.5% discount to PKR 119 Fair Value."],
            ["TOTAL WEIGHTED SCORE", "100%", "86.0 / 100", "HIGH-QUALITY EXPORTER AT AN ATTRACTIVE VALUATION"]
        ]
    )

    add_h1("22. Final Long-Term Investment Conclusion")
    add_p("Interloop Limited (PSX: ILP) is a High-quality business at an attractive valuation (86.0/100). At PKR 100.50 (15.5% discount to PKR 119.00 Fair Value), long-term investors can accumulate 50% now in the PKR 89-101 Strong Buy zone, keep 50% for dips below PKR 89, and hold 5-10 years for multi-category garment growth and rising dividends.")

    add_h1("23. Sources and References")
    add_p("1. Pakistan Stock Exchange (PSX) ILP Disclosures, FY26 Annual Results & Q1 FY27 Report (dps.psx.com.pk) - Accessed Dec 19, 2026.\n2. Interloop Limited Annual & Sustainability Reports FY22-FY26 (interloop-pk.com).\n3. Nike Supplier Sustainability Council & Adidas ESG Summit Releases.\n4. Indeed.com Pakistan Employee Reviews for Interloop Limited (2025-2026).\n5. Peer Filings: Nishat Mills, Gul Ahmed, Feroze1888 & Nishat Chunian (PSX).")

    add_h1("25. Final Conclusion: Answer the Investor's Questions")
    q_answers = [
        ("1. Is this a good business?", "Yes. ILP leads Pakistan's value-added textile exports with ~20.4% ROE and blue-chip clients like Nike and Adidas."),
        ("2. Is the business improving or deteriorating?", "Strongly improving: FY26 PAT surged +120.5% YoY to PKR 12.45B and Q1 FY27 PAT rose +52%-54% YoY to ~PKR 4.25B."),
        ("3. Does it have a durable moat?", "Yes. Global ~1B-pair hosiery scale, LEED Platinum/Gold & AWS Gold plants, and Nike Sustainability Council status."),
        ("4. Are its products competitive?", "Highly competitive; expanding into knitted apparel, denim, and seamless activewear beyond socks."),
        ("5. Are customers satisfied, and how reliable is the evidence?", "Yes. Long-term multi-category contracts with Nike/Adidas and ESG awards confirm top-tier client satisfaction (formal NPS undisclosed)."),
        ("6. Why has it grown slowly or underperformed, if applicable?", "FY25 saw a cyclical profit dip (PKR 5.38B) due to 22% interest rates and Apparel Park startup costs, now firmly reversing."),
        ("7. Can management realistically improve performance?", "Yes, by lifting Apparel Park and Denim utilization, expanding solar above 21 MW, and opening the Egypt hub."),
        ("8. Is the balance sheet strong enough to survive a serious downturn?", "Moderately strong. Finance costs fell 35% to PKR 6.20B and unutilized limits exceed PKR 46.6B, though CapEx keeps debt elevated."),
        ("9. Is the current share price attractive relative to estimated intrinsic value?", "Yes. PKR 100.50 is a 15.5% discount to PKR 119.00 Fair Value (9.93x TTM P/E, ~4.0% yield)."),
        ("10. What would be a reasonable long-term investment thesis?", "Buy Pakistan's premier ESG-compliant garment exporter as multi-category factories ramp up and hold 5-10 years."),
        ("11. What are the biggest reasons the thesis could fail?", "Loss of Nike/Adidas orders, severe energy tariff spikes, or Net Debt/EBITDA rising above 4.0x."),
        ("12. At what valuation would the stock become attractive, fairly valued or expensive?", "Best Buy: <PKR 89; Strong Buy: PKR 89-101 (current 100.50 sits here); Buy Up To: PKR 112; Hold: >PKR 112."),
        ("13. What evidence should an investor wait for before investing?", "No waiting needed for a 50% starter tranche at PKR 100.50; monitor Q2 FY27 gross margins staying >= 23%."),
        ("14. What should be monitored over the next 12 months?", "Apparel Park utilization, Denim expansion, finance costs, Egypt hub progress, and free cash flow conversion.")
    ]
    for q, a in q_answers:
        add_h2(q); add_p(a, space_after=4)

    add_h2("Final Classification")
    add_p("High-quality business at an attractive valuation (cyclical-growth exporter rebounding strongly).", bold=True, color=c_emerald)

    out_docx = os.path.join(base_dir, "ILP_261219.docx")
    doc.save(out_docx)
    print(f"Saved DOCX: {out_docx}")

if __name__ == "__main__":
    create_ilp_report()
