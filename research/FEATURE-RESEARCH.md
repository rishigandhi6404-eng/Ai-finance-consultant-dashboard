# Personal Finance + Investment Dashboard: Features That Improve Decisions

*Context: Indian retail investor — monthly salary + variable business income, direct stocks, equity mutual funds (some Regular via agent, some Direct), gold/silver funds, one credit card for personal + business, family transfers. Already has: live NSE prices (15-min, market hours), daily AMFI NAVs, holdings P&L/weight/RSI/moving averages, allocation vs target, rule+news consultant flags, rally scanner, income/expense cashflow from bank statements, savings rate, emergency-fund check, goal planning. Design locked: neat, clean, simplified, straightforward, English, no over-explaining.*

*Read: 23 Dec 2026, via web index (`index`, not live-logged-in product verification). Product features change; tax rules below are post-23-July-2024 regime as reported for FY2025-26/2026-27 — re-check before acting on a sale.*

## Summary

The dashboard is already strong on **prices, positions and past cashflow**. What the best products add — and what changes decisions for this profile — is not more prices or signals. It is five missing layers:

1. **Honest return:** XIRR (money-weighted) per holding/portfolio, shown next to a like-for-like benchmark (Nifty 500 / category TRI, or a blended TRI matching target allocation) over the *same cashflows/dates*. Without this, P&L % flatters or insults SIPs randomly.
2. **True exposure:** look-through overlap + concentration (direct stock + same stock inside 3 funds = one bet), sector/market-cap split.
3. **Cost in rupees:** Regular-vs-Direct expense drag per fund, in ₹/year and projected ₹, net of switching tax/exit load. For this user this is likely the single largest guaranteed "return" available.
4. **Tax lots:** unrealised STCG/LTCG by lot, ₹1.25 lakh equity LTCG exemption used/remaining, loss-harvest candidates, gold/silver holding-period clocks, advance-tax estimate. This turns March panic into a February checklist.
5. **Forward cash:** 90-day cashflow forecast that separates salary (stable), business (variable), family transfers, card statement/due dates and known lumps (insurance, tax, SIPs) — plus net-worth trend and insurance gap. This prevents forced selling and card-interest/CIBIL damage, which dwarf stock-picking gains at small portfolio size.

Everything else (Monte Carlo %, Sharpe, style box, health scores, more RSI/news) is secondary or noise. Ranked roadmap in §5.

---

## Findings

### 1. What best products do that this dashboard does not yet

**India**

- **INDmoney** — all-asset net worth in one view: MF, Indian/US stocks, EPF, NPS, PPF, FDs, bank, loans/cards, family aggregation; XIRR vs blended benchmark. Lesson: *one balance sheet*, not separate stock/MF/cash silos. Sources: https://www.themoneydecoded.com/blog/best-investment-tracking-apps ; https://dalalledger.com/best-portfolio-tracker-india-filings (index, 2026-12-23)
- **Groww** — clean direct-MF/stock UX, external holdings track via account aggregator, daily refresh. Lesson: simplicity wins; analytics are deliberately thin — do not copy its return presentation. Source: https://dalalledger.com/best-portfolio-tracker-india-filings
- **Kuvera** — direct MF, CAS import of external folios, XIRR, capital-gains report, **automated tax-loss harvesting**, family accounts, goal mapping. Lesson: tax harvesting as a product feature, not a blog post. Sources: https://kuvera.in/blog/tax-harvesting-in-mutual-funds-how-it-works-and-why-it-matters/ ; https://v2.webnotes.in/kuvera
- **ET Money** — Portfolio Health Check (100+ parameters: returns/risk/diversification/behaviour), Portfolio Breakdown (asset/sector/company/credit/duration look-through), Portfolio Fix (replace underperformers), external MF XIRR, capital-gains statements, goal plans. Lesson: look-through breakdown; warning: opaque composite scores and "replace this fund" nudges encourage churn. Source: https://play.google.com/store/apps/details?id=com.smartspends&hl=en_ZA
- **Zerodha Console/Kite Analytics** — lot-level history adjusted for splits/bonuses, tax P&L / capital-gains report, portfolio XIRR (equity / MF / combined), dividend & interest chart, contributors to return, red-flag/deep-dive, events timeline, family accounts. Lesson: contributors + dividends + tax report from actual trades. Source: https://support.zerodha.com/category/console/portfolio/console-holdings/articles/console-analytics
- **Tickertape** — sector + market-cap allocation, MF overlap coefficient, XIRR, diversification score (Pro), scorecards. Lesson: allocation by *what you own*, not fund labels. Sources: https://v2.webnotes.in/tickertape ; https://dalalledger.com/best-portfolio-tracker-india-filings
- **Smallcase** — basket target weights + periodic rebalance prompts. Lesson: rebalance as a dated, amount-specific action ("sell ₹X, buy ₹Y"), not a drift %. (Basket/theme churn itself: skip.)

