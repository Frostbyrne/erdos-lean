# Chunk 4: literature-resolution candidates

Sweep date: 2026-12-10. The site itself was not fetched. Every candidate still needs a hand check of erdosproblems.com/<n> (and its forum) to see whether the site already credits the paper.
Already-reported check: `gh issue/pr list -R teorth/erdosproblems --state all` (full title scan plus `gh search issues`). No issue or PR mentions any paper below. The only hit is the 1221 statement issue (#414, closed), which does not cite a resolving paper.
Status from `ep/data/problems.yaml`: every problem below is still "open". The last status updates are noted per candidate.

Candidates are ordered by how confident I am that they match the stated problem.

---

## 1. Problem 1111 (El-Zahar–Erdős): DISPROVES. Confidence: high (I checked the whole proof myself). Paper is arXiv-only, 3 weeks old and AI-assisted.

**fc docstring:** "If $t,c\geq 1$ then there exists $d\geq 1$ such that if $\chi(G)\geq d$ and $\omega(G)<t$ then there are anticomplete sets $A,B$ with $\chi(A)\geq \chi(B)\geq c$. El-Zahar and Erdős [ElEr85] pose this as a question. Here $\chi(A)$ is the chromatic number of the induced subgraph $G[A]$."
Formal: `∀ t c ≥ 1, ∃ d ≥ 1, ∀ finite G, d ≤ χ(G) → G.CliqueFree t → ∃ A B, Anticomplete G A B ∧ c ≤ χ(G[A]) ∧ c ≤ χ(G[B])`. Here Anticomplete means disjoint with no edges between the two sets.

**Citation:** Chenghua Liu, Boning Meng, *A disproof of the El-Zahar–Erdős conjecture*, arXiv:2611.24735v1 (18 Nov 2026), 4 pp. Affiliation: "Renormalization Group · r13n.group". Not published in a journal. The paper discloses: "We used OpenAI's GPT-6.2 Astra to help construct the counterexample and develop its proof." MathWorld already reports the result.

**Theorem 1 (p. 1), verbatim:** "For every pair of integers d ≥ 1 and g ≥ 4, there exists a graph G with χ(G) ≥ d and girth at least g such that every anticomplete pair A, B in G satisfies min{χ_G(A), χ_G(B)} ≤ 6." The paper continues: "Taking g = 4 gives triangle-free graphs, so ω(G) < 3 ... the answer to the question of El-Zahar and Erdős is negative already for t = 3 and c = 7."

**Match:**
- Take t = 3 and c = 7 in the negation.
- For every d, Theorem 1 with g = 4 gives a finite G with χ(G) ≥ d and girth ≥ 4. So G is triangle-free, i.e. CliqueFree 3.
- The paper defines "anticomplete" as disjoint with no edge between the sets, the same as fc. χ_G(X) is the chromatic number of G[X], the same as fc's `(G.induce A).chromaticNumber`.
- Every anticomplete pair has min χ ≤ 6 < 7. So no anticomplete pair has both sides with χ ≥ 7. This is exactly the negation of the fc statement at (t, c) = (3, 7).
- G is finite, because it is an induced subgraph of a finite random graph.

**My verification:** I read the full paper (4 pages) and checked each step.
- Lemma 2 (ordered block pairs and "weak" pairs):
  - W_X[Y] ⊆ W_Y, so (S) makes W_X 2-degenerate.
  - The bound χ_H(X) ≤ 3χ(F_X) holds.
  - The earliest-edge argument goes through. If (k,ℓ) ∈ F_B had ℓ > j and k > i, the pair (i,ℓ) would follow both (i,j) and (k,ℓ). Then (O) gives n·D_iℓ^{-1/3} < min(|A_i|, |B_ℓ|), and (L) forces an edge from A_i to B_ℓ.
  - So F_B is bipartite and χ(B) ≤ 6.
- Lemma 3 (random construction), all checked:
  - the (L) union bound: 4^n·exp(−nD^{1/3});
  - the (S) moment bound E[C(Z,q)] ≤ μ^q/q!, the factor (m/N)^{m/8}, and the two-range summation;
  - the short-cycle count.
- Proof of Theorem 1, both checked:
  - α(H) ≤ 2n, using D* ≥ r³;
  - χ(G) ≥ (rn − √n)/(2n) ≥ d with r = 2d+2.
- I found no gap.

**Differences:**
- (a) The disproof is for c = 7, not small c. The fc statement quantifies over all c, so one failing c is enough.
- (b) No relation to the solved variants c ≤ 3 (El-Zahar–Erdős) or to Nguyen–Scott–Seymour's min-degree variant. The paper is consistent with both.
- (c) The paper is unrefereed and very recent.

**Why I think it is uncredited:** fc's references stop at NSS24. The site status is "open" (last update 2025-12-07, before the preprint). No issue or PR mentions it. The forum has 2 posts and 0 proof claims.

---

## 2. Problem 1199 (Owings): SOLVES (affirmative). Confidence: high on the match. I did not check the proof, which is long and dynamical/ultrafilter-based. The authors are established.

**fc docstring:** "Is it true that in any 2-colouring of $\mathbb{N}$ there exists an infinite set $A$ such that all elements of $A+A$ are the same colour? A conjecture of Owings [Ow74]."
Formal: `∀ color : ℕ → Fin 2, ∃ A : Set ℕ, A.Infinite ∧ ∀ n ∈ A+A, ∀ m ∈ A+A, color n = color m`.

**Citation:** Wen Huang, Zhengxing Lian, Song Shao, Rongzhong Xiao, Leiye Xu, Shuhao Zhang, *An affirmative answer to Owings's sumset question*, arXiv:2607.17333 (v1 19 Jul 2026; v3 29 Jul 2026, comment "In the newest version, we resolve the weighted form of Owings's sumset question completely"). arXiv only.

**Theorem 1.1 (p. 2 of v3), verbatim:** "Let N = C1 ⊔ C2. Then there exist i ∈ {1, 2} and an infinite B ⊆ N such that B + B ⊆ Ci." The paper's sumset is "A + A := {x + y : x, y ∈ A}", which includes the diagonal ("B + B = (B ⊕ B) ∪ 2B").

**Match:**
- Given color : ℕ → Fin 2, restrict it to N = {1,2,...} (the paper's convention) and set C_i = color^{-1}(i) ∩ N.
- Theorem 1.1 gives an infinite B ⊆ N with B+B inside one class. All of B+B is positive, so it lies in the domain of the colouring.
- Therefore every element of A := B has A+A monochromatic.
- The paper uses the diagonal-inclusive sumset, as fc does.

**Differences:**
- (a) N excludes 0 in the paper but ℕ includes 0 in Lean. This is harmless, since the restriction argument above covers it.
- (b) I have not verified the proof.
- (c) Abstract v1 and v3 differ only in the weighted generalisation.

**Why I think it is uncredited:**
- fc's references are only Hi79 and Ow74.
- The site status is "open" with last update 2026-04-04, before the preprint.
- The paper does not cite erdosproblems.com. It frames the problem as Owings's question, so the site's maintainers may not have linked it.
- No issue or PR mentions it.

---

## 3. Problem 1061 (σ(a)+σ(b)=σ(a+b)): DISPROVES the "S(x) ~ cx" question. Confidence: medium. Single author, arXiv only, heavy LLM use disclosed. I checked the reduction but not the analytic core.

**fc docstring:** "How many (ordered) solutions are there to `σ(a) + σ(b) = σ(a + b)` with `a + b ≤ x`? Is it true that this number is asymptotic to `c * x` for some constant `c > 0`?"
Formal: `∃ c > 0, S ~[atTop] (fun x ↦ c * x)`, where S counts ordered pairs (a,b) of positive integers with a + b ≤ x.

**Citation:** Eric Li (Trinity College, Cambridge), *A resolution of Erdős Problem 1061 on the sum-of-divisors function*, arXiv:2606.25849v1 (24 Jun 2026), 25 pp. arXiv only. The disclosure says: "Large language models, primarily OpenAI's ChatGPT, were used extensively throughout the research ... the models contributed substantially to the technical development". The same author wrote the Li26 paper that fc already credits for #1177.

**Theorem 1.1 (p. 1), verbatim:** "For every fixed R > 0, lim_{x→∞} S(x)/(x(log x)^R) = +∞. In particular, S(x) ≁ cx for every finite c > 0." S(x) is the same as fc: ordered pairs in N², a+b ≤ x. Remark 1.2 notes that there are no diagonal solutions.

**Match:**
- The definition of S is identical to fc's, including the ordered convention and positive integers.
- Theorem 1.1 implies S(x)/x → ∞. So S ~ cx fails for every finite c > 0, which negates `erdos_1061`.

**Differences:**
- (a) The problem also asks "how many solutions" (an estimate). The paper gives only a superlinear lower bound, not the true order. So the "is it true ... ~cx" part is disproved and the estimation part stays open.
- (b) The core relies on Bienvenu's higher-dimensional Siegel–Walfisz theorem (Green–Tao machinery) as a black box.

**My checks:**
- The "friendly triple" is valid. K = 2^4·3^3·5^3, M = 2^4·3^2·5^2·31 and N = 2^6·3^2·5^2·127 all have abundancy σ(m)/m = 3.582…
- I did not check the lattice sieve or the prime-point counts.

**Why I think it is uncredited:** fc references only Gu04. The site status is "open" (last update 2025-09-28). The yaml shows 1 proof claim, which may be this paper posted to the forum. No issue or PR mentions it.

---

## 4. Problem 1183, part iii: SOLVES the named "in particular" part. Confidence: medium-high. I fully checked the upper bound, checked union-closure and counting in the lower bound, and read the lower-bound averaging as plausible. The authors say it is Lean-verified.

**fc docstring (part iii):** "Let $f(n)$ ... Let $F(n)$ be defined similarly, except that we only require the family be closed under taking unions. Estimate $F(n)$. In particular, is it true that $F(n)\geq n^{\omega(n)}$ for some $\omega(n)\to \infty$ as $n\to \infty$, and $F(n)<(1+o(1))^n$? This is the third part, the 'in particular' question: both conjuncts must hold."
Formal: `(∀ c, ∀ᶠ n, n^c < F n) ∧ ∀ ε > 0, ∀ᶠ n, F n < (1+ε)^n`, where F n is the min over 2-colourings of `Finset (Fin n)` of the max monochromatic union-closed family.

**Citation:** Deep Bhattacharjee, Priyabrata Mandal, Ushashi Bhattacharya, *Resolving Erdős–Ulam Monochromatic Union-Closed Family Conjectures*, arXiv:2610.02833v1 (2 Oct 2026), about 25 pp. arXiv only. A Lean 4 development is at doi:10.5281/zenodo.23094057, and the paper notes "Claude (Anthropic) assisted with the coding". I did not build the Lean code.

**Theorems quoted:**
- **Theorem 1.1 (p. 2):** "Let k ≥ 2 and t ≥ 1 be integers, put M = t2^t k² and c_{k,t} = (k^{2^t+1} t^t (4M²)^{t+1})^{-1}. Every k-colouring of 2^[n] contains a monochromatic union-closed family with at least c_{k,t} n^{t+1} members; that is, F_k(n) ≥ c_{k,t} n^{t+1} for all n ≥ 1."
- **Theorem 1.2 (p. 3):** "Let d ≥ 1 be an integer with 2^d > nd + 2. Then F(n) ≤ Σ_{j=0}^{d−1} C(n,j)." With d = ⌊log₂n⌋ + ⌊log₂⌊log₂n⌋⌋ + 3, this gives F(n) ≤ d·n^{d−1}.
- **Corollary 1.3 (i)–(ii) (p. 3):** "F(n) ≥ n^{ω(n)}, ω(n) = ℓ − 2log₂(ℓ+2) − 1, ℓ = log₂log₂n" and "F(n) < (1+ε(n))^n with ε(n)→0".

**Match:**
- First conjunct: for any real c, take an integer t with t + 1 > c. Theorem 1.1 with k = 2 gives F(n) ≥ c_{2,t} n^{t+1} > n^c for large n.
- Second conjunct: F(n) ≤ n^{O(log n)} < (1+ε)^n eventually, for every ε > 0.
- The paper's F matches fc's: 2-colourings of all subsets of [n], including ∅, and union-closed monochromatic families.

**My verification:**
- Upper bound (§5): take a random colouring and union-bound over ordered independent d-tuples, at most 2^{nd} of them. Each is bad with probability 2^{2−2^d}. Then a union-closed monochromatic family contains no independent d-system, so its VC dimension is ≤ d−1, and Sauer–Shelah finishes. All correct.
- Lower bound:
  - The cubes Q(j,A) = {C_j∖Y_B : B ⊆ A} with A ⊆ [s] < j satisfy (C_j∖Y_B) ∪ (C_{j'}∖Y_{B'}) = C_{j'}∖Y_{B∩B'}, so any union of same-colour cubes is union-closed.
  - Distinct (j,B) give distinct sets.
  - The supersaturation input is the standard box-norm inequality.

**Differences:**
- (a) Only part iii (the "in particular" question) is settled.
- (b) Part ii ("estimate F(n)" up to Θ) stays open. The paper leaves n^{(1−o(1))log log n} ≤ F ≤ n^{(1+o(1))log n} (its Question 9.1).
- (c) Part i (estimate f(n)) gets n/2 ≤ f(n) ≤ (3+o(1)) n log²n (Thm 1.4). That is not a Θ estimate, so it does not resolve part i.
- (d) The lead author has a mixed publication record. This paper's arguments look sound to me and are Lean-checked by the authors' account.

**Why I think it is uncredited:** fc's reference list is only Er78. The site status is "open" (last update 2026-03-07, before the preprint). The yaml shows 11 forum posts and 1 proof claim, so the forum may already discuss it; check. No issue or PR mentions it.

---

## 5. Problem 1062 (fork-free sets): SOLVES the stated part "the limit exists". Confidence: medium-high on the match. Arguments are short and plausible. Unrefereed; the AI-proved core is disclosed.

**fc docstring:** "Erdős asked whether the limiting density `f n / n` exists and, if so, whether it is irrational." f(n) is the largest A ⊆ {1..n} with no element dividing two distinct other elements. The formal statement `erdos_1062.parts.ii` is `∃ l, Tendsto (f n / n) (𝓝 l) ∧ Irrational l`.

**Citation:** Damek Davis (Wharton, UPenn), *Forbidden subgraphs in divisor graphs and an Erdős divisibility problem*, arXiv:2604.17613v1 (19 Apr 2026), 11 pp. arXiv only. Acknowledgments: "The initial version of Corollary 4, covering only the two-fork (divisor-of-two) case, was proved by ChatGPT 5.4 Pro."

**Corollary 4 (p. 4), verbatim:** "Let f(n) and q(n) denote the maximum size, and the number, of subsets of {1,...,n} containing no distinct x, y, z with x | y and x | z. Then there exist effectively computable constants c2 and β2 ≥ 1 such that, for every ε > 0, f(n) = c2 n + O_ε(n exp(−(1−ε)√(log n log log n))) ..." The paper adds: "The question of whether c2 is irrational, raised by Erdős (see [Guy04, Problem B24]), remains open."

**Match:**
- The paper's f equals fc's: "no distinct x,y,z with x|y, x|z" is the same condition as "no element divides two distinct other elements".
- Corollary 4 gives f(n)/n → c₂. That is the existence half.
- The irrationality half is explicitly left open.

**Differences:**
- (a) Only the existence part is settled, so this is not a full resolution. fc bundles existence and irrationality into a single conjunction, so the fc theorem stays open.
- (b) The paper also improves Lebensold's lower bound to c₂ ≥ 0.6729 (numerical, Section 5).
- (c) It depends on McNew's theorem (Eur. J. Combin. 2021).

**Why I think it is uncredited:** fc lists no references beyond the problem page and Lebensold, and does not mention Davis. The site status is "open" (last update 2025-09-28). The yaml shows 14 forum posts and 1 proof claim. The paper cites the site and has been public since April, so the forum may well have it already; check the page text. No issue or PR mentions it.

---

## 6. Problem 1083: SOLVES THE d = 3 CASE (borderline: d = 3 is not separately named in the fc statement). Confidence: high on the math. Medium on whether it counts as a "stated special case".

**fc docstring:** "Let $d\geq 3$, and let $f_d(n)$ be the minimal $m$ such that every set of $n$ points in $\mathbb{R}^d$ determines at least $m$ distinct distances. Estimate $f_d(n)$ - in particular, is it true that $$f_d(n)=n^{\frac{2}{d}-o(1)}?$$"
Formal: ∀ d ≥ 3, ∃ o = o(1), eventually f_d(n) = n^{2/d − o(n)}.

**Citation:** Jonathan Tidor, Hung-Hsun Hans Yu, Dmitrii Zakharov, *The Erdős distinct distances problem in R³*, arXiv:2608.14454v1 (14 Aug 2026), 147 pp. arXiv only, by established authors.

**Theorem 1.1 (p. 3), verbatim:** "There exists a function ε = ε(N) satisfying ε(N) ≲ √(log log N / log N) so that any set of N points in R³ determines at least N^{2/3−ε} distinct distances."

**Match for d = 3:**
- The lower bound is Theorem 1.1.
- The upper bound f_3(n) = O(n^{2/3}) comes from Erdős's grid [Er46b], which fc already cites.
- Together they give f_3(n) = n^{2/3 − o(1)} with o(n) → 0.

**Differences:**
- (a) Only d = 3. The fc theorem quantifies over all d ≥ 3, and §2.6 of the paper only "remarks on higher dimensions". So the fc statement stays open.
- (b) The fc statement does not single out d = 3 as a named part. Classify this as a "special case" only if the site page names d = 3 (it likely discusses d = 3 bounds such as Solymosi–Vu, but I cannot check).

**Why I think it is uncredited:** fc's latest reference is SoVu08. The site status is "open" (last update 2025-10-17). This is a prominent result and the site may already cite it in the text while keeping "open" because d ≥ 4 is unresolved. Check.

---

## 7. Problem 1221 (de Bruijn–Erdős circle sequences): SOLVES all three parts under the normalisation fc adopts. The site tags this problem "ambiguous statement". Confidence: medium. Single author, 13 pp., v2 two days after a v1 that did only one part. I did not check the discrepancy arguments.

**fc docstring (shared by all three parts):** "... Let $\Lambda_r=\inf_a \limsup_n n M_r$, $\lambda_r = \sup_a \liminf_n nm_r$, and $\mu_r=\inf_a \limsup_n M_r/m_r$ ... Is it true that $r(\Lambda_r-1)$, $r(1-\lambda_r)$, and $r(\mu_r-1)$ tend to infinity as $r\to \infty$?" fc normalises the first two as printed: part i reads "$\Lambda_r-r\to\infty$" and part ii reads "$r-\lambda_r\to\infty$". Part iii is r(μ_r − 1) → ∞.

**Citation:** Samuel Korsky, *A Resolution of the de Bruijn–Erdős Consecutive-Gap Problem*, arXiv:2609.07196v2 (9 Sep 2026; v1 7 Sep 2026 "only resolved one of the three limits"). arXiv only.

**Theorem 1.1 (p. 2), verbatim:** "There are absolute constants c > 0 and r0 ∈ N such that, for every integer r ≥ r0 and every sequence of distinct points on T, limsup_{n→∞}(nM_n^{(r)} − r) ≥ c√(log r), limsup_{n→∞}(r − nm_n^{(r)}) ≥ c√(log r), and limsup_{n→∞} M_n^{(r)}/m_n^{(r)} ≥ 1 + log r/(100r)." The paper adds: "Consequently Ar − r ≥ c√log r, r − Ar ≥ c√log r, µr − 1 ≥ log r/(100r)". It states that this "is also recorded as Erdős Problem #1221".

**Match:**
- Sequences: the paper uses distinct points on R/Z, the same as fc's injective `Int.fract`.
- M and m: these are the paper's r-spans, the same as fc's maxSpan and minSpan.
- Part i: Λ_r − r ≥ c√log r → ∞.
- Part ii: r − λ_r ≥ c√log r → ∞.
- Part iii: r(μ_r − 1) ≥ log r/100 → ∞.

**Differences:**
- (a) The site's printed statement is flagged ambiguous (issue #414). Parts i and ii are solved only under the normalised reading that fc and the paper both use. Part iii needs no renormalisation.
- (b) The paper is very recent, single-author and unrefereed, and was revised quickly. The author also has 2605.30959, an earlier partial result. A third-party tracker (kingy.ai) calls it a non-peer-reviewed claim.
- (c) I did not verify the Larcher/Halász discrepancy inputs.

**Why I am unsure it is uncredited:** the site's status last update is 2026-09-12, three days after v2, and the "ambiguous statement" comment may date from then. So the site may already know this paper. The yaml shows 2 proof claims. fc does not cite it. Lowest priority of the list.
