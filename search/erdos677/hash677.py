import sys
from math import gcd
N=int(sys.argv[1]); K=int(sys.argv[2])
def lcm(a,b): return a//gcd(a,b)*b
hits=[]
for k in range(3,K+1):
    seen={}
    for n in range(0,N+1):
        L=1
        for i in range(1,k+1): L=lcm(L,n+i)
        if L in seen:
            for n0 in seen[L]:
                if n>=n0+k: hits.append((k,n0,n))
            seen[L].append(n)
        else: seen[L]=[n]
print("N",N,"K",K,"hits",hits)
