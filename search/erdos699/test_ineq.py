# Test inequalities (i) T0 >= B0C0+B1C2, (ii) T0^2 T1 > n, (iii) (n-1)(n-2)/(T1T2) <= 0.3849 T0^3 if d>0
# on relaxed systems S = primes >= q0 (all residue conditions), brute force.
import sys
def fac(m):
    d={};p=2
    while p*p<=m:
        while m%p==0: d[p]=d.get(p,0)+1; m//=p
        p+=1
    if m>1: d[m]=d.get(m,0)+1
    return d
N=int(sys.argv[1])
for q0 in [5,7,11,13]:
    cnt=0;bad=0
    for n in range(8,N+1):
        F=[fac(n-r) for r in range(3)]
        comps=[]  # (pe, r)
        for r in range(3):
            for p,e in F[r].items():
                if p>=q0: comps.append((p**e,r))
        A=1;B=1;C=1
        for pe,r in comps:
            if r==0:A*=pe
            elif r==1:B*=pe
            else:C*=pe
        T0,T1,T2=n//A,(n-1)//B,(n-2)//C
        for j in range(4,n//2+1):
            k=n-j; ok=True; B0=B1=C0=C1=C2=1
            for pe,r in comps:
                j0=j%pe
                if j0>r or (k%pe)!=r-j0: ok=False;break
                if r==1:
                    if j0==0:B0*=pe
                    else:B1*=pe
                if r==2:
                    if j0==0:C0*=pe
                    elif j0==1:C1*=pe
                    else:C2*=pe
            if not ok: continue
            cnt+=1
            c1= T0>=B0*C0+B1*C2
            c2= T0*T0*T1>n
            d=k-j
            c3= (d==0 and B*C0*C2==1) or (d>0 and (n-1)*(n-2)<=(0.3849/4/(2 if n%2==0 else 1))*T0**3*T1*T2*(1+1e-12))
            if not(c1 and c2 and c3): bad+=1; print("VIOLATION",q0,n,j,c1,c2,c3)
    print("q0",q0,"solutions",cnt,"violations",bad)
