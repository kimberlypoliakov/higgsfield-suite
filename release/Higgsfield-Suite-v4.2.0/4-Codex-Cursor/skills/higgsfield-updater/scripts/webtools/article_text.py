# Clean article text from a saved Higgsfield blog/creator-hub HTML (no execution).
# Usage: python3 -I article_text.py FILE.html  -> prints title/date/description + main body
import sys, re, subprocess, os, json
here=os.path.dirname(os.path.abspath(__file__))
f=sys.argv[1]
raw=open(f,encoding='utf-8',errors='replace').read()
desc=re.search(r'<meta name="description" content="([^"]*)',raw)
dp=re.search(r'"datePublished":"([^"]*)',raw); dm=re.search(r'"dateModified":"([^"]*)',raw)
txt=subprocess.run([sys.executable,'-I',os.path.join(here,'extract.py'),f,'text'],capture_output=True,text=True).stdout
i=txt.find('\n# ')
j=txt.find('## Discover more')
if j<0: j=txt.find('## AI-native creative suite')
body=txt[i:j if j>0 else None]
print('DESC:',desc.group(1) if desc else '')
print('PUBLISHED:',dp.group(1) if dp else '', 'MODIFIED:',dm.group(1) if dm else '')
print(body.strip())
