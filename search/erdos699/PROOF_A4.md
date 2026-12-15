# Erdős #699, case i = 3: the A^4 bound

This proof builds on [`PROOF.md`](PROOF.md) and uses its notation. Assume 4 | n and k = n − j ≥ j ≥ 4. Let
T1 ∈ {1,3} and T2 ∈ {2,6} be the parts of n−1 and n−2 coming from primes outside S, and set τ = T1·T2.

**Theorem.** Any i = 3 counterexample satisfies A^4 ≤ τ²·T1·n^4 / (64 (n−1)^3) ≤ (27/16)·n·(n/(n−1))^3.
If 3 | n, it satisfies A^4 ≤ n^4/(16(n−1)^3). In particular A = O(n^{1/4}).

```
I did not close the case. I proved three new things. (1) The odd-part bound improves from A^3 <= 0.3n to A^4 <= (27/16)·n·(n/(n-1))^3, so A = O(n^{1/4}). (2) There is an exact one-variable reformulation of the low-digit system. (3) Every piece of the B and C splits has a forced minimum size, so B and C each have at least 2 distinct prime factors.

Notation and assumptions are those of PROOF.md: 4 | n, k = n - j >= j >= 4, d = k - j, j = A·B0·C0·x, j-1 = B1·C1·u, j-2 = C2·w, k = A·B1·C2·y, k-1 = B0·C1·v, k-2 = C0·z, tau = T1·T2.

(1) Reformulation (*). The low-digit system has a solution j exactly when there is an even d with 0 < d <= n-8 such that
- A | d,
- B | d^2 - 1,
- C | d(d^2 - 4).
The split pieces are B0 = gcd(B, d-1), B1 = gcd(B, d+1), C0 = gcd(C, d-2), C1 = gcd(C, d), C2 = gcd(C, d+2).
Proof: B0 | j and B0 | k-1 give B0 | d-1. The other pieces follow the same way. For the converse, j = (n-d)/2, using n ≡ 1 mod B and n ≡ 2 mod C, and every modulus is odd. For p >= 3 the numbers d-2, d, d+2 are pairwise coprime mod p, so each prime power of C goes wholly into one piece. d = 0 would force B = 1.

(2) Two exact identities.
- (I1) A^2·C0·C2·x·y - C1^2·u·v = T1. Proof: jk - (j-1)(k-1) = n-1 = T1·B, then divide by B.
- (I2) B1·u + B0·v = T2·C0·C2. Proof: (j-1) + (k-1) = n-2, then divide by C1.
Together they give A^2·x·y·(B1·u + B0·v) = T2·(T1 + C1^2·u·v).

(3) New bound on A. By AM-GM, B1·u + B0·v >= 2·sqrt(B·u·v). Also B·C1^2·u·v = (j-1)(k-1) <= (n-2)^2/4. Since x, y, u, v >= 1 and B = (n-1)/T1:
- 2·A^2·sqrt(B) <= tau·(1 + (n-2)^2/(4(n-1))) = tau·n^2/(4(n-1)).
- Hence A^4 <= tau^2·T1·n^4/(64(n-1)^3).
- Since tau^2·T1 <= 108, this is A^4 <= (27/16)·n·(n/(n-1))^3.
- If 3 | n then T1 = 1 and tau = 2, which gives A^4 <= n^4/(16(n-1)^3).
- In terms of T0 = n/A, roughly A^3 < 1.7·T0, where the old bound gave A^2 < 0.3·T0.
- The new bound beats A^3 <= 0.3n once n > about 2.4e6. At n = 1e18 it gives A < 3.8e4 instead of 6.7e5.
- Under the new filter there are 150,369 candidates up to 1e18 (the old filter had 4,173,061), 844,274 up to 1e21 and 4,760,569 up to 1e24. Extending the 1e18 search toward 1e24 is now a feasible follow-up, limited only by factoring roughly 80-bit numbers.
```

## Verification

A separate adversarial agent re-derived the reformulation (*), the identities I1 and I2, the AM–GM step and
the final bound, including how the prime 3 enters A, B, C and T. Its verdict was CONFIRMED. It also tested
the identities with its own code: every even n from 8 to 2600, under 8 prime-set modes (10,376
configurations, 110,489 solutions), produced 0 failures, and the worst bound ratio was 0.25.

It corrected two side remarks, neither of which the bound depends on:
- The new bound beats the PROOF.md bound for every n ≥ 692, not only from about 2.4·10^6.
- At n = 10^18 the bound gives A ≤ 36,042.

The piece-size lemmas and the 2-adic remark from the same derivation were **not** verified and are not
used anywhere.
