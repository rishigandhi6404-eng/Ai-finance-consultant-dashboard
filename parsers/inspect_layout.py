import subprocess,sys
txt=subprocess.run(['pdftotext','-layout',sys.argv[1],'-'],capture_output=True,text=True).stdout.splitlines()
for i,l in enumerate(txt):
    if 'SALARY' in l:
        print('---',i)
        for x in txt[max(0,i-3):i+4]: print(repr(x))
        break
