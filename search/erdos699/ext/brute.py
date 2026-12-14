#!/usr/bin/env python3
"""Independent brute force for control (c).
For every n = 0 mod 4, 8 <= n <= N, and every j in [4, n/2], test the j-form low-digit
system of PROOF.md Lemma 1 directly (no d-reformulation, no CRT, sieve factoring):
  for each S-prime power q || n-r (r = 0,1,2):  j mod q in {0,...,r}.
S = primes >= 5 dividing n(n-1)(n-2), plus 3 if 9 | one of them   (mode 'true')
S = primes >= max(5,pmin)                                          (mode 'pmin P' / 'no3' = pmin 5)
Prints 'LOWDIGIT n j' for each solution, and for n <= GCDMAX also checks the definition directly:
gcd(C(n,3), C(n,j)) has no prime factor in S  (via math.comb), printing 'FULL n j'.
Usage: brute.py N [pmin]"""
import sys, math
import numpy as np
N = int(float(sys.argv[1])); PMIN = int(sys.argv[2]) if len(sys.argv) > 2 else 3
GCDMAX = 1200
spf = np.arange(N + 1, dtype=np.int64)
for p in range(2, int(N ** 0.5) + 1):
    if spf[p] == p:
        blk = spf[p * p::p]; m = blk == np.arange(p * p, N + 1, p); blk[m] = p; spf[p * p::p] = blk
def fac(x):
    d = {}
    while x > 1:
        p = int(spf[x]); d[p] = d.get(p, 0) + 1; x //= p
    return d
def inS(p, e):
    if p >= 5: return p >= PMIN
    return p == 3 and e >= 2 and PMIN <= 3
nlow = 0; nfull = 0
for n in range(8, N + 1, 4):
    comps = []; Sp = []
    for r in range(3):
        for p, e in fac(n - r).items():
            if inS(p, e): comps.append((p ** e, r)); Sp.append(p)
    j = np.arange(4, n // 2 + 1, dtype=np.int64)
    ok = np.ones(len(j), dtype=bool)
    for q, r in comps:
        ok &= (j % q) <= r
    for jj in j[ok]:
        nlow += 1; print("LOWDIGIT", n, int(jj))
    if n <= GCDMAX:
        c3 = math.comb(n, 3)
        for jj in range(4, n // 2 + 1):
            g = math.gcd(c3, math.comb(n, jj))
            if all(g % p for p in Sp):
                nfull += 1; print("FULL", n, jj)
                assert ok[jj - 4], "full solution not in low-digit system"
print("SUMMARY N=%d pmin=%d lowdigit=%d full(n<=%d)=%d" % (N, PMIN, nlow, GCDMAX, nfull))
