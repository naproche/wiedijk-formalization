# The rules as patterns (nodes; rho, epsilon, beta) in the sense of graph-theory/unavoidable-patches, compared with the way in which the
# search programs apply the rules, and a direct test of the assumed sentence on random triangulations of several surfaces.
import sys, os, random, collections
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from formal import *
def pattern(p):                      # one rule: list of sectors (spoke range, hat range, fans); node 0 stands for the dart x
    n=len(p); rho={}; eps={}; beta={}; new=[0]
    def node(): new[0]+=1; return new[0]-1
    def rset(rg):                    # the allowed numbers of darts; 9 stands for 9 and more
        lo,hi=rg; return ('from',lo) if hi>=9 else ('in',frozenset(range(lo,hi+1)))
    y=[node() for _ in range(n)]     # y[j] = s^j(x), the darts at the vertex that sends
    for j in range(n-1): rho[y[j]]=y[j+1]
    beta[y[0]]=('in',frozenset([n]))
    for k in range(n):
        sp,hat,fans=p[k]; u=y[(k-2)%n]; w=node(); eps[u]=w      # w: the dart back from the neighbour number k-2
        if sp!=(5,9): beta[w]=rset(sp)
        need=[]                       # (number of turns after w, range): hat = second neighbour, fan t = neighbour 3+t
        if hat!=(5,9): need.append((2,hat))
        for t,f in enumerate(fans):
            if f!=(5,9): need.append((3+t,f))
        cur=w; pos=0
        for turns,rg in sorted(need):
            while pos<turns: z=node(); rho[cur]=z; cur=z; pos+=1
            v=node(); eps[cur]=v; beta[v]=rset(rg)
    return new[0],rho,eps,beta
def allowed(b,n): return n>=b[1] if b[0]=='from' else n in b[1]
def rule_holds(pt,x,s,a,deg):        # RuleHolds: is there an h with h(0)=x that follows rho, epsilon and meets beta (h is forced)
    n,rho,eps,beta=pt; h={0:x}; st=[0]
    while st:
        z=st.pop()
        if z in beta and not allowed(beta[z],deg[h[z]]): return False
        for m,g in ((rho,s),(eps,a)):
            if z in m:
                y=g[h[z]]
                if m[z] in h:
                    if h[m[z]]!=y: return False
                else: h[m[z]]=y; st.append(m[z])
    return True
# the way of unav.cpp: rule applied at the dart from spoke i to the hub, vertices found as neighbours of the spokes
def applies_program(p,x,s,a,deg):
    n=len(p)
    if deg[x]!=n: return False
    inv={}
    def turn(y,k):                   # k-th dart after y
        for _ in range(k% deg[y]): y=s[y]
        return y
    for k in range(n):
        u=turn(x,(k-2)%n); q=a[u]    # u leads to the neighbour N(i,k-2); q leads back
        sp,hat,fans=p[k]
        if not (sp[0]<=deg[q] and (sp[1]==9 or deg[q]<=sp[1])): return False
        v=a[turn(q,2)]
        if not (hat[0]<=deg[v] and (hat[1]==9 or deg[v]<=hat[1])): return False
        for t,f in enumerate(fans):
            v=a[turn(q,3+t)]
            if not (f[0]<=deg[v] and (f[1]==9 or deg[v]<=f[1])): return False
    return True
# hat and fan positions of inrule in unav.cpp, seen from the hub h (target) with spokes around it
def inrule_program(p,x,s,a,deg):
    n=len(p)
    if deg[x]!=n: return False
    isv={v:k for k,v in s.items()}
    y=a[x]                            # dart from the hub to the spoke i
    A=lambda z:deg[z]
    def spoke(j):                     # dart at spoke i+j pointing to the hub
        z=y
        for _ in range(abs(j)): z=s[z] if j>0 else isv[z]
        return a[z]
    def N(j,k):                       # k-th neighbour of spoke i+j, as the dart at that neighbour pointing back
        z=spoke(j)
        for _ in range(abs(k)): z=s[z] if k>0 else isv[z]
        return a[z]
    inr=lambda d,rg: rg[0]<=d and (rg[1]==9 or d<=rg[1])
    for k in range(n):
        sp,hat,fans=p[k]
        if not inr(A(N(0,k-2)),sp): return False
        if hat!=(5,9):
            if k==1: v=N(1,3)
            elif k==2: v=spoke(2)
            elif k==3: v=spoke(-2)
            elif k==4: v=N(-1,-3)
            else: raise Exception('hat')
            if not inr(A(v),hat): return False
        for t,f in enumerate(fans):
            j=3+t
            if k==1: v=N(1,1+j)
            elif k==2: v=spoke(j)
            elif k==3: v=N(-1,-1+j)
            else: raise Exception('fan')
            if not inr(A(v),f): return False
    return True

