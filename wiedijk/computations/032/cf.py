# port of cfmap.v (darts are integers) and conversion into kernel patches
import re, sys
import os
PROOF=os.environ.get('FOURCOLOR','fourcolor')+'/theories/proof/'   # clone of rocq-community/fourcolor at c1d6b1c
SRC=PROOF+'configurations.v'
class PM:   # pointed hypermap
    def __init__(s,e,n,f,p,mark): s.e,s.n,s.f,s.p,s.mark=e,n,f,p,mark
def base(): return PM({0:1,1:0},{0:1,1:0},{0:0,1:1},1,[])
def order(g,x):
    k=1;y=g[x]
    while y!=x: y=g[y];k+=1
    return k
def ecpR(G,n):
    p=G.p; o=order(G.n,p)
    for _ in range(max(o-n,0)): p=G.n[p]
    return PM(G.e,G.n,G.f,p,G.mark)
def ecpU(G):
    x0=G.p; X=len(G.e); Xe=X+1; nx0=G.n[x0]
    e=dict(G.e); e[X]=Xe; e[Xe]=X
    n={y:(X if y==nx0 else G.n[y]) for y in G.n}; n[X]=Xe; n[Xe]=G.n[nx0]
    f={y:(Xe if G.f[y]==nx0 else G.f[y]) for y in G.f}; f[X]=X; f[Xe]=nx0
    return PM(e,n,f,X,G.mark)
def ecpN(G):
    x0=G.p; X=len(G.e); Xe=X+1; e0,n0,f0=G.e,G.n,G.f
    long_=f0[e0[x0]]!=n0[x0]
    e=dict(e0); e[X]=Xe; e[Xe]=X
    n={}
    for y in n0:
        n[y]= Xe if y==x0 else (X if n0[n0[y]]==x0 else n0[y])
    n[X]= n0[x0] if long_ else X
    n[Xe]= f0[e0[x0]]
    f={}
    for y in f0:
        f[y]= Xe if y==e0[f0[e0[x0]]] else (X if y==e0[n0[x0]] else f0[y])
    f[X]=x0
    f[Xe]= f0[e0[f0[e0[x0]]]] if long_ else X
    G2=PM(e,n,f,X,G.mark)
    return G2
def check(G):
    for x in G.e: assert G.e[G.n[G.f[x]]]==x
def load():
    s=open(SRC).read(); out=[]
    for n,star,body in re.findall(r'Definition cf(\d+) := Config(\*?)([^.]*)\.',s):
        t=re.findall(r'[A-Z]|\d+',body); t=[int(x) if x.isdigit() else x for x in t]
        cc=[]
        while isinstance(t[0],int): cc.append(t.pop(0))
        out.append((int(n),star=='*',cc,t))
    return out
