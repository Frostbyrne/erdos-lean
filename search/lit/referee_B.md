# Referee report: group B

Referee B, 2026-12-12. I followed REFEREE_BRIEF.md.

- I did not access erdosproblems.com or its forum.
- I did not read the sweep agent's notes (cand*.md, log*.md).
- Full texts came from arXiv PDFs (one request every 3.5 s or slower) and from the openai/math GitHub repository (via `gh api`).
- Local context came from the formal-conjectures (fc) snapshot, the teorth/erdosproblems data snapshot in `ep/` (2026-12-10), and the wiki snapshot.
- Scripts ran with `nice -n 19` and live in /tmp/refB/scripts.

## Summary

| # | Verdict | One-line reason |
|---|---|---|
| 65 | **PARTIAL** | Theorem 1.2 proves fc part (ii) only for k ≥ K₀, where K₀ is ineffective. The kn and k(n−k) conventions agree after reparametrisation, and both regimes are "large". |
| 32 | **CONFIRMED** (for the O(log N) part only) | Theorem 1.2 gives B(X) ≥ c·log X·log log X for every complement. So `erdos_32.variants.log_bound` is false (the answer is no). The main o((log N)²) question stays open. The 20-page sieve lemma (Lemma 3.1) was not line-checked. |
| 142 | **PARTIAL**, resting on an unverified AI manuscript | Theorem 1.1 implies `erdos_142.variants.lower` (o(N/log N)) in one line, and the paper derives this itself in §11.3. But the quantitative bound is **not** in OpenAI's Lean formalization and has no human verification. It is not "already credited" in the #142 record. |
| 168 | **CONDITIONAL-ON-SITE-WORDING** (defaults to PARTIAL) | The mathematics checks out: I brute-forced τ = g up to 2·10⁶ and reproduced ρ to about 28 digits. But the answer is an explicit series, not a closed form, and GSW 1977 already gave a (less explicit) series. Whether this "answers what the limit is" is an editorial call. |
| 120 | **CONDITIONAL-ON-SITE-WORDING** | The results are unconditional and match `Erdos120For {q^n}` exactly. But the fc docstring does **not** name the 2^{-n} or geometric case. The main question for all infinite A stays open. |

---

## 1. #65: Montgomery, Milojević, Pokrovskiy, Sudakov, arXiv:2609.26401

**Verdict: PARTIAL.** Erdős's minimisation question (fc `erdos_65.parts.ii`) is proved for all sufficiently large k (k ≥ K₀, where K₀ is ineffective). Small k stays open.

**Problem statement (fc 65.lean).**
- Docstring of `parts.ii`: "Is the sum ∑1/a_i minimised when G is a complete bipartite graph?" The setting is G with n vertices and **kn** edges.
- Lean statement: for all real k > 0, all G on n vertices with |E| = k·n, and every complete bipartite K_{A,B} with |A|+|B| = n and |E(K_{A,B})| = k·n, we have s(K_{A,B}) ≤ s(G).
- Docstring and Lean agree. The Lean statement fixes one reading: the comparison graph has exactly n vertices, with no isolated vertices added. When no such K_{A,B} exists for a given k, the statement is vacuous.

**Theorem quotes.**
- Conjecture 1.1 (p. 2): "(Erdős [5]). Let k, n ∈ N satisfy 1 ≤ k ≤ n/2. Among all graphs G with n vertices and at least k(n − k) edges, the complete bipartite graph K_{k,n−k} minimises s(G). Equivalently, every such graph satisfies ∑_{ℓ∈C(G)} 1/ℓ ≥ ∑_{ℓ=2}^{k} 1/(2ℓ)." [5] is Erdős, Combinatorica 1 (1981).
- Theorem 1.2 (p. 3): "Let k be a sufficiently large integer, and let G be a graph on n vertices, where n ≥ 2k, with more than (k − 1)(n − k + 1) edges. Then ∑_{ℓ∈C(G)} 1/ℓ ≥ ∑_{ℓ=2}^{k} 1/(2ℓ). Moreover, if e(G) ≥ k(n − k), then equality holds if and only if G is a complete bipartite graph with vertex classes of sizes k and n − k."
- Abstract: "We prove this conjecture for all sufficiently large k."

