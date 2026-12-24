import zipfile, xml.etree.ElementTree as ET, sys, json, re
NS={'m':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
def rows(path):
    z=zipfile.ZipFile(path)
    shared=[]
    if 'xl/sharedStrings.xml' in z.namelist():
        root=ET.fromstring(z.read('xl/sharedStrings.xml'))
        for si in root.findall('m:si',NS):
            shared.append(''.join(t.text or '' for t in si.findall('.//m:t',NS)))
    sheets=[n for n in z.namelist() if re.match(r'xl/worksheets/sheet\d+\.xml',n)]
    out=[]
    for sh in sheets:
        root=ET.fromstring(z.read(sh))
        for r in root.findall('.//m:row',NS):
            cells={}
            for c in r.findall('m:c',NS):
                ref=c.get('r'); col=re.match(r'([A-Z]+)',ref).group(1)
                v=c.find('m:v',NS); isv=c.find('m:is/m:t',NS)
                val=''
                if v is not None:
                    val=shared[int(v.text)] if c.get('t')=='s' else v.text
                elif isv is not None: val=isv.text or ''
                cells[col]=val
            out.append(cells)
    return out

MAP={'BAJAJ HOUSING FINANCE':'BAJAJHFL','MAHARASHTRA BANK':'MAHABANK','BANK OF MAHARASHTRA':'MAHABANK','ORKLA':'ORKLAINDIA','VAML':'VAML','VAIBHAV':'VAML','VARUN BEVERAGES':'VBL','KALAMANDIR':'KALAMANDIR','SAI SILKS':'KALAMANDIR','IRCON':'IRCON','INDIAN RAILWAY FIN':'IRFC','CASTROL':'CASTROLIND'}
result=[]
for path in sys.argv[1:]:
    meta={}
    for cells in rows(path):
        vals=list(cells.values())
        if vals and vals[0] in ('StartDate','Total Trades','Total Charges'):
            meta[vals[0]]=vals[1] if len(vals)>1 else ''
        # trade row: A scrip B buy/sell C buyprice D sellprice E qty ... S date (col 19 = S)
        scrip=cells.get('A',''); bs=cells.get('B','')
        if bs not in ('Buy','Sell'): continue
        sym=None
        for k,v in MAP.items():
            if k in scrip.upper(): sym=v; break
        if not sym:
            print(json.dumps({'other':scrip,'bs':bs,'qty':cells.get('E'),'date':cells.get('S')})); continue
        price=float(cells.get('C') or cells.get('D') or 0)
        qty=float(cells.get('E') or 0)
        date=cells.get('S','')[:10]
        if qty>0 and price>0 and date:
            result.append({'date':date,'symbol':sym,'type':bs.lower(),'units':qty,'price':price,'amount':round(qty*price,2),'scrip':scrip})
    print(json.dumps({'file':path.split('/')[-1],'meta':meta}))
result.sort(key=lambda x:x['date'])
print(json.dumps(result,indent=1))
