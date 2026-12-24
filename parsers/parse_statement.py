import subprocess, re, json, sys
from collections import defaultdict

pdf, out = sys.argv[1], sys.argv[2]
lines = subprocess.run(['pdftotext','-layout',pdf,'-'],capture_output=True,text=True).stdout.splitlines()
rows=[]
for i,line in enumerate(lines):
    m=re.match(r'\s*(\d{2}-[A-Za-z]{3}-2026)\s+\d{2}-[A-Za-z]{3}-2026\s+(\S+)\s*(.*)$', line)
    if not m: continue
    date, ref, rest = m.groups()
    nums=re.findall(r'-?[\d,]+\.\d{2}', rest)
    if len(nums)<2: continue
    bal=float(nums[-1].replace(',',''))
    # description: same-line text before amounts + wrapped lines above/below in desc column
    desc=rest[:rest.rfind(nums[-2])].strip() if nums[-2] in rest else ''
    for j in (i-1,i+1):
        if 0<=j<len(lines):
            s=lines[j]
            if len(s)>80 and s[:80].strip()=='' and s.strip() and not re.match(r'\s*\d{2}-[A-Za-z]{3}-2026',s):
                desc=(desc+' '+s.strip()).strip()
    rows.append({'date':date,'desc':desc,'bal':bal})
prev=24504.36
for r in rows:
    r['signed']=round(r['bal']-prev,2); prev=r['bal']

def cat(r):
    d=r['desc'].upper(); s=r['signed']
    if 'EMPLOYER NAME' in d: return 'bonus' if False else 'salary'
    if 'ANGELONE' in d or 'ANGEL ONE' in d: return 'investment_angel' if s<0 else 'angel_credit'
    if 'NIPPON' in d or 'BANDHAN' in d or 'INDIANCLEARING' in d: return 'investment_mf'
    if 'FUNDS TRF TO XX0056' in d or 'FCPG' in d: return 'credit_card_payment'
    if 'FAMILY UPI HANDLE' in d: return 'family_transfer'
    if 'OWN UPI HANDLE' in d: return 'own_account_transfer'
    if 'ATD:' in d: return 'atm_cash'
    if 'ACH CR' in d or 'CREDIT INTEREST' in d: return 'dividend_interest'
    if 'NSE CLEARING' in d: return 'mf_redemption_credit'
    return 'other_credit' if s>0 else 'other_debit'

months=defaultdict(lambda: defaultdict(float)); counts=defaultdict(lambda: defaultdict(int))
for r in rows:
    mon=r['date'][3:6]; c=cat(r)
    months[mon][c]=round(months[mon][c]+r['signed'],2); counts[mon][c]+=1
totals=defaultdict(float)
for m,v in months.items():
    for c,x in v.items(): totals[c]=round(totals[c]+x,2)
summary={'rows':len(rows),'closing':rows[-1]['bal'] if rows else None,
 'months':{m:dict(v) for m,v in months.items()},'totals':dict(totals)}
open(out,'w').write(json.dumps(summary,indent=1))
print(json.dumps(summary,indent=1))
