# Chunk 3 literature-resolution candidates

Sweep of the 99 problems in `chunk3.json`, run 2026-12-10 to 2026-12-12. Every candidate was
checked against: the fc header and docstrings (clone dated 2026-12-10); `gh issue/pr list -R
teorth/erdosproblems --search <n>` (no hits for any candidate); `ep/data/problems.yaml`
(all six show `status: open` or `open (Lean)`); and the local wiki clone (frozen 2026-06-30;
no row for 786, 876, 881, 944 or 979; 951 has rows from January 2026 for an unnamed "variant",
see the note under 951). I did not fetch erdosproblems.com, so whether the site already credits
each paper, in its comments or forum, still has to be checked by hand.

Ordering: the full disproofs come first, then the stated parts.

---

## 786: disproves both parts (high confidence, but arXiv-only and AI-assisted)

**Problem (fc docstrings, parts i and ii).** "Let $\epsilon > 0$. Is there some set
$A\subset\mathbb{N}$ of density $> 1 - \epsilon$ such that $a_1\cdots a_r = b_1\cdots b_s$ with
$a_i, b_j\in A$ can only hold when $r = s$?" and "Is there some set $A\subset\{1, ..., N\}$ of size
$\geq (1 - o(1))N$ such that $a_1\cdots a_r = b_1\cdots b_s$ with $a_i, b_j\in A$ can only hold
when $r = s$?" In fc, `Set.IsMulCardSet` quantifies over Finsets `a b ⊆ A`, so the elements on each
side are distinct.

**Citation.** Shisheng Li, *A negative answer to Erdős Problem #786*, arXiv:2609.37471v1
[math.NT], 28 Sep 2026 (the PDF is dated 30 Sep 2026; 6 pp.). Lean:
github.com/daizisheng/erdos-786 (created 2026-09-28). Not published in a journal. The
Acknowledgements say: "This work was carried out with substantial assistance from AI systems
(OpenAI's GPT models and Anthropic's Claude), including the development of the proofs and the Lean
formalization."

**Theorems (p. 2, quoted).**
> Theorem 1. For every N ≥ 286 and every admissible A ⊆ {1,...,N}, Σ_{a∈A} 1/a ≤ ½ log N +
> (log log N + 2)². Consequently an admissible set has upper logarithmic density at most 1/2, and
> natural density at most 1/2 whenever the latter exists.
>
> Theorem 2. There is an absolute constant η > 0 such that for all sufficiently large N, every
> admissible A ⊆ {1,...,N} satisfies |A| < (1 − η)N. One may take η = e^{−5000} for N ≥ e^{200000}.
>
> "Theorem 2 answers (ii) negatively, and also (i)…"

Here "admissible" means property (P): "S, T ⊆ A finite, ∏_{s∈S} s = ∏_{t∈T} t ⟹ |S| = |T|"
(p. 1).

**Match, line by line.**
- Elements are distinct, as in the fc Finset definition. (P) is stated for finite subsets S, T,
  which is exactly `IsMulCardSet`.
- Part (i), "for every ε > 0 is there A of density > 1−ε": Theorem 1 says no admissible set has
  natural density > 1/2. So for ε = 1/2 no such A exists, and the answer is no. (The fc statement
  also needs 0 ∉ A; that only narrows the existential, so the negation still holds.)
- Part (ii), "A ⊆ [1,N] with |A| ≥ (1−o(1))N": Theorem 2 gives |A| < (1−η)N for every
  admissible A, all large N. So no o(1) works, and the answer is no.
- §5 (p. 5) says both fc statements, `erdos_786.parts.i` and `parts.ii`, are proved in Lean "in
  the form False ↔ (statement)", with definitions copied verbatim and only the standard axioms.

**Differences.**
- The paper settles the distinct-elements version. It says (p. 1–2) that the repetition-allowed
  version was already settled by Erdős–Ruzsa–Sárközy (density 1/2) and by Granville–Soundararajan
  via Tao, and that the problem page "lists the distinct version as open". Check that the site's
  statement is the distinct version; fc's Finset formalisation is.
