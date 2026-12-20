# Dump UI strings from window.__I18N_SSR__ (SSR translation table) of a saved page. Regex + json only.
import sys,re,json
s=open(sys.argv[1],encoding='utf-8',errors='replace').read()
m=re.search(r'window.__I18N_SSR__=(\{.*?\})</script>',s,re.S)
if not m: m=re.search(r'window.__I18N_SSR__=(\{.*?\});',s,re.S)
d=json.loads(m.group(1))
for k,v in d.get('en',{}).items():
    print(''.join(x if isinstance(x,str) else '{'+str(x[0])+'}' for x in v))