**Global**

- **Empower (Personal Capital)** — free net worth + allocation + **fee analyzer** (what funds cost you/year) + retirement planner with Monte Carlo. Fee analyzer is repeatedly called its standout. Lesson: fees in ₹, not %. Sources: https://droidcrunch.com/portfolio-management-software/ ; https://beancount.io/compare/empower-alternatives
- **Monarch Money** — budgeting + net worth + investments together, flex budget (fixed / flexible / non-monthly, watch one number), recurring bills, cashflow forecast, Month/Week in Review, household sharing. Lesson: flex budget + forecast + weekly recap fits salary+business+family. Sources: https://www.fool.com/money/personal-finance/monarch-money-review ; https://apprift.io/money/monarch-money-review/
- **Muse Money** — (same family as Monarch) categorisation rules, recurring detection, spending trends. Lesson: rules/tags for personal vs business on one card; no need for 40 categories.
- **Morningstar Portfolio X-Ray** — look-through asset/sector/region/style, weighted expense ratio, Stock Intersection (top 50 stocks across all funds + direct), risk stats vs benchmark. Lesson: Stock Intersection is the exact overlap view this user needs. Sources: https://www.wallstreetsurvivor.com/morningstar-xray/ ; https://developer-beta.morningstar.com/portfolio-xray-api
- **Sharesight** — true time- and money-weighted returns, dividends + corporate actions automatic, capital-gains/tax reports across brokers/markets. Lesson: dividend/corporate-action ledger done properly. Source: https://www.wplegible.com/blog/best-investment-tracking-software/
- **Kubera** — one balance sheet incl. property, private assets, crypto, liabilities; IRR; no advice upsell. Lesson: net worth incl. liabilities (card dues) and illiquid assets, trend over time. Source: https://beancount.io/compare/empower-alternatives

**Gap vs current dashboard:** no XIRR/benchmark, no look-through, no fee-in-rupees, no tax lots, no forward cash/card calendar, no net-worth trend, no insurance gap, no dividend/corporate-action ledger. It has *more* short-term signal (RSI, rally scanner, news flags) than any of the above — which, per §4, is the least valuable layer.

### 2. Analytics that actually change decisions

**XIRR vs absolute return — changes hold/exit/add decisions.** Absolute return treats a 3-year SIP as if all money went in day one. Worked example: ₹10k/month × 36 = ₹3.6L → ₹4.2L is +16.7% absolute, 5.3% naive CAGR, **10.3% XIRR** — an 11-point spread on identical data. Show XIRR only when ≥1 year of cashflows (annualising months is nonsense; Zerodha hides it then), absolute below that. Sources: https://finvestr.com/blog/xirr-vs-cagr-vs-absolute-returns ; https://www.portfolio360.co.in/blog/xirr-vs-cagr-vs-absolute-return/

**Benchmark (TRI) — changes "is my fund/stock-picking working?"** Price indices exclude dividends, flattering funds by ~0.8–1.4 pp/year. SEBI has required TRI benchmarking for MF since 1 Feb 2018 (circular 4 Jan 2018); Nifty 50 5-yr CAGR to Oct 2026: 5.46% price vs 6.70% TRI. Correct comparison: *same cashflows into benchmark* (benchmark XIRR), not fund XIRR vs index CAGR. Use Nifty 500 TRI for equity sleeve, category TRI per fund, gold/silver price for metals, blended TRI for whole portfolio. Sources: https://www.pmssahihai.com/insights/tri-benchmark-rules-pms-mutual-funds ; https://www.someshrenganathan.com/2026/11/Fund-Benchmarks.html

**Fund overlap / look-through concentration — changes "buy another fund?" and position sizing.** Overlap = Σ min(weight A, weight B) over common ISINs (SEBI method). Same-house equity overlap averages ~19%, hybrids ~28%, some pairs >50–78%. With direct stocks too, effective single-stock weight can be 2–3× the visible weight. Decision rule: flag any look-through stock >8–10% of equity, sector >30%, fund pair overlap >40% ("two expense ratios, one portfolio"). Sources: http://useflock.in/blog/how-to-check-mutual-fund-portfolio-overlap ; https://vrcapittal.com/blogs/mutual-fund-portfolio-overlap

