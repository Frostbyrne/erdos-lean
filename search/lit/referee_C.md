# Referee report, group C (#338, #361, #521)

Date: 2026-12-12. Full texts were read from arXiv PDFs (pdftotext): 2611.33191v1, 2611.17205v1, 2611.16157v2.
I did not read the sweep agent's notes and did not access erdosproblems.com. The problem statements come from
`fc/FormalConjectures/ErdosProblems/{338,361,521}.lean`.

## Summary

| # | Claim | Verdict |
|---|-------|---------|
| 338 | Thm 1 answers `basis_after_finite_removal` and `same_order_after_finite_removal` | **CONFIRMED, with one cited lemma unverified** (Lemma 1, a t-summand Kneser theorem; see below) |
| 338 | Thm 2 (local-to-global) answers the main question `erdos_338` | **CONDITIONAL-ON-SITE-WORDING.** The mathematics checks out, with the same Lemma 1 caveat. Whether "complete mod every q" is an acceptable characterization is a human judgement, as the fc docstring itself says. |
| 361 | Cor 1.5 answers "irregular?" | **CONDITIONAL-ON-SITE-WORDING / PARTIAL.** Non-convergence for every 0<c<1 is proved and I verified it. The fc Lean statement (an exact formula for f_c) is NOT resolved. The irregularity was already implied for 1/3<c<2/3 by Alon (1987). |
| 521 | liminf N_n/log n = 1/π, limsup ≥ 2/π, so no a.s. limit 2/π | **CONFIRMED as correct, but NOT independent and NOT first.** The refutation step explicitly uses the April 2026 ChatGPT-5.5-Pro/Kovač paired-sum criterion, and fc already marks #521 solved. Root counting is distinct roots, which matches fc. |

---

## 1. #338: Chen, Yang, Zhao, arXiv:2611.33191v1 (15 Nov 2026, math.GM, 18 pp.)

### Problem statement (fc)
- `erdos_338`: ∀A, (∃h, HasOrder A h) → ((∃t, HasRestrictedOrder A t) ↔ `erdos_338.answer A`). The answer is to be filled in. The docstring says "Whether a condition is a satisfactory answer is up to human judgement."
- `variants.basis_after_finite_removal`: (∀ finite F, ∃h, HasOrder (A\F) h) → ∃t, HasRestrictedOrder A t.
- `variants.same_order_after_finite_removal`: (∃h, ∀ finite F, basisOrder (A\F) = h) → ∃t, HasRestrictedOrder A t.
- Docstring and Lean agree. `HasOrder` means at most h summands, with repetition. `HasRestrictedOrder` means at most t distinct summands. Both hold for all sufficiently large m.

### Verbatim theorems (p. 2)
> **Theorem 1.** Let A ⊆ N. Suppose that ord(A \ F) < ∞ for every finite subset F ⊆ A. Then ord_R(A) < ∞.

> **Theorem 2 (The local to global principle).** Let A ⊆ N with ord(A) < ∞. Then ord_R(A) < ∞ if and only if A is complete modulo q for every integer q ≥ 1.

Definitions (p. 2): N includes 0. S_j(A) = ⋃_{i≤j} iA, which allows repetition and up to j summands. R_j(A) = sums over F ⊆ A with |F| ≤ j. ord(A) = min{h : S_h(A) ∼ N}, and ord_R(A) = min{h : R_h(A) ∼ N}, where ∼ means the sets differ by a finite set. "Complete modulo q" means Σ(A) mod q = Z/qZ (p. 3), where Σ(A) is the set of all finite distinct-subset sums.

### Mapping
- ord and ord_R match fc's `HasOrder` and `HasRestrictedOrder` exactly: "at most h" summands, cofinite.
- In Theorem 1 the hypothesis ranges over F ⊆ A, while fc ranges over any finite F : Set ℕ. These are equivalent, because A\F = A\(F∩A). So Theorem 1 gives `basis_after_finite_removal` directly.
- `same_order_after_finite_removal`: if basisOrder(A\F) = h < ⊤, then HasOrder (A\F) h, because the infimum over ℕ is attained. That is the hypothesis of Theorem 1. So the variant follows.
- `erdos_338`: take answer A := ∀q ≥ 1, ∀w, ∃ finite S ⊆ A with Σ S ≡ w (mod q). Theorem 2 is then exactly the required equivalence for bases. The paper states (p. 3) that this answers Erdős–Graham's "What are necessary and sufficient conditions on a basis A to have restricted order?" The necessary direction is trivial. All the content is in sufficiency. Whether a local-to-global characterization counts as "the" answer is a human-judgement and site-wording question, so the verdict is CONDITIONAL-ON-SITE-WORDING. I consider it a natural and checkable criterion. It also explains Bateman's example, where {1} ∪ hN is not complete mod h.

