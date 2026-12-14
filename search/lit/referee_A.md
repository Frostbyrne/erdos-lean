# Referee report, group A (2026-12-12)

I read each problem statement in `fc/FormalConjectures/ErdosProblems/{174,161,184}.lean` and in `ep/data/problems.yaml`. I read each paper in full from arXiv PDF (or the OpenAI repo PDF). I did not fetch erdosproblems.com, I did not read the sweep agent's notes, and I posted nothing.

| # | Claim | Verdict |
|---|-------|---------|
| 1 | #174, Pálvölgyi 2609.23327 disproves Graham's "every spherical set is Ramsey" | **CONFIRMED** |
| 2a | #174, OpenAI classification, Cor. 7.5 refutes the necessity direction of Leader–Russell–Walters (LRW) | **CONFIRMED** (preprint is unrefereed; I checked the key chain, see below) |
| 2b | #174, OpenAI Thm 1.1 "possibly solves" the main problem "characterise the Ramsey sets" | **CONDITIONAL-ON-SITE-WORDING** (an editorial call on whether a tensor criterion counts as a characterisation) |
| 3 | #161, Mubayi 2611.33108 Cor. 3: for k≥4 the only jump is at α=0 | **PARTIAL**: t≥4 is settled; t=3 at α=0 is still open, so the full question is not resolved. The fc header already cites this exact paper. |
| 4 | #184, Kim 2610.07840v2 solves the problem | **CONFIRMED** as a correct-looking, complete proof of exactly the stated problem (I checked the top level and early sections; Sections 4–6 were not checked line by line). Priority goes to OpenAI's Lean-formalised proof. |

---

## 1. #174, Pálvölgyi, "A cyclic non-Ramsey heptagon", arXiv:2609.23327v1 (20 Sep 2026)

**Statement on the problem.** The docstring of `erdos_174.variants.graham` reads "Graham has conjectured that every spherical set is Ramsey." The Lean statement is ∀ n, A ⊆ ℝⁿ, `A.Finite → Cospherical A → IsRamsey A`. The docstring and Lean agree; Lean just makes finiteness explicit, as `IsRamsey` requires. This variant is a named part of the fc file and is tagged `research open` at fc commit 257e566 (10 Dec 2026).

**Theorem (p. 1, verbatim).** "Theorem 1. For any transcendental r > 2, the seven-point set P = {(0, 0)} ∪ {(j, ±√(j(2r − j))) : j ∈ {1, 3, 4}} lies on the circle (x − r)² + y² = r² and is not Ramsey. In particular, one may take r = π."

**Mapping.** Take n = 2 and A = P. Then P is finite and cospherical, and its non-Ramsey property is exactly ¬`IsRamsey P`. The fc definition asks for a k such that for every d there is a k-colouring of ℝᵈ with no congruent monochromatic copy. The paper gives one colouring χ∘F with a fixed number of colours that works in every dimension. Dimensions d ≤ 1 are vacuous because P is not collinear. So the claim refutes `erdos_174.variants.graham` exactly.

