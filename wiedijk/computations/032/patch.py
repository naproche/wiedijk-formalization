# configurations as kernel patches (D; sigma, alpha on the inner darts I; boundary darts B; contract X)
import collections
import os, sys; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
from cf import *
def build(cp):
    G=base(); enum=[]; k=len(cp)
    for idx in range(k-1,-1,-1):
        s=cp[idx]
        if isinstance(s,int): G=ecpR(G,s)
        elif s=='Y':
            g=G.p; ng=G.n[g]; empty=(idx==k-1)
            G=ecpN(ecpU(G)); enum=[] if empty else [ng]+enum
        elif s=='H':
            g=G.p; ng=G.n[g]; G=ecpN(ecpN(ecpU(G))); enum=[G.f[G.p],ng,g]+enum
    check(G); return G,enum
def cyc(g,x):
    r=[x]; y=g[x]
    while y!=x: r.append(y); y=g[y]
    return r
class Patch: pass
def patch(cf):
    num,sym,cc,cp=cf
    G,enum=build(cp)
    ring=cyc(G.n,G.p); ringset=set(ring)
    # faces
    face={}; faces=[]
    for x in G.e:
        if x not in face:
            c=cyc(G.f,x); 
            for y in c: face[y]=len(faces)
            faces.append(c)
    ringfaces=[face[x] for x in ring]
    P=Patch(); P.num=num; P.sym=sym; P.G=G; P.face=face; P.faces=faces; P.ring=ring; P.ringfaces=ringfaces
    rf=set(ringfaces); P.kernel=[i for i in range(len(faces)) if i not in rf]
    P.D=[x for x in G.e if face[x] not in rf]; Ds=set(P.D)
    P.sig={x:G.f[x] for x in P.D}
    P.al={x:G.e[x] for x in P.D if G.e[x] in Ds}
    P.B=[x for x in P.D if x not in P.al]
    P.X=[]
    for i,y in enumerate(enum):
        if i in cc: P.X.append(y)
    P.enum=enum; P.cc=cc
    P.first=0 # first dart created is dart 1/0 of base
    return P
def analyse(P):
    r={}
    G=P.G; sig,al=P.sig,P.al; Bs=set(P.B)
    r['ring simple']=len(set(P.ringfaces))==len(P.ringfaces)
    # K0
    def rho(b):
        z=sig[b]
        if z in Bs: return z
        w=sig[al[z]]
        assert w in Bs, 'K0'
        return w
    P.rho={b:rho(b) for b in P.B}
    r['K1']=len(cyc(P.rho,P.B[0]))==len(P.B)
    m=len(P.kernel); Ein=len(al)//2
    tri=set()
    for x in al:
        # triangle x, phi x, phi^2 x  with phi=sig al
        a=x; ok=True; t=[x]
        for _ in range(2):
            a=al.get(a); 
            if a is None: ok=False;break
            a=sig[a]; t.append(a)
        if ok and al.get(a) is not None and sig[al[a]]==x: tri.add(frozenset(t))
    r['K2']=(m-Ein+len(tri)==1); P.m=m; P.Ein=Ein; P.F3=len(tri)
    # kappa: kernel neighbours of each ring vertex
    kap=collections.Counter(P.face[G.e[b]] for b in P.B); r['kappa']=(min(kap.values()),max(kap.values()))
    # radius 2 : centre c, every kernel vertex adjacent to kernel neighbour of c
    adj={k:set() for k in P.kernel}
    for x in al: adj[P.face[x]].add(P.face[al[x]])
    P.adj=adj
    cen=[c for c in P.kernel if all(any(v in adj[u] for u in adj[c]) for v in P.kernel)]
    r['centres']=len(cen); P.cen=cen
    P.deg={k:len(P.faces[k]) for k in P.kernel}
    return r
