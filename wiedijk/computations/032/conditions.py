# the finite conditions on the patches and contracts
import collections
import os, sys; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
from patch import *
L=load(); st=collections.Counter(); rows=[]
for cf in L:
    P=patch(cf); r=analyse(P); G=P.G; sig,al=P.sig,P.al; Bs=set(P.B)
    # triangle relation inside the patch: x, sig x inner => sig al sig x inner and al sig al sig x = sig^-1 al x
    isig={v:k for k,v in sig.items()}
    ok=True
    for x in P.D:
        y=sig[x]
        if x in al and y in al:
            z=sig[al[y]]
            if not (z in al and al[z]==isig[al[x]]): ok=False
        # b in B, sig b inner => sig al sig b in B ; and the converse x inner, sig x in B => isig al x in B
        if x in Bs and y in al and sig[al[y]] not in Bs: ok=False
        if x in al and y in Bs and isig[al[x]] not in Bs: ok=False
    st['triangle relation in the patch',ok]+=1
    st['boundary walk is one cycle (K1)',r['K1']]+=1; st['chi of the kernel is 1 (K2)',r['K2']]+=1; st['has a centre (K4)',r['centres']>0]+=1; st['contract edges',len(P.X)]+=1
    E0=set(P.X)|{G.e[x] for x in P.X}; kern=set(P.kernel); st['contract edges have a kernel end',all(P.face[x] in kern or P.face[G.e[x]] in kern for x in P.X)]+=1; st['contract sparse',all(sum(1 for y in cyc(G.n,x) if y in E0)<=1 for x in E0)]+=1
    # steps of the boundary walk of type "same ring vertex": rho(b) reached through an inner dart
    same={b:(sig[b] not in Bs) for b in P.B}
    # longest run of same steps
    mx=0
    for b in P.B:
        k=0;y=b
        while same[y] and k<10: y=P.rho[y];k+=1
        mx=max(mx,k)
    st['longest run of same-vertex steps',mx]+=1
    # ring vertices as classes of B
    cls={}; 
    for b in P.B: cls[b]=P.face[G.e[b]]
    assert all((cls[b]==cls[P.rho[b]])==same[b] for b in P.B)
    X=P.X; E=set(X)|{G.e[x] for x in X}; touched={P.face[x] for x in E}
    # triads: kernel vertex with >=3 touched neighbours, one neighbour untouched
    tr=[]; tr5=[]
    for k in P.kernel:
        nb=[P.face[G.e[x]] for x in P.D if P.face[x]==k]
        t=sum(1 for v in nb if v in touched)
        if t>=3 and t<len(nb): tr.append(k)
        if t>=3 and (P.deg[k]!=5 or t<5): tr5.append(k)
    if len(X)==4: st['|X|=4: triad (>=3 touched, one untouched)',bool(tr)]+=1; st['|X|=4: triad, RSST form',bool(tr5)]+=1
    # number of components of X in K and whether a T-path of 4 is possible when ring vertices are identified
    if len(X)==4:
        g=collections.defaultdict(set)
        for x in X: a,b=P.face[x],P.face[G.e[x]]; g[a].add(b); g[b].add(a)
        seen=set();comp=0
        for v in list(g):
            if v in seen: continue
            comp+=1; s=[v]
            while s:
                u=s.pop()
                if u in seen: continue
                seen.add(u); s+=list(g[u])
        st['|X|=4: number of components',comp]+=1
        kx=sum(1 for x in X if P.face[x] in set(P.kernel) and P.face[G.e[x]] in set(P.kernel)); st['|X|=4: edges with both ends in the kernel',kx]+=1
        st['|X|=4: vertices of X-degree >= 3',any(len(v)>=3 for v in g.values())]+=1
for k,v in sorted(st.items(),key=str): print(k,v)
