# Parse Higgsfield Academy TanStack SSR payloads (no execution; regex only).
# Usage: python3 -I academy_parse.py catalog FILE.html   -> course list (json lines)
#        python3 -I academy_parse.py lesson FILE.html    -> lesson meta + mdx text + vtt/resources
import sys, re, json
mode, f = sys.argv[1], sys.argv[2]
s = open(f, encoding='utf-8', errors='replace').read()
tsr = '\n'.join(re.findall(r'<script[^>]*data-tsr-stream-part[^>]*>(.*?)</script>', s, re.S))
def unq(x):
    try: return json.loads('"'+x+'"')
    except Exception: return x
STR = r'"((?:[^"\\]|\\.)*)"'
if mode == 'catalog':
    seen=set()
    for m in re.finditer(r'\{id:"[0-9a-f-]{36}",slug:'+STR+r',title:'+STR+r',description:'+STR+r',lesson_count:(\d+),reading_minutes:(\d+),duration_minutes:(\d+),difficulty:'+STR, tsr):
        slug=m.group(1)
        if slug in seen: continue
        seen.add(slug)
        tail=tsr[m.end():m.end()+1500]
        cats=re.search(r'categories:\$R\[\d+\]=\[([^\]]*)\]',tail)
        pub=re.search(r'published_at:'+STR,tail); upd=re.search(r'updated_at:'+STR,tail)
        print(json.dumps(dict(slug=slug,title=unq(m.group(2)),description=unq(m.group(3)),lessons=int(m.group(4)),duration_min=int(m.group(6)),difficulty=m.group(7),categories=cats.group(1) if cats else None,published=pub.group(1) if pub else None,updated=upd.group(1) if upd else None),ensure_ascii=False))
elif mode == 'lesson':
    t=re.search(r'<title>([^<]*)',s); print('TITLE:',t.group(1) if t else '')
    d=re.search(r'<meta name="description" content="([^"]*)',s); print('DESC:',d.group(1) if d else '')
    for k in ['video_subtitles','resources']:
        m=re.search(k+r':\$R\[\d+\]=\[(.*?)\]\}?,',tsr)
        if m: print(k.upper()+':', re.findall(r'(?:src|url|title|name|label):'+STR, m.group(1)))
    for m in re.finditer(r'objectives:\$R\[\d+\]=\[(.*?)\]\s*,examples',tsr): print('OBJECTIVES:',[unq(x) for x in re.findall(r'title:'+STR,m.group(1))]); break
    h=re.search(r'homework:\$R\[\d+\]=\{definition:\$R\[\d+\]=\{id:'+STR+r',version:\d+,title:'+STR+r',description:'+STR,tsr)
    if h: print('HOMEWORK:',unq(h.group(2)),'|',unq(h.group(3)))
    a=re.search(r'authors:\$R\[\d+\]=\[(.*?)\]',tsr)
    if a: print('AUTHORS:',re.findall(r'name:'+STR,a.group(1)))
    i=tsr.find('mdxTree:')
    if i>=0:
        j=tsr.find(',head:',i); body=tsr[i:j if j>0 else None]
        out=[]
        for m in re.finditer(r'tagName:"(\w+)"|value:'+STR+r'|href:'+STR, body):
            if m.group(1):
                tg=m.group(1)
                if tg in('p','li','h1','h2','h3','h4','pre','blockquote','tr'): out.append('\n'+('#'*int(tg[1])+' ' if tg[0]=='h' and tg[1:].isdigit() else '- ' if tg=='li' else ''))
            elif m.group(2) is not None: out.append(unq(m.group(2)))
            elif m.group(3): out.append(' <'+unq(m.group(3))+'> ')
        print('BODY:'); print(re.sub(r'\n\s*\n+','\n',''.join(out)))
