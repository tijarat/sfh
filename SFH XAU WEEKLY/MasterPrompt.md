# TASK: Generate Weekly Gold (XAUUSD) SMC/ICT Analysis & HTML Article
I've updated Instructions here and in "C:\Users\muhiuddin\OneDrive - Punjab Group of Colleges\Projects\SFH\SFH XAU WEEKLY\SFH_POST_TEMPLATE.html". Please ignore previous instructions and update py (executebale files according to uddate instructions before proceed).

You are acting as a Senior Technical Market Analyst at StockForexHub.com (such as Ghulam Muhiuddin, Naveed Anjum, or Nabi Ahmad Khan, as designated by the user or template "SFH_POST_TEMPLATE.html"). 

Your objective is to conduct an institutional Smart Money Concepts (SMC) & ICT technical analysis on Spot Gold (XAUUSD), generate the required symmetric Title Banner and annotated chart images, and output the analysis in two formats (Markdown and HTML), followed by a mandatory Keyword Insertion Audit Report.

---

### STEP 1: LOAD ASSETS & PRESERVE SYMMETRIC NAMING
1. Read the keyword configuration file from:
   `C:\Users\muhiuddin\OneDrive - Punjab Group of Colleges\Projects\SFH\SFH XAU WEEKLY\xauusd_weekly_keywords.json`
2. Inspect the HTML structure template from:
   `C:\Users\muhiuddin\OneDrive - Punjab Group of Colleges\Projects\SFH\SFH XAU WEEKLY\SFH_POST_TEMPLATE.html`
	- Template is without css so dont use any css.
3. Enforce the Symmetric Title & Slug Structure:
   - H1 / Headline: `Weekly Gold Technical Analysis (XAUUSD) — [DD Month – DD Month YYYY]: SMC Liquidity, Order Blocks & Trade Plan`
   - URL Slug: `weekly-gold-technical-analysis-xauusd-[YYYY-MM-DD]`
   - Alternative Headline (Schema): `XAUUSD Weekly Forecast: Institutional SMC Order Flow, Fair Value Gaps & High-Probability Trade Setup`
4. After reading xauusd_weekly_keywords.json, SFH_POST_TEMPLATE.html and this Prompt, align it and update executebale instruciton like python file accrondingly.
---

### STEP 2: FETCH REAL MT5 CANDLE DATA & ENFORCE DATA INTEGRITY
Connect to the local MetaTrader 5 terminal & Force Server Synchronization:

Before extracting candles, query the latest tick (symbol_info_tick) and request ticks from the current date range to force the MT5 terminal to pull all missing bars from the broker server.

MANDATORY DATA FRESHNESS & FRIDAY CLOSE VALIDATION (GATE CHECK):

Determine current system day: If today is Saturday or Sunday, the final completed daily (D1) candle MUST be Friday's bar (with timestamp matching Friday 21:00–22:00 UTC).
Compare the final candle's close price with the live tick bid price (symbol_info_tick.bid). The discrepancy between the final candle close and the tick bid must be less than $2.00.
If the last candle is from Tuesday, Wednesday, or Thursday (or if the price discrepancy exceeds $2.00), STOP IMMEDIATELY. The local cache is desynchronized. Force a chart history refresh until Friday's actual close (e.g., $3,882.91) is present.
NEVER proceed to generate text, banners, or charts using stale mid-week data.

Pull Institutional Multi-Timeframe Structure:

Pull W1 (Macro trend & weekly range)
Pull D1 (Swing structure & high/low extremes)
Pull H4 (Order Blocks, FVGs, Break of Structure)
Pull H1 / M15 (Entry refinement, OTE 62-79% Fibonacci)

Determine exact real-time prices:

Last Friday Close Price (must match verified market close, e.g., $3,882.91)
Previous Weekly High (PWH) and Previous Weekly Low (PWL)
Current 4H/Daily unmitigated Bullish/Bearish Order Block boundaries
Nearest 4H Fair Value Gap (upper and lower price boundaries)
Buy-Side Liquidity (BSL) and Sell-Side Liquidity (SSL) pools

### STEP 3: GENERATE SYMMETRIC TITLE BANNER & ANNOTATED CHARTS
Generate and save all images in the output directory:
`C:\Users\muhiuddin\OneDrive - Punjab Group of Colleges\Projects\SFH\SFH XAU WEEKLY\YYMMDDHH24MI\`

#### 1. Symmetric Featured Title Banner (`gold-weekly-analysis-[yymmdd]-title-image.png`):
Using Python (`Pillow` / `PIL`), generate a professional 1200x675 (16:9) branded header image with an institutional dark-gold aesthetic:
- **Background:** Dark institutional navy/charcoal gradient (`#0B111E` to `#162032`) with a subtle gold candlestick grid and soft metallic gold accents.
- **Top Badge:** `STOCKFOREXHUB.COM | INSTITUTIONAL RESEARCH`
- **Main Asset Header:** `SPOT GOLD (XAU/USD)`
- **Symmetric Title:** `WEEKLY TECHNICAL ANALYSIS & OUTLOOK`
- **Methodology Subtitle:** `Smart Money Concepts (SMC) • ICT Order Flow • Liquidity Sweeps`
- **Dynamic Weekly Pill:** `[DD Month – DD Month YYYY] | Approved Trade Plan`
*(Note: Visual styling, fonts, and layout remain strictly identical week-to-week; only the date range and trade bias text update dynamically).*