**Regular vs Direct drag — changes switch/stay, guaranteed.** Same portfolio, only cost differs. Typical equity gap ~0.8–1.0 pp/year (large-cap ~0.7–0.8, mid-cap ~1.0–1.3, index ~0.2–0.35). SEBI illustration: ₹20k/month, 15 yr, 12% gross: ₹94.4L direct (0.7% TER) vs ₹86L regular (1.7%) — ₹8.4L for identical holdings. AMFI TER ranges reported: Regular 0.36–4.3%, Direct 0–2.7%. Dashboard must show: ₹/year drag on current holding, and switch maths net of STCG/LTCG + exit load + exemption use. Often answer is "switch in tranches across FYs using ₹1.25L exemption", not "switch all now". Sources: http://economictimes.indiatimes.com/mf/mf-news/explained-why-sebi-is-making-direct-mutual-fund-plans-default-option-starting-november-1/articleshow/135516468.cms?from=mdr ; https://upstox.com/learning-center/mutual-funds/direct-vs-regular-mutual-funds-difference-which-is-better/article-834/

**Tax estimation + harvesting — changes sell timing/amount, worth up to ₹15,625/year free.** Current rules (post 23 Jul 2024):
| Asset | Long-term after | STCG | LTCG |
|---|---|---|---|
| Listed equity + equity MF (≥65% equity) | 12 months | 20% | 12.5% above ₹1.25L/year (shared across all equity, not per fund) |
| Gold/silver ETF (listed) | 12 months | slab | 12.5%, no exemption, no indexation |
| Gold/silver FoF (unlisted, e.g. gold savings fund) | 24 months | slab | 12.5%, no exemption |
| Debt/specified MF bought ≥1 Apr 2023 | — | slab always | — |
Plus 4% cess (+ surcharge cap). STCL offsets STCG+LTCG; LTCL only LTCG; carry forward 8 years if ITR on time; losses set off *before* ₹1.25L exemption. Gain-harvesting: realise LTCG up to unused exemption, rebuy immediately (India has no wash-sale rule for this; watch exit load/STT), cost base steps up. Value: 12.5% × ₹1.25L = ₹15,625/year if fully used. Sources: https://www.hdfc.bank.in/blogs/mutual-funds/how-your-mutual-fund-investments-will-be-taxed-in-fy-2025-26 ; https://kuvera.in/blog/tax-harvesting-in-mutual-funds-how-it-works-and-why-it-matters/ ; https://knowledge-base.tas.org.in/passive-fund-taxation/
*Note source disagreement on gold FoF vs ETF dates during transition (FY2024-25 vs from 1 Apr 2025) — dashboard should label metal funds by listed/unlisted and show "long-term on [date]" per lot, with a verify note.*

**Rebalancing bands — changes trade/no-trade, prevents tinkering.** Vanguard: no optimal frequency; annual/semiannual check, 5 pp threshold balances risk/cost; annual preferred when tax matters. Use 5/25 rule: 5 pp for sleeves ≥20% target, 25% relative for small sleeves (10% gold → band 7.5–12.5%; flat 5 pp would never trigger). Prefer rebalancing with new SIP/business surplus before selling (tax-free). Show exact ₹ to target. Sources: https://static.squarespace.com/static/53068354e4b083d9ce6ab0da/53d2f42ae4b05818c5593360/53d2f42be4b05818c5593de5/1326929360787/01_2012_Rebalancing_Vanguard.pdf ; https://summitward.com/learn/how-often-to-rebalance

**Concentration / volatility / drawdown — changes sizing, not timing.** Useful as one line: max drawdown of portfolio (reconstructed), worst holding contribution, top-5 look-through weight. Sharpe/beta/alpha for a small portfolio: skip — unstable, no action attached.

**SIP step-up + goal probability — changes SIP amount.** Step-up tied to salary hike/business surplus rule (e.g. +10%/year or 50% of surplus) beats a static SIP. Monte Carlo: show as range (10th/50th/90th percentile corpus + "on track / short by ₹X/month"), never a precise %. Success-rate is assumption-sensitive (1 pp return ≈ 14 pp success); 85–90% is a sane target, 100% means over-saving. Sources: https://fireretirementplanning.com/en-CA/guides/how-monte-carlo-simulation-works/ ; https://www.moneywhatif.com/financial-terms/monte-carlo-simulation

