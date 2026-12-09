# Erdős Problem 475 (Graham's rearrangement conjecture): exhaustive verification for small primes

Conjecture ([Erdős #475](https://www.erdosproblems.com/475), Graham 1971): for a prime p, every
A ⊆ F_p \ {0} has an ordering a_1, …, a_t whose partial sums a_1, a_1+a_2, …, a_1+⋯+a_t are pairwise
distinct.

- **Already proved:** for |A| ≤ 12 (Costa–Pellegrini), for |A| ≥ p−3 (Hicks–Ollis–Schmitt), and for all
  *sufficiently large* p, by combining the small-, medium-, large- and very-large-set theorems of 2024–2026.
  None of those has an explicit threshold.
- **Open for small primes:** only 13 ≤ |A| ≤ p−4, which first occurs at p = 17.

## Result

**The conjecture holds for every prime p ≤ 37.** Every A ⊆ F_p \ {0} with 13 ≤ |A| ≤ p−4 has a valid
ordering, so with the known cases, every A of every size works.

| p | Classes checked (13 ≤ t ≤ p−4) | Exact Burnside count | Failures | Where |
|---|---:|---:|---:|---|
| 17, 19, 23 | all sizes | matches | 0 | local |
| 29 | 6,847,424 | 6,847,424 | 0 | local |
| 31 | 29,321,201 | 29,321,201 | 0 | local |
| 37 | 1,846,608,386 | 1,846,608,386 | 0 | [Actions run 48192383881](https://github.com/Frostbyrne/erdos-lean/actions/runs/48192383881), 16 shards |
| 41 | 27,259,817,918 expected | | | in progress |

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

## Limitations

- This is a finite verification. The orderings are found by search, but they aren't stored as a
  certificate. Re-running `g475` reproduces them deterministically.
- Not Lean-certified.
- Produced by an AI agent (Claude).