**Mapping (kn versus k(n−k)).** I write a for the paper's k (the smaller side), and k for the fc parameter (edges divided by n).
1. In fc, K_{A,B} has |A| = a ≤ n/2 (swap sides if needed) and a(n−a) = kn edges.
2. Then s(K_{a,n−a}) = ∑_{ℓ=2}^{a} 1/(2ℓ), since its cycle lengths are 4, 6, …, 2a.
3. G has e(G) = kn = a(n−a). Also a(n−a) − (a−1)(n−a+1) = n − 2a + 1 > 0, so e(G) > (a−1)(n−a+1). Theorem 1.2 (applied with k := a) then gives s(G) ≥ s(K_{a,n−a}), provided a ≥ K₀.
4. The two parameters are comparable: k = a(n−a)/n lies in [a/2, a]. So "k sufficiently large" (fc) and "a sufficiently large" (paper) describe the same regime. The fc statement therefore holds for all k ≥ K₀.
5. Edge cases: a = 1 gives s = 0, which is trivial. The paper says nothing for 2 ≤ a < K₀.
6. The conventions agree. The 1981 k(n−k) form is the fc kn form with k_fc = a(n−a)/n.
7. Caveat: under a different reading, "complete bipartite graph with kn edges, possibly plus isolated vertices", the comparison graph K_{a,b} with a+b < n is **not** covered. In that case ab need not exceed (a−1)(n−a+1). Neither fc nor the paper uses this reading.

**What is missing.** Lean `parts.ii` quantifies over **all** k > 0. The paper gives only k ≥ K₀, and K₀ is not computed ("the requirements could in principle be computed explicitly", p. 3). So the fc statement is not proved as stated. Only its large-k form is, and no "sufficiently large k" version is named in fc. Hence PARTIAL.

**Proof steps checked.**
- Lemma 2.7 (p. 6), paths in almost-complete pairs: the auxiliary-graph degree bound δ(L) ≥ 7|L|/8, the Dirac/greedy path, and the Hall matching. For |X| > 2k/5, each b misses at most 4εk < |X| edges, so N(X) = B∖F.
- Corollary 2.8: verified.
- Lemma 3.1, case n = 2k: e(G) ≥ k² > (2k−1)²/4 + 1. Brandt and Erdős–Gallai then give all lengths 3..k. I re-derived inequality (5): ∑_{ℓ=3}^{k} 1/ℓ − ∑_{ℓ=2}^{k} 1/(2ℓ) = 1/24 + ∑_{ℓ≥5} 1/(2ℓ) > 0.
- Lemma 3.1, minimum-degree step: verified.
- The tightness example K_{k−1,n−k+1} for the weakened edge condition: verified.
- The final assembly (p. 26): the cases |H| = 0, 1, ≥ 2 come from Lemmas 5.1, 6.1 and 6.4. The logic is sound given those lemmas.
- **Not checked:** Lemma 3.2 (n > k^{1.02}), the cluster theory (Sections 4 and 5, including Lemma 5.1), the two-case endgame (Lemmas 6.1 and 6.4), and Appendix A (the adapted Liu–Montgomery black box).

**Status.**
- arXiv v1 only, 22 Sep 2026, 51 KB. No journal version, withdrawal or erratum found.
- One web search found no critique.
- The acknowledgement dates the work to May–June 2025. There is no AI-assistance disclosure.
- Strong authors; consistent with Liu–Montgomery (2023), which gave only the asymptotic (1/2 − o(1)) log k bound.
- Priority: nothing earlier for exact minimisation (GKS84, GPSV85 and LiMo20 are weaker).
- ep data for #65: open (last updated 2025-08-31).

---

## 2. #32: Radomskii, arXiv:2610.14127v3

**Verdict: CONFIRMED.** The fc variant `erdos_32.variants.log_bound` ("Can the bound O(log N) be achieved?") is answered **negatively**. The main question `erdos_32` (o((log N)²)) remains open, as the paper itself says.

**Problem statement (fc 32.lean).**
- `IsAdditiveComplementToPrimes A`: every sufficiently large n equals p + a with p prime and a ∈ A.
- `log_bound`: ∃ A, a complement with |A ∩ [1,N]| = O(log N).
- The docstring names this part explicitly: "Can the bound O(log N) be achieved … Erdős offered $50."
- The Lean statement is an existential, so the disproof means the statement must be **negated** before it can be closed. Recording it as "solved" requires flipping the statement.