# ---------- triangulated systems (s,a) on closed orientable surfaces ----------
from planar import icosa
class T:
    def __init__(self,rot):
        self.s={}; self.a={}
        for v,l in rot.items():
            for i,w in enumerate(l): self.s[(v,w)]=(v,l[(i+1)%len(l)]); self.a[(v,w)]=(w,v)
        ix={x:i for i,x in enumerate(self.s)}; self.s={ix[x]:ix[y] for x,y in self.s.items()}; self.a={ix[x]:ix[y] for x,y in self.a.items()}
        self.inv={y:x for x,y in self.s.items()}
    def degs(self):
        d={}
        for x in self.s:
            if x not in d:
                c=cycle(self.s,x)
                for y in c: d[y]=len(c)
        return d
    def triangulated(self):
        s,a=self.s,self.a
        return all(a[x]!=x and a[a[x]]==x and s[a[s[a[s[a[x]]]]]]==x and s[a[x]]!=x for x in s)
    def flip(self,x):
        s,a,inv=self.s,self.a,self.inv; y=a[x]
        if len(cycle(s,x))<6 or len(cycle(s,y))<6 or y in cycle(s,x): return False
        q1=s[y]; q=s[x]; l1=a[q1]; l=a[q]
        if l1 in (x,y) or l in (x,y): return False
        for z in (x,y): p,n=inv[z],s[z]; s[p]=n; inv[n]=p
        for z,l_ in ((x,l1),(y,l)): n=s[l_]; s[l_]=z; inv[z]=l_; s[z]=n; inv[n]=z
        return True
def subdivide(rot):
    new={}; 
    for v,l in rot.items(): new[('v',v)]=[('e',frozenset((v,w))) for w in l]
    for v,l in rot.items():
        for i,w in enumerate(l):
            e=('e',frozenset((v,w)))
            if e in new: continue
            def third(p,q,d): r=rot[p]; return r[(r.index(q)+d)%len(r)]
            u1=third(v,w,1); u2=third(v,w,-1); E=lambda p,q:('e',frozenset((p,q)))
            # around the midpoint of vw, counterclockwise when seen from v: w, then the side of u1, v, the side of u2
            new[e]=[('v',w),E(w,u1),E(v,u1),('v',v),E(v,u2),E(w,u2)]
    return new
def torus(m,n):
    return {(i,j):[((i+1)%m,j),((i+1)%m,(j+1)%n),(i,(j+1)%n),((i-1)%m,j),((i-1)%m,(j-1)%n),(i,(j-1)%n)] for i in range(m) for j in range(n)}
def connected_sum(r1,r2):
    r1={('p',v):[('p',w) for w in l] for v,l in r1.items()}; r2={('q',v):[('q',w) for w in l] for v,l in r2.items()}
    a=next(iter(r1)); b,c=r1[a][0],r1[a][1]; a2=next(iter(r2)); c2,b2=r2[a2][0],r2[a2][1]
    m={a2:a,b2:b,c2:c}
    f=lambda v:m.get(v,v)
    def at(l,start): i=l.index(start); return l[i:]+l[:i]
    out={v:list(l) for v,l in r1.items()}
    for v,l in r2.items():
        if v not in m: out[v]=[f(w) for w in l]
    for (p,x,y),(p2,x2,y2) in (((a,b,c),(a2,b2,c2)),((b,c,a),(b2,c2,a2)),((c,a,b),(c2,a2,b2))):
        l=at(r1[p],y); assert l[-1]==x, 'face'          # y ... x (the face p,x,y lies between x and y)
        l2=at(r2[p2],x2); assert l2[-1]==y2, 'face2'     # x2 ... y2
        out[p]=l+[f(w) for w in l2[1:-1]]
    return out
