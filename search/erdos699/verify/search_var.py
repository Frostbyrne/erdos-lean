import os
NO3=os.environ.get('NO3')=='1'
NOF=os.environ.get('NOF')=='1'
import sys
N=int(sys.argv[1]); FULL=len(sys.argv)>2
def oddA(m):
    if NO3:
        while m%3==0: m//=3
        return m
    # A = m with the 3-part removed iff v3(m)==1
    if m%3==0 and (m//3)%3!=0: return m//3
    return m
cands=[]
a=2
while (1<<a)<=N:
    pa=1<<a; m=1
    while m*pa<=N:
        A=oddA(m)
        if (NOF or 5*A**3<=12*m*pa) and m*pa>=8: cands.append(m*pa)
        if not NOF and m*m>65*pa+100: break   # A>=m/3 => A^3>=m^3/27 > 2.4 pa m when m^2>64.8 pa
        m+=2
    a+=1
print("N",N,"candidates",len(cands))
if not FULL: sys.exit()
def fac(x):
    d={};p=2
    while p*p<=x:
        while x%p==0: d[p]=d.get(p,0)+1; x//=p
        p+=1 if p==2 else 2
    if x>1: d[x]=d.get(x,0)+1
    return d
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
            if p>=5 or (not NO3 and p==3 and e>=2): comps.append((p**e,r))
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