**Theorem quotes (p. 2).**
- Theorem 1.1: "There exist absolute constants c∗ > 0 and X∗ > 0 with the following property. For every set B ⊆ Z≥0 and every real X ≥ X∗, put H = ⌊c∗ log X log log X/(B(X) + 1)⌋. If H ≥ 1, there is an integer N such that {N+1,…,N+H} ⊆ [X/2, X] and {N+1,…,N+H} ∩ (P + B) = ∅."
- Theorem 1.2: "There is an absolute constant c > 0 such that every asymptotic additive complement B ⊆ Z≥0 to the primes satisfies B(X) ≥ c log X log log X (X ≥ X₀(B))."
- Following text: "Theorem 1.2 rules out B(X) = O(log X), answering this part of Problem 32 in [12]. The estimate (1.3) leaves open the question whether B(X) = o((log X)²) is possible."

**Mapping.**
- The paper's B ⊆ Z≥0 with B(X) = #(B ∩ [0,X]) corresponds to fc's A ⊆ ℕ counted on [1,N]. The counts differ by at most 1.
- "Asymptotic additive complement" (every n ≥ n₀ lies in P + B) is exactly fc's eventual definition.
- B(X) ≥ c log X log log X contradicts B(X) = O(log X).

**Proof steps checked (all of Sections 4 and 5, pp. 27–31).**
- Preliminary sieve: averaging K(r) over residue classes mod Q = ∏_{p≤x} p, with x = (1/3) log X. This gives |S| ≤ HM·φ(Q)/Q ≤ (3c∗e^{−γ} + o(1))x ≤ ηx, using Mertens.
- Shift bound |s| ≤ X = e^{3x}.
- Choice of a B-free interval (u, v) ⊆ [X/2, X] of length L ≥ X/(2(M+1)).
- Estimates Q·e^x = X^{2/3+o(1)} and y = X^{o(1)} ≪ L.
- Placement of N = b + Qt in the middle third. For a ≥ v the difference is negative. For a ≤ u, N + j − a > L/3 > y ≥ p, so N + j − a is composite.
- Deduction of Theorem 1.2 from Theorem 1.1 (take X ≥ max{X∗, 2n₀}).
- Theorem 1.3 deduction.
- Lemma 3.2 (exceptional primes, log Δ = O(x³)): verified.
- All of the above is correct.
- **Not line-checked:** the body of Lemma 3.1 (pp. 4–27). This is the "large-shift" covering lemma built on weighted divisor sums. It adapts the weight construction of "[5] OpenAI, Improved Long Gaps Between Primes", and the paper says the adaptation "is given in detail in Section 3". The key lemmas are 3.3–3.9 (S₁ = (1+o(1))A^k and S₂ ≪ kA^k(e^{−u} + (log D)²/z² + kD³/T)). The final comparison S₂/S₁ = o(1) on p. 27 follows from them.
- Plausibility check: the heuristic for random t gives an expected number of uncovered forms of about k·6(log x)⁶/x. That leaves a huge margin across e^x choices of t, so the lemma is very plausible. The numbers in Theorem 1.1 are consistent: ηx shifts remain after sieving by primes ≤ x.

**Status.**
- v1 9 Oct 2026, v2 19 Oct, v3 1 Nov 2026 (32 pp). v3 is "substantially revised and expanded version of 'A lower bound for additive complements to the primes'".
- Not withdrawn. No published critique found.
- No AI disclosure for the writing. The method credits an OpenAI preprint.
- Companion paper arXiv:2609.38408 (same author) contains the Romanoff-gap version.
- Priority: Ruzsa (1998) gave only liminf ≥ e^γ, which does not exclude O(log N). Ruzsa's Conjecture 2 (B(X)/log X → ∞) was open, and I found no earlier proof.
- ep data for #32: open.

---

## 3. #142: OpenAI, "Quasipolynomial Bounds for Arithmetic Progressions" (openai/math family 159, dated 23 Sep 2026)

