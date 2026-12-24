import zipfile, xml.etree.ElementTree as ET, sys, re
NS={'m':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
z=zipfile.ZipFile(sys.argv[1]); shared=[]
if 'xl/sharedStrings.xml' in z.namelist():
    root=ET.fromstring(z.read('xl/sharedStrings.xml'))
    for si in root.findall('m:si',NS): shared.append(''.join(t.text or '' for t in si.findall('.//m:t',NS)))
for sh in [n for n in z.namelist() if re.match(r'xl/worksheets/sheet\d+\.xml',n)]:
    print('SHEET',sh)
    root=ET.fromstring(z.read(sh))
    for r in root.findall('.//m:row',NS):
        vals=[]
        for c in r.findall('m:c',NS):
            v=c.find('m:v',NS); isv=c.find('m:is/m:t',NS)
            if v is not None: vals.append(shared[int(v.text)] if c.get('t')=='s' else v.text)
            elif isv is not None: vals.append(isv.text or '')
            else: vals.append('')
        line=' | '.join(vals).strip(' |')
        if line: print(line)