### Proof check (Theorem 2 in detail; Theorems 1 and 3 too)
**Verified line by line:**
- **Lemma 3** (p. 4–5): the injection y ↦ y−a into R_{r−1}∩[0,N] gives (1). Then M²−|P| ≤ rMe. The maximal-disjoint-family argument gives p_n ≤ 2e|V| ≤ 4r(Q−1)e for n ∉ D_{r,Q}. All correct.
- **Lemma 4** (p. 6–10), arithmetic: the parameters are α_{r−1} = α_r²/(64rQ_r) and L_r = ⌈8α_r^{−2}⌉. Q_r uses only L_j with j ≥ r, so the definitions are not circular. The estimates e ≤ 2α_{r−1}N and |D_r∩[1,2N]| ≥ M²/N − r(8Q_r−7)e ≥ α_r²N(1 − (8Q_r−7)/(32Q_r)) ≥ ¾α_r²N hold, so L_r|D_r∩[1,2N]| ≥ 6N and the liminf of the weighted counting sum is ≥ 3. I rederived all of these.
- **Lemma 4**, greedy step: |W_{r,ℓ}| ≤ b + Σ_{j>r}2jL_j + 2r(L_r−1) = Q_r − 1 < Q_r. The Q_r pairwise-disjoint representations G_i therefore include one that avoids W. The union U ⊆ A\F has distinct elements, |U| ≤ K, and sums to s. Correct.
- **Theorem 3** (p. 10–14):
  - The contradiction argument for (8) builds a compatible profinite residue sequence x_n, represents s_n ≡ x_n (mod n!), and extracts coordinates that are either constant or tend to ∞. J ≠ ∅ because s_{m_k} ≥ m_k. Pigeonhole mod M_v then gives x_v ∈ u + jC_{M_v}, which contradicts (9). Correct.
  - Then T_Q(t−u) ⊆ jC_Q, and the g-fold sum gives T_Q(0) ⊆ gjC_Q. The identity r = (g−1)(t−u) + (r − (g−1)(t−u)) checks out.
  - The zero-sum (pigeonhole) argument gives |E_v| ≤ g−1.
  - Lifting the c_i to distinct elements of A in infinite classes mod Q = lcm(g,q) gives H = g−1+gj, independent of q. Correct.
- **Theorem 2, sufficiency** (p. 15): uniform completeness gives E_v with |E_v| ≤ H. Lemma 4 with b = H gives n − e_v ∈ R_K(A\E_v), so ord_R ≤ K+H. Correct.
- **Theorem 2, necessity**: trivial, correct.
- **Theorem 1** (p. 16): every tail A_N is a basis, so gcd(A_N) = 1. Then gcd(q, residue classes hit infinitely often) = 1, and Bézout with distinct elements from infinite classes gives completeness mod q. Apply Theorem 2 with F = ∅. Correct.

**Cited inputs not re-proved:**
- **Lemma 2** = Hegyvári–Hennecart–Plagne 2003 (Crelle 560), Thm 4: if A is a basis of order r, then d(r×A) > 0. Search results summarising HHP confirm that this is one of the "two Erdős conjectures" proved there. I did not read HHP's exact hypotheses (for example whether 0 ∈ A, or order meaning "exactly h"). Either convention gives r×(A∪{0}) ⊆ R_r(A), so the use is fine.
- **Lemma 1 (load-bearing; NOT verified).** Stated as: for infinite X_1..X_t, if d(X_1+…+X_t) < liminf Σ_i |X_i∩[0,N]|/N, then the sum is eventually periodic. The paper attributes it to Kneser (1953) with no derivation.
  - The forms I could confirm are the two-summand form and the h-summand form with Σ d(X_i) on the right. These are too weak here: the individual sets C_r may each have lower density 0, while only the weighted sum of counting functions is large.
  - The naive induction from two sets to t sets fails, because Kneser's inequality controls d(Y), not Y(N) pointwise.
  - I believe the t-summand liminf form is plausibly true. Kneser's method is the standard route, and Halberstam–Roth, *Sequences*, Ch. I may state it. But I could not confirm it.
  - Only "S contains an infinite AP tail" is actually needed. Because every C_r contains 0, a weaker statement would suffice, but I did not find a self-contained replacement.
  - **Before filing, someone should check Kneser 1953 Satz 1 or Halberstam–Roth for the several-summand liminf form.** If only the two-summand form exists, Lemma 4 has a gap at exactly this step.

