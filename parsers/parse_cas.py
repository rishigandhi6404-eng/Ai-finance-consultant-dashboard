import zipfile, xml.etree.ElementTree as ET, sys, re, datetime
NS={'m':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
z=zipfile.ZipFile(sys.argv[1]); shared=[]
root=ET.fromstring(z.read('xl/sharedStrings.xml'))
for si in root.findall('m:si',NS): shared.append(''.join(t.text or '' for t in si.findall('.//m:t',NS)))
sh='xl/worksheets/sheet2.xml'; root=ET.fromstring(z.read(sh))
WANT={'HDFC Multi Cap Fund Regular Growth':'HDFC Multi Cap Fund','Bandhan Small Cap Fund-Regular Plan-Growth':'Bandhan Small Cap Fund','NIPPON INDIA GROWTH MID CAP FUND - GROWTH PLAN GROWTH OPTION':'Nippon India Growth Mid Cap Fund'}
print('date,holding,type,amount,units,price,note')
for r in root.findall('.//m:row',NS):
    vals=[]
    for c in r.findall('m:c',NS):
        v=c.find('m:v',NS)
        vals.append((shared[int(v.text)] if c.get('t')=='s' else v.text) if v is not None else '')
    if len(vals)<6 or vals[0].strip() not in WANT: continue
    vals[0]=vals[0].strip()
    desc,date,nav,units,amt=vals[1],vals[2],float(vals[3] or 0),float(vals[4] or 0),float(vals[5] or 0)
    if units<=0 or amt<=0: continue
    if 'Purchase - via HDFC MFOnline - Partners' in desc: continue
    d=datetime.datetime.strptime(date,'%d-%b-%Y').date().isoformat()
    print(f"{d},{WANT[vals[0]]},buy,{amt},{units},{nav},MF Central CAS detailed")
