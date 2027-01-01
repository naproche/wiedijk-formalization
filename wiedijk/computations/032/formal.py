# The assumed sentence of #32, checked against the definitions as they stand in the Naproche files.
# Every function below is a literal transcription of a ForTheL definition (its name is given in the comment).
# Sets are Python sets, maps are dicts. A patch is (K; r, e): K darts, r rotation, e partial reversal.
import sys, os, collections, itertools, random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from patch import load, patch, analyse, cyc
from export_reduce import export
from rules import rules

# ---------- maps and cycles ----------
def cycle(p,x):                      # CycleOf (finite, p permutes a set with x)
    c=[x]; y=p[x]
    while y!=x: c.append(y); y=p[y]
    return c
def permutes(p,Z):                   # PermutesClass
    return all(x in p and p[x] in Z for x in Z) and len({p[x] for x in Z})==len(Z)

# ---------- patches (graph-theory/patches) ----------
def partly_reverses(e,K):            # PartlyReverses
    return all(e[x] in K and e[x] in e and e[x]!=x and e[e[x]]==x for x in K if x in e)
def rim(K,e): return {x for x in K if x not in e}                 # Rim
def passes(x,r,e):                   # PassesTo: the y such that x passes to y, or None
    if x in r and r[x] in e and e[r[x]] in r: return r[e[r[x]]]
    return None
def closed_triangles(K,r,e):         # ClosedTriangles
    for x in K:
        y=passes(x,r,e)
        if y is None or y not in K: continue
        if x in e:
            if not (y in e and e[y] in r and r[e[y]]==e[x]): return False
        elif y in e: return False
    return True
def rim_walk(K,r,e):                 # RunsAround: the only t on the rim
    t={}
    for x in rim(K,e):
        if r[x] not in e: t[x]=r[x]
        else:
            y=passes(x,r,e)
            if y is None: return None
            t[x]=y
    return t
def one_rim(K,r,e):                  # OneRim
    R=rim(K,e); t=rim_walk(K,r,e)
    return t is not None and len(R)>0 and all(t[x] in R for x in R) and len(set(t.values()))==len(R) and set(cycle(t,next(iter(R))))==R
def no_fans(K,r,e):                  # NoFans (FansOut)
    R=rim(K,e)
    for x in R:
        y=x; k=0
        while k<4:
            z=passes(y,r,e)
            if z is None or z not in R: break
            y=z; k+=1
        if k==4: return False
    return True
def close(x,z,r,e,cy):               # CloseTo: same vertex or adjacent
    return z in cy[x] or any(y in e and e[y] in cy[z] for y in cy[x])
def has_centre(K,r,e,cy):            # HasCentre (Overlooks)
    V=[]; seen=set()
    for x in K:
        if x not in seen: V.append(x); seen|=cy[x]
    return any(all(any(close(q,y,r,e,cy) and close(y,x,r,e,cy) for y in V) for x in V) for q in V)
def is_patch(K,r,e):
    cy={}
    for x in K:
        if x not in cy:
            c=frozenset(cycle(r,x))
            for y in c: cy[y]=c
    return {'permutes':permutes(r,K),'partly reverses':partly_reverses(e,K),'closed triangles':closed_triangles(K,r,e),'one rim':one_rim(K,r,e),
            'no fans':no_fans(K,r,e),'centre':has_centre(K,r,e,cy)},cy

# ---------- contracts ----------
def accompanies(x,y,r,e):            # AccompaniesDart
    return x not in e and y not in e and (passes(x,r,e)==y or passes(y,r,e)==x)
def points_at(x,X,r,e,cy):           # PointsAt
    return x in X or any(accompanies(x,y,r,e) or (x in e and y in cy[e[x]]) for y in X)
def triad(K,X,r,e,cy):               # Triad, TriadAt
    for x in K:
        if not points_at(x,X,r,e,cy): continue
        P=[y for y in cy[x] if points_at(y,X,r,e,cy)]
        if len(P)>=3 and len(P)<len(cy[x]): return True
    return False
def sparse(X,r,e):                   # SparseIn
    return all(x in r and r[x] not in X and not any(accompanies(x,y,r,e) for y in X) for x in X)
def edges_of(X,e): return len({frozenset((x,e[x])) if x in e else frozenset((x,)) for x in X})
def is_contract(X,K,r,e,cy):         # Contract
    n=edges_of(X,e)
    return {'inside':X<=K,'nonempty':len(X)>0,'sparse':sparse(X,r,e),'closed':all(e[x] in X for x in X if x in e),'few edges':n<=3 or (n<=4 and triad(K,X,r,e,cy))}

# ---------- the members of A ----------
def members():
    for cf in load():
        P=patch(cf); analyse(P); G=P.G; K=set(P.D); r=dict(P.sig); e=dict(P.al)
        X=set()
        for x in P.X:
            for y in (x,G.e[x]):
                if y in K: X.add(y)
        yield cf[0],0,K,r,e,X,P
        yield cf[0],1,K,{v:k for k,v in r.items()},e,X,P      # mirror image