- Theorem 1, the density bound 1/2, is not formalised. Only Theorem 2, the route through
  (1−η)N, is in Lean.
- It credits earlier partial work: Gessel's forum proof claim and gist, 7/8 density bound for (i),
  6 Sep 2026.

**Why probably uncredited.** The fc header has no reference beyond the site. `problems.yaml` has
786 as `open`, last updated 2025-08-31, `formal_status: unformalized`. The wiki has no 786 row,
and there are no gh issues or PRs. The paper's own Lean claim against fc has not reached fc
(fc still marks both parts `research open`).

---

## 881: disproves (high confidence on the mathematics because of the Lean proof; arXiv-only preprint)

**Problem (fc docstring).** "Let `A ⊂ ℕ` be an additive basis of order `k` which is minimal in the
sense that if `B ⊂ A` is any infinite set, then `A \ B` is not a basis of order `k`. Must there
exist an infinite `B ⊂ A` such that `A \ B` is an additive basis of order `k + 1`?"

**Citation.** Max Guillabert (CRX) and C. Camelo (Warwick), *Erdős Problem #881 has a negative
answer at order 17*, arXiv:2612.07791v1 [math.CO], 4 Dec 2026 (11 pp.). Lean:
github.com/max-otc/crx-erdos-881, Palomar PALOMAR-2026-12-03-000121, formal-conjectures PR #9223.

**Theorems (pp. 2–3, quoted).**
> Theorem 1.1 (k = 17, Lean-verified). There are a set A ⊆ N and an integer t0 ∈ N such that: (i)
> 0 ∈ A; (ii) 17A ⊇ [t0, ∞); (iii) every nonzero a ∈ A has a private target n_a ∈ N with n_a ∉
> 18(A \ {a}); (iv) n_a ≠ n_a′ for distinct nonzero a, a′ ∈ A.
>
> Corollary 1.2 (disproof of Erdős Problem #881). Let A be as in Theorem 1.1. In the exact and in
> the at-most convention, A is a minimal asymptotic additive basis of order 17, and A \ B is not an
> asymptotic additive basis of order 18 for any infinite B ⊆ A. Hence the answer to Problem #881
> is negative.

**Match.**
- "minimal basis of order k (infinite-deletion minimality)": Corollary 1.2 proves this for k = 17,
  using the paper's definition on p. 1, which is the infinite-B form, not the strong single-element
  form.
- "must there exist an infinite B with A\B a basis of order k+1": no such B exists for k = 17. So
  the universal question has the answer no.
- Both summation conventions are covered. The exact one is in Lean and matches fc `erdos_881`. The
  at-most one is handled on paper using 0 ∈ A and the padding lemma.

**Differences.**
- It is a counterexample at one order, k = 17. It says nothing about 3 ≤ k ≤ 16; it expects the
  method to work for k ≥ 13 but does not claim it. Since the problem asks "must", one
  counterexample settles it, but the site may want to record that it is answered for k = 17 only.
- It has 0 ∈ A, and the definitions use N = {0,1,2,…}. If the site intends A ⊆ {1,2,…}, the
  at-most-convention argument needs rechecking. The paper's argument for that convention relies on
  0 ∈ A.
- An earlier forum claim (3 May 2026) of a negative answer for all k ≥ 2 is reported there to have
  major gaps. A positive answer for k = 2 is claimed in formal-conjectures PR #7858 (fc variant
  `two` is marked solved with a Palomar link). The two are consistent.

**Why probably uncredited.** `problems.yaml` has 881 as `open (Lean)`, both updated 2026-12-04.
Under MAINTENANCE.md, `open (Lean)` means an undigested formal proof, with the informal status
still open. The fc header lists no paper, only the Palomar link. The paper is 6 days old, and the
wiki has no row for 881.

---

## 876 (part i): disproves the stated question "Is it possible that a_{n+1}−a_n < n?" (medium confidence; non-arXiv preprint)

