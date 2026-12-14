# Erdős #169, k = 3: attempt to beat f(3) ≥ 3.0085385

(Results section at the bottom is filled in by the run.)

## How the record (Kiichi / Shiori / Rin, Sep 2026) is built
Source: https://computoergosum.com/principia/papers/erdos169-ap-free-reciprocal-sums.pdf

* Head: the Szekeres set cut at 3^16: Z0 = {1 + n : n < 3^16, ternary digits of n in {0,1}},
  max 21523361, sum 3.0042099553.
* 84 stages; each places M ∈ {1,2,3} translates of one Wróblewski block
  B(p,q,r) = {Σ k_i (2p−1)^{i−1} : 0 ≤ k_i < p, Σ T_p(k_i) = r}, T_p(k) = (k−a_p)(k−b_p)/2,
  above the current head [0,z] (t = max B):
  M=1: a = max(2z, z+t)+1;  M=2: 2z+1, 2z+2t+2 (needs 3t<z);
  M=3: m=max(z,t): m+z+1, 3m+2t+z+3, 3m+4t+z+4.
* Correctness: each block is 3-AP-free (no carries in base 2p−1, strict convexity of T_p);
  the union is 3-AP-free by window separation (W): for windows I_j=[l_j,r_j] and all
  triples (i,j,k) not all equal, [l_i+l_k, r_i+r_k] ∩ [2l_j, 2r_j] = ∅.
* Stages chosen by a Bellman DP over log z (p ≤ 14). True sum 3.008538522178; Lean proves > 3.0085385.
* Our float reproduction of their 84 stages: 3.0085385220 (construct.py).

## Generalised block (what is new here)
Positions i = 0..q−1 (low→high), digit range [0, d_i], weights W_0 = 1,
W_{i+1} = W_i (2 d_i + 1), centre parameter m_i, h_i(k) = (k−m_i)(k−m_i−1)/2,
B = {Σ k_i W_i : Σ h_i(k_i) = r}.

**Lemma.** B is 3-AP-free.
*Proof.* Let x + z = 2y with x, y, z ∈ B, digit vectors (x_i), (y_i), (z_i).
Induct on positions from the bottom: for i < q−1, x_i + z_i ≤ 2 d_i < 2 d_i + 1 and
2 y_i ≤ 2 d_i, and both sides agree modulo 2d_i+1 (after the lower positions have been
shown equal and removed), so x_i + z_i = 2 y_i exactly; then remove position i and
divide by 2d_i+1. At the top position nothing remains above, so x_{q−1} + z_{q−1} =
2 y_{q−1} exactly **with no bound on d_{q−1}**. Each h_i has forward differences
k − m_i, strictly increasing, so it is strictly convex on the integers:
h(x_i) + h(z_i) ≥ 2 h(y_i) whenever x_i + z_i = 2y_i, with equality iff x_i = z_i.
Summing over i: 2r = Σ (h(x_i)+h(z_i)) ≥ 2 Σ h(y_i) = 2r, so equality holds everywhere,
x = z, and then y = x. ∎

Wróblewski's B(p,q,r) is the special case d_i = p−1, m_i = ⌊(p−1)/2⌋ for all i.
The new freedoms searched: (1) top digit range d_top unrestricted (up to 2p+1),
(2) top centre m_top ∈ [−1, d_top] (lop-sided: biases mass to small top digits, which
weigh more in Σ 1/(a+s)), (3) p up to 18, (4) finer DP grid.  This also gives a much
finer ladder of block lengths t, which the gluing rules exploit.

## Verification (verify.py, shares no code with the search)
* Head: brute force (all pairs x<y of the 65536 head elements; 2y−x not in head),
  plus the digit argument (ternary digits {0,1}: no carries in x+z or 2y, so
  x_i + z_i = 2y_i digitwise forces equality).
* Blocks: lemma hypotheses checked per window; lemma brute-force tested on 400
  random small instances (top digits up to 12, random centres); negative control
  (radix 2d instead of 2d+1) must produce failures.
* Gluing: exact min/max of each block → windows; (W) checked for all triples by a
  plain O(n^3) loop; windows pairwise disjoint and disjoint from the head.
* Sum: head Σ ⌊10^60/n⌋; each window split on its top D digits, exact count c and
  value sum S per class, Jensen Σ 1/(a+s) ≥ c²/(c a + S), floored at 10^−60.
