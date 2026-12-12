import os
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls

def create_sys_report():
    doc = docx.Document()
    
    sections = doc.sections
    for section in sections:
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
        shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{color_hex}"/>')
        cell._tc.get_or_add_tcPr().append(shading)

    def set_cell_margins(cell, top=80, bottom=80, left=120, right=120):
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

    def add_styled_table(headers, rows):
        table = doc.add_table(rows=len(rows)+1, cols=len(headers))
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        table.style = 'Table Grid'
        hdr_cells = table.rows[0].cells
        for i, h_text in enumerate(headers):
            set_cell_shading(hdr_cells[i], "0F172A")
            set_cell_margins(hdr_cells[i])
            p = hdr_cells[i].paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            r = p.add_run(h_text)
            r.font.name = 'Calibri (Headings)'; r.font.size = Pt(9); r.bold = True; r.font.color.rgb = RGBColor(255, 255, 255)
        for r_idx, row_data in enumerate(rows):
            row_cells = table.rows[r_idx+1].cells
            bg = "F8FAFC" if r_idx % 2 == 1 else "FFFFFF"
            for c_idx, val in enumerate(row_data):
                set_cell_shading(row_cells[c_idx], bg)
                set_cell_margins(row_cells[c_idx])
                p = row_cells[c_idx].paragraphs[0]
                p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
                r = p.add_run(str(val))
                r.font.name = 'Calibri (Headings)'; r.font.size = Pt(9); r.font.color.rgb = c_charcoal
                if c_idx == 0:
                    r.bold = True
        doc.add_paragraph()

    # Header & Footer
    sec = sections[0]
    header = sec.header
    hp = header.paragraphs[0]
    hp.text = ""
    htab = header.add_table(rows=1, cols=3, width=Inches(6.5))
    htab.alignment = WD_TABLE_ALIGNMENT.CENTER
    for idx, (txt, align, col) in enumerate([
        ("StockForexHub.Com", WD_ALIGN_PARAGRAPH.LEFT, c_slate),
        ("RESEARCH & VALUATION REPORT:PSX:SYS", WD_ALIGN_PARAGRAPH.CENTER, c_navy),
        ("12-DEC-2026", WD_ALIGN_PARAGRAPH.RIGHT, c_slate)
    ]):
        c = htab.cell(0, idx)
        p = c.paragraphs[0]
        p.alignment = align
        r = p.add_run(txt)
        r.font.name = 'Calibri (Headings)'; r.font.size = Pt(8.5); r.bold = True; r.font.color.rgb = col

    footer = sec.footer
    fp = footer.paragraphs[0]
    fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    def add_field(p, field_name):
        run = p.add_run()
        run.font.name = 'Calibri (Headings)'; run.font.size = Pt(8.5); run.font.color.rgb = c_slate
        run._r.append(parse_xml(r'<w:fldChar %s w:fldCharType="begin"/>' % nsdecls('w')))
        run._r.append(parse_xml(r'<w:instrText %s xml:space="preserve"> %s </w:instrText>' % (nsdecls('w'), field_name)))
        run._r.append(parse_xml(r'<w:fldChar %s w:fldCharType="separate"/>' % nsdecls('w')))
        run._r.append(parse_xml(r'<w:fldChar %s w:fldCharType="end"/>' % nsdecls('w')))
    r_pre = fp.add_run("Page "); r_pre.font.name = 'Calibri (Headings)'; r_pre.font.size = Pt(8.5); r_pre.font.color.rgb = c_slate
    add_field(fp, "PAGE")
    r_mid = fp.add_run(" of "); r_mid.font.name = 'Calibri (Headings)'; r_mid.font.size = Pt(8.5); r_mid.font.color.rgb = c_slate
    add_field(fp, "NUMPAGES")

    # TITLE PAGE
    base_dir = r"C:\Users\muhiuddin\OneDrive - Punjab Group of Colleges\Projects\SFH\PSX\SYS\SYS_261212"
    banner_path = os.path.join(base_dir, "systems-limited-sys-title-banner.jpg")
    if os.path.exists(banner_path):
        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img.add_run().add_picture(banner_path, width=Inches(6.4))

    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_before = Pt(16)
    r_t = p_title.add_run("SYSTEMS LIMITED (PSX: SYS)\nINSTITUTIONAL EQUITY RESEARCH & FORENSIC VALUATION REPORT")
    r_t.font.name = 'Calibri (Headings)'; r_t.font.size = Pt(18); r_t.bold = True; r_t.font.color.rgb = c_navy

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_s = p_sub.add_run("5-10 Year Long-Term Growth Investment | Technology & Communication | Pakistan Stock Exchange\nResearch Date: 12-DEC-2026 | Author: Muhiuddin, Certified Technical Market Analyst | StockForexHub.Com")
    r_s.font.name = 'Calibri (Headings)'; r_s.font.size = Pt(10.5); r_s.font.color.rgb = c_emerald

    add_styled_table(
        ["Key Valuation Metric", "Verified Value (Dec 12, 2026)", "Operational & Export Metric", "Verified Value (9M 2026)"],
        [
            ["Current Market Price", "PKR 118.00 (52W: 105.05 - 174.40)", "9M 2026 Consolidated Revenue", "PKR 76.49 Billion (+33.2% YoY)"],
            ["12-Month Fair Value", "PKR 144.00 (18.1% Discount)", "9M 2026 Consolidated PAT", "PKR 9.09 Billion (+14.4% YoY)"],
            ["Buy Range / Max Entry", "108-122 (50%) | <108 (50%) | Up to 136", "Export Share of Revenue", "~85% - 90% (USD / GCC Pegged)"],
            ["Trailing P/E & P/B", "14.70x P/E | 2.80x P/B (MCap 180.7B)", "Trailing Free Cash Flow", "~PKR 10.57 Billion"],
            ["Cash Dividend Yield", "1.7% (CY25 DPS: PKR 2.00; Growth)", "Return on Equity (ROE)", "~22.0% TTM"]
        ]
    )
    doc.add_page_break()

    # 23 NUMBERED SECTIONS
    add_h1("1. Research Date and Source Limitations")
    add_p("Research Date: December 12, 2026 (12-DEC-2026). Primary data is sourced from Pakistan Stock Exchange (PSX) filings, Systems Limited audited annual reports (CY2021-CY2025), unaudited 9M 2026 consolidated accounts (ended September 30, 2026), corporate briefings, and independent B2B/employee review platforms. Note: All historical per-share figures (EPS and DPS) are normalized to the post-May 2025 5-for-1 stock split (PKR 2 face value, ~1.531 billion shares). Systems Limited does not publicly disaggregate net profit margins for every individual client vertical; vertical profitability is therefore evaluated qualitatively.")

    add_h1("2. Executive Summary and Investment Verdict")
    add_p("Systems Limited (PSX: SYS) is Pakistan's largest listed IT services and digital transformation exporter, commanding a market capitalization of ~PKR 180.66 Billion. Generating ~85% to 90% of its revenue in foreign currencies across the Middle East, North America, Europe, and APAC while maintaining a cost-efficient delivery base in Pakistan and Egypt, Systems Limited grew 9M 2026 revenue by +33.2% YoY to PKR 76.49 Billion and net profit by +14.4% YoY to PKR 9.09 Billion.")
    add_p("At PKR 118.00 per share (14.70x trailing P/E, 22.0% ROE), the stock trades at an 18.1% discount to our 12-month Fair Value of PKR 144.00. Verdict: Attractive for further long-term investment consideration (suitable for moderate-to-growth investors targeting capital appreciation rather than high immediate cash dividends).")

    add_h1("3. Company Overview and Business Model")
    add_p("Founded in 1977, Systems Limited is led by Founder/Chairman Aezaz Hussain and CEO Muhammad Asif Peer, with insiders/sponsors holding ~25%, mutual funds ~26%, and public/retail investors ~48%-49% (65.0% free float). Key subsidiaries include TechVista Systems FZ-LLC (Dubai, driving MEA expansion) and NdcTech (specialized core banking and Temenos digital partner). Value is created by billing global enterprise clients in USD/AED/SAR while delivering engineering from lower-cost talent hubs.")

    add_h1("4. Five- to Ten-Year Financial History")
    add_p("Consolidated financial performance (PKR Million, except split-adjusted per-share metrics at Rs. 2 face value):")
    add_styled_table(
        ["Consolidated Metric", "CY2021", "CY2022", "CY2023", "CY2024", "CY2025", "9M 2026"],
        [
            ["Consolidated Revenue (PKR M)", "15,304", "31,760", "53,435", "67,473", "80,392", "76,492"],
            ["Standalone Gross Margin (%)", "33.84%", "33.02%", "30.36%", "25.13%", "26.77%", "~27.0%"],
            ["Standalone Operating Margin (%)", "23.66%", "23.60%", "22.15%", "14.85%", "17.30%", "~17.5%"],
            ["Consolidated PAT (PKR M)", "4,380", "6,630", "8,689", "7,460", "11,041", "9,085"],
            ["Split-Adjusted EPS (PKR)", "3.24", "4.72", "5.97", "5.11", "7.52", "5.93"],
            ["Cash Dividend Paid (PKR)", "1.00 (adj.)", "1.00 (adj.)", "1.20 (adj.)", "1.50 (adj.)", "2.00", "Annual"]
        ]
    )
    for chart_name in ["chart1_revenue_pat.png", "chart2_segments_geography.png"]:
        cp = os.path.join(base_dir, chart_name)
        if os.path.exists(cp):
            p_c = doc.add_paragraph(); p_c.alignment = WD_ALIGN_PARAGRAPH.CENTER; p_c.add_run().add_picture(cp, width=Inches(6.2))

    add_h1("5. Product-by-Product Analysis")
    add_p("1) BFSI & Core Banking Transformation (NdcTech/Temenos): Largest vertical (+25.5% YoY in H1 2026), delivering high-margin core banking modernization across MEA and Pakistan. 2) Enterprise Digital, Cloud & AI: Microsoft Azure/Dynamics, IBM, AWS, and Salesforce implementations. 3) Telecommunications & Retail/CPG: Digital commerce, CRM, and billing modernization. 4) Managed Services & BPO: Recurring multi-year support and back-office operations.")

    add_h1("6. Product-Wise Competitor Comparison")
    add_styled_table(
        ["Service Category", "Systems Limited", "Key Competitors", "Competitive Edge"],
        [
            ["Core Banking (BFSI)", "NdcTech + Temenos Partner", "Avanza, TPS, Temenos Direct", "Deepest regional Temenos model-bank integration."],
            ["Enterprise Cloud/ERP", "Microsoft/IBM/AWS Practice", "10Pearls, Contour, Tkxel", "Superior balance-sheet scale for mega-contracts."],
            ["Asset Finance Tech", "General BFSI Digital", "NetSol Technologies (NETSOL)", "Broader multi-industry footprint vs. NetSol niche."],
            ["Digital Marketing/IoT", "Enterprise CX Practice", "Symmetry (SYM) / Octopus", "End-to-end enterprise ERP-to-cloud integration."]
        ]
    )

    add_h1("7. Customer Satisfaction and Independent Feedback")
    add_p("On Clutch, enterprise clients rate Systems Limited at 4.5+ stars out of 5, praising cost-competitive technical delivery and global vendor certifications. On Glassdoor and Indeed, engineers value exposure to marquee international banking/telecom projects and competitive pay, though recurring complaints cite tight deadlines, long hours in regional delivery arms like TechVista MEA, and mid-management bureaucracy.")

    add_h1("8. Industry and Market Analysis")
    add_p("Pakistan's IT export sector benefits from young engineering talent and strong demand for cloud, cybersecurity, and AI modernization across GCC Vision 2030 initiatives (especially Saudi Arabia and UAE). Unlike domestic industries, IT exports enjoy zero local demand constraints, though currency stability and domestic wage inflation periodically test margins.")

    add_h1("9. Expansion and Management Execution")
    add_p("Management successfully integrated NdcTech (2022) and scaled TechVista Systems across UAE, Saudi Arabia, Qatar, and Egypt, driving consolidated revenue from PKR 15.3B (2021) to >PKR 100B+ annualized run-rate in 2026 while capping domestic Pakistan exposure below 15%.")

    add_h1("10. Reasons for Underperformance")
    add_p("Operationally, revenue continues compounding at ~30%+ YoY. The stock's pullback from its 52-week high of PKR 174.40 to PKR 118.00 (-32.3%) reflects: (1) standalone gross margin compression from 33.8% (2021) to 25.1% (2024) before recovering to ~27% in 2025-2026; (2) flat PKR reducing automatic FX windfalls; and (3) working-capital borrowing costs (~PKR 10.6B short-term debt).")

    add_h1("11. Crises and Corporate Governance")
    add_p("Systems Limited maintains a clean audit and regulatory record on the PSX with zero major governance scandals or regulatory defaults. Related-party transactions with subsidiaries (TechVista, NdcTech) are fully consolidated and disclosed under Big Four audit oversight.")

    add_h1("12. Competitive Moat Assessment")
    add_p("Systems Limited holds a Moderate-to-Strong Moat built on: (1) Scale & Referenceability (>PKR 100B revenue scale enables bidding on sovereign and Tier-1 banking contracts that smaller Pakistani firms cannot touch); (2) Partner Ecosystem (Temenos, Microsoft, IBM, AWS); and (3) Multi-shore Delivery Arbitrage.")

    add_h1("13. Management and Capital Allocation")
    add_p("Management reinvests ~73% of earnings at ~22% ROE into global expansion and M&A while paying steady annual cash dividends (PKR 2.00/share for CY2025 on PKR 2 FV). Share count expanded via the 2025 5-for-1 split and minor ESOP allocations without dilutive distress raises.")

    add_h1("14. Peer-Group Financial Benchmarking")
    add_styled_table(
        ["PSX Peer Metric (Dec 2026)", "SYS (Systems Ltd)", "NETSOL", "SYM (Symmetry)", "OCTOPUS"],
        [
            ["Market Cap (PKR B)", "~180.7 B", "~10.4 B", "~2.9 B", "~4.0 B"],
            ["Annual Revenue (PKR B)", "~99.5 B (TTM)", "~9.9 - 12.7 B", "~0.53 - 1.0 B", "~1.43 B"],
            ["Trailing P/E", "14.70x", "~7.2x", "~15.0x", "~46.0x"],
            ["Return on Equity (ROE)", "~22.0%", "~12.8% - 21.2%", "~10.0% - 16.2%", "~0.7% - 3.1%"]
        ]
    )
    for chart_name in ["chart3_peer_comparison.png", "chart4_cashflow_dividends.png"]:
        cp = os.path.join(base_dir, chart_name)
        if os.path.exists(cp):
            p_c = doc.add_paragraph(); p_c.alignment = WD_ALIGN_PARAGRAPH.CENTER; p_c.add_run().add_picture(cp, width=Inches(6.2))

    add_h1("15. Future Growth and Improvement Opportunities")
    add_p("1) Shift contract mix from staff augmentation toward higher-margin AI, data engineering, and Temenos SaaS upgrades. 2) Deepen Saudi Vision 2030 enterprise penetration. 3) Tighten receivable collection cycles to reduce short-term borrowings (~PKR 10.6B) and boost free cash flow conversion.")

    add_h1("16. Bear, Base and Bull Business Scenarios")
    add_styled_table(
        ["Scenario", "CY27E Norm. PAT", "Forward EPS", "Target Multiple", "12-Month Target", "Upside vs. PKR 118.00"],
        [
            ["Bull Case (Margin >30%)", "PKR 15.1 B", "PKR 9.85", "17.5x P/E", "PKR 172.00", "+45.8% + 1.7% Div"],
            ["Base Case (Steady 27% GM)", "PKR 14.8 B", "PKR 9.70", "15.0x P/E", "PKR 144.00", "+22.0% + 1.7% Div"],
            ["Bear Case (Margin Squeeze)", "PKR 13.0 B", "PKR 8.50", "11.5x P/E", "PKR 98.00", "-16.9% + 1.5% Div"]
        ]
    )

    add_h1("17. Valuation, Margin of Safety & 5-10 Year Buy/Hold Plan")
    add_p("Fair Value: PKR 144.00/share — derived using Cost of Equity (Ke) = 17.0% (10Y PIB ~12.5% + 4.5% ERP) and Terminal Growth (g) = 8.5%: 5-Year DCF (PKR 10.57B TTM FCF, 18% 5Y growth) = PKR 142.00; Forward P/E (15.0x on CY27E EPS PKR 9.70) = PKR 145.50; Growth-Adjusted PEG = PKR 144.00. At PKR 118.00, SYS trades at an 18.1% discount (PKR 26.00/share below Fair Value).")
    add_styled_table(
        ["Price Zone (PKR)", "Action", "Brief Rule for 5-10 Year Investors"],
        [
            ["Below PKR 108.00", "BEST BUY (Add Remaining 50%)", "25%+ discount near 52-week low (105.05). Deploy remaining 50% budget on market-wide dips."],
            ["PKR 108.00 - PKR 122.00", "STRONG BUY (Start Accumulating 50%)", "Current price (PKR 118.00, 18.1% discount) sits here. Accumulate your first 50% position now."],
            ["PKR 122.01 - PKR 136.00", "BUY UP TO PKR 136 (Max Entry)", "Maximum buy-up-to rate (~6%-15% discount). Small adds only; if already bought lower, hold."],
            ["Above PKR 136.00", "HOLD & COMPOUND (Pause New Buying)", "Stop adding new cash. Hold 5-10 years to compound at 22% ROE; sell only on Thesis Breakers."]
        ]
    )

    add_h1("18. Dividend and Shareholder Returns")
    add_p("Systems Limited paid PKR 2.00/share (100% on PKR 2 FV) for CY2025 (~1.7% cash yield at PKR 118.00). While the cash yield is modest compared to PSX banks, SYS retains ~73% of earnings to compound book value and earnings at >20% ROE, historically delivering strong multi-year total returns via bonus issues and capital gains.")

    add_h1("19. Pakistan-Specific Risks")
    add_p("1) Prolonged PKR stability/appreciation paired with local wage inflation squeezing export margins. 2) Super Tax and changes to IT export tax exemptions/final tax regimes. 3) Brain drain of senior Pakistani engineers migrating abroad. 4) Regional geopolitical disruption in Middle East client markets.")

    add_h1("20. Monitoring Dashboard and Investment Thesis Breakers")
    add_p("Buy/Add: Price <= PKR 136 (max entry) with quarterly export growth >= 15% YoY and gross margin >= 25%. Hold: Core BFSI/MEA revenue expanding and positive FCF. Sell / Thesis Breakers: USD export growth stalling <10% for two consecutive years, gross margin dropping permanently <20%, or severe governance/audit qualification.")

    add_h1("21. Weighted Investment Scorecard")
    add_styled_table(
        ["Scorecard Pillar", "Weight", "Score", "Evaluation Rationale"],
        [
            ["Business Quality & Export Moat", "15%", "14.0 / 15", "88%-90% FX revenue, BFSI/Temenos leadership, global delivery scale."],
            ["Balance Sheet & Cash Resilience", "15%", "13.0 / 15", "Strong cash (~10-22B) & PKR 10.57B TTM FCF; ~10.6B working-capital debt."],
            ["Historical Growth & ROE", "15%", "14.0 / 15", "Revenue 5x since CY21; 9M 2026 PAT +14.4%; ~22% ROE."],
            ["Growth Pipeline & Execution", "15%", "13.5 / 15", "MEA (TechVista), North America & NdcTech integrations scaling rapidly."],
            ["Management & Governance", "10%", "9.0 / 10", "Founder-led alignment (Aezaz Hussain & Asif Peer); 65% free float."],
            ["Client & Talent Feedback", "10%", "8.0 / 10", "4.5+ star Clutch client ratings vs. delivery work-life balance pressure."],
            ["Industry & Macro Positioning", "10%", "7.5 / 10", "Natural USD hedge, tempered by PKR stability & local wage inflation."],
            ["Valuation & Margin of Safety", "10%", "7.5 / 10", "14.70x P/E offers an 18.1% discount to PKR 144 Fair Value (low 1.7% yield)."],
            ["TOTAL WEIGHTED SCORE", "100%", "86.5 / 100", "HIGH-QUALITY GROWTH COMPOUNDER AT AN ATTRACTIVE VALUATION"]
        ]
    )

    add_h1("22. Final Long-Term Investment Conclusion")
    add_p("Systems Limited (PSX: SYS) is a High-quality business at an attractive valuation (86.5/100). At PKR 118.00 (18.1% discount to PKR 144.00 Fair Value), long-term growth investors can accumulate 50% now in the PKR 108-122 Strong Buy zone, keep 50% for dips below PKR 108, and hold 5-10 years for hard-currency IT export compounding.")

    add_h1("23. Sources and References")
    add_p("1. Pakistan Stock Exchange (PSX) Systems Limited Disclosures & 9M 2026 Results (dps.psx.com.pk) - Accessed Dec 12, 2026.\n2. Systems Limited Audited Annual Reports CY2021-CY2025 & Investor Presentations (systemsltd.com).\n3. PSX May 2025 5-for-1 Stock Split Notification & Shareholding Free-Float Disclosures.\n4. Clutch.co Client Reviews & Glassdoor/Indeed Employee Reviews (2025-2026).\n5. Peer Filings: NetSol Technologies, Symmetry Group & Octopus Digital (PSX).")

    add_h1("25. Final Conclusion: Answer the Investor's Questions")
    q_answers = [
        ("1. Is this a good business?", "Yes. Systems Limited generates ~22% ROE, PKR 10.57B in trailing free cash flow, and earns 85%-90% of its revenue in foreign currencies."),
        ("2. Is the business improving or deteriorating?", "Improving: 9M 2026 revenue surged +33.2% YoY to PKR 76.49B, PAT rose +14.4% to PKR 9.09B, and standalone gross margins recovered from 25.1% (CY24) to ~27%."),
        ("3. Does it have a durable moat?", "Yes. Enterprise scale (>PKR 100B run-rate), Temenos/Microsoft/IBM partnerships, and multi-shore cost arbitrage."),
        ("4. Are its products competitive?", "Highly competitive; Clutch client reviews average 4.5+ stars across MEA, North America, and Europe."),
        ("5. Are customers satisfied, and how reliable is the evidence?", "Yes—B2B enterprise clients on Clutch praise delivery quality and cost competitiveness, though formal internal NPS is not disclosed."),
        ("6. Why has it grown slowly or underperformed, if applicable?", "Revenue has grown rapidly; the stock's pullback from PKR 174.40 to PKR 118.00 reflects prior 2024 margin compression and flat PKR."),
        ("7. Can management realistically improve performance?", "Yes, by shifting toward higher-margin AI/cloud contracts and tightening working-capital receivable cycles."),
        ("8. Is the balance sheet strong enough to survive a serious downturn?", "Yes. SYS holds PKR 10B-22B in cash/equivalents against manageable ~PKR 10.6B short-term working-capital borrowings."),
        ("9. Is the current share price attractive relative to estimated intrinsic value?", "Yes. At PKR 118.00, SYS trades at an 18.1% discount to our PKR 144.00 Fair Value (14.70x P/E)."),
        ("10. What would be a reasonable long-term investment thesis?", "Accumulate Pakistan's premier USD-earning IT exporter at an 18% discount and compound wealth at ~22% ROE over 5-10 years."),
        ("11. What are the biggest reasons the thesis could fail?", "Prolonged PKR appreciation with high local wage inflation, global tech recession, or loss of export tax incentives."),
        ("12. At what valuation would the stock become attractive, fairly valued or expensive?", "Best Buy: <PKR 108; Strong Buy: PKR 108-122 (current PKR 118 sits here); Buy Up To: PKR 136; Hold & Compound: >PKR 136."),
        ("13. What evidence should an investor wait for before investing?", "No waiting required for a 50% starter tranche at PKR 118.00; monitor quarterly gross margins staying >= 26%."),
        ("14. What should be monitored over the next 12 months?", "USD export growth rate, standalone gross margin recovery toward 28%-30%, receivable days, and CY26 final dividend.")
    ]
    for q, a in q_answers:
        add_h2(q)
        add_p(a, space_after=4)

    add_h2("Final Classification")
    add_p("High-quality business at an attractive valuation (growth compounder; low immediate dividend yield).", bold=True, color=c_emerald)

    out_docx = os.path.join(base_dir, "SYS_261212.docx")
    doc.save(out_docx)
    print(f"Saved DOCX: {out_docx}")

if __name__ == "__main__":
    create_sys_report()
