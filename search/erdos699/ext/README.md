# Erdős #699, case i = 3: exhaustive search extension (target n ≤ 10^24)

The goal is to extend the computer check in `~/erdos-lean/search/erdos699/PROOF.md` from 10^18 to 10^24. PROOF.md's check covers n ≤ 10^18 with the filter A^3 ≤ 2.4n. This search uses the **unproven** bound A^4 ≤ (27/16)·n·(n/(n−1))^3 only as a candidate filter. The filter it actually applies is the looser A^4 ≤ 2n. That is a safe superset for n ≥ 20, and the controls cover the small n separately.

**Conditionality.** A clean result at 10^24 proves "no i = 3 counterexample with n ≤ 10^24" only if the A^4 bound holds. That bound is the new claim in `../699_close.json` (entry 1). Without the bound, the result still covers every n ≤ 10^24 with A^4 ≤ 2n. The old proven filter A^3 ≤ 2.4n has 418,643,628 candidates up to 10^24. `-filter old` supports that run, but it would take roughly 290 CPU-hours.

## What is searched (`e699ext.c`)

Candidates are n = 2^a·m with a ≥ 2, m odd, 8 ≤ n ≤ N, and A^4 ≤ 2n. Here A is the S-part of n: m with one factor 3 removed when 3 || m. All of this uses exact `unsigned __int128` arithmetic. Floor-division forms avoid overflow: A^3 ≤ ⌊2n/A⌋, and 5A^2 ≤ ⌊12n/A⌋ for the old filter.