def part1():
    st=collections.Counter()
    for num,mir,K,r,e,X,P in members():
        a,cy=is_patch(K,r,e); b=is_contract(X,K,r,e,cy)
        for k,v in {**a,**b}.items(): st[k,v]+=1
        st['edges in the contract',edges_of(X,e)]+=1
        # the rim against the input of the reducibility program: the walk t visits the outer vertices in the order of the ring
        t=rim_walk(K,r,e); x0=min(rim(K,e)); w=cycle(t,x0); n,m,E,XX,order=export(P); ring=P.ringfaces
        v=[P.face[P.G.e[x]] for x in w]; run=[v[i] for i in range(len(v)) if v[i]!=v[i-1]]
        ok=len(run)==n and len(set(run))==n
        i=ring.index(run[0]); f=[ring[(i+k)%n] for k in range(n)]; b2=[ring[(i-k)%n] for k in range(n)]
        st['rim walk = ring',ok and (run==f or run==b2)]+=1
        same=all((r[x] in e)==(P.face[P.G.e[t[x]]]==P.face[P.G.e[x]]) for x in rim(K,e))
        st['passing = same outer vertex',same]+=1
        # the edges of the patch are the edges between inner vertices and to the ring
        idx={f_:i_ for i_,f_ in enumerate(ring)}
        for k_ in P.kernel: idx[k_]=len(idx)
        F=set()
        for x in K:
            a_,b_=idx[P.face[x]],idx[P.face[P.G.e[x]]]; F.add((min(a_,b_),max(a_,b_)))
        for i_ in range(n): F.add((min(i_,(i_+1)%n),max(i_,(i_+1)%n)))
        st['edges = input of reduce',F==E]+=1
        # no edge outside of X joins two ends of a path of X-edges (then the program allows no more than the definition)
    for k,v in sorted(st.items(),key=str): print(k,v)
if __name__=='__main__' and len(sys.argv)>1 and sys.argv[1]=='1': part1()

# ---------- part 2: colourings of the rim and Kempe closed classes (graph-theory/patch-colourings), by brute force ----------
PAIRINGS=[{0:1,1:0,2:3,3:2},{0:2,2:0,1:3,3:1},{0:3,3:0,1:2,2:1}]      # all p that pair colours
def colours_rim(f,K,r,e,R):          # ColoursRim
    for x in R:
        if r[x] not in e and f[r[x]]==f[x]: return False
        y=passes(x,r,e)
        if y is not None and y in K and f[y]!=f[x]: return False
    return True
def noncrossing_literal(cl,n):       # Noncrossing on the cycle 0,1,...,n-1: two classes are separated by a set U that is left once
    arcs=[set((a+i)%n for i in range(l)) for a in range(n) for l in range(1,n)]+[set(range(n)),set()]
    for x in range(n):
        for y in range(n):
            if cl[x]==cl[y]: continue
            cx={z for z in range(n) if cl[z]==cl[x]}; cyy={z for z in range(n) if cl[z]==cl[y]}
            if not any(cx<=U and not (cyy&U) for U in arcs): return False
    return True
def partitions(n):                   # all partitions of 0..n-1 as restricted growth strings
    def rec(i,a,m):
        if i==n: yield tuple(a); return
        for v in range(m+1): a.append(v); yield from rec(i+1,a,max(m,v+1)); a.pop()
    yield from rec(0,[],0)
_nc={}
def typed(types):                    # all noncrossing partitions whose classes contain only one type of elements
    if types in _nc: return _nc[types]
    n=len(types); out=[]
    def rec(i,stack,cl,m):           # stack: open classes from outside to inside
        if i==n: out.append(tuple(cl)); return
        for d in range(len(stack)):  # join the class at depth d, all inner ones are closed
            c=stack[d]
            if types[cl.index(c)]==types[i]: cl.append(c); rec(i+1,stack[:d+1],cl,m); cl.pop()
        cl.append(m); rec(i+1,stack+[m],cl,m+1); cl.pop()
    rec(0,[],[],0); _nc[types]=out; return out
def test_enumerator():
    for n in range(1,8):
        A={p for p in partitions(n) if noncrossing_literal(p,n)}; B=set(typed((0,)*n)); assert A==B,(n,len(A),len(B))
    print('noncrossing partitions: the literal definition and the enumerator agree for 1..7 points; numbers',[len(typed((0,)*n)) for n in range(1,8)])
