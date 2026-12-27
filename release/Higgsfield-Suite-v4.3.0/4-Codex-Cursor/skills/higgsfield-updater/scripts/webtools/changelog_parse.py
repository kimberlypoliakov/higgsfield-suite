# Parse Higgsfield Creator Hub changelog HTML -> compact entries (date | title | type | product | first line)
import sys,subprocess,os,re
here=os.path.dirname(os.path.abspath(__file__))
for f in sys.argv[1:]:
    txt=subprocess.run([sys.executable,'-I',os.path.join(here,'extract.py'),f,'text'],capture_output=True,text=True).stdout
    L=txt.split('\n')
    for i,l in enumerate(L):
        if l.startswith('## ') and i>0 and re.match(r'^[A-Z][a-z]+ \d{1,2}, \d{4}$',L[i-1].strip()):
            print(L[i-1].strip(),'|',l[3:].strip(),'|',L[i+1].strip(),'|',L[i+2].strip(),'|',L[i+3].strip()[:260])