For each candidate:
1. Fully factor n−1 and n−2 using GMP. The method is trial division below 4096, then Pollard–Brent rho. Every factorization is multiplied back and checked against the original.
2. Form S: primes p ≥ 5 dividing n(n−1)(n−2), plus 3 if 9 divides one of them. Then form A, B, C, the S-parts of n, n−1, n−2. The program asserts the structure from PROOF.md: T1 = (n−1)/B ∈ {1,3}, T2 = (n−2)/C ∈ {2,6}, and not both contain 3.
3. Solve the low-digit system of PROOF.md Lemma 1 in the variable d = k − j = n − 2j. It needs d even, 0 ≤ d ≤ n−8, A | d, and:
   - d ≡ ±1 mod every S-prime power q ‖ n−1;
   - d ≡ 0 or ±2 mod every S-prime power q ‖ n−2.

   This is an elementary re-parametrisation of Lemma 1. With n ≡ r mod q and q odd, the conditions j mod q ∈ {0..r} map one-to-one onto these d-residue sets. This equals claim (*), except that d = 0 is also allowed, which gives a superset. The program enumerates every combination of residue choices by CRT, using mpz. To keep the work small, it CRT-enumerates a greedy subset of prime powers with the best log q / log(#choices) ratio until A·Q > n. Each residue class then has at most one even d in range. The remaining prime powers are tested directly on that d. The search is exhaustive over all residue choices.
4. For every low-digit solution, check the exact Kummer condition v_p(C(n,j)) = 0 for all p ∈ S, using no-carry digit addition. Print the result, then confirm it independently with `verify.py n j`.

**Primality argument.** For x < 3,317,044,064,679,887,385,961,981 (≈ 3.3·10^24), a strong probable-prime test to the first 13 prime bases (2..41) is deterministic (Sorenson–Webster 2015, ψ13). The program runs that test and also GMP's `mpz_probab_prime_p(x,25)` (BPSW + MR) on every number, and aborts if they disagree. All numbers factored here are below 10^24, so every primality decision is proved. The summary field `nondet_primality` counts any numbers above the bound, which only occur if N > 3.3·10^24, and must be 0. Below 4096² = 16,777,216, a cofactor left after trial division is prime by construction.

## Sharding

Candidates are numbered in a fixed enumeration order. Shard s of k takes the indices ≡ s mod k, which spreads the load evenly. Each SUMMARY line includes the global candidate count plus XOR and SUM hashes of that shard's candidate list. `aggregate.py` checks that the shards are complete and pairwise distinct, and that the combined hashes and count equal those of a single `-count` enumeration. It then re-verifies any LOWDIGIT line with `verify.py`.

## Files

| file | role |
|---|---|
| `e699ext.c` | search. `-N 1e24 [-filter new\|old\|none] [-no3 \| -pmin P] [-shard i -nshards k] [-count] [-v]` |
| `brute.py` | independent j-form brute force (sieve factoring, loop over every j, direct `math.comb` gcd for n ≤ 1200) |
| `compare.py` | control (c): exact set equality between e699ext and brute.py solutions |
| `countcheck.py` | independent Python candidate count |
| `partscheck.py` | checks e699ext's A, B, C against pure-Python factoring (rho + MR) |
| `verify.py` | independent exact verifier for a reported (n, j); `--selftest` checks it against `math.comb` gcd on 38,612 pairs |
| `aggregate.py` | combines shard outputs and checks completeness and consistency |
| `ci/e699ext.yml` | GitHub Actions workflow (copy into `.github/workflows/`) |

Build with `gcc -O2 -Wall -o e699ext e699ext.c -lgmp -lm`. On GitHub runners, `apt-get install libgmp-dev` first.

## Local results (2026-12-14, nice 19, one core)

- **Control (a).** `-no3 -filter none -N 2e5` gives LOWDIGIT solutions at exactly n = 28, 244, 2188, 19684, 177148, each with d = 0 and j = n/2. Under true S, `verify.py` rejects each one because 3 divides the gcd.
- **Control (b).** `-filter old -N 1e18` gives candidates = 4,173,061 and lowdigit_solutions = 0, which exactly matches `/tmp/e699/run1e18.txt`. That took 760 CPU-seconds, with nondet_primality = 0. The output is in `control_b_1e18_old.txt`.
- **New filter, N = 10^18.** Run as 3 shards and aggregated: 157,104 candidates, 0 solutions, 26 CPU-seconds. The aggregate check reported COMPLETE_CONSISTENT, and it correctly flags a run with a shard missing.
- **Old filter at 10^24.** There are 418,643,628 candidates, which is too many for this budget, roughly 290 CPU-hours.
- **Control (c).** `compare.py` showed identical (n, j) solution sets with no filter for:
  - true S, n ≤ 10^5: 0 = 0
  - no3, n ≤ 10^5: 4 = 4
  - pmin=13, n ≤ 10^5: 279 = 279
  - pmin=7, 11, 13 for n ≤ 2·10^4: 18, 73, 231

  In the relaxed systems, the Kummer-full subset equals the direct `math.comb` gcd result for n ≤ 1200, for example 119 = 119 at pmin=13.
- **True S without filter, n ≤ 2·10^6.** 499,999 candidates, 0 solutions, matching i3.py.
- **Candidate counts (new filter A^4 ≤ 2n).** C and `countcheck.py` agree: 157,104 at 10^18, 882,685 at 10^21, 4,961,570 at 10^24.
- **partscheck.** 249 candidates near 10^24 (shard 11/20000), 0 mismatches in A, B, C.
- **Cost.** A 1/2000 sample at 10^24 (2,481 candidates) took 6.1 s, about 2.46 ms per candidate, mostly rho. The full 10^24 run is about 12,200 CPU-seconds, roughly 3.4 CPU-hours locally.

## CI plan (≤ 2 concurrent jobs, 25-minute limit, 4 vCPU)

The plan is 64 shards: 16 matrix jobs × 4 shards each, one process per vCPU, with `max-parallel: 2`.

- **Per job.** Each shard is about 77.5k candidates, about 190 s locally. Even if the runner is 2–3× slower, that is about 10 minutes per job.
- **Wall time.** Controls take about 10 minutes, as one job. Then 8 waves of 2 search jobs at 6–10 minutes each, then the aggregate job. Total is roughly 1.5 hours.
- **Controls job.** It runs (a); (b) as 4 parallel shards, about 4 minutes; (c); partscheck; and the verify self-test.
- **Aggregate job.** Pass requires `AGGREGATE COMPLETE_CONSISTENT` with `lowdigit=0`.
