# Usage: python3 -I extract.py FILE [text|links|ldjson|tsr]
import sys, re, json, html
from html.parser import HTMLParser
f, mode = sys.argv[1], sys.argv[2]
s = open(f, encoding='utf-8', errors='replace').read()
class P(HTMLParser):
    def __init__(s2):
        super().__init__(); s2.out=[]; s2.skip=0; s2.links=[]
    def handle_starttag(s2,t,a):
        if t in ('script','style','noscript','svg'): s2.skip+=1
        if t=='a':
            d=dict(a); s2.links.append(d.get('href'))
        if t in ('p','div','li','h1','h2','h3','h4','br','section','article','tr'): s2.out.append('\n')
        if t in ('h1','h2','h3','h4'): s2.out.append('#'*int(t[1])+' ')
        if t=='img':
            d=dict(a)
            if d.get('alt'): s2.out.append(' [img:'+d['alt']+'] ')
    def handle_endtag(s2,t):
        if t in ('script','style','noscript','svg'): s2.skip-=1
    def handle_data(s2,d):
        if not s2.skip: s2.out.append(d)
p=P(); p.feed(s)
if mode=='text':
    t=''.join(p.out); t=re.sub(r'[ \t]+',' ',t); t=re.sub(r'\n\s*\n+','\n',t); print(t)
elif mode=='links':
    seen=set()
    for l in p.links:
        if l and l not in seen: seen.add(l); print(l)
elif mode=='ldjson':
    for m in re.findall(r'<script type="application/ld\+json">(.*?)</script>',s,re.S): print(json.dumps(json.loads(m),indent=1))
elif mode=='tsr':
    for m in re.findall(r'<script[^>]*data-tsr-stream-part[^>]*>(.*?)</script>',s,re.S): print(m)
