# Chunk 2 candidates (literature-resolution sweep)

Dedupe step applied (DEDUPE_NOTE.md). Problems 768 and 593 (E. Li, arXiv:2606.24872 and
arXiv:2606.24882) were deep-read and both match their problems. However, Tao's wiki table
(wiki/AI-contributions-to-Erdős-problems.md, lines 309 and 293) already lists them as
"Candidate full solution". So they moved to log2.md as "already reported (wiki)".

The remaining candidate is arXiv-only. Its problem already has a public footprint: the wiki lists
the earlier Kovač/GPT-5.5 manuscripts for 521, but not this paper. The hand check should
therefore ask whether the site's reference list or discussion credits *this paper*. The site was
not fetched.

---

## 521 — disproves (confidence: medium)

**Problem (fc docstring, `erdos_521`):** "Let $(\epsilon_k)_{k\geq 0}$ be independently uniformly chosen at random from $\{-1,1\}$. If $R_n$ counts the number of real roots of $f_n(z)=\sum_{0\leq k\leq n}\epsilon_k z^k$ then is it true that, almost surely, $\lim_{n\to \infty}\frac{R_n}{\log n}=\frac{2}{\pi}$?" fc marks it `research solved`, answer no. It links a Star Fleet Math Lean proof and says "This result was obtained first by others, who deserve the credit"; those others are not named in fc.

**Citation:** Zengjing Chen, Xiaodong Liu, Jie Peng, Hanchao Wang, Mingjian Zhang, *The limit point set of real roots of random polynomials: a resolution of Erdős problem 521*, arXiv:2611.16157v2 (v2 15 Nov 2026), 49 pp., math.PR. No journal reference. No AI disclosure seen.

**Theorem (v2, p. 3):** "Theorem 1.1. Let $\{P_n\}$ be the sequence in (1.1), and suppose that $E|\xi_0|^{2+\delta}<\infty$ for some $\delta>0$. Almost surely, we have $\liminf_{n\to\infty} \frac{N_n(\mathbb R\setminus[-1,1])}{\log n}=0$, $\liminf_{n\to\infty}\frac{N_n}{\log n}=\frac1\pi$. Moreover, $\limsup_{n\to\infty}\frac{N_n}{\log n}\ge\frac2\pi$ almost surely. Consequently, $N_n/\log n$ almost surely has no limit." Here (1.1) is $P_n(x)=\sum_{j=0}^n \xi_j x^j$ for one infinite i.i.d. sequence with mean zero and (WLOG) variance one, and $N_n$ is the number of distinct real roots. Under an exponential moment (Thm 1.2) the paper identifies the limit set as $[1/\pi, 1/\pi + C_*]$.

**Match:**
- Rademacher signs: mean 0, variance 1, bounded, so the (2+δ)-moment condition holds.
- Nested polynomials: the paper uses one infinite coefficient sequence. This matches `littlewoodPolynomial ω n` over `rademacherMeasure`.
- $R_n$ corresponds to $N_n$ (distinct real roots). fc's `realRootCount` is also `ncard (rootSet ℝ)`, i.e. distinct roots.
- Since liminf = 1/π < 2/π almost surely, the a.s. limit 2/π fails. This is exactly fc's `¬ Claim`.

**Differences found:**
- If the site's $R_n$ counts roots *with multiplicity*, the liminf statement does not transfer verbatim. However, the limsup ≥ 2/π plus liminf-of-distinct argument does not directly cover that reading either. fc chose the distinct-root reading.
- The paper itself cites two earlier public manuscripts that already ruled out a.s. convergence to 2/π: "ChatGPT 5.5 Pro, helped and orchestrated by V. Kovač, On Erdős problem #521 for Gaussian Kac polynomials (Apr 24 2026)" and "ChatGPT 5.5 Pro, On Erdős problem #521 for Kac polynomials (Apr 29 2026)". The second covers Rademacher coefficients. So this paper is very likely *not first*. Its novelty is the full limit set.

**Why possibly not credited:**
- The fc header lists only the site link. yaml informal_status is open (formal_status Lean).
- The site likely credits the April 2026 manuscripts (521 has 2 proof claims). This arXiv paper may be missing as a later, more complete reference.
- Report only if the site lacks it. It is not a priority claim.
