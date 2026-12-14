#!/usr/bin/env python3
"""Combine shard outputs of e699ext and check completeness/consistency.
Usage: aggregate.py BINARY N FILTER NSHARDS out1.txt out2.txt ...
Checks: every shard 0..NSHARDS-1 present exactly once with matching N/filter/global count; no FATAL;
sum of shard candidates == global count; XOR/SUM hashes of shard candidate sets equal those of a single
-count enumeration (so the shards partition the candidate set exactly).  Every LOWDIGIT line is re-verified
with verify.py.  Exit 0 iff complete & consistent; prints totals."""
import sys, re, subprocess, os
here = os.path.dirname(os.path.abspath(__file__))
binary, N, filt, k = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4])
files = sys.argv[5:]
sums = {}; low = []; fatal = []
for f in files:
    t = open(f).read()
    fatal += re.findall(r"^FATAL.*", t, re.M)
    low += re.findall(r"^LOWDIGIT n=(\d+) j=(\d+)", t, re.M)
    for line in re.findall(r"^SUMMARY .*", t, re.M):
        d = dict(kv.split("=", 1) for kv in line.split()[1:])
        sh = int(d["shard"].split("/")[0])
        if sh in sums: sys.exit("duplicate shard %d" % sh)
        sums[sh] = d
ok = True
missing = sorted(set(range(k)) - set(sums))
if missing: print("MISSING shards:", missing); ok = False
if fatal: print("FATAL lines:", fatal); ok = False
ref = subprocess.run([binary, "-N", N, "-filter", filt, "-count"], capture_output=True, text=True).stdout
r = dict(kv.split("=", 1) for kv in re.search(r"^SUMMARY .*", ref, re.M).group(0).split()[1:])
cand = sum(int(d["candidates"]) for d in sums.values())
xh = 0; sh_ = 0
for d in sums.values():
    xh ^= int(d["xorhash"], 16); sh_ = (sh_ + int(d["sumhash"], 16)) % 2 ** 64
    if d["N"] != r["N"] or d["filter"] != filt or d["global_candidates"] != r["global_candidates"] or d["shard"].split("/")[1] != str(k):
        print("inconsistent shard header", d); ok = False
if not missing:
    if cand != int(r["global_candidates"]): print("candidate sum mismatch", cand, r["global_candidates"]); ok = False
    if xh != int(r["xorhash"], 16) or sh_ != int(r["sumhash"], 16): print("hash mismatch"); ok = False
nlow = sum(int(d["lowdigit_solutions"]) for d in sums.values()); nfull = sum(int(d["full_solutions"]) for d in sums.values())
nondet = sum(int(d["nondet_primality"]) for d in sums.values()); cpu = sum(float(d["cpu"][:-1]) for d in sums.values())
print("N=%s filter=%s shards=%d/%d candidates=%d (global %s) lowdigit=%d kummer_full=%d nondet_primality=%d cpu=%.0fs"
      % (r["N"], filt, len(sums), k, cand, r["global_candidates"], nlow, nfull, nondet, cpu))
for n, j in low:
    print(subprocess.run([sys.executable, os.path.join(here, "verify.py"), n, j], capture_output=True, text=True).stdout)
print("AGGREGATE", "COMPLETE_CONSISTENT" if ok else "INCOMPLETE_OR_INCONSISTENT")
sys.exit(0 if ok else 1)
