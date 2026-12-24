# Personal Finance Dashboard and Market Briefing

## Separate live prices from imported holdings

- Split every figure into what is live, what is imported and what is estimated, and label it that way in the dashboard and in chat. Quantity and average cost change only on a trade, a recurring investment or a corporate action, while the market price moves on its own, so an imported holding valued at a current quote is not a live account connection.

- State the refresh cadence and the timestamp of the last quote beside any price called live. A mutual fund net asset value is published once a day after close, so present it with its value date and never as intraday live.

- Verify a connection route before promising it, including whether it is free, what credentials it needs and whether those credentials can be stored safely. When a broker or fund platform has no usable one-time connection, offer statement import plus scheduled price and net asset value refresh, and a local script on the user's own computer only when true tick streaming is worth that setup.

- Never ask the user to send account passwords, trading PINs, one-time codes or tax identifiers for a dashboard. Ask for holdings exports, consolidated account statements, tradebooks and bank statements instead, and keep account numbers out of stored notes.

## Reconcile imports against the source

- Reconcile each import to the source document before reporting success. Match holding count, quantity, invested amount and current value to the statement or screenshot total, allowing only rounding differences, and show that match when the user asks whether the details were entered correctly.

- Dedupe holdings that appear in two sources, such as a fund shown in both a broker account and a consolidated statement, using the security identifier where one exists. Count each holding once and say which source was treated as the record.

- Let the statement correct the user's recollection, and flag the correction plainly. A fund name, plan type or purchase route remembered in chat is a lead to check, not a fact to enter.

- Never infer a purchase route or date from a round price or from a holding missing in a tradebook. Ask the user or verify it from a corporate action, allotment or transaction record, since a holding bought today and an initial public offering allotment can look identical in a summary.

- Show a clear missing-data state where a calculation needs an input that has not arrived, such as buy dates for return and tax figures. A labelled gap is better than a precise-looking number built on a guessed date, and a partial benchmark comparison must say which cashflows it covers.

- Classify cashflow with the user before judging it. Card spending and incoming transfers can mix personal and business money, and variable business income is not salary, so ask what each large recurring flow is before calling it leakage or counting it as income.

## Build a dashboard the user opens daily

- Keep the home view to the few numbers that decide the day, such as net worth, the day change, where the money sits and one verdict line naming anything that needs action. Put detail behind taps and tabs, write short direct labels in the language the user locks for the app, and avoid long explanations and two-sided commentary inside the dashboard.

- Preserve data, layout and locked design when the user asks for a narrow change such as app language or one new feature. Say what stayed untouched when delivering the update.

- Prefer decision-changing analytics over more price watching. Useful layers include money-weighted return against a benchmark on the same cashflow dates, fee drag of a regular plan against its direct plan in currency per year with switch tax, tax holding periods and exemption use, card due dates, and net worth split into savings added against market movement.

- Verify the exact access route on the device the user is holding before giving menu steps for sharing or opening the dashboard elsewhere. App menus differ by platform and an option that exists on the web may not exist in the phone app, so check the current interface or the user's screenshot instead of sending them hunting through guessed menus.

- Explain a public share link before creating one. Anyone holding the link can see the portfolio, and a shared copy can drift from the private dashboard, so offer the private signed-in route first and proceed only on the user's clear choice.

## Review holdings with evidence

- Give each holding a plain flag with its reason, source and date, such as hold, watch or review, driven by concentration, allocation drift, plan cost, drawdown and verified news. Check a reported corporate action, buyback or record date against the official filing before treating it as a deadline.

- Put the cost of a change beside its benefit, including tax, exit load and charges, before recommending a switch or redirect. A recurring investment that keeps adding to an already overweight asset class is a finding worth surfacing early.

- Leave the final buy, sell or switch decision with the user and never promise a return or a rally. Record each dated flag so a later review can check whether it was right.

## Give the daily briefing a committed verdict

- Lead the market briefing with the news that matters and why it matters, then the market setup, with source links and the time each figure was checked. Keep a holding-specific item separate from general market news.

- Commit to a market direction call for the day with a probability and the condition that would flip it, instead of presenting both sides without a view. Rank same-day rally candidates by catalyst strength, and give each a ticker, catalyst, confidence, the confirmation to watch and the level or event that invalidates it.

- Name a short avoid or weak list with the reason, and say plainly when there is no high-conviction candidate rather than filling the list. Recheck prices and results that landed after the briefing was prepared before sending it, since a close or a listing figure can reverse the morning read.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [AMFI](https://www.amfiindia.com/) for official mutual fund net asset values. Carry the exact scheme name and plan into the check and verify the value date, not just the number.

- [NSE India](https://www.nseindia.com/) for listed prices and corporate action filings. Carry the exact ticker into `browser.browse` and verify the quote time and the filing date before reporting either.

## Alternatives for better results

- Use [Financial Planning](/opt/muse/skills/financial-planning/SKILL.md) alongside this skill for budgeting, debt and affordability decisions that sit outside the portfolio.

- Reconcile the dashboard against a fresh consolidated statement on a monthly rhythm, and after any large trade, so quantities never drift silently from the account.
