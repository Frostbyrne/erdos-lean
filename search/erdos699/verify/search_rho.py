import sys
N=int(sys.argv[1]); FULL=len(sys.argv)>2
def oddA(m):
    # A = m with the 3-part removed iff v3(m)==1
    if m%3==0 and (m//3)%3!=0: return m//3
    return m
cands=[]
a=2
while (1<<a)<=N:
    pa=1<<a; m=1
    while m*pa<=N:
        A=oddA(m)
        if 5*A**3<=12*m*pa and m*pa>=8: cands.append(m*pa)
        if m*m>65*pa+100: break   # A>=m/3 => A^3>=m^3/27 > 2.4 pa m when m^2>64.8 pa
        m+=2
    a+=1
print("N",N,"candidates",len(cands))
if not FULL: sys.exit()
import random
def isprime(n):
    if n<2: return False
    for p in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n%p==0: return n==p
    d=n-1;s=0
    while d%2==0: d//=2;s+=1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37):
        x=pow(a,d,n)
        if x in (1,n-1): continue
        for _ in range(s-1):
            x=x*x%n
            if x==n-1: break
        else: return False
    return True
def rho(n):
    from math import gcd
    if n%2==0: return 2
    while True:
        c=random.randrange(1,n); x=y=random.randrange(2,n); d=1
        while d==1:
            x=(x*x+c)%n; y=(y*y+c)%n; y=(y*y+c)%n; d=gcd(abs(x-y),n)
        if d!=n: return d
def fac(x,d=None):
    if d is None: d={}
    for p in (2,3,5,7,11,13):
        while x%p==0: d[p]=d.get(p,0)+1; x//=p
    if x==1: return d
    if isprime(x): d[x]=d.get(x,0)+1; return d
    f=rho(x); fac(f,d); fac(x//f,d); return d
def egcd_inv(a,m): return pow(a,-1,m)
sols=0; work=0
for n in sorted(cands):
    if n<8: continue
    m=n
    while m%2==0: m//=2
    A=oddA(m)
    comps=[]
    for r in (1,2):
        for p,e in fac(n-r).items():
            if p>=5 or (p==3 and e>=2): comps.append((p**e,r))
    comps.sort(reverse=True)
    if comps:
        L,rL=comps[0]; rest=comps[1:]
        M=A*L; starts=[]
        for t in range(rL+1):  # j==0 mod A, j==t mod L
            j0=(t*A*pow(A,-1,L))%M if A>1 else t%M
            # solve j==0 mod A, j==t mod L
            j0=(A*(((t)*pow(A,-1,L))%L))%M
            starts.append(j0)
    else:
        M=A; rest=[]; starts=[0]
    for s in starts:
        j=s
        while j<=n//2:
            work+=1
            if j>=4 and all(j%q<=r for q,r in rest):
                sols+=1; print("SOL",n,j)
            j+=M
print("lowdigit solutions",sols,"j-tested",work)
