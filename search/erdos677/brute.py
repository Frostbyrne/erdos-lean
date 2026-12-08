import sys
from math import gcd
N=int(sys.argv[1]);K=int(sys.argv[2])
def M(n,k):
    L=1
    for i in range(1,k+1): L=L//gcd(L,n+i)*(n+i)
    return L
tot=0
for k in range(3,K+1):
    vals={}
    for x in range(0,N+k+1): vals.setdefault(M(x,k),[]).append(x)
    for v in vals.values():
        for a in range(len(v)):
            for b in range(a+1,len(v)):
                if v[a]<=N and v[b]<v[a]+k: tot+=1
print("brute overlap pairs (x2 within window, x1<=N)",tot)