**Verdict: PARTIAL, with a strong caveat.** The fc variant `erdos_142.variants.lower` (r_k(N) = o_k(N/log N)) follows immediately from the manuscript's Theorem 1.1. The main problem (an asymptotic formula) and the `isTheta` and `three` variants stay open. But the validity of the claim rests entirely on an unrefereed AI-generated manuscript of about 198 pages, and its quantitative bound has neither a Lean formalization nor a human reading.

**Is the variant stated in #142?**
- Yes, in fc: `erdos_142.variants.lower (k) (hk : 1 < k) : r_k(N) =o[atTop] N/log N`, with docstring "Show that r_k(N) = o_k(N / log N)". It is tagged `research open`.
- The name "lower" is odd, but the content is unambiguous.
- Whether the erdosproblems.com page itself lists this as a stated part I cannot check. On the brief's definition (fc docstring plus Lean), it is stated.
- Lean edge case: `1 < k` includes k = 2, where r_2(N) ≤ 1, so that case is trivial.
- I could not inspect the definition of `Set.IsAPOfLengthFree.maxCard`: the ForMathlib sources are absent from the snapshot. The docstring says it is the "largest subset of {1,…,N} with no non-trivial k-AP".

**Theorem quotes.**
- Theorem 1.1 (p. 4): "For each fixed integer k ≥ 3 there are constants C_k, c_k, ε_k > 0 such that, for every N ≥ 2, r_k(N) ≤ C_k N exp(−c_k (log N)^{ε_k})."
- The definition (p. 4) uses subsets of [N] = {1,…,N} with "no nonconstant k-term arithmetic progression … with d > 0". This matches fc.
- §11.3 (p. 84) derives the variant explicitly: "the preceding estimate with B = 2 gives r_k(N) = o(N/ log N)". That estimate (p. 83) is "for each fixed B > 0, there is a constant C_{k,B} with r_k(N) ≤ C_{k,B} N (log N)^{−B}".

**Mapping.** log N · exp(−c(log N)^ε) → 0 for any c, ε > 0. So Theorem 1.1 implies `variants.lower` for each fixed k ≥ 3. The o-constant depends on k, as fc allows.

**Is it "already credited" because of #3?** No, not in any record I can see.
- ep `problems.yaml` #3: formal_status "Lean", linking `openai/math …/Conclusions.lean#L38`, with the note "Not yet digested by a human reader, so the informal status remains open". Status "open (Lean)".
- ep #142: plain "open", last updated 2025-08-31. No cross-reference.
- The wiki snapshot (AI-contributions page) has no row for #3 or #142.
- OpenAI's own `lean/docs/159.md` says: "The selected theorem is the reciprocal-sum consequence. **The paper's quantitative upper bound for the largest progression-free subset of {1,…,N} is outside this statement.**" So the Lean proof credited for #3 does not certify the bound needed here. (Press coverage quotes Bloom: the "Lean file currently only proves a weaker bound".)
- Logically, #3's statement does not imply o(N/log N). The converse direction does work: by Olivier's theorem plus r_k(2N) ≤ 2r_k(N), summability of r_k(2^m)/2^m gives o(N/log N). But #3 as stated is not known to give that summability.
- Conclusion: this is a cross-listing of a consequence of an already-public source, not a new discovery. Any filing should present it as a pointer, flagged as resting on the unverified quantitative theorem.

**Proof steps checked.**
- Corollary 1.2 (p. 4): the dyadic summation.
- The inversion between (1.1) and (1.2) (Section 10.4, p. 81).
- The §11.3 deduction.
- **Not checked:** the 190-page density-increment argument (Sections 2–10 and Appendices A–I). No independent verification exists in what I could find.

**Status.**
- openai/math repository, family 159. history.md lists no withdrawal of or fix to this manuscript (other papers were withdrawn on 7 Oct 2026).
- Wholly AI-generated: README "produced by an unnamed internal OpenAI model … Some of the unformalized results could have issues."
- No arXiv version and no peer review.
- Public critiques found (Tao and others) concern the release method, not this proof specifically.

---

## 4. #168: Li, Li, Yang, arXiv:2612.11149

