# Erdős Problem 699, case i = 3: structure theorem and verification to n ≤ 10^18

[Erdős #699](https://www.erdosproblems.com/699) asks: for 1 ≤ i < j ≤ n/2, does some prime p ≥ i always divide
gcd(C(n,i), C(n,j))? The cases i = 1, 2 are classical. The first open case is **i = 3**. There, a
counterexample means gcd(C(n,3), C(n,j)) is a power of 2 for some 4 ≤ j ≤ n/2.

## Result

**Theorem (i = 3).** Write n = 2^a·m with m odd, and let A = m/3 if 3 ∥ m, otherwise A = m. Suppose
4 ≤ j ≤ n/2 and gcd(C(n,3), C(n,j)) has no prime factor ≥ 3. Then:

1. n is even. If n ≡ 2 (mod 4), then n < 35.
2. If n ≡ 0 (mod 4), then A³ ≤ n³ / (2√3 (n−1)(n−2)). In particular A³ < 0.3·n for n ≥ 100, so the odd
   part of n is at most 3·(0.3n)^{1/3}.

**Computation.** There is no counterexample with n < 35: a low-digit system check covers n ≤ 2·10^6, and a
direct Kummer check covers n ≤ 3·10^5. An exhaustive search over every n ≡ 0 (mod 4) with n ≤ 10^18 and
A³ ≤ 2.4n finds none either. That is 4,173,061 candidate values of n, and the filter contains the theorem's
bound for every n ≥ 3.

**Corollary.** The i = 3 case of Erdős #699 holds:
- for every odd n;
- for every n ≡ 2 (mod 4);
- for every n ≤ 10^18;
- for every n ≡ 0 (mod 4) outside a set of at most O(N^{1/3} log N) integers up to N.

Any counterexample with i = 3 must have 4 | n, an odd part of O(n^{1/4}) (see below), and n > 10^24.

Previous computation reached n ≤ 10^7 (all n), plus special families up to about 1.3·10^8 (Cong, 2026).

## Extension to n ≤ 10^24 (stronger bound)

**Theorem (A^4 bound).** Any i = 3 counterexample also satisfies A^4 ≤ (27/16)·n·(n/(n−1))^3, so
A = O(n^{1/4}). The proof is in [`PROOF_A4.md`](PROOF_A4.md); an independent adversarial agent checked it
and found it correct.

**Search to 10^24.** Using this bound as the filter, [`ext/e699ext.c`](ext/) (GMP) enumerated all
4,961,570 candidates n ≡ 0 (mod 4) with n ≤ 10^24 and A^4 ≤ 2n. The search ran on 128 shards in
[Actions run 49355484989](https://github.com/Frostbyrne/erdos-lean/actions/runs/49355484989).
- All shards were present and consistent: aggregate status COMPLETE_CONSISTENT, with counts and hashes
  matching a single global enumeration.
- It found 0 low-digit solutions and 0 full solutions.
- Every primality test was deterministic (Miller–Rabin with 13 bases is proven correct below 3.3·10^24),
  so nondet_primality = 0.

The same run included four controls:
- **(a)** With the prime 3 dropped, it reproduces exactly n = 28, 244, 2188, 19684 and 177148 as solutions of the low-digit (Lemma 1) system, which is a necessary condition. They are not all full counterexamples: for example, n = 19684 fails the full gcd test.
- **(b)** The old filter at 10^18 reproduces exactly 4,173,061 candidates with 0 solutions.
- **(c)** It agrees with an independent direct brute force for n ≤ 10^5 under four prime-set modes.
- Its factorizations agree with a pure-Python factorizer.

**So there is no counterexample with i = 3 and n ≤ 10^24.** This depends on the A^4 bound, which is
proved and independently checked.

## Bounding j (Lemma N1)

**Lemma N1.** In any i = 3 counterexample, j(j−1)(j−2) ≥ A·(n−1)(n−2)/(T1·T2) ≥ (n−1)(n−2)/6.

*Proof.* By Lemma 1 of [`PROOF.md`](PROOF.md):
- A·B0·C0 divides j;
- B1·C1 divides j−1;
- C2 divides j−2.

These three divisors are pairwise coprime because A, B and C are, and j, j−1 and j−2 are all positive.
Hence A·B·C ≤ j(j−1)(j−2). Finally, B·C = (n−1)(n−2)/(T1·T2) with T1·T2 ≤ 6. ∎

**Corollaries.**
- For each fixed j, a counterexample must have n < √6·j^{3/2} + 2. So only finitely many n need checking
  for each j, with an explicit bound.
- Every counterexample has n > 10^24. Exact integer arithmetic then gives j ≥ 5,503,212,081,491,046.
  **So the i = 3 case holds for every j ≤ 5,503,212,081,491,045 and every n.** The previously stated
  range was j ≤ 5.

The lemma came from a further proof-search agent. I checked it by hand, and a separate adversarial agent confirmed the lemma and both corollaries (the j threshold is tight). Its brute force over n ≤ 20,000 on relaxed prime sets found 0 violations whenever T1·T2 ≤ 6. The same round produced other
lemmas (an exact conic for C1, sharper bounds on d, and checks of the families n = 2^a and 3·2^a beyond
10^24 that rely on FactorDB probable primes). None of those has been independently verified, so they are
not claimed here.

## Proof

The full proof is in [`PROOF.md`](PROOF.md). In outline: Kummer's theorem restricted to the lowest base-p
digits of n, n−1 and n−2 turns the condition into exact divisibilities j, k ≡ 0, 1, 2 modulo the S-parts of
n, n−1 and n−2, where k = n − j. Combining these divisibilities in pairs gives three inequalities. The
2-adic structure of n, n−1 and n−2 then rules out odd n, rules out n ≡ 2 (mod 4) beyond 35, and forces the
odd part of n to be tiny when 4 | n.

## Overlap with known results

- **n = 2j:** the case d = k − j = 0 is Price/GPT-5.6's accepted result. The proof here re-derives it in
  one line.
- **Small j at i = 3:** j ≤ 5 is also covered by Del Pin's and MaxDKaos's ranges.
- **Larger i:** the unaccepted Van Doorn–Rocca claim treats 4 ≤ i ≤ about 1000 non-effectively and
  explicitly leaves out i = 3.

## Verification

An independent adversarial agent checked every step of the proof and found no error. Its changes were
wording only: the "n < 35" small-case qualifier, the n ≥ 100 condition, and the credits above.

It also checked with its own code (in `verify/`):
- **Direct Kummer brute force:** no counterexample for 8 ≤ n ≤ 300,000.
- **Positive control:** with the prime 3 dropped, the code reproduces the forum's known failures n = 10,
  28, 244 and 2188.
- **Relaxed systems:** 504 solutions with no violation of any inequality.
- **Enumeration:** its count of the 10^18 search's candidates agrees exactly at 10^9 (4,176), at 10^12
  (41,766) and at 10^18 (4,173,061).
- **Search code:** it reviewed `i3search.c` for completeness, CRT handling and 128-bit overflow. An
  independent Python search found 0 solutions at 10^9 and 10^12.

## Files

- `i3search.c`: the search to 10^18 (log in `run1e18.txt`, 313 s on one core).
- `i3.py`: the low-digit system check for small n.
- `test_ineq.py`: tests of inequalities (i)–(iii) on relaxed systems.
- `verify/`: the verifier's independent code.

## Status

This is a partial result. It does not resolve #699, and it is not Lean-formalized yet. The theoretical part
(Kummer/Lucas digits, divisibility bookkeeping, three inequalities) is a plausible Lean target. The
10^18 search is not.

Produced by AI agents (Claude): one agent derived the proof and ran the search, and a separate agent
verified both.
