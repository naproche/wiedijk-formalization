# export kernel patches and rules for the unavoidability checker
import os, sys; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
from patch import *; from rules import rules
out=open('unav.txt','w')
L=load(); print(len(L),file=out)
for cf in L:
    P=patch(cf); analyse(P); D=P.D; ix={x:i for i,x in enumerate(D)}; kv={k:i for i,k in enumerate(P.kernel)}
    print(cf[0],len(D),len(P.kernel),file=out)
    print(' '.join(str(ix[P.sig[x]]) for x in D),file=out)
    print(' '.join(str(ix[P.al[x]]) if x in P.al else '-1' for x in D),file=out)
    print(' '.join(str(kv[P.face[x]]) for x in D),file=out)
    print(' '.join(str(P.deg[k]) for k in P.kernel),file=out)
print(len(rules),file=out)
for n,p in rules:
    print(n.replace("'","p"),len(p),file=out)
    for sp,h,f in p: print(sp[0],sp[1],h[0],h[1],len(f),' '.join(f'{a} {b}' for a,b in f),file=out)
out.close()