**Verdict: CONDITIONAL-ON-SITE-WORDING; PARTIAL by default.** The mathematics appears correct and is formalized in Lean. Whether "an explicit series" answers part (i), "What is the limit F(N)/N?", is an editorial judgment:
- Graham–Spencer–Witsenhausen (1977) already expressed the limit as a series ∑ (τ(v) − τ(v−1))/v, where τ is a finite hitting-set optimum.
- Eberhard had computed 35 digits (cited p. 3, via OEIS).
- The new contribution replaces τ by an explicit counting formula g. It is not a closed form, and irrationality (part ii) stays open.

**Problem statement (fc 168.lean).**
- `erdos_168.parts.i`: `Tendsto (F N / N) atTop (𝓝 erdos_168.parts.i.answer)`, with the answer left as `sorry`. This is a "question value" problem, so what counts as an acceptable "answer" is up to the maintainers.
- `F` is defined via `IntervalNonTernarySets` on {1..N}, and the paper uses the same F.
- Docstring/Lean discrepancy (not ours to fix): `parts.ii` uses `limsup`, while its docstring says "the limit". This is harmless because the limit exists.

**Theorem quotes (p. 3).**
- Theorem 1.1: "For every real number t ≥ 0 we have τ(t) = g(t)." Here g(t) = min_{c∈{0,1,2}} (N_c(t) − γ_c(t)), and γ_c is defined by (2) from (d₀, d₁, d₂).
- Theorem 1.2: "lim_{N→∞} F(N)/N = 1 − (1/3) ∑_{a,b≥0} (g(2^a3^b) − g(2^a3^b − 1))/(2^a3^b)."
- The abstract states ρ = 0.80096575500655898909…. "The irrationality of ρ, asked in the second part of the problem, remains open."

**Checks I ran independently** (/tmp/refB/scripts/tau168.py and rho.py).
- Exact τ(t) by a row-by-row dynamic program: a cover restricted to row b forces a required subset of row b+1, and I took a superset-minimum transform.
- Compared with the paper's g(t) at t = v and t = v − 1 for all 156 3-smooth v ≤ 2·10⁶: **0 mismatches**. Also τ(1536) = 14 and τ(1296) = 13, as the paper states.
- Summed the g-series exactly (rationals) over 3-smooth v ≤ 10³⁰: ρ ≈ 0.80096575500655898909042032639…. This agrees with the paper's value to about 28 digits; the remainder is tail truncation.
- My first-principles check of the τ dynamic program does not depend on their certificate, but it covers only t ≤ 2·10⁶. The paper's induction step for n > 55296 (Sections 4–6) I did not check by hand.
- The Lean repository daizisheng/erdos-168 (release v1.0, created 2026-12-04):
  - States `erdos168_part_i : Tendsto (F N / N) atTop (nhds (1 − (1/3)·∑' p, (g1val (weight p) − g1val (weight p − 1))/weight p))`.
  - F is copied verbatim from fc.
  - The README claims the axioms are only propext, Classical.choice and Quot.sound, with no native_decide, and that the finite base 256..55296 is kernel-checked from a certificate.
  - **I did not build it.**

**Status.**
- arXiv v1, 7 Dec 2026, five days old. No critique could exist yet.
- No AI disclosure in the paper (the Lean repository does not say either way).
- ep #168: open.
- Priority: GSW77 (existence of the limit and the τ-series); Chung–Erdős–Graham 2002 (the colour formula, which fails at t = 1536); Veselinov (rate of convergence).

---

## 5. #120: Erdős similarity, 2^{-n} and geometric case

Sources:
- OpenAI, "The dyadic case of the Erdős similarity conjecture" (25 Sep 2026)
- OpenAI, "The geometric case …" (5 Oct 2026; openai/math family 084)
- Jiang–Xi, arXiv:2610.11449
- Iosevich–Yavicoli, arXiv:2611.02454

**Verdict: CONDITIONAL-ON-SITE-WORDING.**
- The results are **unconditional**: the theorems have no extra hypotheses.
- They prove `Erdos120For {q^n : n ≥ 1}` for every q ∈ (0,1), and `Erdos120For {a_n}` for every positive null sequence with liminf a_{n+1}/a_n > 0.
- But the fc docstring does **not** name the 2^{-n} or geometric case. 120.lean contains only `erdos_120` (all infinite A, open) and `variants.finite_set` (Steinhaus).
- If the erdosproblems.com page explicitly names A = {2^{-n}} as a special case, this is CONFIRMED for that named case. Otherwise it is an unnamed special case and should be filed only as partial progress.
- The main problem stays open: no result covers super-exponentially decaying sequences, such as 2^{-n²}, or general infinite sets.

