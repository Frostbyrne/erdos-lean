# Complete search for M(n,k)=M(m,l), m>=n+k, 2<=l<=L, n<=N, 2<=k<=K (k may be < or >= l).
# For fixed l, P(m)=prod_{i=1..l}(m+i) = g*M(m,l) where g | D_l := prod_{1<=i<j<=l}(j-i) (each prime power p^e
# dividing the ratio is bounded by the pairwise differences), so we solve P(m)=g*V for every divisor g of D_l.
import sys
from math import gcd, prod, isqrt
def divisors(x):
    ds=[1]; p=2
    while p*p<=x:
        if x%p==0:
            e=0
            while x%p==0: x//=p; e+=1
            ds=[d*p**i for d in ds for i in range(e+1)]
        p+=1
    if x>1: ds=[d*q for d in ds for q in (1,x)]
    return sorted(ds)
def integer_nthroot(T,l):
    # exact floor l-th root via Newton
    if T<2: return T,True
    x=1<<((T.bit_length()+l-1)//l)
    while True:
        y=((l-1)*x+T//x**(l-1))//l
        if y>=x: break
        x=y
    while x**l>T: x-=1
    while (x+1)**l<=T: x+=1
    return x,x**l==T
N,K,L=map(int,sys.argv[1:4])
def M(n,k):
    r=1
    for i in range(1,k+1): r=r//gcd(r,n+i)*(n+i)
    return r
D={l:divisors(prod(j-i for i in range(1,l+1) for j in range(i+1,l+1))) for l in range(2,L+1)}
def solve(T,l):
    # find m>=0 with prod(m+i, i=1..l)==T; P increasing in m
    r,_=integer_nthroot(T,l); out=[]
    for m in range(max(0,r-l-1), r+2):
        if prod(m+i for i in range(1,l+1))==T: out.append(m)
    return out
sols=set()
for k in range(2,K+1):
    for n in range(1,N+1):
        V=M(n,k)
        for l in range(2,L+1):
            if l==k: continue
            for g in D[l]:
                for m in solve(g*V,l):
                    if m>=n+k and M(m,l)==V: sols.add((n,k,m,l))
for s in sorted(sols): print("M(%d,%d)=M(%d,%d)"%s)
print("N",N,"K",K,"L",L,"count",len(sols))
