import sys, itertools
from math import prod
N=int(sys.argv[1])
# smallest prime factor sieve
spf=list(range(N+1))
for p in range(2,int(N**0.5)+1):
    if spf[p]==p:
        for m in range(p*p,N+1,p):
            if spf[m]==m: spf[m]=p
def fac(m):
    d={}
    while m>1:
        p=spf[m]; d[p]=d.get(p,0)+1; m//=p
    return d
def crt_sets(parts):
    # parts: list of (q, residues); return list of residues mod Q
    Q=1; R=[0]
    for q,rs in parts:
        newR=[]
        inv=pow(Q,-1,q) if Q>1 else 0
        for a in R:
            for b in rs:
                # x = a + Q*t, x = b mod q
                t=((b-a)*inv)%q if Q>1 else b
                newR.append(a+Q*t if Q>1 else b)
        Q*=q; R=newR
    return Q,R
def lucas_ok(j,n,p):
    while j:
        if j%p>n%p: return False
        j//=p; n//=p
    return True
lowsol=[]; fullsol=[]
for n in range(8,N+1):
    parts=[]; primes=[]
    b3=0
    for k in range(3):
        for p,e in fac(n-k).items():
            if p>=5:
                parts.append((p**e, list(range(k+1)))); primes.append(p)
            if p==3: b3=e; k3=k
    if b3>=2 and len(sys.argv)<3:
        parts.append((3**b3, list(range(k3+1)))); primes.append(3)
    # group by number to reduce: just CRT all, but cap size
    Q,R=crt_sets(parts)
    for r in R:
        j=r
        while j<=n//2:
            if j>3:
                lowsol.append((n,j))
                if all(lucas_ok(j,n,p) for p in primes): fullsol.append((n,j))
            j+=Q
print("low-digit-only solutions:",len(lowsol)); print(lowsol[:80])
print("full Lucas (p>=3 dividing C(n,3)):",fullsol)
