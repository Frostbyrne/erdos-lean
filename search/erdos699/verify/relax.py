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
  sols=viol=0
  for n in range(8,N+1):
    comps=[]
    for r in range(3):
        for p,e in fac(n-r).items():
            if p>=q0: comps.append((p**e,r))
    A=B=C=1
    for q,r in comps:
        if r==0:A*=q
        elif r==1:B*=q
        else:C*=q
    T0,T1,T2=n//A,(n-1)//B,(n-2)//C
    for j in range(4,n//2+1):
        k=n-j; B0=B1=C0=C1=C2=1; ok=True
        for q,r in comps:
            j0=j%q
            if j0>r: ok=False;break
            assert (k%q)==r-j0
            if r==1:
                if j0==0:B0*=q
                else:B1*=q
            elif r==2:
                [C0,C1,C2]  # noqa
                if j0==0:C0*=q
                elif j0==1:C1*=q
                else:C2*=q
        if not ok: continue
        sols+=1; d=k-j; bad=[]
        # divisibilities
        for mod,val in [(A,j),(A,k),(B0,j),(B0,k-1),(B1,j-1),(B1,k),(C0,j),(C0,k-2),(C1,j-1),(C1,k-1),(C2,j-2),(C2,k)]:
            if val%mod: bad.append('div')
        x=j//(A*B0*C0); y=k//(A*B1*C2)
        if T0!=B0*C0*x+B1*C2*y: bad.append('i')
        if not (T1*B1>A*C0 and T1*B0>A*C2 and T2*C1*C2>A*B0 and T2*C0*C1>A*B1): bad.append('ii4')
        if not T1*T2*C1>A*A: bad.append('ii')
        if not T0*T0*T1>n: bad.append('ii-final')
        if d==0 and B!=1: bad.append('d0')
        if d>0:
            if (A*A*B*C0*C2)*4 and (j*k)%(A*A*B*C0*C2): bad.append('iii-div')
            if d%(A*C1): bad.append('iii-AC1')
            if n%2==0 and 8*A**3*B*C>d*(n*n-d*d): bad.append('iii')
            if n%2==0 and 12*A**3*B*C>n**3/3**0.5*(1+1e-12): bad.append('iii-max')
        if bad: viol+=1; print('VIOL',q0,n,j,bad)
  print('q0',q0,'N',N,'relaxed solutions',sols,'violations',viol)
