# discharging rules from discharge.v as lists of (spoke range, hat range, fans)
import re
import os, sys; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
from cf import PROOF
s=open(PROOF+'discharge.v').read()
defs={}
def rng(t):
    if t=='*': return (5,9)
    m=re.fullmatch(r'(\d)([+-]?)',t)
    if m: k=int(m.group(1)); return (k,9) if m.group(2)=='+' else ((5,k) if m.group(2)=='-' else (k,k))
    m=re.fullmatch(r'(\d)\?(\d)',t); return (int(m.group(1)),int(m.group(2)))
for name,body in re.findall(r"Definition (drule\d+'?)\s*:= Part ([^.]*)\.",s):
    sub=[]; 
    for it in [x for x in body.split('$')][1:-1]:
        it=it.strip(); m=re.match(r'\[([^\]]*)\]\s*(\S+)',it)
        if m: h=m.group(1).split(); sp=rng(m.group(2)); hs=[rng(a) for a in h]; sub.append((sp,hs[0],hs[1:]))
        else: sub.append((rng(it),(5,9),[]))
    defs[name]=sub
base=re.search(r'Definition base_drules : drules := @seqn part 38([^.]*)\.',s).group(1).split()
def mirror(p):
    # mirror_part then rotate 5 times by size-1, as symmetrize_drules does
    n=len(p); out=[]
    for i in range(n):
        sp,_,f=p[i]; nxt=p[(i+1)%n][1]; out.insert(0,(sp,nxt,f[::-1]))
    # rot_part k p == p rotated k times (drop k, then take k)
    for _ in range(5): out=out[n-1:]+out[:n-1]
    return out
def norm(p): return [(sp,h,tuple(f)) for sp,h,f in p]
rules=[]
for b in base:
    p=defs[b]; q=mirror(p); rules.append((b,p))
    if norm(q)!=norm(p): rules.append((b+'~',q))
if __name__=='__main__':
    print(len(defs),len(base),len(rules))
    for n,p in rules: print(n,len(p),p)