**Problem (fc docstring for `erdos_876.parts.i`).** "Let $A=\{a_1<a_2<\cdots\}\subset \mathbb{N}$
be an infinite sum-free set - that is, there are no solutions to $a=b_1+\cdots+b_r$ with
$b_1<\cdots<b_r<a\in A$. How small can $a_{n+1}-a_n$ be? Is it possible that $a_{n+1}-a_n<n$?"
fc reads it as "for all large n" and states the negation:
`¬ ∃ A, A.Infinite ∧ IsSubsetSumFree A ∧ ∀ᶠ n in atTop, gap A n < n`. Part (ii), the maximum of
Σ1/a, stays open.

**Citation.** Samuel Korsky, *An Integral Criterion for Gaps in Sum-Free Sequences*, Hexagon
preprint hexagon:2612.00286v1, posted 3 Dec 2026 (PDF dated 22 Sep 2026). URL:
https://hexagonmath.org/2612.00286v1, PDF at https://hexagonmath.org/pdf/2612.00286v1. The record
page declares "Text origin: A mix of human-written and AI-generated", "Declared AI tools: OpenAI
ChatGPT", and that all parts have been checked by a human. It is not on arXiv and has no journal.
I found it through the MathWorld "A-Sequence" entry.

**Theorem (pp. 1–2, quoted).**
> Theorem 1.1 (Integral criterion). If ∫_{x0}^∞ dx/G(x) diverges, then every infinite sum-free
> sequence satisfies limsup_{n→∞} Δn/G(n) = ∞. If the integral converges, there is an infinite
> sum-free sequence with Δn ≍ G(n).
>
> "For F = 1 this answers Erdős's specific question. Even O(n log n) gaps are impossible."

Here G(x) = xF(x) with F ≥ 1 nondecreasing and slowly varying, and Δn = a_{n+1} − a_n. Sum-free
is defined (p. 1) as "none of its terms is a sum of two or more distinct earlier terms".

**Match.**
- Sum-free: "not a sum of two or more distinct earlier terms" is the same as fc
  `IsSubsetSumFree`, which forbids sums of distinct smaller elements; a single element cannot equal
  a larger one.
- Taking F ≡ 1 gives G(n) = n, and ∫dx/x diverges. So every infinite sum-free sequence has
  limsup Δn/n = ∞, which means Δn ≥ n for infinitely many n.
- That is exactly the negation of "Δn < n for all large n", the fc reading.
- The paper also answers the vaguer "how small can the gaps be" through the integral criterion:
  O(n(log n)^{1+δ}) gaps are possible, O(n log n) gaps are not.

**Differences.**
- Indexing (a_1 vs `Nat.nth` from 0) only shifts n by one. limsup Δn/n = ∞ is unaffected.
- Not refereed, and not on arXiv. The proof (§3) depends on Bergelson–Simmons' completeness
  theorem (Acta Arith. 177 (2017), Main Theorem 2.1) and an Erdős 1962 counting lemma. I read it
  through once and saw no gap, but I did not check it line by line.
- Independent supporting evidence: Leung's Lean disproof of fc `erdos_876.parts.i` is registered
  on Palomar (PALOMAR-2026-12-08-000003) and linked in fc. The paper also cites an earlier forum
  proof claim attributed to GPT 5.6 Sol Pro via Price ([9]).
- Only part (i) is addressed. Part (ii), the maximum reciprocal sum, is untouched.

**Why probably uncredited.** `problems.yaml` has 876 as `open` / `unformalized`, last updated
2025-08-31. fc links only the Palomar Lean proof, not Korsky. The wiki has no row, and there are no
gh issues or PRs. The site's forum thread may already link Korsky; please check.

---

## 944 (stated case k = 4, r = 1, i.e. Dirac's conjecture): solves stated part (medium-high confidence; computer-assisted, working-paper venue)

**Problem (fc).** Main: "Let $k \ge 4$ and $r\ge 1$. Must there exist a graph $G$ with chromatic
number $k$ such that every vertex is critical, yet every critical set of edges has size $>r$?"
Named special case (`erdos_944.variants.dirac_conjecture.k_eq_four`): "The case $k=4$ and $r=1$
was the remaining open case: Are there $4$-critical graphs without any critical edges?"

