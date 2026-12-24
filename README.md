# AI Finance Consultant Dashboard

A personal AI finance and investment consultant dashboard for Indian investors — built to answer one question every day: **is my money working as well as it should, and what (if anything) should I change?**

## What it does

- **Live portfolio** — NSE stock/ETF prices refreshed in market hours (with the exact price timestamp shown), mutual fund NAVs updated daily from AMFI.
- **You vs Nifty vs AI** — a hero graph comparing your actual returns (XIRR on real transaction dates), the same money invested in Nifty 50 on the same dates, and a hypothetical line showing what would have happened if you had followed the AI's dated advice. The AI line only starts from the first real advice — no backfilled track record.
- **Action alerts** — home-screen cards flagging holdings to review trimming, adding, or watching, each with reason, risk, and source.
- **Ask AI chatbot** — ask questions about your own finances; answers are grounded in your actual holdings, SIPs, tax position, and spending.
- **Decision analytics** — Regular-vs-Direct plan fee drag in rupees with a tax-aware switch plan, ₹1.25 lakh LTCG exemption tracker, per-holding tax lots and loss-harvesting view, allocation vs target.
- **Money view** — income/expense analysis from bank statements, credit-card due manager, savings rate and emergency-fund tracking.
- **Privacy lock** — figures start locked behind a passcode; shared links show percentages only until unlocked.

## How it works

Holdings are imported once from broker exports, MF Central CAS, and bank statements (see `templates/` and `parsers/`), then prices and NAVs update automatically. Quantities only need re-importing after trades or SIP changes. Live data, imported data, and estimates are always labelled as such — nothing estimated is presented as live.

Design principles: a few decision numbers and one verdict line on the home screen, maximum three actions, most days "nothing to do". Research flags (Hold / Watch / Review) with reasoning — never guaranteed returns or direct buy/sell instructions. Final decisions stay with the investor.

## Repository contents

- `docs/BLUEPRINT.md` — full product blueprint: data sources, consultant engine, scanner, daily rhythm, privacy rules. (`docs/BLUEPRINT-V1.md` is the earlier draft.)
- `research/FEATURE-RESEARCH.md` — research behind the feature roadmap: which analytics actually change decisions, and which to skip.
- `skill/` — the AI consultant playbook: operating rules for live vs imported data, reconciliation, advice framing, and tax-aware recommendations.
- `templates/` — CSV import templates for holdings and cashflow.
- `parsers/` — Python parsers for broker tradebooks, mutual fund statements, MF Central CAS, and bank statement PDFs.

No personal financial data is included in this repository.

## Disclaimer

This is a personal research and tracking tool, not investment advice. Personalised investment advice in India requires a SEBI-registered adviser.
