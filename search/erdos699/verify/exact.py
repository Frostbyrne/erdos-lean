import sys
from math import comb, gcd
N=int(sys.argv[1]); pmin=int(sys.argv[2])
bad=[]
for n in range(8,N+1):
    c3=comb(n,3)
    for j in range(4,n//2+1):
        g=gcd(c3,comb(n,j))
        while g%2==0: g//=2
        if pmin==5:
            while g%3==0: g//=3
        if g==1: bad.append((n,j))
print(N,pmin,bad)