def brute(num,K,r,e,X,P,whole):
    t=rim_walk(K,r,e); R=rim(K,e); x0=next(x for x in sorted(R) if r[x] not in e); w=cycle(t,t[x0]); n=len(w)
    fs=[]                            # all colourings of the rim, first outer vertex arbitrary
    same=[r[x] in e for x in w]      # same outer vertex for w[i], w[i+1]
    def rec(i,f):
        if i==n:
            if same[n-1]: ok=f[0]==f[-1]
            else: ok=f[0]!=f[-1]
            if ok: fs.append(tuple(f))
            return
        for c in ([f[-1]] if i and same[i-1] else range(4)):
            if i and not same[i-1] and c==f[-1]: continue
            f.append(c); rec(i+1,f); f.pop()
    rec(0,[]); 
    for f in fs[:50]: assert colours_rim(dict(zip(w,f)),K,r,e,R)
    # colourings of the patch
    V=[]; vid={}
    for x in K:
        if x not in vid:
            c=cycle(r,x)
            for y in c: vid[y]=len(V)
            V.append(c)
    def inner(f,test):               # is there a map c, constant on the vertices, with test at every dart
        g=dict(zip(w,f)); col=[None]*len(V)
        def go(i):
            if i==len(V): return True
            for c in range(4):
                col[i]=c; ok=True
                for x in V[i]:
                    if x in e:
                        d=col[vid[e[x]]]
                        if d is not None and vid[e[x]]<=i and not test(x,d,c): ok=False; break
                    elif not test(x,g[x],c): ok=False; break
                if ok and go(i+1): return True
            col[i]=None; return False
        return go(0)
    ext={f for f in fs if inner(f,lambda x,d,c:d!=c)}                      # ExtendsInto
    con={f for f in fs if inner(f,lambda x,d,c:(d==c)==(x in X))}          # ContractedAlong
    S=set(fs)-ext; rounds=0
    # whole: partitions of all darts of the rim; otherwise partitions of the outer vertices (a class that separates two darts
    # with the same outer vertex is useless, because the exchange on it is not constant there, hence not a colouring of the rim)
    pos=list(range(n)) if whole else [i for i in range(n) if not same[i-1]]
    grp=[]; q=-1
    for i in range(n):
        if whole or not same[i-1]: q+=1
        grp.append(q)
    while True:                      # largest Kempe closed class without an extending member
        bad=[]
        for f in S:
            for p in PAIRINGS:
                ty=tuple(min(c,p[c]) for c in f); ty=tuple(0 if a==ty[0] else 1 for a in ty); good=False
                for cl in typed(tuple(ty[i] for i in pos)):
                    m=max(cl)+1; ok=True
                    for U in range(1,1<<m):
                        if tuple(p[c] if U>>cl[grp[i]]&1 else c for i,c in enumerate(f)) not in S: ok=False; break
                    if ok: good=True; break
                if not good: bad.append(f); break
        if not bad: break
        S-=set(bad); rounds+=1
    return len(fs),len(ext),len(con),rounds,len(S),len(S&con)
def part2(maxring,maxrim,whole):
    test_enumerator()
    ref={}
    for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','pkg','reduce.out')):
        a=l.split(); ref[int(a[0])]=(int(a[6]),int(a[14]),a[15])
    cnt=0; diff=0; cr=0
    for num,mir,K,r,e,X,P in members():
        if len(P.ring)>maxring or len(rim(K,e))>maxrim: continue
        res=brute(num,K,r,e,X,P,whole); q=ref[num]; cnt+=1
        ok=(res[0],res[4])==q[:2] and res[5]==0; diff+=not ok; cr+=q[1]>0
        if not ok or cnt<=6: print(num,mir,'ring',len(P.ring),'rim',len(rim(K,e)),res,q,ok,flush=True)
    print('patches compared with the reducibility program:',cnt,'(with a nonempty largest class:',cr,') differences:',diff)
# ---------- part 3: a noncrossing partition into classes of one type can be coarsened to one with m+1 classes ----------
def crossing(cl):
    n=len(cl); st=[]
    last={c:i for i,c in enumerate(cl)}
    for i,c in enumerate(cl):
        if c in st:
            while st[-1]!=c:
                if last[st[-1]]>i: return True
                st.pop()
        else: st.append(c)
        while st and last[st[-1]]<=i: st.pop()
    return False
def part3(mm):
    for m in range(1,mm+1):
        L=typed(tuple(i%2 for i in range(2*m))); full=0; stuck=0
        for cl in L:
            k=max(cl)+1
            if k==m+1: full+=1; continue
            assert k>m+1
            # merge two classes of one type without creating a crossing
            found=False; first={c:cl.index(c) for c in set(cl)}
            for a in range(k):
                for b in range(a+1,k):
                    if (first[a]-first[b])%2==0 and not crossing([a if c==b else c for c in cl]): found=True; break
                if found: break
            stuck+=not found
        print('blocks',2*m,'typed noncrossing partitions',len(L),'with m+1 classes',full,'not extendable',stuck,flush=True)
if __name__=='__main__' and len(sys.argv)>1 and sys.argv[1]=='2': part2(int(sys.argv[2]),int(sys.argv[3]),len(sys.argv)>4)
if __name__=='__main__' and len(sys.argv)>1 and sys.argv[1]=='3': part3(int(sys.argv[2]))
