#!/usr/bin/env python3
"""Independent exact verifier for a reported (n, j) (pure Python integers; shares no code with e699ext.c).
Decides whether gcd(C(n,3), C(n,j)) is a power of 2, i.e. whether (n, j) is a genuine
counterexample to Erdos #699 with i = 3, via Kummer/Legendre: v_p(C(n,j)) = (s_p(j)+s_p(n-j)-s_p(n))/(p-1)
for every odd prime p | C(n,3).  For n <= 5000 it also evaluates the gcd with math.comb directly.
Usage: verify.py n j     |   verify.py --selftest"""
import sys, math, random
def is_prime(x):
    if x < 2: return False
    for p in (2,3,5,7,11,13,17,19,23,29,31,37,41):
        if x % p == 0: return x == p
    d, s = x - 1, 0
    while d % 2 == 0: d //= 2; s += 1
    # bases 2..41: deterministic below 3.317e24 (Sorenson-Webster); add random bases above
    bases = [2,3,5,7,11,13,17,19,23,29,31,37,41] + ([random.randrange(2, x - 1) for _ in range(40)] if x >= 3317044064679887385961981 else [])
    for a in bases:
        y = pow(a, d, x)
        if y in (1, x - 1): continue
        for _ in range(s - 1):
            y = y * y % x
            if y == x - 1: break
        else: return False
    return True
def rho(n):
    if n % 2 == 0: return 2
    while True:
        c = random.randrange(1, n); f = lambda v: (v * v + c) % n
        x = y = random.randrange(2, n); d = 1
        while d == 1:
            x = f(x); y = f(f(y)); d = math.gcd(abs(x - y), n)
        if d != n: return d
def factor(n, out):
    if n == 1: return
    for p in range(2, 1000):
        while n % p == 0: out[p] = out.get(p, 0) + 1; n //= p
    stack = [n] if n > 1 else []
    while stack:
        x = stack.pop()
        if is_prime(x): out[x] = out.get(x, 0) + 1; continue
        d = rho(x); stack += [d, x // d]
    return out
def digsum(x, p):
    s = 0
    while x: s += x % p; x //= p
    return s
def vp_binom(n, j, p): return (digsum(j, p) + digsum(n - j, p) - digsum(n, p)) // (p - 1)
def odd_primes_of_C3(n):
    # odd primes dividing C(n,3) = n(n-1)(n-2)/6, using exact valuations
    fs = {}
    for r in range(3): factor(n - r, fs)
    fs[2] = fs.get(2, 0) - 1; fs[3] = fs.get(3, 0) - 1
    return sorted(p for p, e in fs.items() if p > 2 and e > 0)
def verdict(n, j):
    assert 4 <= j <= n // 2
    S = odd_primes_of_C3(n)
    bad = [p for p in S if vp_binom(n, j, p) > 0]
    return S, bad
if __name__ == "__main__":
    if sys.argv[1] == "--selftest":
        cnt = 0
        for n in range(8, 400):
            c3 = math.comb(n, 3)
            for j in range(4, n // 2 + 1):
                g = math.gcd(c3, math.comb(n, j))
                while g % 2 == 0: g //= 2
                S, bad = verdict(n, j)
                assert (g == 1) == (not bad), (n, j); cnt += 1
        print("selftest PASS on", cnt, "pairs (n < 400)"); sys.exit(0)
    n, j = int(sys.argv[1]), int(sys.argv[2])
    S, bad = verdict(n, j)
    print("n=%d j=%d  S=%s" % (n, j, S if len(S) < 30 else str(S[:30]) + "..."))
    if n <= 5000:
        g = math.gcd(math.comb(n, 3), math.comb(n, j))
        while g % 2 == 0: g //= 2
        print("direct gcd odd part =", g)
    if bad: print("NOT a counterexample: p | gcd for p in", bad)
    else: print("GENUINE COUNTEREXAMPLE: gcd(C(n,3),C(n,j)) is a power of 2")
