#!/usr/bin/env python3
"""Cross-check e699ext's factor-derived A, B, C (S-parts of n, n-1, n-2) against verify.py's
independent pure-Python factorization.  Usage: partscheck.py N nshards shard"""
import sys, subprocess, re, os
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
from verify import factor
N, k, s = sys.argv[1:4]
out = subprocess.run([os.path.join(here, "e699ext"), "-N", N, "-nshards", k, "-shard", s, "-v"], capture_output=True, text=True).stdout
def Spart(x, n_mod):
    f = factor(x, {}); r = 1
    for p, e in f.items():
        if p >= 5 or (p == 3 and e >= 2): r *= p ** e
    return r
bad = 0; cnt = 0
for n, A, B, C in re.findall(r"^PARTS n=(\d+) A=(\d+) B=(\d+) C=(\d+)", out, re.M):
    n, A, B, C = map(int, (n, A, B, C)); cnt += 1
    if (Spart(n, 0), Spart(n - 1, 1), Spart(n - 2, 2)) != (A, B, C): bad += 1; print("MISMATCH", n)
print("partscheck: %d candidates, %d mismatches -> %s" % (cnt, bad, "PASS" if bad == 0 and cnt > 0 else "FAIL"))
