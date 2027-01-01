# input of reduce.c: ring size, kernel size, edges, contract, order of the vertices
import os, sys; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
from patch import *
def export(P):
    G=P.G; ring=P.ringfaces; n=len(ring); idx={f:i for i,f in enumerate(ring)}
    for k in P.kernel: idx[k]=len(idx)
    E=set()
    for i in range(n): E.add((i,(i+1)%n) if i<(i+1)%n else ((i+1)%n,i))
    for x in P.D:
        a,b=idx[P.face[x]],idx[P.face[G.e[x]]]; E.add((min(a,b),max(a,b)))
    X=[(idx[P.face[x]],idx[P.face[G.e[x]]]) for x in P.X]
    V=len(idx); adj={v:set() for v in range(V)}
    for a,b in E: adj[a].add(b); adj[b].add(a)
    # order: greedy, most coloured neighbours first
    order=[0]; left=set(range(1,V))
    while left:
        v=max(left,key=lambda u:(len(adj[u]&set(order)),len(adj[u]))); order.append(v); left.remove(v)
    return n,V-n,E,X,order
if __name__=='__main__':
    sel=[int(a) for a in sys.argv[1:]]
    for cf in load():
        if sel and cf[0] not in sel: continue
        P=patch(cf); analyse(P); n,m,E,X,order=export(P)
        print(cf[0],n,m,len(X)); print(len(E),' '.join(f'{a} {b}' for a,b in sorted(E))); print(' '.join(f'{a} {b}' for a,b in X)); print(' '.join(map(str,order)))