**Mapping.** fc `Erdos120For A` asks for E measurable with volume E > 0 such that for all a ≠ 0 and all b, the image a·A + b is not contained in E.
- Dyadic Theorem 1.1 (p. 2): "For every η ∈ (0, 1), there is a compact set E_η ⊆ [0, 1] with m(E_η) > 1 − η such that for every x ∈ R and every s ∈ R ∖ {0}, x + sD ⊈ E_η", where D = {2^{-n} : n ≥ 1}.
- Geometric Theorem 1.1 (p. 1): "For every q ∈ (0, 1) and η ∈ (0, 1), there is a compact set E_{q,η} ⊆ [0, 1] with m(E_{q,η}) > 1 − η such that for every x ∈ R and s ∈ R ∖ {0}, x + sq^n ∉ E_{q,η} for some integer n ≥ 1."
- Jiang–Xi Theorem 1.1 (p. 1): "Let a_n > 0, a_n → 0, and lim inf a_{n+1}/a_n > 0. For every η ∈ (0, 1) there is a compact set E ⊂ [0, 1] such that m(E) > 1 − η and ∀x ∈ R ∀s ∈ R ∖ {0} ∃n ≥ 1 : x + sa_n ∉ E."
- Iosevich–Yavicoli Theorem 1.1 (p. 2) restates the geometric theorem and attributes it to OpenAI.
- A compact set is measurable, both signs of s are covered, and b ∈ ℝ is arbitrary. The match is exact.

**Proof steps checked.**
- Dyadic Section 6 (pp. 14–15), reduction from Lemma 2.1 (a periodic open H with density ≤ 6p hitting every x + t·D, t ∈ [1,2]) to the theorem:
  - For s > 0, pick k with 2^k s ∈ [1,2) and set j = max{1,k}. Then x + s·2^{−(n+j−k)} ∈ 2^{−j}H_j, and the index n+j−k ≥ 1.
  - Measure: m((±2^{−j}H_j) ∩ [0,1]) = ρ(H_j), so the total is ≤ 12∑p_j = η/2.
  - Negative s is handled by the symmetry −C = C.
  - All correct.
- Jiang–Xi Lemma 2.1 (p. 3), extracting a subsequence with ratios in [c/2, 1/2]: correct. Avoiding a subsequence's copy is enough.
- **Not checked line by line:** the random tree-routing construction (dyadic Sections 3–5, geometric Sections 2–5).
- Mitigating evidence:
  1. OpenAI has a Lean Comparator formalization of the dyadic case (`lean/docs/084.md`: "For every 0<η<1, it constructs a compact set E⊂[0,1] of measure greater than 1−η that contains no affine copy of {2^{−n}:n≥1} … Both signs of s are included."). I did not build it.
  2. Iosevich and Yavicoli, specialists on this problem whose own prior work the OpenAI paper cites, wrote a 37-page independent exposition of the geometric proof without reporting any gap.
  3. Jiang–Xi independently re-ran the construction for variable ratios.

**Status.**
- The OpenAI manuscripts are unrefereed AI output; history.md shows no withdrawal or fix for them.
- Jiang–Xi: arXiv v1, 8 Oct 2026, 10 pp. It credits "[17, 18] OpenAI … unpublished manuscript" for the tree construction. No AI disclosure for their own writing.
- Iosevich–Yavicoli: arXiv v1, 2 Nov 2026, 37 pp. It states: "The theorem and the finite tree construction are due to OpenAI."
- Priority:
  - Falconer and Eigen handled a_{n+1}/a_n → 1. Jiang–Xi is strictly more general than that.
  - Kolountzakis (1997) and Chlebík's criteria do not cover geometric sequences.
  - The Cruz–Lai–Pramanik "full proof" was withdrawn.
  - Feng–Lai–Xiong is bi-Lipschitz only.
  - Nothing earlier settles the 2^{-n} case.
- ep #120: open. The wiki lists #120 only for an unrelated "variant problem" (de Reyna 1983, March 2026), not for this case.