### Status and priority
- v1 only, 15 Nov 2026, primary class math.GM. math.GM is an unusual class for established number theorists, and arXiv sometimes reclassifies papers there. It is worth noting but not evidence of error.
- No AI-use disclosure. No errata or rebuttals found by web search.
- Prior partial result: Veljjanoski (forum, Oct 2026; GitHub) proved the positive-lower-density case. The paper cites it, and fc already records it as `lowerDensity_pos`. I found no earlier full resolution.

---

## 2. #361: Matijasevick, arXiv:2611.17205v1 (12 Nov 2026, math.CO, 16 pp.)

### Problem statement (fc)
The docstring asks two questions: "What is the size of the largest set A ⊆ {1..⌊cn⌋} such that n is not a sum of a subset of A? Does this depend on n in an irregular way?" **The Lean statement formalizes only the first**, as `subsetSumAvoidanceNumber c = erdos_361.answer c` (an exact function, `question value`). The "irregular" question has no Lean counterpart. This is a docstring/Lean mismatch, and it matters here.

### Verbatim theorems
> **Corollary 1.5 (Irregularity)** (p. 3). Let 0 < c < 1. The numbers φ_q(c), q ∈ Q(c), are pairwise distinct limit points of f_c(n)/n. In particular f_c(n)/n does not converge, and the number of its limit points is at least the number of prime powers not exceeding 2 + log₂(1/min{c, 1 − c}), which tends to infinity as c → 0+ or c → 1−. Together with Theorem 1.1: f_c(n)/n converges if and only if c ≥ 1.

> **Theorem 1.4 (i)** (p. 2). f_c(n) ≤ (c/2 + o(1))n as n → ∞, and f_c(n) ≥ cn/2 − 1 for every odd n. **(ii)** Assume c < 1 and let q ∈ Q(c). Then f_c(n) ≤ (φ_q(c) + o(1))n as n → ∞ through the integers with snd(n) ≥ q, and f_c(n) ≥ φ_q(c)n − q whenever snd(n) = q.

> **Theorem 1.2 (Inverse theorem)** (p. 2). Let s ≥ 1, q = snd(s), ε > 0. There is T_0 = T_0(s, ε) such that for T ≥ T_0, E ≥ 1 with 2^{q−2}E ≤ sT: if A ⊆ [1, E] satisfies |A| ≥ E/q + εT, then sT is a sum of at most 2^{q−2}(⌈2s/ε⌉ + 1) distinct elements of A.

### Mapping and definitions
- The paper's f_c(n) = F(⌊cn⌋, n), where F(M, n) = max{|A| : A ⊆ [1,M], n ∉ Σ(A)} and Σ is taken over nonempty subsets. fc's `maxSubsetSumAvoidingCard` also quantifies over B = ∅, so it additionally requires n ≠ 0. The two agree for all n ≥ 1.
- **Author's Lean repo** (github.com/matejasevick/erdos361; read, not built):
  - The `Challenge.lean` and `Statement.lean` definitions are `Avoids A n := ∀ B ⊆ A, B.sum id = n → B = ∅`, `F M n := sup card over (Icc 1 M).powerset filtered by Avoids`, and `Fc c n := F ⌊c*n⌋₊ n`. These equal fc's definitions for every n ≥ 1; they differ only at n = 0, which is irrelevant to limits.
  - `erdos361_irregular (c) (0<c) (c<1) : ¬∃L, Tendsto (Fc c n / n) atTop (𝓝 L)` is a faithful statement of non-convergence.
  - Grep found no `sorry` outside Challenge.lean, and no `axiom` or `native_decide` in the development; the "axiom" hits are only in comments.
  - Per the paper, Comparator was not run. The repo was created and last pushed on 12 Nov 2026, in 4 commits.