**Proof steps I checked (all of them, by hand).**
- Circle membership: y² = j(2r−j) ⇔ x² − 2rx + y² = 0. Since r > 2, every point is real.
- Weights are 2 at the origin and −2, 2, −1 at each of the points with j = 1, 3, 4. Then Σλ = 2−4+4−2 = 0. The first moments are Σλx = −4+12−8 = 0, and Σλy = 0 by symmetry. The second moments are Σλx² = −4+36−32 = 0 and Σλxy = 0, and Σλy² = 2Σλ_j·j(2r−j) gives r-coefficient −8+24−16 = 0 and constant 4−36+32 = 0.
- D(p) = (0, j/y). Then ΣλD(p) = 0 by the ± symmetry. In ΣλD(p)pᵀ, the only nonzero row is (Σλ j x/y, Σλ j) = (0, 2(−2+6−4)) = 0.
- Σλ‖D(p)‖² = Σ 2λ_j·j/(2r−j) = −4/(2r−1)+12/(2r−3)−8/(2r−4). Over the common denominator with u = 2r, the numerator is −4(u²−7u+12)+12(u²−5u+4)−8(u²−4u+3) = −24. This confirms (3).
- The expansion of D(t + Ap): the zeroth, first and second moments kill the ‖D(t)‖², cross and ‖D(A)p‖² terms. The mixed term is 2·tr(AᵀD(A)·Σλ p D(p)ᵀ) = 0. AᵀA = I keeps the last term. Hence Σλ F(p') = −24 for every congruent copy in every ℝⁿ.
- The colouring step does not need Rado. Colour x by ⌊(x mod 48)/1.5⌋, which uses 32 colours. If a copy were monochromatic, then −24 = 48·(integer) + Σλ_pε_p with |Σλε| < 12·1.5 = 18, which is impossible. The existence of a derivation D with D(r) = 1 is standard (r transcendental, char 0).

**Status.** arXiv v1 only, no journal-ref and no withdrawal. AI disclosure on p. 1: "This manuscript was written entirely by ChatGPT. I (Dömötör Pálvölgyi) contributed nothing to the proofs or ideas". The Appendix is labelled unchecked, but the Appendix is not needed for this claim. I found no rebuttal.
- Formal corroboration: fc PR #7706 (open) links a Lean proof of `¬ erdos_174.variants.graham`, carlostoledo1891/heptagon-ramsey-lean@914298f, `graham_false'`. A maintainer (anxkhn) checked that the statement copy matches. That proof sits on OpenAI's Lean necessity direction. I did not rebuild it.
- Priority: I found no earlier disproof. OpenAI's 23 Sep paper (Prop. 7.7, a twelve-point example) cites Pálvölgyi as prior.
- Site status: problems.yaml still shows #174 as "open" (2025-08-31).

---

## 2. #174, OpenAI, "A classification of finite Euclidean Ramsey configurations", OpenAI Math Release, 23 Sep 2026

Source: github.com/openai/math/preprints/A-classification-of-finite-Euclidean-Ramsey-configurations-September-23-2026/paper.pdf. The repo's initial commit is adc7f124 (6 Oct 2026); the paper is 26 pp.

**Theorem 1.1 (p. 2, verbatim).** "Let A = {a1,…,as} ⊂ Rᵈ be a finite set of at least two points with affine span Rᵈ, and define pi, F, B, mF as above. Then A is Ramsey if and only if there is a matrix P ∈ Mat_{d+1}(B) such that (pi ⊗ 1)ᵀ P (1 ⊗ pi) = 0 (1 ≤ i ≤ s), (1) mF(Pαβ) = δαβ (1 ≤ α, β ≤ d). (2)" Here F = ℚ(coordinates), B = F ⊗_ℚ F, and mF is multiplication.

**Corollary 7.4 (p. 23).** "Every nonempty set of at most five distinct points on a circle is Ramsey. In particular, every cyclic quadrilateral is Ramsey."

**Corollary 7.5 (p. 23).** "For every transcendental a ∈ (−1, 1), the cyclic quadrilateral Ka = {(−1, 0), (1, 0), (a, √(1−a²)), (a, −√(1−a²))} is Ramsey and is not subtransitive."

The paper's Ramsey definition (p. 1) reads "for every integer r ≥ 2, there is an integer D ≥ 1 such that every map c : R^D → {1,…,r} is constant on a congruent copy of A". This is equivalent to fc `IsRamsey`.

### 2a. Refutation of LRW, CONFIRMED

**Mapping.** `erdos_174.variants.leader_russell_walters` states, for finite A, `IsRamsey A ↔ IsSubtransitive A`. K_a ⊂ ℝ² is a counterexample to "→".
- Non-subtransitivity comes from Leader–Russell–Walters, "Transitive sets and cyclic quadrilaterals", J. Combin. 2 (2011), arXiv:1012.5468, p. 2, verbatim: "Corollary 2. The cyclic quadrilateral with vertices (−1, 0), (1, 0), (a, √(1−a²)), (a, −√(1−a²)), where a is transcendental, does not embed into any transitive set."
- I checked that it follows from their Theorem 1: with z = (−1,0), y = (1,0), x = (a, s), w = (a, −s), we get w = z + α(x−z) + β(y−z) with α = −1 ≠ 1 and β = a+1, which is transcendental.
- That paper also states, as Conjecture 3, that these kites are *not* Ramsey, so Cor. 7.5 refutes that conjecture as well.
- Definition match: fc `IsTransitive` (an ambient isometry maps X onto itself) is equivalent to LRW's definition (the isometry group of a finite set acts transitively), because isometries between finite subsets extend.
- Docstring/Lean mismatch: the docstring says "rotations act transitively" but the Lean statement uses all isometries. The refutation holds under either reading, since rotation-transitive sets are a subclass.

**What the refutation rests on.** Cor. 7.4 → Prop. 7.3 → the *sufficiency* direction of Thm 1.1, which is the hard direction.

**Proof steps I checked.**
- Prop. 2.4 (necessity, pp. 6–7), fully. ℓ∘Φ = 0 gives Σᵢ Hᵢ(bᵢ) = −1 on every copy and ΣᵢHᵢ(z) = 0 pointwise. The colouring by K = 2^{s+1} intervals mod 2 then yields "odd integer with |·| < 1", a contradiction.
- Lemma 3.1 (completion and flatness: Q₂ ∈ ∩Jᵢ·R̂ ⇒ ∈ I·R̂, then truncation): the logic is sound.
- Lemma 4.2: Gaussian interpolation, d/dt φ_{S+tC} = D_Cφ, and the bound ∫(D_C b)⁻‖Ux‖² ≤ tr(USUᵀ).
- Lemma 4.3: convolution preserves coset sums and moment identity (18); the Taylor step gives n^kμ_n → D_C b.
- Lemma 4.1: from the equal multisets per coset, B₊−B₋ = I_d and tr B₋ < η, then padding gives Gram (1+η)I and ηI.
- Lemma 5.3: the weight synchronisation αₜ(1−ρ) = 1/t − ρ.
- Lemma 5.4: Ellis–Numakura and the corner group p(βS)p.
- Lemma 5.5: realising common factors by common strings.
- Prop. 5.1: in the Hales–Jewett step, t variable positions × weight 1/t give squared distances exactly ‖aᵢ−aⱼ‖².
- Lemma 6.1: (x,y)⁻¹ = (x⁻¹,x⁻¹)(y,x)(y⁻¹,y⁻¹).
- Lemma 6.2: the right-fraction product rules (23) and (24), and the commutator induction giving N^{(s−2)} ⊂ Lᵢ.
- Lemma 6.3: averaging pushes differences down the derived series, and the cost/degree ratio is ≤ (2B/m₀)((h−1)/h)^k.
- Prop. 6.4: μ/λ ≤ q + sδ.
- Final assembly: q < 1/(2n) and δ = 1/(2sn) give a ratio < 1/n.
- Prop. 7.3: the adjugate trick z = det M·b − ι adj(M)Db ∈ ker D with m_F(z) = δh.
- Cor. 7.4: products of two chords vanish at four of the five circle points and not at the fifth, because no three circle points are collinear.

I found no error. I did not re-derive every estimate in Lemmas 4.2/4.3 (the Schwartz-tail and uniform O(n⁻¹) bounds) or every case of the orbit-by-orbit bookkeeping in Lemma 6.3.

**Formal corroboration (not rebuilt by me).** openai/math contains Lean proofs whose statements match the claims:
- `lean/ComparatorChallenges/EuclideanRamsey.lean` has `theorem classification … : Ramsey a ↔ FieldCriterion a`.
- `EuclideanRamseyCircle.lean` has `at_most_five_circle_points_ramsey`.
- `EuclideanRamseyTransitive.lean` covers transitive subsets.
- The solution modules in `lean/OAI/Combinatorics/EuclideanRamsey/` (47 files) contain no `sorry`, `admit` or `axiom`, and the comparator JSON permits only propext/Quot.sound/Classical.choice.
- A third party (heptagon-ramsey-lean, fc PR #7706) built against this library and ran leanchecker/nanoda on it. That exercises the necessity half.
- Cor. 7.5 itself is not formalised; the LRW non-embedding step is the published LRW result.

**Status.** Unrefereed OpenAI preprint, authored "OpenAI" (fully AI). It has a single commit, with no errata or critiques found. Related open fc issue/PRs: #6975 ("Add the Ramsey property for at most five points on a circle"), #7517 and #9422. Site: open per problems.yaml.

### 2b. "Possibly solves", CONDITIONAL-ON-SITE-WORDING

**What the main problem asks.** `erdos_174` reads "Characterise the Ramsey sets in ℝⁿ". In Lean, the set {A | IsRamsey A} equals `erdos_174.answer n` (a sorry'd answer, tagged `question value`).

**What Theorem 1.1 gives.** It is a genuine if-and-only-if criterion for every finite set:
- singletons are handled separately;
- the empty set is trivially Ramsey in fc's `IsRamsey`, and the paper excludes it;
- the Lean module provides `classification_nonempty` for arbitrary ambient dimension.

So the answer set can be written down.

**Why the verdict is conditional.** Whether an algebraic tensor criterion over F⊗_ℚF counts as "characterising" the Ramsey sets is an editorial judgement. The paper itself says (p. 3): "It is not a procedure for recovering those relations from numerical approximations to arbitrary real coordinates." The verdict also depends on the sufficiency proof, which is AI-authored and unrefereed but Lean-formalised per the repo. Recommend: report it as a claimed full classification with a Lean proof, and leave the status change to the site.

---

## 3. #161 ($500), Mubayi, "Large blow-ups of uniform hypergraphs", arXiv:2611.33108v1 (24 Nov 2026)

**Same paper as the fc citation?** Yes. The fc header cites "[Mu26] Mubayi, Dhruv, *Large blow-ups of uniform hypergraphs* (2026), arXiv:2611.33108v1".
- The `erdos_161.parts.i` docstring already says "For t ≥ 4, α = 0 is the only jump by [Mu26, Corollary 3], while the jump at α = 0 for triples (t = 3) remains open."
- `erdos_161.parts.ii` (t ≥ 3, all positive α, β give the same order) is tagged `research solved` on the strength of Mu26.

So fc already credits this paper. problems.yaml still shows #161 "open" (2025-08-31), so the site, as far as the local data shows, may not.

**Theorems (pp. 2–3, verbatim).**
- "Theorem 1. Fix integers h ≥ k ≥ 2 and a real a > 0. There are b > 0 and n0 such that every n-vertex k-graph with n ≥ n0 and at least anʰ copies of K_h^(k) contains K_h^(k)[t] for some t ≥ b(log n)^{1/(k−1)}."
- "Corollary 3. For each k ≥ 2 and each fixed 0 < α < 1/2, F_2^(k)(n, α) = Θ_{k,α}((log n)^{1/(k−1)}). For k ≥ 4, the value α = 0 is the only jump in the asymptotic order of F_2^(k)(n, α) on 0 ≤ α < 1/2."
- p. 3: "Whether there is a jump at zero for triples remains open."

**Mapping and mismatches.**
- *Strict vs non-strict.* Erdős and Mubayi require "more than α·C(|S|,k)". fc requires "at least α·C(|X|,t)" plus a positivity clause. fc's docstring sandwiches F_strict(α/2) ≤ F(α) ≤ F_strict(α), so Θ-orders agree for 0 < α < 1/2. The α = 0 convention ("each colour occurs") matches.
- *What is resolved.* For t ≥ 4 the order is constant on (0, 1/2) and jumps at 0, so there is exactly one jump. For t = 3 (CFS 2011 plus Mubayi) there is no jump on (0, 1/2). Whether there is a jump at 0 for t = 3 is open; it is equivalent to log r₃(K_s;2)/s² → ∞ (Erdős–Hajnal stepping-up for triples). For t = 2 there is no jump.
- So "only one jump?" has a complete answer for every t ≠ 3. For t = 3, the "at most one jump, at 0" part is settled.
- In Lean, `parts.i` quantifies over all t ≥ 1 with one answer set per t, so it is not resolvable while t = 3 is open. `parts.ii` (t ≥ 3, positive α) is resolved.
- Is "k ≥ 4" or "positive α only" a part that the site names explicitly? Per Mubayi, Erdős "singled out k > 3 as the range in which this might fail". I cannot check this without the site.
- The abstract's phrasing, "For k ≥ 4, this … answers a 1990 question of Erdős for which he offered a $500 prize", is accurate only for k ≥ 4. The prize question as a whole is not closed because of t = 3.

**Proof steps I checked.**
- Lemma 4 (p. 8–9). The Hölder step: ρ(J) = E_Y Π_u (d_u/N) ≤ Π_u ρ(S_{i,u}J)^{1/t}. The h-fold iteration gives ρ(J) ≤ ρ([t]ʰ)^{|J|/tʰ}; I verified that S_{h,j_h}…S_{1,j_1}J is full or empty according to (j₁…j_h) ∈ J. Then Σ_X 1/ρ(J(X)) = Σ_J n_J/ρ(J) ≤ Q|X|. AM–GM and the exact identity E|J(X)|/tʰ = p give ρ_full ≥ Q^{−1/p}.
- Proof of Thm 1. Q ≤ 2^{m t^k} because clique patterns are determined by the k-wise edge indicators. With list length 2t, ρ_full ≤ h·C(N,t)(t/N)^{2t} ≤ h(et/N)^t. With t = c(log N)^{1/(k−1)} and 2^k m c^{k−1} ≤ p₀/2, the left side is ≥ √N, which contradicts the right side being O(t).
- Cor. 2 (adding non-edges of H). Cor. 3: R = r_k(K_h;q) parts, a monochromatic K_h[t], and the fraction of crossing k-sets ≥ 1 − C(k,2)/h ≥ 1 − α. The random upper bound uses Chernoff with ξ = 1 − 2α. The k ≥ 4 step uses stepping-up r_k(K_s;2) ≥ 2^{2^{cs}}, giving F(n,0) = O(log log n).
- I also checked the triangle case (Section 2.2) and the single-edge case.
- Not checked: the tetrahedron appendix (it is illustrative only).

The argument is short and elementary. I found no gap, which is notable for a 1976 conjecture, so independent expert reading is advisable.

**Status.** arXiv v1 only, no journal-ref, no comments, no withdrawal. AI disclosure (p. 13): "AI tools (GPT 6.2 Astra) generated the main proof ideas … I have independently checked all proofs and take full responsibility". No critiques found. fc also links a Lean formalisation (Ren26, Palomar) of the reduction `of_hypergraph_nikiforov`, which is conditional on the Nikiforov-type hypothesis that Mubayi's Thm 1 supplies. The hypothesis itself is not formalised.

---

## 4. #184, Jaehoon Kim, "A proof of the Erdős–Gallai cycle decomposition conjecture", arXiv:2610.07840v2

v1 is dated 6 Oct 2026 (42 KB); v2, the version I read, is dated 9 Oct 2026 (32 KB).

**Problem.** Docstring: "Any graph on n vertices can be decomposed into O(n) many edge-disjoint cycles and edges." Lean `erdos_184`: ∃ f = O(n) such that for every finite simple graph G there is a finset D of subgraphs, each `IsCycleOrEdge` (connected and 2-regular, or exactly one edge), with `IsDecomposition G D` and |D| ≤ f(|V|). The docstring and Lean agree.
- No specific constant is asked for. The (1+c)n lower bound is a separate `variants.lower_bound`.
- problems.yaml marks it "open (Lean)", with formal status Lean via OpenAI's Main.lean#L207 (fc #6898) and the note "Not yet digested by a human reader, so the informal status remains open." Forum: `proof_claims: 2`.

**Theorem (p. 1, verbatim).** "Theorem 1.1. The edges of every n-vertex graph can be decomposed into O(n) cycles and edges." Section 1.2 defines decomposition: "A decomposition of a graph G into cycles and edges is a partition of E(G) into the edge sets of cycles and single edges."
- All graphs are finite and simple, matching Lean.
- Cycles and edges both count, and the paper's total is "at most 14kn cycles and edges" (p. 4), with k an absolute constant.
- So f(n) = 14kn works in Lean, for all n and not just large n.

**Constant.** The constant is absolute but large and not optimised (p. 21: "Our constant is large … It would be interesting to determine the optimal constant, which is at least 3/2"). That fully meets the O(n) form. If the site page additionally asks for the optimal constant, that part stays open; I cannot check this without the site.

**Proof steps I checked.**
- Top-level procedure (pp. 3–4), fully.
  - Step (a) runs at most n times, each recording fewer than k single edges.
  - Step (b): f(d) − f(d−2) = ½∫_{d−1}^{d+1} x^{−3/2} ≥ d^{−3/2} ≥ b^{−3/2}, so each heavy cycle drops Φ < n by ≥ 1, giving ≤ n cycles.
  - Step (c): the ≥ |S|/12 vertices with ≤ 2 outside neighbours drop below degree k, are isolated by (a), and never reappear. So Σ|S| ≤ 12n, and (c) uses ≤ 12kn parts.
  - The hypotheses of Thm 1.3 (light, δ ≥ k ≥ δ₀) and Thm 1.4 (δ(R′[S]) ≥ |S|^{1/1000}, C_{1/1000} ≤ k) hold at each call.
- Lemma 3.1 and Lemma 3.2 (DFS-forest region/separator construction), fully.
- The final counting of Thm 1.4 (pp. 20–21): (15 + 2b_α)n parts.
- Not checked line by line: Section 4 (cherry/cycle counting Lemmas 4.1–4.3), Section 5 (the five-step proof of Thm 1.3) and Sections 6.1–6.3 (expander routing).
- Thm 1.4 relies on published inputs: Bucić–Montgomery (Adv. Math.) Thm 6.2 and Conlon–Fox–Sudakov (RSA 2014) Thm 6.3. I did not check that each is quoted faithfully.

**Status, independence and priority.**
- arXiv v2, no journal-ref, no withdrawal. No critiques found; a secondary tracker (kingy.ai) lists it as a provisional preprint.
- AI disclosure (p. 21): "The author made extensive use of ChatGPT (OpenAI) and Claude (Anthropic) in developing the arguments … The author has verified all results".
- Note added (p. 21): "After the first version of this paper was submitted to arXiv, and before it appeared, OpenAI announced an independent proof of Conjecture 1 [18]." OpenAI's proof is a different strategy (induction plus cut-expander quotients).
- Priority: OpenAI's preprint "A linear cycle-and-edge decomposition of every graph" is dated 24 Sep 2026 and comes with a Lean proof. The openai/math repo's public initial commit is 6 Oct 2026 21:58 UTC, about 15 h after Kim's v1 at 06:42 UTC. So the work is independent and nearly simultaneous, with OpenAI's work dated earlier.

**Bottom line.** This is a human-verified, independent informal proof of exactly the stated problem. It is a reasonable basis for moving the informal status from "open" to "proved", but on priority the credit is shared with, or goes first to, OpenAI's paper and Lean proof.
