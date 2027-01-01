# variants of unav.txt for the controls: 1: without configuration 1; 2: rule 1 counted only once
import sys
k=int(sys.argv[1]); L=open('unav.txt').read().split('\n'); n=int(L[0]); conf=[L[1+5*i:6+5*i] for i in range(n)]; rest=L[1+5*n:]
if k==1: conf=conf[1:]
if k==2: m=int(rest[1].split()[1]); rest=[str(int(rest[0])-1)]+rest[2+m:]
print('\n'.join([str(len(conf))]+[x for c in conf for x in c]+rest),end='')