### Proof check
- **Odd n:** the even numbers in [1,⌊cn⌋] avoid odd n, so f_c(n) ≥ ⌊⌊cn⌋/2⌋ and liminf over odd n of f_c(n)/n ≥ c/2. Trivial.
- **Even n (q = 3, s = 2):** I verified Theorem 1.2 step by step:
  - Lemma 2.2(a), "distinctification": replacing g,g by u, 2g−u lowers the excess, and the pairs are disjoint and number ≥ m > |support|.
  - Lemma 2.2(b): the random-deletion bound via r_3.
  - The gcd step: d < q, so d | s.
  - The normalization |B| ≥ (1/q+η)L, and y ∈ [2^{q−2}L, KL].
  - Lemma 2.3, the central interval: γ/2 = L+1−N missing points, and the case split in Step 3.
  - Lemma 2.5: if 2^jL ≥ 2N_j−3 for all j ≤ q−2, Freiman's 3k−3 bound gives N_{j+1} ≥ 3N_j−3, and the inequality (3/2)^{q−2} ≥ q/2 then forces L ≤ 3/(2η), a contradiction.
  - The pairing lemma 5.1 and Prop 5.2(b),(c) for q = 3. These give lim sup over even n of f_c(n)/n ≤ c/3 (c ≤ 1/2) or 2c/3 − 1/6 (c > 1/2). Both are < c/2 for 0 < c < 1.
  - So non-convergence holds for every 0 < c < 1. I did not separately verify the q ≥ 4 limit points, Corollary 1.6's exactness, or the alternative zero-sum route in §6; none of these is needed.
- **Priority remark:** Alon 1987 (J. Number Theory 27, Cor 2.6, f(N,2N) = (1/3+o(1))N) already gives, for even n:
  - f_c(n) ≤ f(n/2, n) ≲ n/6 when c ≤ 1/2;
  - f_c(n) ≲ (c − 1/3)n when 1/2 < c < 2/3, using the pairing lemma.
  
  Comparing with ≥ cn/2 on odd n, non-convergence follows from 1987 results for 1/3 < c < 2/3; the paper itself notes the c = 1/2 case. The site kept #361 open anyway. That suggests the intended question is the exact or structural description of f_c(n), or a stronger sense of "irregular" than non-convergence. This is why I do not give CONFIRMED.

