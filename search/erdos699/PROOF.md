# Erdős #699, case i = 3: proof

```
THEOREM (case i=3). Let 4 <= j <= n/2. Write n = 2^a·m with m odd. Let A = m/3 if 3 || m, and A = m otherwise. If gcd(C(n,3), C(n,j)) has no prime factor >= 3, then 4 | n (for n >= 35; smaller n are excluded by computation) and
  A^3 <= n^3 / (2√3 (n-1)(n-2)),  so A^3 < 0.3n for n >= 100.
In particular, for n >= 100 the odd part of n is at most 3(0.3n)^{1/3}. A computer check also shows there is no counterexample with n <= 10^18. So for i = 3 the conjecture holds for every odd n, for every n ≡ 2 mod 4, for every n ≡ 0 mod 4 outside a set of size O(N^{1/3} log N) up to N, and for every n <= 10^18.

PROOF. Let k = n-j >= j >= 4. Let S be the set of primes p >= 3 dividing C(n,3). For p >= 5, p is in S iff p | n(n-1)(n-2). Since v3(C(n,3)) = v3(n(n-1)(n-2)) - 1, 3 is in S iff 9 divides one of n, n-1, n-2. Assume no prime of S divides C(n,j). By Kummer there are no carries when adding j + k = n in base p, for each p in S.

Lemma 1. Let p be in S and p^e || n-r with r in {0,1,2}. Then n ≡ r mod p^e and r < p, so the lowest e base-p digits of n are r, 0, ..., 0. With no carries, j ≡ j0 and k ≡ r-j0 mod p^e for some j0 in [0,r].

Definitions. Let A, B, C be the products of p^{v_p(·)} over p in S for n, n-1, n-2. Note: if 3 | m with v3 >= 2, then 3 is in S and A = m. These are odd and pairwise coprime. Set T0 = n/A, T1 = (n-1)/B, T2 = (n-2)/C. Each T_r has only the prime factors 2 and 3, and 3 divides T0·T1·T2 at most once. Split B = B0·B1 and C = C0·C1·C2 by the value of j0. Lemma 1 then gives:
  A | j, k;  B0 | j, k-1;  B1 | j-1, k;  C0 | j, k-2;  C1 | j-1, k-1;  C2 | j-2, k.
Write j = A·B0·C0·x, k = A·B1·C2·y, j-1 = B1·C1·u, k-1 = B0·C1·v, j-2 = C2·w, k-2 = C0·z. All six cofactors are >= 1 because j >= 4.

(i) From n = j + k: T0 = B0C0x + B1C2y >= 2.

(ii) Divide n-1 = j+(k-1) by B0B1: T1B1 = AC0x + C1v > AC0.
     Divide n-1 = (j-1)+k: T1B0 > AC2.
     Divide n-2 = j+(k-2) by C0: T2C1C2 > AB0.
     Divide n-2 = (j-2)+k by C2: T2C0C1 > AB1.
     Multiplying the four gives T1T2C1 > A^2. With C1 <= (n-2)/T2 this gives T0^2·T1 > n.

(iii) Let d = k-j >= 0.
     If d = 0, then B0 | gcd(j, j-1) and B1 | gcd(j-1, j), so B = 1 and n-1 = T1 <= 3, which is impossible.
     So d >= 1. A | d and C1 | (k-1)-(j-1) = d, with gcd(A, C1) = 1.
     From the divisibilities above, A^2·B·C0·C2 | jk = (n^2-d^2)/4.
     If n is even then d is even, so 2·A·C1 | d and A·C1 <= d/2.
     Then A^3·B·C <= d(n^2-d^2)/8 <= n^3/(12√3).

Odd n. T0 is 1 or 3, so (i) forces T0 = 3 and B0C0x + B1C2y = 3. Each of B0, C0, B1, C2 is 1 or >= 5, so all four equal 1. Then B = 1, so n-1 = T1. Since 3 | n, this means n-1 = 2^a. Also C = C1, and n-2 is odd and coprime to 3, so T2 = 1 and C1 = n-2. Then n-2 must divide j-1, but 3 <= j-1 < n-2. Contradiction.

n ≡ 2 mod 4. T0 is 2 or 6 and T1 is 1 or 3, and they cannot both contain the factor 3. So T0^2·T1 <= 36, and (ii) gives n < 35 (36 > n^2/(n-2) > n forces n <= 34; these small n are excluded by computation).

n ≡ 0 mod 4. T1 is 1 or 3 and T2 is 2 or 6, so T1·T2 <= 6 and BC >= (n-1)(n-2)/6. Then (iii) gives A^3 <= n^3/(2√3(n-1)(n-2)).

Computation.
- i3.py: for every n <= 2·10^6 and every j, the low-digit system of Lemma 1 (with p = 3 handled correctly) has no solution with j >= 4. This covers all n < 36.
- i3search.c: checks every n ≡ 0 mod 4 with n <= 10^18 and A^3 <= 2.4n. That is 4,173,061 values of n. It factors n-1 and n-2, takes the CRT of the residue classes j ≡ 0 mod A and j ≡ 0 or 1 mod each prime power of B, and tests the conditions for C. It found no solution.
- test_ineq.py: brute-force check of (i)-(iii) on relaxed systems.

Hence no counterexample with i = 3 and n <= 10^18. Any counterexample with i = 3 has 4 | n and odd part O(n^{1/3}).
```
