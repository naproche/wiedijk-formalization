# tests of the map-level formulas of the plan on random planar triangulations (darts, sigma, alpha)
import random
def cyc(p):
    seen=set();n=0
    for x in p:
        if x in seen: continue
        n+=1
        while x not in seen: seen.add(x); x=p[x]
    return n
class M:
    def __init__(s,sig,al): s.sig=dict(sig); s.al=dict(al); s.isig={v:k for k,v in sig.items()}
    def D(s): return list(s.sig)
    def phi(s): return {x:s.sig[s.al[x]] for x in s.sig}
    def chi(s): 
        return cyc(s.sig)-len(s.sig)//2+cyc(s.phi())
    def comps(s):
        D=s.D(); seen=set(); n=0
        for x in D:
            if x in seen: continue
            n+=1; st=[x]
            while st:
                y=st.pop()
                if y in seen: continue
                seen.add(y); st+= [s.sig[y],s.al[y]]
        return n
def from_adj(rot): # rot: vertex -> cyclic list of neighbours (simple)
    sig={};al={}
    for v,l in rot.items():
        for i,w in enumerate(l): sig[(v,w)]=(v,l[(i+1)%len(l)]); al[(v,w)]=(w,v)
    return M(sig,al)
def octa():
    return {0:[1,2,3,4],5:[4,3,2,1],1:[0,4,5,2],2:[0,1,5,3],3:[0,2,5,4],4:[0,3,5,1]}
def icosa():
    rot={}; 
    rot['N']=[('a',i) for i in range(5)]; rot['S']=[('b',i) for i in reversed(range(5))]
    for i in range(5):
        rot[('a',i)]=['N',('a',(i-1)%5),('b',(i-1)%5),('b',i),('a',(i+1)%5)]
        rot[('b',i)]=['S',('b',(i+1)%5),('a',(i+1)%5),('a',i),('b',(i-1)%5)]
    return rot
def flip(rot,rng):
    v=rng.choice(list(rot)); w=rng.choice(rot[v]); l=rot[v]; i=l.index(w); a=l[(i+1)%len(l)]; b=l[(i-1)%len(l)]
    if b in rot[a] or len(rot[v])<=3 or len(rot[w])<=3: return
    l.remove(w); rot[w].remove(v)
    # v,w removed; insert a-b
    la=rot[a]; i=la.index(v); j=la.index(w); # v,w adjacent in la
    if la[(i+1)%len(la)]==w: la.insert(i+1,b)
    else: la.insert(j+1,b)
    lb=rot[b]; i=lb.index(v); j=lb.index(w)
    if lb[(i+1)%len(lb)]==w: lb.insert(i+1,a)
    else: lb.insert(j+1,a)
def addv(rot,rng,name):
    v=rng.choice(list(rot)); l=rot[v]; w=rng.choice(l); u=l[(l.index(w)+1)%len(l)]
    # triangle v,w,u
    def ins(x,p,q): # insert name between consecutive p,q in either order
        lx=rot[x]; i=lx.index(p); 
        if lx[(i+1)%len(lx)]==q: lx.insert(i+1,name)
        else: 
            j=lx.index(q); assert lx[(j+1)%len(lx)]==p; lx.insert(j+1,name)
    ins(v,w,u); ins(w,u,v); ins(u,v,w)
    # orientation: at v: w -> u is +1; so face (v,w,u) ccw; at new vertex ccw order v,w,u
    rot[name]=[v,w,u]
def rnd(n,rng,flips=400):
    rot={k:list(v) for k,v in octa().items()}
    for i in range(n): addv(rot,rng,10+i)
    for _ in range(flips): flip(rot,rng)
    return rot
if __name__=='__main__':
    rng=random.Random(5); ok=0; tri=0
    for t in range(200):
        r=rnd(rng.randint(0,18),rng); m=from_adj(r); 
        assert m.comps()==1 and m.chi()==2
        ph=m.phi(); assert all(ph[ph[ph[x]]]==x for x in ph)
        # the relation al.sig.al = isig.al.isig
        assert all(m.al[m.sig[m.al[x]]]==m.isig[m.al[m.isig[x]]] for x in m.sig); ok+=1
        # charge
        deg={v:len(l) for v,l in r.items()}; assert sum(10*(6-d) for d in deg.values())==120
    print('random planar triangulations ok',ok)
    m=from_adj(icosa()); assert m.chi()==2; ph=m.phi(); assert all(ph[ph[ph[x]]]==x for x in ph); print('icosahedron ok')
    # T/N: connected vertex sets N with K2-type count: chi_N + sum over sides
    from itertools import product
    cnt=0;sides=0
    for t in range(3000):
        r=rnd(rng.randint(3,16),rng); m=from_adj(r); V=list(r)
        v=rng.choice(V); N={v}
        for _ in range(rng.randint(0,6)):
            c=[w for u in N for w in r[u] if w not in N]
            if c: N.add(rng.choice(c))
        if len(N)>=len(V)-1: continue
        # characteristic of the induced complex on N
        E=sum(1 for u in N for w in r[u] if w in N)//2
        T=sum(1 for x in m.sig if x[0] in N and x[1] in N and m.phi()[x][1] in N)//3 if False else None
        ph=m.phi(); T=sum(1 for x in m.sig if x[0] in N and ph[x][0] in N and ph[ph[x]][0] in N)//3
        chi=len(N)-E+T
        # quotient map: darts not inside N
        D=[x for x in m.sig if not (x[0] in N and x[1] in N)]
        if not D: continue
        B=[x for x in D if x[0] in N]
        # rho on boundary darts: next boundary dart: sigma, if inside N then follow (alpha then sigma) until boundary
        def rho(b):
            y=m.sig[b]
            while y[1] in N: y=m.sig[m.al[y]]
            return y
        s2={x:(rho(x) if x[0] in N else m.sig[x]) for x in D}
        q=M(s2,{x:m.al[x] for x in D})
        # number of cycles of rho = number of sides (components of the boundary); quotient planar iff ... 
        c=cyc({b:rho(b) for b in B}); 
        assert (c==1)==(chi==1)
        if chi==1:
            assert q.comps()==1 and q.chi()==2; phq=q.phi()
            L={};seen=set()
            for x in phq:
                if x in seen: continue
                k=0;y=x
                while y not in seen: seen.add(y);y=phq[y];k+=1
                assert k<=3
            cnt+=1
        else: sides+=1
    print('T/N planar with faces <=3 for connected N with chi 1:',cnt,' N with several sides:',sides)
