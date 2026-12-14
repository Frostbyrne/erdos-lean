# Chunk 1 literature-resolution candidates

Sweep date: 2026-12-10. Snapshots used: formal-conjectures (fc) and teorth/erdosproblems (ep) as of
2026-12-10. erdosproblems.com itself was NOT fetched; the main session must check each problem page and
forum thread by hand before anything is reported.

Two candidates. Both are recent arXiv-only preprints with no journal version, so neither is refereed.
No candidate is a full resolution of the problem's main question.

Dedupe (per DEDUPE_NOTE.md): I grepped the local wiki clone (wiki/*.md, frozen 2026-06-30) for the
problem numbers 338 and 361 (whole-word) and for 2611.33191, 2611.17205, Matijasevick and "restricted
order". There were no hits. Both papers postdate the wiki freeze, so the site comment threads still
need the main session's manual check.

---

## Candidate 1: Problem 338, the finite-removal variant (plus a claimed answer to the main question)

### Problem (quoted from fc `ErdosProblems/338.lean`)
Main question (`erdos_338`, research open):
> The restricted order of a basis $A$ is the least integer $t$ (if it exists) such that every large
> integer is the sum of at most $t$ distinct summands from $A$. What are necessary and sufficient
> conditions that this exists?

Variant `erdos_338.variants.basis_after_finite_removal` (research open):
> Is it true that if $A \setminus F$ is a basis for all finite sets $F$ then $A$ must have a
> restricted order?

Lean: `∀ A : Set ℕ, (∀ F : Set ℕ, F.Finite → ∃ h, HasOrder (A \ F) h) → ∃ t, HasRestrictedOrder A t`.
Here `HasOrder A h` means every sufficiently large natural number is a sum of at most h elements of
A, with repetition allowed. `HasRestrictedOrder A t` means every sufficiently large natural number is
a sum of at most t distinct elements of A.

Variant `erdos_338.variants.same_order_after_finite_removal` (research open): the same conclusion
under the stronger hypothesis that every $A \setminus F$ has the same exact order.

### Citation
Shi-Qiang Chen, Quan-Hui Yang, Lilu Zhao, "On a problem of Erdős and Graham related to restricted
order", arXiv:2611.33191v1 [math.GM], 15 Nov 2026. arXiv-only, with no journal reference. The paper
has no AI-use statement.

### Theorem text (verbatim from the arXiv v1 PDF, p. 2)
Definitions (p. 2): "S_j(A) = ∪_{i=0}^{j} iA", where "iA is the set of sums of i elements of A,
where repetitions are allowed, and 0A = {0}". "R_j(A) = {Σ_{a∈F} a : F ⊆ A, |F| ≤ j}. The summands
in R_j(A) are distinct". X ∼ Y means both X \ Y and Y \ X are finite.
"ord(A) = min{h ≥ 1 : S_h(A) ∼ N}, ord_R(A) = min{h ≥ 1 : R_h(A) ∼ N}. If the corresponding minimum
does not exist, we set the order equal to ∞."

> "Erdős–Graham's Problem. Let A ⊆ N. Is it true that if ord(A \ F) < ∞ for every finite subset
> F ⊆ A, then ord_R(A) < ∞? In this paper, we resolve the above Erdős–Graham problem affirmatively.
> **Theorem 1.** Let A ⊆ N. Suppose that ord(A \ F) < ∞ for every finite subset F ⊆ A. Then
> ord_R(A) < ∞."

> "**Theorem 2 (The local to global principle).** Let A ⊆ N with ord(A) < ∞. Then ord_R(A) < ∞ if
> and only if A is complete modulo q for every integer q ≥ 1."
> (Here A is complete modulo q if Σ(A) mod q = Z/qZ, where Σ(A) = ∪_j R_j(A) is the set of finite
> subset sums.) "Erdős and Graham [3, p.206] also asked the following: 'What are necessary and
> sufficient conditions on a basis A to have restricted order?' Theorem 2 provides an answer to this
> question."

Theorem 1 is proved in Section 5 (pp. 16–17) from Theorem 2: gcd(A ∩ [N,∞)) = 1 for every N, so A
is complete modulo every q. Theorem 2 is proved in Section 4 (pp. 14–15), using Theorem 3
(local completeness implies uniform local completeness) and Lemmas based on Hegyvári–Hennecart–Plagne
and Kneser-type results.

### Line-by-line match (Theorem 1 against `basis_after_finite_removal`)
- ∀ A ⊆ ℕ: the paper has A ⊆ N, where N includes 0. fc takes `A : Set ℕ`. These are the same.
- The hypothesis "∀ finite F, A \ F has finite order": the paper ranges over finite F ⊆ A, and fc
  over all finite F : Set ℕ. These are equivalent, since A \ F = A \ (F ∩ A).
- "Has finite order" / `∃ h, HasOrder (A \ F) h`: the paper's S_h(X) ∼ N (sums of at most h
  elements, with repetition, cofinitely many naturals). This is exactly `HasOrder`, which uses a
  multiset of at most h elements and all sufficiently large m.
- Conclusion "ord_R(A) < ∞" / `∃ t, HasRestrictedOrder A t`: R_t(A) ∼ N means sums of at most t
  distinct elements cover all but finitely many naturals. This is exactly `HasRestrictedOrder`,
  which uses a Finset of at most t elements.
- The `same_order_after_finite_removal` variant follows at once, because its hypothesis implies the
  hypothesis of Theorem 1.
- The main question `erdos_338`: Theorem 2 gives an explicit condition, "A is complete modulo q for
  every q ≥ 1", for bases (`∃ h, HasOrder A h`). The fc docstring says whether a condition is a
  satisfactory answer "is up to human judgement".

### Differences found
1. fc lets F be any finite set of naturals, while the paper requires F ⊆ A. As noted above, these
   are equivalent.
2. Theorem 2 answers the main question only if the maintainers accept "locally complete" as a
   satisfactory necessary-and-sufficient condition. That condition is not purely structural, since
   it quantifies over all moduli q.
3. The variant `erdos_338.variants.eq_order` (when restricted order = order) and
   `variants.bounded_by_order` are not addressed. They remain open.
4. The paper is an unrefereed v1. Its arXiv category is math.GM, which is unusual for this content
   and may be a moderator reclassification.
5. fc credits only a forum partial result for this variant (Veljjanoski, 1 Oct 2026, for A of
   positive lower density). The paper cites that result as its ref [11], a GitHub repository.

### Classification
- Theorem 1: **solves a stated part**. It solves the variants `basis_after_finite_removal` and
  `same_order_after_finite_removal`, which the problem asks as explicit sub-questions.
- Theorem 2: claims an answer to the main question. Whether that counts as an answer is up to human
  judgement. Do not call the problem "solved" on this basis alone.

### Confidence
High that the paper's theorem matches the stated sub-question exactly. The authors are established
additive number theorists, and the proof of Theorem 1 given Theorem 2 is short and checks out. I did
not verify Theorem 2's proof line by line.

### Why the site probably does not credit it
- The fc file, as of 2026-12-10, marks the variant open and credits only Veljjanoski's forum partial
  result.
- ep `problems.yaml` lists #338 as open.
- No issue or PR in teorth/erdosproblems mentions 2611.33191 or "restricted order".
- The paper appeared on arXiv on 15 Nov 2026.

---

## Candidate 2: Problem 361, the irregularity question

### Problem (quoted from fc `ErdosProblems/361.lean`)
> Let $c > 0$ and $n$ be some large integer. What is the size of the largest set
> $A \subseteq \{1, \ldots, \lfloor c n \rfloor\}$ such that $n$ is not a sum of a subset of $A$?
> Does this depend on $n$ in an irregular way?

fc formalizes only the first question, as `subsetSumAvoidanceNumber c = erdos_361.answer c` with an
unknown answer function. Here subsetSumAvoidanceNumber c n = max |A| over A ⊆ [1, ⌊cn⌋₊] such that
no subset of A sums to n. The second question is not formalized.

### Citation
Mateo Matijasevick, "Forbidden subset sums in a linear range: an inverse theorem and the
Erdős–Graham irregularity problem", arXiv:2611.17205v1 [math.CO], 12 Nov 2026, 16 pp. arXiv-only.
The acknowledgments say: "This paper is based on ideas produced with a research pipeline combining
the AI systems GPT-5 (OpenAI) and Claude (Anthropic). The literature search, the numerical
computations, and the Lean formalization were prepared with the assistance of Claude." The Lean
repository is github.com/matejasevick/erdos361, created 2026-11-12.
**This is an AI-assisted, single-author, unrefereed preprint and needs extra scrutiny.**

### Theorem text (verbatim, pp. 1–2)
Notation: "F(M, n) = max{|A| : A ⊆ [1, M], n ∉ Σ(A)}, f_c(n) = F(⌊cn⌋, n) (c > 0)", where Σ(A) is
the set of subset sums.
> "Theorem 1.1 (Regular range). For all integers 1 ≤ n ≤ M we have F(M, n) = M − ⌈n/2⌉.
> Consequently, for every c ≥ 1 and n ≥ 1, f_c(n) = ⌊cn⌋ − ⌈n/2⌉, and f_c(n)/n → c − 1/2."

> "Theorem 1.4 (Asymptotics for 0 < c < 1). Let 0 < c ≤ 1. (i) f_c(n) ≤ (c/2 + o(1))n as n → ∞,
> and f_c(n) ≥ cn/2 − 1 for every odd n. Hence limsup f_c(n)/n = c/2 = lim_{n odd} f_c(n)/n.
> (ii) Assume c < 1 and let q ∈ Q(c). Then f_c(n) ≤ (φ_q(c) + o(1))n as n → ∞ through the integers
> with snd(n) ≥ q, and f_c(n) ≥ φ_q(c)n − q whenever snd(n) = q. ..."

> "Corollary 1.5 (Irregularity). Let 0 < c < 1. The numbers φ_q(c), q ∈ Q(c), are pairwise distinct
> limit points of f_c(n)/n. In particular f_c(n)/n does not converge ... Together with Theorem 1.1:
> f_c(n)/n converges if and only if c ≥ 1."

> "Corollary 1.6 (c = 1/2). f_{1/2}(n)/n → 1/4 along odd n and f_{1/2}(n)/n → 1/6 along even n.
> Hence the set of limit points of f_{1/2}(n)/n is exactly {1/6, 1/4}."

Here snd(n) is the least positive non-divisor of n, φ_q(c) = max{c/q, c − 1/2 + (1−c)/q}, and Q(c) is
the set of prime powers q with 2^{q−2} min{c, 1−c} ≤ 1, which always contains 2 and 3.

The Lean challenge file (`Challenge.lean` in the repository) states `erdos361_irregular`:
`∀ c, 0 < c → c < 1 → ¬ ∃ L, Tendsto (fun n => (Fc c n : ℝ)/n) atTop (nhds L)`, with
`Fc c n = F ⌊c*n⌋₊ n`. Its `F` and `Avoids` definitions agree with fc's
`subsetSumAvoidanceNumber` and `AvoidsSubsetSum`. fc's AvoidsSubsetSum forbids every subset,
including ∅, from summing to n, and that is equivalent for n ≥ 1.

### Line-by-line match
- "c > 0, n large": the paper treats every c > 0, splitting into c ≥ 1 and 0 < c < 1, and studies
  n → ∞.
- "Largest A ⊆ {1..⌊cn⌋} with n not a subset sum": this is the paper's f_c(n) = F(⌊cn⌋, n), the same
  as fc's `subsetSumAvoidanceNumber c n`.
- "Does this depend on n in an irregular way?": Corollary 1.5 says that for every 0 < c < 1,
  f_c(n)/n has at least two distinct limit points, along odd n and along n ≡ 2, 4 (mod 6), so it
  does not converge. For c ≥ 1 there is an exact closed form, so the dependence is regular. This
  answers the second question, reading "irregular" as non-convergence of f_c(n)/n.
- "What is the size?": answered exactly for c ≥ 1, by Theorem 1.1. For 0 < c < 1 it is answered
  asymptotically only along the classes snd(n) = q ∈ Q(c). It is open along the other classes, as
  the paper itself says in Section 9.

### Differences found
1. "Irregular way" is informal. The paper reads it as "f_c(n)/n does not converge" (plus a count of
   limit points). The maintainers may want a different reading. That is a judgement call.
2. The first question, an exact size or formula for all c, is NOT fully answered for 0 < c < 1. fc's
   formal statement (`= answer c`) is therefore not resolved.
3. The c ≥ 1 formula is, by the paper's own account, already noted in the forum discussion of #361.
   The new content is the upper bounds for 0 < c < 1.
4. The preprint is AI-assisted and unrefereed. The author reports that the key statements, including
   `erdos361_irregular`, are machine-checked in Lean using only the standard axioms. I did not
   rebuild the Lean project (no heavy compute).
5. fc's `n` ranges over ℕ, including n = 0, and fc uses ⌊·⌋₊. Both agree with the repository's
   statements. This does not matter for asymptotics.

### Classification
**Solves a stated part.** It answers the problem's explicit second question ("Does this depend on n
in an irregular way?": yes for 0 < c < 1, no for c ≥ 1). It gives only a partial answer to the first
question.

### Confidence
Medium. The statement match is clear, but the paper is a fresh AI-assisted preprint and "irregular"
needs a reading.

### Why the site probably does not credit it
- fc 361 has no references at all and keeps the problem open.
- ep `problems.yaml` lists #361 as open, last updated 2025-08-31. The forum shows 2 proof-claim
  posts, which may or may not be this paper.
- No issue or PR in teorth/erdosproblems mentions 2611.17205 or Matijasevick.
- The main session must check the forum thread, because the paper says it reproduces forum
  constructions and data.
