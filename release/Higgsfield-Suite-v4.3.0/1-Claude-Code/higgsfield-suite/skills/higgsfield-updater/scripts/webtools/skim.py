# Skim an article .txt (from article_text.py): desc, date, H1, key takeaways, headings.
import sys,re
for f in sys.argv[1:]:
    L=open(f,encoding='utf-8').read().split('\n')
    print('########',f)
    out=[];kt=False
    for l in L:
        if l.startswith(('DESC:','PUBLISHED:','# ')): out.append(l)
        elif l.strip()=='Key Takeaways': kt=True; out.append('KT:')
        elif l.startswith('## '):
            kt=False; out.append(l)
        elif kt: out.append('  - '+l.strip()[:400])
    print('\n'.join(out))
