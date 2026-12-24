# Personal AI Finance Consultant — Free V1 Blueprint

Date: 23 Dec 2026
Status: Proposal, the user's approval pending. Koi account connect nahi hua, koi order-place access nahi liya jayega.

## Sach pehle
- Koi AI "1000 saal ka experience" ya guaranteed maximum returns nahi de sakta.
- Strong system = sahi data + fixed rules/calculations + research + har suggestion ka evidence, risk aur invalidation.
- V1 sirf read-only research aur review flags dega. Buy/sell ka final decision Personal hoga. Personalised regulated advice ke liye SEBI-registered adviser alag cheez hai.

## Free architecture (Muse/Billu ke andar)
1. **Portfolio data**
   - Angel One stocks/ETF/SGB/gold ETF: SmartAPI holdings, positions, funds (API free; credentials sirf Secure Vault se, chat me kabhi nahi).
   - Mutual funds: CAS/statement import se units; daily NAV MFapi.in/AMFI se (free, no key).
   - Physical/digital gold, FD, PPF, NPS, bank cash: ek baar manual entry, phir statement/update par refresh. In sabke liye ek universal free live API nahi hai.
   - Dusra broker ho to: Upstox API free; Zerodha Personal API free for holdings (live/historical data paid Connect plan me).
2. **Daily refresh**
   - Subah existing 9am briefing ke saath: portfolio value, kal ka change vs Nifty/Sensex, top movers aur unki wajah.
   - Market close ke baad: NAV/closing prices update, next-day watchlist.
   - News sirf holdings + watchlist par: exchange filings, results, RBI/SEBI, company announcements; rumour alag label.
3. **Rules engine (LLM se pehle, numbers yahi karega)**
   - Allocation: equity / debt / gold / cash; ek stock/fund/sector me concentration.
   - XIRR, invested vs current, drawdown, benchmark comparison.
   - Direct vs Regular plan, expense ratio, MF overlap warning.
   - Rebalancing bands (target se kitna door), SIP continuity, emergency cash check.
   - Tax-lot age: short-term/long-term holding period flags (tax advice nahi, sirf data).
4. **AI consultant layer**
   - Har holding par: thesis abhi valid hai ya nahi, naya evidence, valuation context, risk.
   - Output categories: Hold / Watch / Review trim / Review add / No action — wajah, confidence, source link, aur "yeh view kab galat hoga" ke saath.
   - Koi bhi suggestion bina source aur bina data-date ke nahi.
5. **Scorecard**
   - Har suggestion journal me date ke saath save; 1/3/6 mahine baad check ki suggestion sahi thi ya galat. Isi se agent "seekhega" — andaz se nahi, apne record se.

## Personal actual structure (23 Dec 2026)
- Angel One: mutual funds + individual delivery stocks (main holdings).
- MF Central: kuch mutual fund investments jo third party se kiye gaye, wahan track hote hain.
- Data plan: Angel One SmartAPI se demat holdings (stocks + demat-mode MF units); MF Central se Detailed CAS import se SOA folio MF (third-party wale). Dono ko ISIN + units se dedupe karna zaroori hai taaki ek hi fund do baar na gina jaye. MF Central ka individual ke liye public free API nahi hai — CAS ek baar import, phir daily NAV se value update, aur mahine me ek baar ya naye SIP/transaction par CAS re-import (ya Gmail par aane wala monthly e-CAS, the user's permission se).

## V1 banane ke liye the user se chahiye (password bilkul nahi)
- MF Central se Detailed CAS statement (PDF) — since inception / maximum period.
- Angel One holdings export (Excel/CSV) ya SmartAPI connect ki permission (Secure Vault se).
- Gold kis form me hai: physical grams, digital gold, Gold ETF, SGB? (agar hai to)
- Goal aur time: paisa kab chahiye, monthly SIP kitna, kitna girna bardasht hai (risk).

## One-time connection — checked reality (23 Dec 2026)
- the user chahta hai: ek baar connection, phir Angel One (stocks + MF) aur MF Central (third-party agent se kiye MF) daily/live dashboard par track hon.
- Angel One SmartAPI login ke liye 4 cheezein chahiye: API key + client code + MPIN + TOTP secret. Muse ka secure connector ek hi secret store karta hai, isliye SmartAPI ko Muse ke andar directly connect karna declined hai (checked 23 Dec 2026). Credentials chat/file me rakhna mana hai — ye route nahi lenge.
- Static IP sirf API orders/GTT par check hota hai; login, holdings, quotes, historical data kisi bhi IP se chalta hai. Session roz midnight expire hota hai, script roz khud login karta hai.
- MF Central: AMFI ke naye consent flow (Jan 2026 se) ke baad third-party apps ko direct API data band hai; ab OTP + QR-code PDF download/upload wala process hai. Personal dashboard ke liye one-time live connection available nahi. Waise bhi MF ka NAV din me ek baar (market close ke baad) aata hai — MF "live" hota hi nahi.
- **Recommended free setup:** holdings ek baar import (Angel export + MF Central CAS) → dashboard stocks ko live/daily prices se aur MF ko daily NAV se khud update kare → SIP units NAV se auto-estimate → mahine me ek baar CAS se reconcile. Quantity sirf tab badlegi jab the user trade/SIP change kare.
- **Optional true auto-sync:** the user ke apne computer par chalne wala chhota script (credentials usi ki machine par, Muse ko kabhi nahi) SmartAPI se holdings pull karke dashboard file update kare. PC band ho to sync ruka rahega.
- Browser se roz Angel One login wala route bhi hai, par usme roz OTP/TOTP approval lagega — background live nahi hoga.

## Phases
- Phase 1 (free, turant): manual/CAS import + daily prices/NAV + allocation/XIRR dashboard + subah ki briefing me portfolio section.
- Phase 2 (optional): local SmartAPI sync script the user's machine par.
- Phase 3: suggestion journal + scorecard + rebalancing alerts.
- Auto-trading: nahi. API order access tabhi sochenge jab the user alag se bole; SEBI static-IP rules bhi lagenge.

## Cost
- Software/data: ₹0 (SmartAPI free, MFapi/AMFI free, Muse ke andar hi chalega).
- Brokerage/tax sirf tab jab the user khud koi trade kare.
