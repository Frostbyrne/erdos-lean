# Erdős Problem 677: no same-length lcm coincidence for n ≤ 10^7, 3 ≤ k ≤ 40

Let M(n,k) = lcm(n+1, …, n+k). [Erdős #677](https://www.erdosproblems.com/677) asks whether
M(m,k) ≠ M(n,k) for all m ≥ n+k. This is the formal-conjectures statement `erdos_677`, where
`lcmInterval n k` is the lcm of `Ioc n (n+k)`.

**Result.** For every 0 ≤ n ≤ 10^7 and every 3 ≤ k ≤ 40, no m ≥ n+k satisfies M(m,k) = M(n,k). The cases
k = 1, 2 are trivial. The search covers every m, not just m ≤ 10^7. As far as we could find, this is the
first systematic search reported for the same-length equation.

## Why the search is complete in m

- Farhi (2007): n·C(n+k,k) divides lcm(n, …, n+k). Substituting gives (m+1)·C(m+k,k−1) | M(m,k).
- M(n,k) ≤ ∏(n+i), so a solution needs (m+1)·C(m+k,k−1) ≤ ∏_{i≤k}(n+i).
- That inequality bounds m by cap(n,k), which is increasing in n. For each k we test every m ≤ cap(10^7,k);
  at k = 40 this is about 1.44·10^8.
- The caps used are floating-point plus a 1000 margin. All 38 caps logged on CI are at least 1002 above the
  exact integer caps in `caps_exact_1e7.txt`.

## Method and checks

- `s677.c` computes a sliding-window 64-bit hash of the prime-exponent profile of M(x,k) for all x up to the
  cap, then sorts. Equal lcm values always give equal hashes, so the hash can only add candidates, never
  hide a solution. No candidate (HIT) appeared.
- **Positive control:** overlapping-window coincidences (m < n+k) for N = 2000, k ≤ 12 number 98 in both
  `s677.c` and brute-force `brute.py`. This control runs in every CI job.
- **Independent verification** by a separate agent, which reviewed the Farhi argument and the C code and
  wrote its own exact-lcm implementation (dict of bigints, exact caps, no hashing). Results matched
  `s677.c` exactly: N = 2·10^4 with k ≤ 15 gave 0 hits and 196 overlap pairs; N = 10^5 with k ≤ 40 gave
  0 hits and 5,307 overlap pairs.
- CI runs: [48176802879](https://github.com/Frostbyrne/erdos-lean/actions/runs/48176802879) (first run) and
  [48180215846](https://github.com/Frostbyrne/erdos-lean/actions/runs/48180215846) (widened margin, all
  caps logged).

## Limitations

- This is a finite verification. It does not prove the conjecture.
- The result is not Lean-certified: the range is too large for kernel `decide`.
- Produced by an AI agent (Claude), and verified by a separate AI agent plus brute-force controls.