### Can "irregular" fairly be read as non-convergence?
Partly. Non-convergence of f_c(n)/n, driven by the arithmetic of n (here snd(n)), is a reasonable rigorous meaning: f_c(n) is not ~ g(c)·n. The paper proves more than that: explicit limits along classes, and arbitrarily many limit points as c → 0 or c → 1. However:
- (a) The fc Lean statement asks for the exact value. The paper gives only asymptotics along some residue classes, plus the exact value for c ≥ 1.
- (b) The weak reading was already settled for a range of c by Alon 1987.
- (c) The liminf and the full set of limit points remain open for c ≠ 1/2 (the paper's own Problem 9.3).

Verdict: **CONDITIONAL-ON-SITE-WORDING.** If the site treats "irregular" as the question to be answered, this is a full answer to that part. Otherwise it is PARTIAL (the irregularity sub-question, plus c ≥ 1 exactly).

### Status
- v1 only, 12 Nov 2026.
- **AI disclosure** (Acknowledgments, p. 15): "based on ideas produced with a research pipeline combining the AI systems GPT-5 (OpenAI) and Claude (Anthropic)… the Lean formalization were prepared with the assistance of Claude."
- Sole author, Purdue address. No rebuttals found.

---

## 3. #521: Chen, Liu, Peng, Wang, Zhang, arXiv:2611.16157v2 (v1 12 Nov, v2 15 Nov 2026, math.PR, 49 pp.)

### Problem statement (fc)
`erdos_521 : ¬ Claim`, where Claim is: a.s. `realRootCount ω n / log n → 2/π`. Here `realRootCount = Set.ncard (rootSet ℝ)`, i.e. **distinct** real roots, of f_n = Σ_{k≤n} ε_k z^k with one infinite i.i.d. ±1 sequence. fc already tags this `research solved` and links a Lean proof (Star Fleet Math). The docstring says the result "was obtained first by others". Tao's wiki snapshot lists V. Kovač with GPT-5.5 Pro: 25 Apr 2026 "solution to variant" and 30 Apr 2026 "candidate full solution".

### Verbatim theorems
> **Theorem 1.1** (p. 3). Let {P_n} be the sequence in (1.1), and suppose that E|ξ_0|^{2+δ} < ∞ for some δ > 0. Almost surely, we have lim inf N_n(R∖[−1,1])/log n = 0, lim inf N_n/log n = 1/π. Moreover, lim sup N_n/log n ≥ 2/π almost surely. Consequently, N_n/log n almost surely has no limit.

> **Corollary 1.3** (p. 3). Let {P_n} be the sequence in (1.1), with P(ξ_0 = 1) = P(ξ_0 = −1) = 1/2. Then all conclusions of Theorem 1.2 hold, both for distinct real roots and for real roots counted with algebraic multiplicity.

Here N_n is "the number of distinct real roots of P_n" (p. 1), with a single infinite coefficient sequence. This matches fc. Theorem 1.2 (p. 3) also gives limsup = 1/π + C_*, with the limit set exactly [1/π, 1/π + C_*], under an exponential moment.

### Proof check (the part that refutes the Claim)
Only liminf N_n/log n ≤ 1/π < 2/π is needed. Chain (§4.1, p. 42–43):
1. **Lindley process.** W_j = (W_{j−1} − Z_j)^+ with Z_j = (−u_j−v_j, −u_j+v_j), u_j = ξ_{2j+1}, v_j = ξ_{2j}. The coordinatewise-maximum representation gives: W_m = 0 iff U_k ≤ −|V_k| for all k ≤ m, where U_k, V_k are backward partial sums. Verified.
2. **Recurrence (Rademacher case).** −Z_j is uniform on {(±2,0),(0,±2)}, so W/2 is a simple random walk on Z²_{≥0} with blocked steps turned into self-loops. The Nash–Williams cutsets have 2(r+1) edges each, so Σ 1/(conductance) diverges and the walk is recurrent: returns to 0 happen infinitely often a.s. Verified. The Peigné–Woess route for general laws was not checked and is not needed for ±1.
3. **Abel identity (4.2).** σQ_{2m+1}(y) = (1−y²)Σ_{k<m}(U_k + yV_k)y^{2k} + (U_m + yV_m)y^{2m}. I rederived it from the coefficient pattern of Q_{2m+1}: coefficient y^{2i} is u_{m−i} and coefficient y^{2i+1} is v_{m−i}. At a return time every bracket is ≤ 0. The k = 0 bracket is u_m + y v_m with |u_m| = 1 > |y v_m|, so it is strictly negative. Hence Q has no zeros in 0<|y|<1, i.e. P_{2m+1} has no real roots with |x| > 1. Verified.
   - Numerical sanity check: `/tmp/refC/scripts/chk521.py`, one ±1 sequence, 4001 coefficients. All 7 return times found gave polynomials with 0 exterior real roots, and Q < 0 on a grid in (−1,1)∖{0}.
4. **Do's inner strong law.** Lemma A.1, p. 46 = Do, AIHP 2026 / arXiv:2403.06353v2, Thm 1.1: N_n([−1,1])/log n → 1/π a.s. under 2+δ moments. The arXiv v2 abstract confirms this. Note that Do's v1 had wrongly claimed the full-line law → 2/π, and v2 retracted it to [−1,1]. Along return times N_n = N_n([−1,1]), so liminf ≤ 1/π. Combined with N_n ≥ N_n([−1,1]), liminf = 1/π. Verified, given Do's theorem.
5. **limsup ≥ 2/π.** This cites Do [Lemma 2.3, §2.1] for full-line convergence along dyadic degrees. I did not verify it. It is not needed to refute fc's Claim.

**Distinct versus multiplicity:** the argument counts distinct roots, as fc does. For the liminf bound, distinct ≤ with-multiplicity, so the upper bound transfers whichever convention Do uses. Cor 1.3 also covers multiplicity via Peled–Sen–Zeitouni (O(n^{−2}) multiple-root probability). The match is fine.

**Not checked:** §2–3 (the Gaussian large deviations, the KMT coupling, the constant C_*, the limit-set filling), about 40 pages. None of it is needed for #521 as posed.

### Independence and priority
**Not independent.** §4.1 (p. 42) says: "Its deterministic step is the paired-sum criterion of ChatGPT 5.5 Pro [4, Lemmas 7.1–7.2]". The references [3] and [4] are the Kovač/ChatGPT-5.5-Pro manuscripts of 24 and 29 Apr 2026. The paper also says (p. 2) that "[3, 4] rule out almost-sure convergence to 2/π for Gaussian and Rademacher coefficients". So the paper is a correct published-style write-up that reproduces the refutation, with the deterministic step re-proved in a few lines. Priority belongs to Kovač/GPT-5.5 Pro (April 2026). The genuinely new content is the exact limsup 1/π + C_* and the limit set [1/π, 1/π + C_*], which go beyond the problem.

### Status
- v2 15 Nov 2026; v1 12 Nov 2026, same size (55 KB). I did not diff v1 and v2.
- The authors make no AI-use disclosure for their own work; they cite the AI manuscripts as sources.
- No rebuttals found.
- Verdict: **CONFIRMED** that it correctly proves fc's `¬Claim` with a matching root convention, but it is **a non-independent confirmation**: not a new resolution, and nothing new to file for #521 itself. A possible venue note: it is the first paper giving the exact limsup and the limit set.