def genus(t):
    s,a=t.s,t.a; V=len({min(cycle(s,x)) for x in s}); f={x:s[a[x]] for x in s}; F=len({min(cycle(f,x)) for x in s}); E=len(s)//2
    return (2-(V-E+F))//2
def occurs(K,r,e,cy,t,deg):          # PatchOccurs: a map h of the darts of K that commutes with r, e and keeps vertices apart
    s,a=t.s,t.a; x0=min(K); d0=len(cy[x0])
    for y0 in s:
        if deg[y0]!=d0: continue
        h={x0:y0}; st=[x0]; ok=True
        while st and ok:
            z=st.pop(); w=h[z]
            if deg[w]!=len(cy[z]): ok=False; break
            for m,g in ((r,s),(e,a)):
                if z in m:
                    if m[z] in h:
                        if h[m[z]]!=g[w]: ok=False; break
                    else: h[m[z]]=g[w]; st.append(m[z])
        if ok and len(h)==len(K): return h
    return None
def occurrence_literal(h,K,r,e,cy,t):# Occurrence
    s,a=t.s,t.a
    return all(x in h and r[x] in h and h[r[x]]==s[h[x]] and (x not in e or (e[x] in h and h[e[x]]==a[h[x]])) and all(h[y]!=h[x] or y==x for y in cy[x]) for x in K)
if __name__=='__main__':
    seed=int(sys.argv[1]); num=int(sys.argv[2]); rng=random.Random(seed)
    PT=[(n,p,pattern(p)) for n,p in rules]; print('patterns',len(PT),'nodes',sum(q[0] for _,_,q in PT),'first rules',[n for n,_,_ in PT][:6])
    A=[]
    for nu,mir,K,r,e,X,P in members():
        cy={}
        for x in K:
            if x not in cy:
                c=frozenset(cycle(r,x))
                for y in c: cy[y]=c
        A.append((len(K),nu,mir,K,r,e,cy))
    A.sort(key=lambda q:q[0]); st=collections.Counter()
    ico=icosa(); base={'sphere':[ico,subdivide(ico)],'torus':[torus(5,6),torus(6,8)]}
    base['genus 2']=[connected_sum(torus(5,5),torus(5,5)),connected_sum(torus(6,6),torus(5,5))]; base['genus 3']=[connected_sum(base['genus 2'][0],torus(5,5))]
    for run in range(num):
        kind=rng.choice(list(base)); t=T(rng.choice(base[kind])); assert t.triangulated()
        D=list(t.s); want=rng.choice([0,3,10,30,100,400]); k=0
        for _ in range(want): k+=t.flip(rng.choice(D))
        assert t.triangulated(); deg=t.degs(); assert min(deg.values())>=5; g=genus(t); assert g=={'sphere':0,'torus':1,'genus 2':2,'genus 3':3}[kind],(kind,g)
        H=collections.Counter()
        for x in D:
            for n,p,q in PT:
                b=rule_holds(q,x,t.s,t.a,deg); b1=applies_program(p,x,t.s,t.a,deg); b2=inrule_program(p,x,t.s,t.a,deg)
                st['rule tests']+=1; st['rule holds']+=b; assert b==b1==b2,(n,x,b,b1,b2)
                H[x]+=b
        crowded=any(H[x]>5 for x in D); over=False
        for x in D:
            c=cycle(t.s,x)
            if len(c)<=11 and 10*len(c)+sum(H[y] for y in c)<60+sum(H[t.a[y]] for y in c): over=True; break
        st[kind,'crowded' if crowded else 'not crowded','small overcharged' if over else 'no small overcharged']+=1
        if crowded or over:
            for _,nu,mir,K,r,e,cy in A:
                h=occurs(K,r,e,cy,t,deg)
                if h: assert occurrence_literal(h,K,r,e,cy,t); st['a member of A occurs']+=1; st['member',nu]+=1; break
            else: print('FAILURE',kind,run); st['FAILURE']+=1
        elif rng.random()<0.3: st['no premise; some member occurs' if any(occurs(K,r,e,cy,t,deg) for _,nu,mir,K,r,e,cy in A) else 'no premise; no member occurs']+=1
    print('different members met',sum(1 for k in st if k[0]=='member'))
    for k,v in sorted(((k,v) for k,v in st.items() if k[0]!='member'),key=str): print(k,v)
