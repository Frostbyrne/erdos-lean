# Literature-resolution sweep for open Erdős problems

Status: 2026-12-12. Chunks 0, 1, 2 and 4 are done and refereed; chunk 3 (problems 770–985) is still running.

## Scope
491 of the 570 problems marked `open` in teorth/erdosproblems `data/problems.yaml` (snapshot 2026-12-10), namely those with a statement in google-deepmind/formal-conjectures (fc). The other 79 have no offline statement and were not swept.

## Method
1. **Sweep.** Five agents searched arXiv, journals, OEIS and the web over ranges of problem numbers. Coverage logs are in `lit/log*.md`. The shared web-search budget ran out partway through, so some problems got only arXiv-side searches. Recall is limited for papers that answer an Erdős question without naming it.
2. **Deduplication** against:
   - the references fc mirrors from each problem page;
   - teorth/erdosproblems issues and PRs;
   - Tao's wiki *AI contributions to Erdős problems* (frozen 2026-06-30);
   - for the first 7 candidates only, the erdosproblems.com problem page and discussion thread, read by hand.

   Further site access was blocked by a permission check (the site's robots.txt disallows AI crawlers), so **every entry marked "site thread unchecked" needs a human to read `https://www.erdosproblems.com/forum/discuss/N` and the proof-claims thread before submission**. Of the 7 candidates checked by hand, 5 were already reported there.
3. **Refereeing.** An independent adversarial referee read each survivor in full, without the sweep agent's argument. Reports: `lit/verify_1111_1221.md` and `lit/referee_{A,B,C}.md`.

Verdicts are line-by-line readings by AI agents, not formal verifications or expert review. All papers below are arXiv preprints without journal publication, and most disclose substantial AI assistance.

---

## Tier 1: verified, fully checked, not found on the site

### #1111 (El Zahar–Erdős): disproved
- **Paper:** Liu & Meng, *A disproof of the El-Zahar–Erdős conjecture*, arXiv:2611.24735v1 (18 Nov 2026). Discloses GPT-6.2 Astra assistance.
- **Theorem 1:** for all d ≥ 1 and g ≥ 4 there is a finite graph with χ ≥ d and girth ≥ g in which every pair of disjoint anticomplete sets A, B has min(χ(G[A]), χ(G[B])) ≤ 6.
- **Match:** take g = 4, so ω < 3. Then with t = 3 and c = 7 no d exists. This negates the site statement ("if t,c≥1 then there exists d≥1 such that if χ(G)≥d and ω(G)<t then there are anticomplete sets A,B with χ(A)≥χ(B)≥c") and the fc statement `erdos_1111`. In both the paper and the problem, χ is the chromatic number of the induced subgraph, and the graphs are finite.
- **Checks:**
  - Full proof read by both the sweep agent and the referee: Lemma 2 (cut plus 2-degeneracy gives χ(B) ≤ 6) and Lemma 3 (random construction, girth cleanup). No gap found.
  - Site check by hand (2026-12-11): no mention on the page or in its 2-comment thread, and 0 proof claims.
  - Not in the wiki or any teorth issue or PR.

### #174 (Euclidean Ramsey): stated conjecture of Graham refuted
- **Paper:** D. Pálvölgyi, *A cyclic non-Ramsey heptagon*, arXiv:2609.23327v1 (2026). The paper states it was written entirely by ChatGPT.
- **Theorem 1:** a 7-point set on a circle that is not Ramsey.
- **Match:** this refutes Graham's conjecture, recorded on the problem, that every spherical set is Ramsey (fc `erdos_174.variants.graham`). The main characterisation question stays open.
- **Checks:**
  - The referee re-derived every identity, including the weighted sum −24/R with R = (2r−1)(2r−3)(2r−4), and the explicit 32-colouring.
  - **Site thread unchecked.** A Lean proof of the disproof is linked in google-deepmind/formal-conjectures PR #7706 (open), so the formalisation community already knows the result. It is not credited in fc's references or in problems.yaml.

## Tier 2: verified, with a long lemma not line-checked

### #174: necessity direction of the Leader–Russell–Walters conjecture refuted
- **Paper:** OpenAI, *A classification of finite Euclidean Ramsey configurations* (OpenAI Math Release, 23 Sep 2026; Lean statements in openai/math).
- **Corollary 7.5:** kites K_a with transcendental a are Ramsey but not subtransitive (by LRW's own Corollary 2, J. Combin. 2011). This also refutes LRW's Conjecture 3.
- **Checks:** the referee checked the sufficiency chain section by section (Prop 2.4, Lemmas 3.1–6.3, Props 6.4 and 7.3) but did not re-derive every estimate in Lemmas 4.2–4.3 and 6.3.
- **Open question:** whether Theorem 1.1's tensor criterion counts as a full "characterisation" is the maintainers' call.
- **Site thread unchecked.**

### #32 (additive complements of the primes): O(log N) part answered negatively
- **Paper:** A. Radomskii, arXiv:2610.14127v3 (2026).
- **Theorem 1.2:** every additive complement B of the primes has B(X) ≥ c·log X·log log X.
- **Match:** this negates fc `erdos_32.variants.log_bound` (whether some complement has O(log N) elements). The main o((log N)²) question stays open.
- **Checks:** the referee checked §§4–5 but not the 20-page covering Lemma 3.1.
- **Site thread unchecked.** problems.yaml lists 0 proof claims.

---

## Correct, but already known, not first, or already in flight (not for submission)

| # | Paper | Why not |
|---|---|---|
| 1221 | Korsky, arXiv:2609.07196v2 (all three parts; referee CONFIRMED) | The site lists 2 proof claims and updated the status 3 days after v2, so it is very likely already claimed. The discussion thread has no comments; the proof-claims thread is unchecked. |
| 184 | J. Kim, arXiv:2610.07840v2 (referee CONFIRMED, §§4–6 not line-checked) | Already "open (Lean)" via OpenAI's earlier proof. The site lists 2 proof claims. Kim's human proof could support moving the informal status to proved, credited jointly with or after OpenAI's. |
| 521 | Chen–Liu–Peng–Wang–Zhang, arXiv:2611.16157v2 | Correct, but its key step is from the April 2026 Kovač/GPT-5.5 manuscripts that the wiki already lists. Its new content (the full limit set) goes beyond the problem. |
| 161 | Mubayi, arXiv:2611.33108 (k ≥ 4) | Already cited in fc's references, which mirror the site. Partial: t = 3 is open. |
| 156 | Howe–Huffman–Kohlmeyer–Kruer (Hexagon preprint) | Already in teorth PR #736. |
| 1061, 1062, 1083, 1183, 1199 | various | Already reported in site comments and/or the wiki (checked by hand). |

## Promising, but not defensible as stated (for specialists)

| # | Paper | Issue |
|---|---|---|
| 338 | Chen–Yang–Zhao, arXiv:2611.33191 | Theorems 1–2 check out except for Lemma 1, which is cited to Kneser 1953 in a multi-summand liminf form the referee could not find. Two-set Kneser is not enough. If the cited form holds, Theorem 1 answers the stated finite-removal variants. |
| 361 | Matijasevick, arXiv:2611.17205 | Proves that f_c(n)/n does not converge for 0 < c < 1. Whether that answers "irregular" depends on the site's wording, and Alon 1987 already gives it for 1/3 < c < 2/3. |
| 168 | Li–Li–Yang, arXiv:2612.11149 | An explicit series for the limit, verified numerically to about 28 digits. Whether a series answers "what is the limit" is an editorial call; Graham–Spencer–Witsenhausen 1977 already had a series. |
| 120 | OpenAI dyadic/geometric manuscripts; Jiang–Xi arXiv:2610.11449; Iosevich–Yavicoli arXiv:2611.02454 | Settle 2⁻ⁿ and geometric sequences unconditionally. This counts only if the site page names that case; fc does not. |
| 65 | Montgomery–Milojević–Pokrovskiy–Sudakov, arXiv:2609.26401 | Erdős's sharp form holds for k ≥ K₀ (not computed). The problem asks for all k. |
| 142 | OpenAI, *Quasipolynomial bounds for arithmetic progressions* | Implies the stated o(N/log N) variant, but the ~198-page proof has not been read by a human. |

## Rejected near-misses (selection; full lists in `lit/log*.md`)
- **#1093:** Zhang, arXiv:2609.25042, withdrawn in v2.
- **#1210:** E. Li proves the result for almost all n only.
- **#1070:** identifies the limit with another unknown constant.
- **#317:** Steinerberger, arXiv:2403.17041. Its pigeonhole step treats subset sums of {1/k} as distinct (1/2 = 1/3 + 1/6).
- **#382:** Tao, arXiv:2603.27990, Remark 6.2 disclaims #382 (the paper addresses #380).
- **#61:** Erdős–Hajnal is now known for all paths (arXiv:2610.24887 and arXiv:2611.01963). The problem names only P₅ and C₅.
- **#579:** arXiv:2511.17191 works in the sparse regime only.
- **#695:** Ford–Konyagin–Luca covers almost all primes only.
