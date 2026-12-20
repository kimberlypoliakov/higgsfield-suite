# Parse Higgsfield community pages (TanStack SSR payload) -> JSON lines (regex only, no execution).
# Usage: python3 -I community_parse.py projects FILE.html | creators FILE.html | blogs FILE.html
import sys,re,json
mode,f=sys.argv[1],sys.argv[2]
s=open(f,encoding='utf-8',errors='replace').read()
t='\n'.join(re.findall(r'<script[^>]*data-tsr-stream-part[^>]*>(.*?)</script>',s,re.S))
STR=r'"((?:[^"\\]|\\.)*)"'
def u(x):
    try: return json.loads('"'+x+'"')
    except Exception: return x
def g(c,k,typ='s'):
    m=re.search(r'[,{]'+k+r':(?:\$R\[\d+\]=)?'+(STR if typ=='s' else r'([\d.]+|null|!0|!1)' if typ=='n' else r'\[([^\]]*)\]'),c)
    if not m: return None
    v=m.group(1)
    if typ=='a': return [u(x) for x in re.findall(STR,v)] + re.findall(r'label:'+STR, c[m.end():m.end()+0])
    return u(v) if typ=='s' else v
if mode=='projects':
    parts=t.split('publication_id:')[1:]; seen=set()
    for c in parts:
        c=c[:12000]
        name=g(c,'name'); slug=g(c,'slug')
        if not slug or slug in seen: continue
        seen.add(slug)
        aw=re.findall(r'nomination:'+STR+r',label:'+STR+r',contest_key:'+STR,c)
        print(json.dumps(dict(name=name,slug=slug,type=g(c,'type'),duration_s=g(c,'duration_seconds','n'),description=g(c,'description'),
            tags=g(c,'tags','a'),genres=g(c,'genres','a'),style=g(c,'style'),categories=g(c,'categories','a'),
            author=g(c,'username'),headline=g(c,'headline'),location=g(c,'location'),views=g(c,'views','n'),likes=g(c,'likes','n'),
            comments=g(c,'comments','n'),created=g(c,'created_at'),show_prompts=g(c,'show_prompts','n'),contest=g(c,'contest_key'),
            awards=[a[1] for a in aw]),ensure_ascii=False))
elif mode=='creators':
    seen=set()
    for m in re.finditer(r'username:'+STR+r',avatar_url:'+STR+r',headline:'+STR+r'(.{0,600})',t):
        un=u(m.group(1))
        if un in seen: continue
        seen.add(un); tail=m.group(4)
        def n(k):
            x=re.search(k+r':([\d.]+)',tail); return x.group(1) if x else None
        loc=re.search(r'location:'+STR,tail)
        print(json.dumps(dict(username=un,headline=u(m.group(3)),location=u(loc.group(1)) if loc else None,views=n('total_projects_views'),likes=n('total_projects_likes'),followers=n('followers_count'),rating=n('rating')),ensure_ascii=False))
if mode=='blogs':
    for m in re.finditer(r'state:"published",title:'+STR+r',subtitle:(?:null|'+STR+r'),slug:'+STR+r'.*?contentUrl:'+STR+r'.*?publishedAt:'+STR+r'.*?username:'+STR+r'.*?likesCount:(\d+),viewsCount:(\d+)',t,re.S):
        print(json.dumps(dict(title=u(m.group(1)),slug=m.group(3),content_url=m.group(4),published=m.group(5)[:10],author=m.group(6),likes=int(m.group(7)),views=int(m.group(8)),url='https://higgsfield.ai/@%s/blogs/%s'%(m.group(6),m.group(3))),ensure_ascii=False))
if mode=='shots':
    seen=set()
    for m in re.finditer(r'kind:"shot",shot:\$R\[\d+\]=\{id:'+STR+r',media:\$R\[\d+\]=\{type:'+STR+r',description:'+STR+r',width:(\d+),height:(\d+).*?username:'+STR+r'.*?likes:(\d+),job:.*?jobSetType:'+STR,t,re.S):
        if m.group(1) in seen: continue
        seen.add(m.group(1))
        print(json.dumps(dict(id=m.group(1),type=m.group(2),w=int(m.group(4)),h=int(m.group(5)),author=u(m.group(6)),likes=int(m.group(7)),model=m.group(8),prompt=u(m.group(3))),ensure_ascii=False))
if mode=='creators2':
    for m in re.finditer(r'\{userId:'+STR+r',username:'+STR+r',headline:(?:null|'+STR+r'),.*?rating:(\d+).*?displayName:(?:null|'+STR+r'),location:(?:null|'+STR+r'),followers:(\d+),following:\d+,likes:(\d+),views:(\d+)',t):
        print(json.dumps(dict(username=m.group(2),headline=u(m.group(3) or ''),rating=int(m.group(4)),location=u(m.group(6) or ''),followers=int(m.group(7)),likes=int(m.group(8)),views=int(m.group(9)),url='https://higgsfield.ai/@'+m.group(2)),ensure_ascii=False))
    for m in re.finditer(r'kind:"project",project:\$R\[\d+\]=\{id:'+STR+r',publicationId:'+STR+r',name:'+STR+r',description:(?:null|'+STR+r').*?href:'+STR+r'.*?likesCount:(\d+),viewsCount:(\d+)',t):
        print(json.dumps(dict(project=u(m.group(3)),description=u(m.group(4) or ''),href=m.group(5),likes=int(m.group(6)),views=int(m.group(7))),ensure_ascii=False))