**Cashflow forecast with variable income — changes spending/SIP pause decisions.** Method: baseline = salary + conservative business (average of lowest 3 of last 12 months), surplus allocated by fixed waterfall (tax reserve → card → emergency → SIP top-up → family). 90-day rolling forecast: opening cash, expected receipts (date + confidence), SIPs, card due, insurance, advance tax, family transfers. Monarch-style flex budget: fixed / flexible-left / non-monthly. Sources: https://gowithfund.com/blog/budgeting-on-a-variable-income-a-freelancer-s-guide ; https://illusly.com/blog/freelance-cash-flow-management

**Credit card (mixed personal/business) — changes payment timing, protects CIBIL + cash.** Utilisation ~30% of CIBIL score (payment history ~35%); keep <30%, ideally <10%. Bureau sees **statement-date balance, not due-date** — paying in full by due date still reports high utilisation if statement balance was high. Fix: pay down before statement date. Dashboard: statement date, due date, utilisation now, personal vs business split (for reimbursement/tax), "pay ₹X by [statement date] to report <30%". Sources: https://www.cardbuzz.co/blogs/credit-utilisation-ratio-how-it-shapes-your-cibil-score-e9bc4409-aed9-5d9c-b7a5-7be26e931930 ; https://www.airtel.in/blog/free-credit-report/high-credit-utilization-lowering-credit-score/

**Emergency fund adequacy — refine, don't just check.** With variable business income: target 6–9 months essential spend (not 3), held split: instant-access + liquid fund; show months covered *excluding* equity/gold, and refill rule after use.

**Insurance gap — changes one purchase that dwarfs portfolio tweaks.** Term: 10–15× income, 15–20× with young children/loans; needs method = family expenses + loans + goals − assets − existing cover. Health: base + super top-up (medical inflation ~10–15%/yr cited); employer cover ends with job. Show gap in ₹, premium due dates in cashflow forecast. Sources: https://sampadasarathi.com/insights/sampoorn-suraksha-year-end-insurance-protection-check-india-2026 ; https://thesalaryinvestor.com/how-much-term-insurance-do-i-need-india/

**Net-worth trend — changes savings behaviour.** Monthly snapshot: assets (bank, MF, stocks, metals, EPF/PPF if any) − liabilities (card, loans). Decompose change: savings added vs market move. That decomposition is the self-knowledge: "net worth +₹80k: +₹65k you saved, +₹15k market."

**Dividend/interest + corporate actions — changes hold/sell around record dates, catches missed money.** Ledger: dividends received (taxable at slab, TDS), expected dividend ₹ (shares × DPS), buyback tender decision (price vs market, record date), bonus/split adjustment to cost lots. NSE publishes ex/record dates; T+1 settlement means buy by trading day before record date. Sources: https://strota.in/corporate-actions ; https://marketholidays.in/last-date-to-buy-for-dividend

### 3. Candidate features: decision / data / free India data / effort

Effort = small custom dashboard, assuming holdings + transactions + bank/card statements already ingested.

| Feature | Decision improved | Data needed | Free in India? | Effort |
|---|---|---|---|---|
| XIRR per holding/portfolio + benchmark XIRR (TRI) | Hold/exit/add; fund vs index | Transaction dates/amounts (have/need import); TRI series | TRI: NSE Indices factsheets/site, free; AMFI NAV history free | **Low–Med** |
| Regular→Direct drag ₹/yr + switch plan net of tax | Switch tranches | TER direct vs regular per scheme; lots | AMFI TER disclosure + AMC factsheet, free; CAS shows commission | **Low** |
| Tax lots: ST/LT, exemption used, harvest list, advance tax | Sell timing/amount; March actions | Lot dates/cost (FIFO), realised gains FY, slab | Own data; rules public | **Med** (rules careful) |
| Look-through overlap + top stocks/sectors/cap | Add fund? trim stock? | Monthly scheme portfolios (ISIN, weight) | Yes: AMC + AMFI monthly, within 10 days of month-end, spreadsheet; SEBI overlap disclosure same-house | **Med–High** (parsing many AMC formats) |
| Rebalance bands 5/25 + ₹ action via new money first | Trade/no-trade | Target, current weights (have) | Own data | **Low** |
| 90-day cashflow forecast + waterfall | SIP pause/top-up, spending | Recurring detection, salary/business split, known lumps | Own bank/card data | **Med** |
| Card: statement/due, utilisation, personal/business split | Pay-early amount/date | Card statement (limit, dates, txns tagged) | Own statement | **Low** |
| Net-worth trend + savings-vs-market split | Savings rate honesty | Monthly snapshots (start now) | Own data | **Low** |
| Insurance gap + premium calendar | Buy/top-up cover | Cover amounts, income, loans, dependants (manual once) | Manual | **Low** |
| Dividend/interest ledger + expected income | Reinvest, tax provision | Corporate actions, holdings | NSE/BSE corporate actions free (site; terms restrict scraping — check); bhavcopy free | **Med** |
| Corporate actions calendar (own holdings only) | Buyback tender, sell before/after record | NSE actions filtered to holdings | NSE free to view; automated use check terms | **Med** |
| Goal range (3 scenarios) + SIP step-up rule | SIP amount | Goal, horizon, assumed return/vol | Own data | **Low** (scenarios) / Med (Monte Carlo) |
| Drawdown + contributors | Sizing, panic control | Daily portfolio value history (reconstruct from NAV/prices) | AMFI NAVAll.txt free daily; NSE bhavcopy free | **Med** |
| Emergency months (essential-spend basis) | Buffer top-up | Essential spend, liquid balances | Own data | **Low** |

