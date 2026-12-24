import zipfile, xml.etree.ElementTree as ET, sys, re, datetime
NS={'m':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
z=zipfile.ZipFile(sys.argv[1]); shared=[]
root=ET.fromstring(z.read('xl/sharedStrings.xml'))
for si in root.findall('m:si',NS): shared.append(''.join(t.text or '' for t in si.findall('.//m:t',NS)))
sh=[n for n in z.namelist() if re.match(r'xl/worksheets/sheet\d+\.xml',n)][0]
root=ET.fromstring(z.read(sh))
print('date,holding,type,amount,units,price,note')
for r in root.findall('.//m:row',NS):
    cells={}
    for c in r.findall('m:c',NS):
        col=re.match(r'([A-Z]+)',c.get('r')).group(1); v=c.find('m:v',NS)
        cells[col]=(shared[int(v.text)] if c.get('t')=='s' else v.text) if v is not None else ''
    fund=cells.get('B','')
    if fund not in ('Aditya Birla Sun Life Gold Fund','Edelweiss Gold and Silver ETF FoF'): continue
    d=datetime.datetime.strptime(cells['A'],'%d-%b-%Y').date().isoformat()
    typ='buy' if cells['C'] in ('Purchase','Switch In') else 'sell'
    print(f"{d},{fund},{typ},{cells['G']},{cells['E']},{cells['F']},Angel One MF statement")
