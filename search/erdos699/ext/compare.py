#!/usr/bin/env python3
"""Control (c): compare e699ext (d-form + CRT) against brute.py (direct j-form) for n <= N, no filter.
Usage: compare.py N mode   (mode: true | no3 | pmin=P)"""
import sys, subprocess, re, os
N, mode = sys.argv[1], sys.argv[2]
here = os.path.dirname(os.path.abspath(__file__))
cargs = [os.path.join(here, "e699ext"), "-N", N, "-filter", "none"]
bargs = [sys.executable, os.path.join(here, "brute.py"), N]
if mode == "no3": cargs += ["-no3"]; bargs += ["5"]
elif mode.startswith("pmin="): P = mode[5:]; cargs += ["-pmin", P]; bargs += [P]
c = subprocess.run(cargs, capture_output=True, text=True).stdout
b = subprocess.run(bargs, capture_output=True, text=True).stdout
cs = {(int(m[0]), int(m[1])) for m in re.findall(r"^LOWDIGIT n=(\d+) j=(\d+)", c, re.M)}
bs = {(int(m[0]), int(m[1])) for m in re.findall(r"^LOWDIGIT (\d+) (\d+)", b, re.M)}
cfull = {(int(m[0]), int(m[1])) for m in re.findall(r"^LOWDIGIT n=(\d+) j=(\d+) d=\d+ kummer_full=1", c, re.M)}
bfull = {(int(m[0]), int(m[1])) for m in re.findall(r"^FULL (\d+) (\d+)", b, re.M)}
print("mode=%s N=%s  e699ext=%d  brute=%d  only_e699ext=%d  only_brute=%d" % (mode, N, len(cs), len(bs), len(cs - bs), len(bs - cs)))
print("  kummer-full (C, n<=1200) = %d   direct-gcd (brute, n<=1200) = %d   kummer-full all n = %d" % (len({x for x in cfull if x[0] <= 1200}), len(bfull), len(cfull)))
ok = cs == bs and {x for x in cfull if x[0] <= 1200} == bfull
print("  sample:", sorted(cs)[:8])
print("CONTROL_C", mode, "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