Free-data notes: AMFI NAVAll.txt is the canonical free daily NAV file, no auth; historical NAV via AMFI archive (90-day windows). MF portfolios monthly with lag — overlap is always ~1 month stale, label it. NSE/BSE bhavcopy = free EOD prices; undocumented website JSON endpoints may breach terms — prefer published files. Sources: https://skillmd.com/skills/sharma23yash-oss/market-data-sources-india ; https://v2.webnotes.in/amfi-nav-file-navall ; http://useflock.in/blog/how-to-check-mutual-fund-portfolio-overlap

### 4. Behavioural design

Evidence: losses hurt ~2× gains (prospect theory; meta-analysis coefficient ~1.96). Morningstar Mind the Gap: US fund investors earned ~1.1–1.2 pp/year less than their funds over 10 years — timing, not fund choice. Barber-Odean: most active traders 11.4% vs market 17.9%. Disposition effect: investors ~50% more likely to sell winners than losers; sold winners then outperformed kept losers. Myopic loss aversion (Benartzi-Thaler): frequent checking → more loss sightings → lower equity allocation / panic. Sources: https://pacewealthapp.com/blog/behavior-gap ; https://nivritee.com/research/behavioural-biases-that-cost-investors ; https://planmyretire.com/university/pitfalls/expert-insights/behavioral-research.html

Design for once-a-day, no over-explaining:

- **One verdict line, max 3 actions.** e.g. "On track. Nothing to do today." / "2 actions: pay card ₹38k by 5th (statement), harvest ₹92k LTCG before 31 Mar." Silence is a feature — most days should say nothing to do.
- **Demote intraday.** 15-min prices + RSI + rally scanner invite checking/trading — the behaviour gap's fuel. Keep on a separate "market" tab, never on home; home shows end-of-day, weekly change, vs benchmark, vs goal. No red/green flashing on home.
- **Show behaviour cost to self:** own XIRR vs benchmark XIRR vs fund return — gap labelled plainly. Contributors/losers with holding period + tax status counters disposition effect ("selling winner now: 20% STCG; long-term in 42 days").
- **Pre-commitment rules, not alerts:** rebalance band breached, allocation drift, card statement in 3 days, SIP failed, insurance premium due, tax harvest window (Feb–Mar), corporate action on holding. No price-move/news alerts.
- **Weekly summary (Monarch-style Month in Review, weekly):** net worth change split savings/market, cash in/out by salary/business/family, flexible spend left, one line vs goal. Monthly: XIRR vs TRI, overlap/concentration, fee drag. Quarterly: rebalance check. Annually: tax harvest, insurance, step-up.
- **Frame in rupees and months, not %:** "fees ₹18,400/year", "emergency 4.2 months", "goal short ₹6,500/month". Percentages hide stakes at small corpus.
- **Friction before sell:** show tax ₹, holding-period clock, and "what changed?" checklist. No one-tap trade from dashboard.

### 5. Prioritised roadmap

**Build now (top 5)**
1. **XIRR + benchmark XIRR (TRI)** — honest scoreboard; low-med effort.
2. **Regular-plan drag + switch plan** — guaranteed saving, specific to this user; low effort.
3. **Tax lots + ₹1.25L exemption tracker + harvest list** (incl. gold/silver clocks) — ₹15k/yr + avoids 20% STCG mistakes; med.
4. **Card statement-date manager + personal/business split** — CIBIL + interest + reimbursement; low.
5. **Net-worth trend with savings-vs-market split** — start snapshots now, value compounds; low.