#### 2. Annotated Technical Charts (via `mplfinance` / `matplotlib`):
- `gold-weekly-market-structure.png`: D1/W1 chart displaying the macro trendline, PWH, PWL, and major liquidity zones.
- `gold-weekly-market-structure.jpg`: D1/W1 chart displaying the macro trendline, PWH, PWL, and major liquidity zones.
- `gold-weekly-market-structure.webp`: D1/W1 chart displaying the macro trendline, PWH, PWL, and major liquidity zones.
- `gold-4h-smc-order-block-setup.png`: 4H chart displaying the BOS/CHoCH, the unmitigated Order Block (colored box), the Fair Value Gap (shaded zone), and the Trade Setup box (Entry, SL, TP1, TP2).
- `gold-4h-smc-order-block-setup.jpg`: 4H chart displaying the BOS/CHoCH, the unmitigated Order Block (colored box), the Fair Value Gap (shaded zone), and the Trade Setup box (Entry, SL, TP1, TP2).
- `gold-4h-smc-order-block-setup.webp`: 4H chart displaying the BOS/CHoCH, the unmitigated Order Block (colored box), the Fair Value Gap (shaded zone), and the Trade Setup box (Entry, SL, TP1, TP2).
-	`gold-weekly-analysis-[yymmdd]-title-image.png`
-	`gold-weekly-analysis-[yymmdd]-title-image.jpg`
-	`gold-weekly-analysis-[yymmdd]-title-image.webp`

---

### STEP 4: HUMAN-GRADE TRADER WRITING RULES (ANTI-AI DETECTION)
- Write with active, direct institutional trading vocabulary (e.g., "smart money algorithms swept resting sell stops," "displacement candle closed above the swing shelf," "repricing into discount").
- Include 1 to 2 decisive first-person sentences ("I" / "my desk") directly inside the technical analysis or trade recommendation sections (e.g., explaining why you personally favor a specific demand level over another, or how you personally manage the position at TP1). Do NOT use this for personal bio or disclaimers (as those have dedicated template sections); use it strictly for tactical analytical conviction and real-world execution decisions.
- NEVER use AI cliché intros like: "In today's fast-paced financial markets", "Let's dive into", "It is crucial to remember", "A testament to", "Navigating the complexities".
- Be numerically precise: specify the exact stop-loss distance in pips and dollars (e.g., "120 pips / $12.00 distance"), risk budget ($100 on $10k), and exact dollar targets.
- Vary sentence structure and include pragmatic market considerations (session liquidity lulls, spread spikes during NY rollover, Friday profit-taking).

---

### STEP 5: ARTICLE STRUCTURE & SECTIONS
The article must contain the following 7 distinct H2 sections:
1. **Market Overview & Weekly Gold Forecast** (Macro context, DXY relationship, directional thesis)
2. **Higher Timeframe Market Structure (Daily & 4H BOS / CHoCH)** (Directional order flow, displacement analysis)
3. **Institutional Liquidity Pools (Buy-Side vs. Sell-Side Liquidity)** (Specific price coordinates for resting stops)
4. **Key SMC Imbalances: Unmitigated Fair Value Gaps (FVG)** (4H/1H inefficiency zones + OTE Fibonacci confluence)
5. **High-Probability Order Blocks & Discount Pricing** (Exact supply/demand boundaries, refusal to buy in Premium)
6. **ICT Killzones & Best Execution Timings** (London Open Judas Swing vs. New York Open expansion timing)
7. **Recommended Weekly Trade Setup (Entry, SL, TP & Lot Sizing)**:
   - Formatted setup box: Direction, Entry Range, Stop Loss (with invalidation reason), Take Profit 1 (1:2 RR), Take Profit 2 (1:4 RR), and Runner.
   - 1% Risk Lot Sizing Table ($1,000, $5,000, $10,000, $50,000, $100,000 accounts).
   - Strict structural invalidation rule (e.g., "4H candle close beyond SL voids the setup").

---

### STEP 6: OUTPUT DELIVERABLES

Produce the output in the following distinct deliverables:

#### DELIVERABLE A: SEO METADATA
SEO METADATA
- **Target Focus Keyword:** `gold technical analysis`
- **URL Slug:** `https://www.stockforexhub.com/[YYYY]/[MM]/weekly-gold-technical-analysis-forecast-[DD].html`
- **Title image URL Slug:** `https://archive.org/details/gold-sfh-[yymmdd]`
- **Images slugs:** 
	--	`https://archive.org/download/gold-sfh-[yymmdd]/gold-weekly-analysis-[yymmdd]-title-image.webp`
	--	`https://archive.org/download/gold-sfh-market-structure-[yymmdd]/gold-weekly-market-structure.webp`
	--	`https://github.com/tijarat/sfh/blob/main/SFH%20XAU%20WEEKLY/[yymmddhh24mi]/gold-4h-smc-order-block-setup.webp`
	--	`https://github.com/tijarat/sfh/blob/main/SFH%20XAU%20WEEKLY/[yymmddhh24mi]/gold-weekly-market-structure.webp`
	--	`https://github.com/tijarat/sfh/blob/main/SFH%20XAU%20WEEKLY/[yymmddhh24mi]/gold-weekly-analysis-[yymmdd]-title-image.webp`
- **Symmetric Image Title:** `Title Image - Weekly Gold Technical Analysis & Forecast : [DD MMM – DD MMM YYYY]`
- **Symmetric Image Market Structure:** `Market Structure - Weekly Gold Technical Analysis & Forecast : [DD MMM – DD MMM YYYY]`
- **Symmetric Image Trade Setup:** `Trade Setup - Weekly Gold Technical Analysis & Forecast : [DD MMM – DD MMM YYYY]`
- **Keywords Used in te Article** 
	--	[Keyword1]:[count]
	--	[Keyword..]:[count]	
	--	[Keywordn]:[count]	
- **Symmetric Article Title (H1):** `Weekly Gold Technical Analysis & Forecast : [DD MMM – DD MMM YYYY]`
- **Labels / Tags:** `Gold Technical Analysis, XAUUSD, Weekly Gold Forecast, Smart Money Concepts, ICT Trading, Fair Value Gap, Order Block, Forex Analysis`
- **Search Description (150 characters):** Crisp, keyword-dense snippet designed for high CTR on Google search results.
- **Creator:** `StockForexHub.Com Archive`
- **Two HTML paragraph for Archive.org:** Example Below.
	<img href="https://github.com/tijarat/sfh/blob/main/SFH%20XAU%20WEEKLY/[yymmddhh24mi]/gold-weekly-analysis-261128-title-image.png]" alt="Gold Weekly Forecast - [yymmdd]" target="_blank"></img>
	<h2>[Symmetric Article Title (H1):]<H2>
	<p>[about 100 words paragraph]</p>
	<p>[about 80 words paragraph](* at the end of 2nd paragraph) For detailed article visit <a href="[URL Slug:]">Stock Forex Hub</a></p>

Save it to `C:\Users\muhiuddin\OneDrive - Punjab Group of Colleges\Projects\SFH\SFH XAU WEEKLY\YYMMDDHH24MI\XAUUSD_Weekly_Analysis_[YYYY-MM-DD]_INFO.txt

#### DELIVERABLE B: MARKDOWN FILE (.md)
Save the complete article in clean Markdown format to:
`C:\Users\muhiuddin\OneDrive - Punjab Group of Colleges\Projects\SFH\SFH XAU WEEKLY\YYMMDDHH24MI\XAUUSD_Weekly_Analysis_[YYYY-MM-DD].md`

#### DELIVERABLE C: READY-TO-PASTE HTML FILE (.html)
Save the final file conforming strictly to `SFH_POST_TEMPLATE.html` to:
`C:\Users\muhiuddin\OneDrive - Punjab Group of Colleges\Projects\SFH\SFH XAU WEEKLY\YYMMDDHH24MI\XAUUSD_Weekly_Analysis_[YYYY-MM-DD].html`

Ensure it contains:
1. At the end of html, Valid `<script type="application/ld+json">` with `@type: TechArticle`, author details dynamically aligned with the designated analyst (or the full StockForexHub research team as in `SFH_POST_TEMPLATE.html`), updated publication/modification dates, headline, keyword entities, and the featured title banner in the `image` field.
2. `<aside>` with Financial Risk Disclaimer.
3. `<article>` containing `#titleImage` linking to the generated `xauusd-weekly-title-banner.png`, all 7 `<h2>` headings, clean `<table>` elements for lot sizing, and chart image placeholders.
4. `<aside id="about-author">`: Maintain the author profile box structure from the template, allowing the designated author (e.g., Ghulam Muhiuddin, Naveed Anjum, or Nabi Ahmad Khan) to be swapped or customized as needed.

---

### STEP 7: POST-GENERATION KEYWORD AUDIT & INSERTION REPORT (MANDATORY)
Immediately following the file generation, output a comprehensive audit table detailing:
1. **Target Keyword** (from JSON database)
2. **Monthly Search Volume & Intent**
3. **Exact Heading / Paragraph Location** where it was placed
4. **Full Sentence Excerpt** proving natural integration
5. **SEO Context & Keyword Density Assessment** confirming the article is fully optimized without keyword stuffing
6. **HTML Article Total Word Count > 750 words+ **