**Citation.** Alex Chan (Harvard Business School), *Buying a Station or Relaxing a Constraint?
Spectrum Repacking and Dirac's Conjecture*, NBER Working Paper No. 35757, September 2026,
doi:10.3386/w35757. Lean and verifier package: github.com/alexgocardinal/dirac-critical-graph
(created 2026-09-09). The paper says (p. 4) the candidate graph was found by an AI-assisted search
("OpenAI's GPT-5.6 Sol model … helped me run the search strategy and program"), and that the proof
is the written argument plus two exhaustive Python verifiers plus Lean.

**Theorem (pp. 6–7, quoted).**
> Theorem 2 (The missing four-channel graph). The graph G∗ satisfies χ(G∗) = 4, χ(G∗ − v) = 3 for
> every v ∈ V(G∗), χ(G∗ − e) = 4 for every e ∈ E(G∗). Thus G∗ is 4-vertex-critical and has no
> critical edge.
>
> Corollary 2 (Dirac's conjecture and the sharp boundary). For every integer k ≥ 4, there exists a
> finite simple graph H such that χ(H) = k, χ(H − v) = k − 1 for every v ∈ V(H), χ(H − e) = k for
> every e ∈ E(H). […] Proof. Theorem 2 proves the claim for k = 4. Jensen (2002) proves it for
> every integer k ≥ 5 […]

G∗ is a 60-vertex, 6-regular Cayley graph on Z5 ⋊ Z12 (Lemma 1). The proof combines the "balanced
puncture" Lemma 2 with a computer enumeration (Lemma 3): G∗ − 0 has exactly 16 normalised proper
3-colourings, and in each one every colour appears twice on N(0).

**Match.**
- "chromatic number k = 4": χ(G∗) = 4.
- "every vertex critical": χ(G∗ − v) = 3 for all v.
- "every critical set of edges has size > r = 1": no single edge is critical, so every critical
  edge set has ≥ 2 edges. Proposition 1 adds that the 3-colour repair number is exactly 2.
- With Jensen (2002) for k ≥ 5, this also gives fc `erdos_944.variants.dirac_conjecture`, all
  k ≥ 4 with r = 1.

**Differences.**
- Only r = 1 at k = 4. The main problem, every r at k = 4, stays open, so this is a stated special
  case, not a solution.
- The venue is an economics working paper series (NBER, JEL C6/D44), not peer-reviewed mathematics.
  Lemma 3 is computer-assisted. Appendix A says Lean accepts the order-60 result via
  `Lean.ofReduceBool` (compiler-reflected computation), and that Jensen's k ≥ 5 family is not
  formalised.
- fc already marks the k = 4 variant solved, citing a different Lean proof
  (KitaKen1/erdos-944-dirac-k4-lean, repo created 2026-09-10). I did not check whether it is the
  same graph. On the site, the human-readable paper would be the literature credit.

**Why probably uncredited.** `problems.yaml` has 944 as `open` / `unformalized`, last updated
2025-08-31. The fc header lists Brown, Lattanzio, Jensen and Martinsson–Steiner, but neither Chan
nor Skottova–Steiner (see the log). The wiki has no row, and there are no gh issues or PRs. I found
the paper through Wikipedia's "Critical graph" article.

---

## 979 (stated case k = 3): solves stated part (medium-high confidence; arXiv-only)

**Problem (fc).** "Let $k ≥ 2$, and let $f_k(n)$ count the number of solutions to
$n = p_1^k + \dots + p_k^k$, where the $p_i$ are prime numbers. Is it true that
$\limsup f_k(n) = \infty$?" Named case `erdos_979.variants.k3` (limsup for k = 3) has the docstring
"Erdős (unpublished)" and is marked solved with a KitaKen1 Lean link.

**Citation.** Yukai Wang and Xu Zhang (Shandong University, Weihai), *Many Representations as Sums
of Three Prime Cubes*, arXiv:2608.19262v1 [math.NT], 18 Aug 2026. Not published in a journal.

**Theorem (p. 1, quoted).**
> Theorem 1.1 (The cubic case). There are integers with arbitrarily many representations as sums
> of three cubes of primes. Equivalently, limsup_{n→∞} F3(n) = ∞.

Here F_k(n) counts unordered representations n = p1^k + … + pk^k by primes, repetitions allowed.
The fc `solutionSet` counts multisets, which is the same thing.

**Match.**
- k = 3: three prime cubes, unordered, repetition allowed, as in the fc multiset count.
- limsup = ∞: Theorem 1.1, via R3 (ordered count) ≤ 3!·F3 and Hecke equidistribution for the CM
  Fermat cubic.
- The paper itself says (p. 1): "The maintained Erdős Problems entry [4] attributes the cubic case
  to an unpublished argument of Erdős and lists the general problem as open. Our first result gives
  a complete proof of the cubic assertion."

**Differences.**
- It settles only k = 3. Theorem 1.2 gives just limsup F4 ≥ 2, and the general k ≥ 4 question
  stays open.
- The site already treats k = 3 as known (Erdős, unpublished; Erdős–Graham p. 47 state it without
  proof). So this would be a first published proof of a claimed case, not a new resolution. That
  weakens the case for crediting it, but the site does not cite it.

**Why probably uncredited.** `problems.yaml` has 979 as `open`, last updated 2025-08-31. fc cites
only Er37b and a Lean repo for k = 3. The wiki has no row, and there are no gh issues or PRs.

---

## 951 (variant: Beurling's conjecture as quoted on the problem page): disproves a stated variant (medium confidence)

**Statement (fc `erdos_951.variants.beurling`, research open).** "Beurling conjectured that if
$1 < a_0 < a_1 < \cdots$ is a sequence of Beurling primes and the number of generalised integers
$\prod_i a_i^{k_i} \le x$ (counted with multiplicity) is $x + o(\log x)$, then $a$ must be the
sequence of primes."

**Citation.** Volodymyr Pavlenkov (University of York), *A Counterexample to Beurling's
Conjecture*, arXiv:2611.37453v1 [math.NT], 27 Nov 2026 (11 pp.). Companion: arXiv:2611.36417v1,
which is conditional on Cramér's conjecture and so is subsumed. Not published in a journal. No AI
disclosure.

**Theorem (p. 2, quoted).**
> Theorem 1.1. There exists a sequence of ordinary primes 5 < r1 < r2 < · · · such that the
> generalized prime system P∗ = (P \ {2, 3, 5, r1, r2, . . .}) ∪ {√r1, √r2, . . .} satisfies
> N_{P∗}(x) = x + O((log x)^β), x → ∞, where β = log 2/log(201/100) = 0.9928559 . . . < 1. Moreover,
> distinct formal products of elements of P∗ have distinct numerical values […]
>
> "Since P∗ ≠ P and β < 1, Theorem 1.1 disproves Beurling's conjecture."

**Match.**
- Beurling primes, 1 < q1 < q2 < … → ∞: P∗ is a set of reals > 1 that tends to ∞.
- Counting with multiplicity, as in fc: the paper's N_P counts formal products with multiplicity.
  It also notes that distinct products have distinct values, so the distinct-value form Erdős uses
  is covered as well (p. 2).
- x + o(log x): O((log x)^β) with β < 1.
- Conclusion fails: P∗ ≠ primes.
- The paper cites the conjecture as recorded in Erdős's 1980 survey and "the commentary to
  [Problem 951]".

**Differences.**
- This is not problem 951's main question (unit separation ⇒ #{a_i ≤ x} ≤ π(x)). The paper says
  explicitly: "We do not impose the unit separation condition occurring in the related question of
  Shapiro."
- Beurling's conjecture appears in the site's commentary and as an fc variant, not as a numbered
  part of Erdős's question. Report it only if the site's page actually states the conjecture.
- The proof is unconditional but uses the Gafni–Tao exceptional-set estimates (Essential Number
  Theory 5 (2026)).
- The wiki lists three AI "solution to variant problem" entries for 951 (27–28 Jan 2026). I cannot
  tell from the wiki which variant they solve; a different variant such as Shapiro's is likely.
  Check them against the site thread.

**Why probably uncredited.** The fc variant is still `research open` and fc cites only Er77c.
`problems.yaml` has 951 as `open`. The paper is two weeks old, and there are no gh issues or PRs.