**Build next (6–10)**
6. **Look-through overlap/concentration** (top stocks incl. direct, sector, cap) — med-high, monthly refresh.
7. **90-day cashflow forecast + surplus waterfall** (salary/business/family) — med.
8. **Rebalance bands 5/25 with ₹ action, new-money first** — low (do with #7).
9. **Insurance gap + premium calendar; emergency months on essential spend** — low.
10. **Dividend/corporate-action calendar for own holdings + goal range/step-up rule** — med/low.

**Skip / demote (impressive, doesn't change decisions)**
- Monte Carlo % to 1 decimal, Sharpe/alpha/beta, style box, opaque health score, fund "verdict"/replacement churn, more screeners/RSI/news alerts, intraday P&L on home, correlation matrix, ESG/ratings. Rally scanner: keep only if it feeds a written watchlist rule; otherwise it manufactures trades.

## Could not verify
- Live in-app features/pricing of INDmoney/Groww/Kuvera/ET Money/Tickertape/Smallcase/Monarch/Muse/Kubera (no logins; index sources only, some vendor/review pages).
- Exact gold/silver FoF transition dates for lots bought/sold in FY2024-25 — sources differ in phrasing; verify per lot with CA/AIS before sale.
- Whether NSE corporate-action/bhavcopy automated fetching is within current NSE terms for this use — check terms; published files are the safe route.
- User's actual TERs, lots, cover, card limit/dates — roadmap assumes typical values; first build step is importing those.

## Sources
All read 2026-12-23, `index`:
- India trackers: https://www.themoneydecoded.com/blog/best-investment-tracking-apps ; https://dalalledger.com/best-portfolio-tracker-india-filings ; https://support.zerodha.com/category/console/portfolio/console-holdings/articles/console-analytics ; https://v2.webnotes.in/tickertape ; https://play.google.com/store/apps/details?id=com.smartspends&hl=en_ZA ; https://kuvera.in/blog/tax-harvesting-in-mutual-funds-how-it-works-and-why-it-matters/
- Global: https://droidcrunch.com/portfolio-management-software/ ; https://beancount.io/compare/empower-alternatives ; https://www.fool.com/money/personal-finance/monarch-money-review ; https://apprift.io/money/monarch-money-review/ ; https://www.wallstreetsurvivor.com/morningstar-xray/ ; https://www.wplegible.com/blog/best-investment-tracking-software/
- Tax/fees: https://www.hdfc.bank.in/blogs/mutual-funds/how-your-mutual-fund-investments-will-be-taxed-in-fy-2025-26 ; https://knowledge-base.tas.org.in/passive-fund-taxation/ ; http://economictimes.indiatimes.com/mf/mf-news/explained-why-sebi-is-making-direct-mutual-fund-plans-default-option-starting-november-1/articleshow/135516468.cms?from=mdr ; https://upstox.com/learning-center/mutual-funds/direct-vs-regular-mutual-funds-difference-which-is-better/article-834/
- Returns/benchmark/overlap/data: https://finvestr.com/blog/xirr-vs-cagr-vs-absolute-returns ; https://www.pmssahihai.com/insights/tri-benchmark-rules-pms-mutual-funds ; http://useflock.in/blog/how-to-check-mutual-fund-portfolio-overlap ; https://vrcapittal.com/blogs/mutual-fund-portfolio-overlap ; https://skillmd.com/skills/sharma23yash-oss/market-data-sources-india ; https://v2.webnotes.in/amfi-nav-file-navall
- Rebalance/card/insurance/cashflow/Monte Carlo: https://summitward.com/learn/how-often-to-rebalance ; https://www.cardbuzz.co/blogs/credit-utilisation-ratio-how-it-shapes-your-cibil-score-e9bc4409-aed9-5d9c-b7a5-7be26e931930 ; https://sampadasarathi.com/insights/sampoorn-suraksha-year-end-insurance-protection-check-india-2026 ; https://gowithfund.com/blog/budgeting-on-a-variable-income-a-freelancer-s-guide ; https://fireretirementplanning.com/en-CA/guides/how-monte-carlo-simulation-works/
- Behaviour/corporate actions: https://pacewealthapp.com/blog/behavior-gap ; https://nivritee.com/research/behavioural-biases-that-cost-investors ; https://strota.in/corporate-actions
