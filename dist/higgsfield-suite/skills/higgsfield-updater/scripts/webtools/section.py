# Print named H2 sections from an article .txt. Usage: section.py FILE "Heading substr" [...]
import sys
L=open(sys.argv[1],encoding='utf-8').read().split('\n'); keys=sys.argv[2:]; on=False
for l in L:
    if l.startswith('## '): on=any(k.lower() in l.lower() for k in keys)
    if on and not l.startswith(('Your browser',' [img')): print(l[:700])
