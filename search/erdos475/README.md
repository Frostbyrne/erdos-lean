# Erdős Problem 475 (Graham's rearrangement conjecture): exhaustive verification for small primes

Conjecture ([Erdős #475](https://www.erdosproblems.com/475), Graham 1971): for a prime p, every
A ⊆ F_p \ {0} has an ordering a_1, …, a_t whose partial sums a_1, a_1+a_2, …, a_1+⋯+a_t are pairwise
distinct.

- **Already proved:** for |A| ≤ 12 (Costa–Pellegrini [CoPe20], as cited on the problem page), for |A| ≥ p−3 (Hicks–Ollis–Schmitt), and for all
  *sufficiently large* p, by combining the small-, medium-, large- and very-large-set theorems of 2024–2026.
  None of those has an explicit threshold.
- **Open for small primes:** only 13 ≤ |A| ≤ p−4, which first occurs at p = 17.

## Result

**The conjecture holds for every prime p ≤ 43.** Every A ⊆ F_p \ {0} with 13 ≤ |A| ≤ p−4 has a valid
ordering, so with the known cases, every A of every size works.

| p | Classes checked (13 ≤ t ≤ p−4) | Exact Burnside count | Failures | Where |
|---|---:|---:|---:|---|
| 17, 19, 23 | all sizes | matches | 0 | local |
| 29 | 6,847,424 | 6,847,424 | 0 | local |
| 31 | 29,321,201 | 29,321,201 | 0 | local |
| 37 | 1,846,608,386 | 1,846,608,386 | 0 | [Actions run 48192383881](https://github.com/Frostbyrne/erdos-lean/actions/runs/48192383881), 16 shards |
| 41 | 27,259,817,918 | 27,259,817,918 | 0 | [Actions run 48549622792](https://github.com/Frostbyrne/erdos-lean/actions/runs/48549622792), 512 shards (D = 22) |
| 43 | 104,300,983,649 | 104,300,983,649 | 0 | [Actions run 48610038910](https://github.com/Frostbyrne/erdos-lean/actions/runs/48610038910), 2,048 shards in 256 jobs |

We could find no previously reported exhaustive prime-by-prime verification. Archdeacon–Dinitz–Mattern–Stinson
made computer checks of the related Alspach conjecture in small cyclic groups.

## Method (`g475.c`)

1. **Reduce to one set per orbit.** Multiplying A by a unit preserves validity. Take a generator g, encode
   A as a bitmask over discrete logs, and multiplication by g^j becomes a cyclic rotation. So checking one
   representative per binary necklace of length p−1 suffices. The necklaces come from FKM (Ruskey)
   generation, pruned to 13 ≤ t ≤ p−4.
2. **Search each set.** Up to 64 randomized greedy attempts. Then randomized DFS with restarts (budget 2000
   nodes, up to 20,000 restarts), and finally an exhaustive DFS. The exhaustive fallback was never needed.
   A set the search can't order is printed as COUNTEREXAMPLE or UNDECIDED; neither appeared.
3. **Completeness.** The number of necklaces generated per p, summed over shards, equals the exact
   Burnside count Σ_t (1/n) Σ_{d|gcd(n,t)} φ(d)·C(n/d, t/d).
4. **Negative control (every CI job).** A variant that also forbids partial sum 0 must reject exactly the
   classes whose sum is 0. For p = 17 it reports 260 failures, and an independent Python orbit enumeration
   finds 260 zero-sum classes.

## Independent verification

A separate agent audited the method and confirmed it:
- **Reduction, generation and sharding** reviewed for correctness. Dumping every representative at
  p = 19, with 1 shard and with 4, gives exactly the 14,601 unit orbits found by brute force.
- **Every returned ordering** was re-checked for p ≤ 23 (4,115, 14,601 and 190,745 of them). None was bad.
- **An independent Python checker** (orbits by direct multiplication, no necklaces) matched the Burnside
  counts for every t at p = 17, 19 and 23. A random sample of 3,000 sets each at p = 29, 31 and 37 had no
  failures.
- **The p = 37 artifacts were re-summed** to exactly 1,846,608,386.

### p = 41 audit

A second independent agent audited the p = 41 run:
- **Shards:** all 512 present exactly once. Each has failures = 0 and dfs_needed = 0, and the total equals
  Burnside exactly.
- **Provenance:** the run's commit has the same `g475.c` as the current file, and the logs confirm the
  arguments (p = 41, t = 13–37, D = 22, NS = 512).
- **Sharding:** the partition was re-checked by dumping every representative at p = 29 with the production
  settings and canonicalising it. The 6,847,424 orbits were all distinct and complete, with none duplicated.
- **Spot check:** an independent Python solver verified 2,437 sets at p = 41 (random sets, arithmetic
  progressions, intervals, symmetric sets and zero-sum sets) with no failures.

### p = 43 audit

Audited on 2026-12-14 by a separate agent (the monitor session), which did not run the search:
- **Shards:** all 2,048 present exactly once, all with the header p = 43, g = 3, t = 13–39. Each has
  failures = 0 and dfs_needed = 0, and the total, 104,300,983,649, equals the exact Burnside count.
- **Provenance:** `g475.c` at the run's commit (804464d) is identical to the current file.
- **Spot check:** an independent Python solver (randomised greedy, then budgeted DFS) ordered 1,608 sets at
  p = 43 and re-checked every ordering: 1,500 random sets with 13 ≤ |A| ≤ 39, plus arithmetic progressions
  with differences 1, 2 and 5 and further random sets for each size. None failed. A first version of this
  checker reported unresolved sets because of a bug (its DFS budget was shared across all sets); the
  corrected version resolved every set.

Earlier p = 41 attempts with shallow sharding (D = 8) were unbalanced, hit the 30-minute job limit and were
cancelled. They are not counted.

## Limitations

- This is a finite verification. The orderings are found by search, but they aren't stored as a
  certificate. Re-running `g475` with identical arguments reproduces them; the RNG state carries across sets within a shard.
- Not Lean-certified.
- Produced by an AI agent (Claude).
