# Source and Data Log — fresh 24 October cycle

## Run identity

- **Model:** GPT-6 (Codex). The runtime exposes GPT-6 through Codex but does not expose a more specific model version or reasoning tier/effort; neither is inferred or fabricated. The report directory explicitly records both as unavailable.

## COT data and retrieval

- **CFTC Legacy Futures Only:** https://www.cftc.gov/dea/futures/deacmelf.htm
- **CFTC TFF Futures Only:** https://www.cftc.gov/dea/futures/financial_lf.htm
- **CFTC release schedule:** https://www.cftc.gov/MarketReports/CommitmentsofTraders/ReleaseSchedule/index.htm
- **Official portal:** https://www.cftc.gov/MarketReports/CommitmentsofTraders/index.htm
- The official CFTC CME futures Legacy page displays report date 20 October 2026 and, for each contract, current Non-Commercial long/short counts and changes from 13 October. Its TFF Futures Only page displays the same as-of date, contract names/codes, group counts and weekly changes. Seven CFTC market IDs used: EUR 099741, GBP 096742, JPY 097741, CHF 092741, CAD 090741, AUD 232741, NZD 112741. These are retained with the market names in `source_inputs.json`.
- Both CFTC pages were opened in a single web source-access call with the UTC+05:00 clock lookup at **Saturday 24 October 2026, 12:12:42 PKT / 07:12:42 UTC**. At final validation, the official CFTC portal, Legacy Futures Only page, TFF Futures Only page, and release schedule were reopened together; the UTC+05:00 lookup returned **Saturday 24 October 2026, 12:39:48 PKT / 07:39:48 UTC**. The same current October 20 snapshot was confirmed. The PDF, article, and CSV use the final verified CFTC access timestamp, not PDF build time. A direct PowerShell HTTPS attempt at 07:10:07.764 UTC failed DNS resolution; browser access to official CFTC pages succeeded.
- The CFTC release calendar states weekly reports are generally released Friday at 3:30 p.m. Eastern Time and reflect the previous Tuesday; October 23, 2026 is on the official 2026 schedule. The current report page is dated October 20, establishing the current snapshot for this cycle. PDF cover publication date is Saturday 24 October (release date + one calendar day); the independent article date is Friday 23 October.
- The previous Legacy long/short inputs are reconstructed as current counts minus the source-reported weekly count changes, using the source's immediately previous date, 13 October 2026. Calculations use the same Futures Only Legacy Non-Commercial classification for all seven currencies.

## Contract and data scope

The primary model uses CFTC's seven CME currency contract market names and CFTC market codes above; no DXY position is substituted. Legacy Non-Commercial is primary. TFF Leveraged Funds is supplementary; Dealer Intermediary and Asset Manager/Institutional weekly changes are descriptive only. TFF values are never mixed into Legacy NPI calculations.

## Price data attempts and limitations

1. **Kraken (first required public-source test):** `https://api.kraken.com/0/public/AssetPairs?pair=NZDJPY` and `https://api.kraken.com/0/public/OHLC?interval=1440&pair=NZDJPY` could not be opened from this session. A shell HTTPS request failed name resolution. No Kraken pair listing or OHLC candles are claimed.
2. **Yahoo Finance:** `https://finance.yahoo.com/quote/NZDJPY=X/history/` could not be opened. Search-visible history extended only from 23 October 2025 through 23 October 2026, short of the requested approximately two years. No Yahoo OHLC series is used.
3. **Dukascopy historical data:** the provider's history documentation lists NZDJPY daily and H4 coverage, and a request for the 1 September 2026 daily candle was attempted against its datafeed endpoint. The local HTTPS request failed DNS resolution (`getaddrinfo failed`); the web retrieval tool also reported that the binary endpoint was inaccessible. No Dukascopy candle values are claimed.
4. **Alternative display provider (Twelve Data):** https://twelvedata.com/markets/689135/forex/nzd-jpy/historical-data was opened in a web request paired with a UTC+05:00 time lookup at **12:19:37 PKT / 07:19:37 UTC**. It displayed an indicative quote of 89.41214 JPY/NZD, last updated 24 October at 14:11 AEDT (03:11 UTC; 08:11 PKT), and recent date-only daily rows. The page did not provide an approximately two-year OHLC history, a verified completed H4 series, or the user's broker quote/spread. The quote is presented as indicative context only. Because the historical and intraday inputs required for structural technical analysis were not available, Chart 4 uses the exact unavailable fallback, no trade levels are assigned, and the report remains non-executable.

The required chart fallback is “Technical chart unavailable — verified OHLC data not obtained.” No daily candles, six-day trend line, support/resistance, entry, stop, TP1/TP2, risk/reward, or exact lot size is fabricated.

## Calendar sources for 26–30 October 2026

- RBNZ October Monetary Policy Review/OCR: https://www.rbnz.govt.nz/news-and-events/events/2026/october/monetary-policy-review-and-ocr-october-2026 — 28 October at 14:00 NZT. NZDT (UTC+13) converts this to 01:00 UTC / 06:00 PKT.
- BOJ release schedule: https://www.boj.or.jp/en/about/calendar/ — updated 23 October 2026; MPM 29–30 October; the October 30 policy statement and “Bank's View” time are undecided.
- Statistics Bureau of Japan CPI release schedule: https://www.stat.go.jp/english/data/cpi/1582.html — Tokyo-area preliminary October CPI on 30 October. Official release-time FAQ: https://www.stat.go.jp/english/data/cpi/1585.html — 08:30 Japan Standard Time, equal to 23:30 UTC on 29 October / 04:30 PKT on 30 October.
- The cited official schedule pages do not assign comparable impact ratings. The table does not invent them.

## Weekend schedule

- OANDA general hours page: https://www.oanda.com/us-en/trading/hours-of-operation/ — FX trading hours are described as Sunday to Friday according to New York time. This is a benchmark source only; the user has not supplied a broker, so user-specific or NZDJPY symbol hours remain unverified.
- For Friday 30 October 2026, New York observes EDT (UTC−4). The 17:00 EDT benchmark is 21:00 UTC / 02:00 PKT Saturday 31 October. The three-hour and one-hour offsets give 23:00 PKT Friday and 01:00 PKT Saturday. They are explicitly not executable until broker hours are confirmed.

## Approved calculations

NPI = 100 × (Legacy Non-Commercial Long − Short) / (Long + Short). Previous long/short counts are reconstructed from current positions minus the CFTC-reported weekly changes. Weekly Delta NPI = current NPI − previous NPI. C2 = clamp(Delta NPI / 20 × 100, −100, +100); C3 = 0.00; final score = 0.60 × current NPI + 0.25 × C2 + 0.15 × C3. Synthetic USD NPI is the negative equal-weighted mean of the seven foreign Legacy NPIs for each date. Pair separation is the absolute score difference; direction follows standard FX quotation.
