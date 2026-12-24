# Personal AI Finance Consultant Dashboard — Free Build Blueprint V2
Date: 23 Dec 2026 | Status: Ready to build, route choice pending. No account connected, no trading access.

## What the user wants
One private dashboard + daily consultant agent covering:
- Angel One: delivery stocks, mutual funds, Gold ETFs
- Third-party agent MFs (e.g. HDFC Flexi Cap) tracked on MF Central
- Income, expenses, bank statements -> savings rate, allocation, where money goes
- Market hours (9:15 AM–3:30 PM IST) live monitoring, news + chart analysis,
  alerts when a holding gets bad/good news, and scanner for rallying stocks
- A-to-Z guidance to maximise returns and balance the portfolio

## Honest limits (checked 23 Dec 2026)
- No AI can guarantee maximum returns or know in advance that a stock will rally.
  System gives evidence-based review flags (Hold / Watch / Review trim / Review add)
  with source, confidence, risk and invalidation. Final buy/sell decision is Personal.
  Personalised regulated advice = SEBI-registered adviser, separate thing.
- MF Central: no free one-time live API for a personal dashboard (AMFI Jan 2026
  OTP/QR-PDF consent change). MF NAV updates once daily after close anyway.
- Angel One SmartAPI needs API key + client code + MPIN + TOTP secret together;
  Muse secure connector stores one secret, so it cannot be connected inside Muse.
  Credentials must never go in chat/files.
- "Analyse every stock, every research paper, all day" free: not literally possible.
  Free data = delayed/public sources. Practical version: full NSE universe screened
  by rules (price/volume/indicators) -> shortlist -> deep news/filing research only
  on holdings + shortlist. That is how real desks work too.

## Free architecture — build inside Muse (recommended, Rs 0)
Why inside Muse: the "consultant brain" (LLM research) is the AI assistant, already paid for.
A standalone app would need a paid LLM API + paid market-data API to do the same.

### 1. Data layer (backend)
| Data | Free source | Refresh |
|---|---|---|
| Holdings quantity/cost | One-time import: Angel One holdings export + MF Central Detailed CAS PDF; dedupe by ISIN+units | Re-import monthly / on trade or SIP change |
| Stock/ETF live price | Public quote sources via the AI assistant checks; optional local SmartAPI script on Personal PC for true live | Intraday checks in market hours |
| MF NAV | AMFI / MFapi.in (free, no key) | Daily after close |
| News/filings | NSE/BSE announcements, company results, RBI/SEBI, reputable news search | Pre-market, midday, post-close |
| Charts/indicators | Computed in code from price history (RSI, MACD, DMA 20/50/200, volume, support/resistance, drawdown) | Daily + intraday for holdings |
| Income/expenses | Bank statement CSV/PDF import (monthly) + manual entries in dashboard | Monthly import, weekly review |
| Gold | Gold ETF price like a stock; physical gold grams x daily gold rate if any | Daily |

### 2. Dashboard (frontend, Muse Space)
- Net worth: invested vs current, XIRR, day change vs Nifty/Sensex
- Allocation: equity / MF / gold / cash, per-stock & per-sector concentration
- Holdings table: qty, avg cost, LTP/NAV, P&L, weight, thesis status, last news flag
- Cashflow: income, expenses by category, savings rate, SIP total, emergency-fund months
- Alerts feed: news flags, price/volume breakouts, rebalancing bands, SIP/expense warnings
- Suggestion journal: every flag dated; checked after 1/3/6 months (scorecard)

### 3. Consultant engine (rules first, LLM second)
Rules engine (code, no guessing): allocation drift, concentration limits,
Direct vs Regular plan + expense ratio, MF overlap, drawdown from peak,
benchmark-relative performance, tax-lot age (STCG/LTCG flag only),
emergency cash, savings-rate trend.
the AI assistant research layer: for each holding/shortlisted stock — what changed,
is the original thesis still valid, valuation context, catalyst, risk,
what would prove the view wrong. No suggestion without source + date.

### 4. Daily rhythm (IST, market days)
- 8:30 AM: pre-market research (extends existing morning briefing)
- 9:15 AM–3:30 PM: intraday watch on holdings + watchlist; alert only on
  material move/news, not noise. (Continuous second-by-second streaming
  needs the optional local SmartAPI script; the AI assistant checks at intervals.)
- 4:00 PM: close report — portfolio vs benchmark, movers + why, NAV update
- Sunday: weekly review — allocation, cashflow, next-week watchlist, scorecard
- Monthly: CAS + bank statement reconcile

### 5. Scanner (new-stock ideas)
Universe screen (rules): liquidity, trend above 50/200 DMA, volume expansion,
RSI not overextended, earnings/news catalyst -> top 5-10 -> the AI assistant deep-checks
filings/news/valuation -> watchlist with entry logic, risk, invalidation.
Output is a research shortlist, never a guaranteed "buy this, it will rally".

## Optional Route B: local Angel One sync script
Small Python script on Personal own computer; credentials stay on his machine,
never shared with Muse. SmartAPI (free) pulls holdings + live quotes/websocket
9:15–3:30 and updates the dashboard data file. PC off = sync paused.
Static IP rule applies to API orders, not holdings/quotes. No auto-trading.

## Standalone software route (if ever wanted outside Muse)
Next.js/Streamlit frontend + Python FastAPI + SQLite/Supabase free tier +
GitHub Actions scheduler + same free data sources. Blocker: LLM research layer
and reliable live data become paid APIs, so it stops being truly free.
Not recommended for V1.

## Build phases
- Phase 1 (now, free): dashboard Space + holdings/CAS import + daily price/NAV
  + allocation/XIRR/cashflow + morning & close reports
- Phase 2: intraday alerts + scanner shortlist + suggestion journal/scorecard
- Phase 3 (optional): local SmartAPI sync for true live Angel One data
- Never: auto-trading, credential storage in chat/files, guaranteed-return claims

## Needed from the user to start Phase 1 (no password/PAN in chat)
1. Angel One holdings export (Excel/CSV) — stocks, MFs, Gold ETFs
2. MF Central Detailed CAS PDF (maximum period) — covers HDFC Flexi Cap etc.
3. One recent bank statement (CSV/PDF) for income/expense baseline
4. Monthly SIP total, goal + horizon, how much fall he can tolerate
