# Chunk 1 coverage log (99 problems)

Method notes:
- Bulk arXiv pass: arXiv advanced search for "Erdős" and "Erdos" (submitted 2024-06 to 2026-12), plus
  phrase searches ("Erdős problem(s)", "problem/question/conjecture of Erdős", "Erdős's problem").
  That gave about 2,200 titles and abstracts. They were regex-matched for chunk numbers
  (#NNN / "Problem NNN") and for per-problem keywords.
- WebSearch: about one targeted query per problem, run in two sessions; the first session hit the
  shared search budget. The listed problems got corpus-only coverage plus a later WebSearch.
- gh: all teorth/erdosproblems issues and PR titles were scanned for chunk numbers. Targeted searches
  were run for the candidate papers.
- erdosproblems.com was never fetched.
- "deep" = full text read. "abstract" = arXiv abstract or metadata checked against the fc statement.
  "quick" = WebSearch plus a corpus grep, with no relevant paper found.

## Dedupe step
The local wiki clone (wiki/*.md, frozen 2026-06-30) was grepped for 338, 361, 2611.33191, 2611.17205,
Matijasevick and "restricted order". There were no hits, so neither candidate is "already reported
(wiki)". The wiki predates both papers (Nov 2026), so the site comment threads are the remaining
dedupe check, which the main session does by hand.

## Per-problem lines
- 269 quick: lcm/P-smooth irrationality search. Nothing found.
- 272 deep: Yang arXiv:2607.23004v1 (exact t(N) for N ≤ 12, starred families only, kernel conjecture
  open). NEAR-MISS: does not prove N²/2 + O(N) or determine t(N). Kupavskii et al. 2610.26243 is about
  k-AP-intersecting families (a different problem).
- 273 quick: nothing. Issue #704 and #340 are computational.
- 274 quick+abstract: Menon arXiv:2611.11002v1 (Nov 2026) claims Herzog–Schönheim for ALL solvable
  groups (Lean-formalized). NEAR-MISS under the rules: the problem names only finite abelian groups
  as a special case, and the full conjecture stays open. Worth the main session's attention as
  uncredited progress. Burkhart 1901.10131 (an earlier solvable claim) carries an arXiv comment
  flagging a gap. Garonzi–Margolis 2509.25118 covers simple and symmetric groups.
- 276 quick: Ismailescu–Son is presumably already discussed on the site. Nothing new.
- 279 quick: nothing.
- 282 quick: nothing. 2406.07218 is about #206.
- 288 quick: nothing.
- 289 quick: nothing. The fc main statement is marked solved/Lean already.
- 291 quick: nothing new (Sh16 and WuYa22 already credited).
- 295 quick: nothing.
- 302 quick: OEIS A390395 and an unverified pastebin upper bound (373/420). Nothing on arXiv. fc
  already records Cambie, van Doorn and Kitamura.
- 306 corpus: already solved and credited (Li26). 2609.32140 is an elementary reproof.
- 311 quick: nothing.
- 312 quick: nothing.
- 313 abstract: Wang arXiv:2605.21518 "Port fillings". NEAR-MISS: conditional on a Bateman–Horn-type
  hypothesis.
- 317 deep: Steinerberger arXiv:2403.17041v2, Theorem 2, claims ∃δ∈{-1,0,1}^n with
  0 < Σδ_k/k ≤ c·2^{-n}, explicitly as "the first part of Problem #317". REJECTED: the
  pigeonhole proof treats the 2^n subset sums of {1/k} as 2^n distinct reals, but subset sums of
  reciprocals coincide (e.g. 1/2 = 1/3 + 1/6). So the argument does not give two DISTINCT values
  within 2^{-n}·O(1), and the claim is unproven as written. This is consistent with the site still
  listing #317 open. Other hits: Bettin–Molteni–Sanna 1806.05402, 2605.04694 and 2610.26622 are
  about ±1 signs or denominators, not this problem.
- 319 quick: nothing (Cr01 credited).
- 322 quick: Aggarwal arXiv:2509.11558 proves limsup = ∞ for p^k + q^k with PRIMES p, q. NEAR-MISS:
  a different set of bases, and the problem asks for n^c growth for all k-th powers.
- 323 quick: nothing.
- 324 quick: nothing.
- 325 quick: nothing beyond Wo15.
- 326 abstract: Larsen 2603.03472 and 2609.08706 (minimal bases of order h ≥ 3 with prescribed
  density). NEAR-MISS: neither addresses a_k/k² → c for order 2.
- 329 abstract: Alexeev–Mixon 2510.19804 (AlMi25, credited) and 2604.25214 (size-4 non-extendable
  Sidon sets, numerical evidence only). Neither touches the open maximal-density question.
- 332 quick: nothing.
- 338 deep: **CANDIDATE 1** Chen–Yang–Zhao arXiv:2611.33191v1.
- 340 quick: nothing.
- 341 corpus: already solved (Li26).
- 342 quick: Agama arXiv:2007.02697 (v12, Mar 2026) claims zero density of Ulam numbers. REJECTED:
  single-author, repeatedly revised, and partly conditional ("under a mild, verifiable counting
  hypothesis"). Not credible enough to report.
- 345 quick: nothing new (Ki17 credited). 2609.25107 is Geneson (credited on 348/349).
- 348 abstract: solved, credited Ge26 (Geneson 2609.25107).
- 349 abstract: Ge26 credited. Nothing further.
- 352 abstract: arXiv:2605.30033 (hyperbolic corners; |A| = O(R²/(log R)^c) for c < 1/2 for the
  fixed-area triangle). NEAR-MISS: partial. Erdős conjectured O(1), and the problem asks for a
  constant c.
- 354 quick: nothing new (YC26 credited). 2607.14071 (strongly complete sets) addresses a different
  1961 Erdős conjecture.
- 357 quick: nothing. 2311.10087 is #356.
- 359 quick: nothing. 2603.09939 (Tang) is #423, credited there.
- 361 deep: **CANDIDATE 2** Matijasevick arXiv:2611.17205v1.
- 365 quick: Tao 2603.27990 (very bad intervals) and 2605.06697. NEAR-MISS: neither bounds the
  count of consecutive powerful pairs by (log x)^{O(1)}.
- 367 quick: nothing beyond the van Doorn comments already in fc.
- 368 quick: nothing.
- 371 corpus: already solved (OAI26a). Lü–Wang-type density improvements (2607.16032) are moot.
- 373 quick: nothing unconditional. 2604.09730 covers the double-factorial variant.
- 376 quick: nothing. Croot–Mousavi–Schmidt 2201.11274 is about multiplicity; 1010.3070 is a
  dubious old claim for three primes and was not pursued.
- 377 quick: nothing.
- 382 deep: Tao arXiv:2603.27990v3. NEAR-MISS: it proves the bad-interval density asymptotics
  (#380), and the paper explicitly says (Remark 6.2) "We do not make progress on these conjectures"
  regarding arbitrarily long bad intervals, which is #382.
- 383 quick: nothing.
- 385 quick: nothing. Tao's blog says it is hard (parity, Siegel zeros).
- 386 quick: nothing.
- 388 quick: nothing. 2609.17543 ("Distinct consecutive products", density-one set) is a different
  Erdős–Graham question.
- 389 quick: nothing.
- 390 quick: nothing. Tao 2503.20170 concerns t(N) (#391).
- 393 quick: nothing. 2610.01899 (square products of factorials) is a different problem.
- 394 quick: nothing.
- 396 quick+deep: Pomerance, "Remarks on the middle binomial coefficient" (Integers / Dartmouth
  preprint, Jan 2026), proves (m+1)···(m+k) | C(2m,m) for density-1 m and k ≤ 0.72 log m.
  NEAR-MISS: the fc statement of #396 is about ∏_{0≤i≤k}(n−i), i.e. factors at and BELOW n, not
  above. Different divisibility. (The main session should confirm the site's wording.)
- 400 abstract: arXiv:2606.23661 (density-one lower bound g_k(n) ≥ (3(k−1)/log 12 − ε) log n).
  NEAR-MISS: a bound only, with no c_k and no asymptotic.
- 406 quick: Han Yu arXiv:2611.35742 gives a power-saving bound on the count; 2610.03789 is
  computational. NEAR-MISS: finiteness is not proved.
- 408 quick: nothing unconditional (EGPS90 is conditional on EH).
- 409 quick: nothing. Steinerberger 2504.08023 is #411.
- 410 quick: nothing.
- 412 quick: nothing.
- 413 quick: nothing. 2512.01739 explicitly makes no progress.
- 414 abstract: 2609.22298 (Lean-certified computation to 10^8) and 2606.17926 (conditional).
  NEAR-MISS: not resolved.
- 416 quick: nothing (OAI26a credited on fc).
- 417 quick: nothing.
- 420 abstract: arXiv:2609.15597 (K(n): d((n+K)!) ≥ 2d(n!), Rankin-type lower bound, AI-assisted).
  NEAR-MISS: that is a different EGIP question, not the density of F(log n, n) in (1,∞).
- 422 quick: nothing. Q-sequence well-definedness is still open (2604.06237, 2603.29622).
- 423 quick: Ta26 (2603.09939) already credited.
- 424 abstract: Ko26 = arXiv:2608.07910, already credited (solved).
- 425 quick: nothing (2606.07428 is about gaps).
- 428 quick: nothing. Weisenberg 2405.12310 is #429.
- 430 quick: nothing.
- 431 corpus: already disproved (OAI26a).
- 436 quick: nothing.
- 445 quick: nothing beyond He00.
- 450 quick: nothing.
- 452 quick: nothing. 2606.19863 is a different Erdős conjecture (n_k).
- 454 quick: nothing.
- 455 quick: nothing.
- 456 quick: nothing.
- 461 quick: nothing. 2607.10431 uses different notation and addresses a different problem.
- 462 abstract: arXiv:2608.24930 (sum of p(n)/n in short intervals). NEAR-MISS: the mean and second
  moment are unconditional, but the uniform statement the problem asks for is proved only under a
  "Maier-consistent bounded-fluctuation hypothesis". The abstract itself says the uniform statement
  "remains open".
- 463 quick: Gafni–Tao 2508.06463 (rough numbers in prime gaps) is a different Erdős prediction
  (#682). 2610.34525 refines it. NEAR-MISS.
- 467 quick: nothing.
- 470 quick: nothing unconditional (Melfi is conditional).
- 472 quick: nothing (OEIS A078425 is computational).
- 478 quick: nothing.
- 479 quick: nothing new (Tang note for k = 2^i, presumably already on the site).
- 483 quick: Schur-number lower bounds (2607.15034, S(6) ≥ 537). NEAR-MISS: no limit result.
- 486 corpus: already solved (Wa26).
- 489 quick: nothing.
- 495 quick: Littlewood is open. 2026 results only disprove the UNIFORM Littlewood conjecture
  (Schleischitz 2603.12611), which is a different statement.
- 500 quick: arXiv:2609.27495 gives π(K_4^3) ≤ 0.557789, an upper bound only. 2609.08336/2609.11802
  are about UNIFORM Turán density (= 1/2), a different parameter. NEAR-MISS.
- 503 abstract: arXiv:2611.05421 (Isosceles sets and two-distance sets) proves
  iso(d) = max{g(d), M(d)+1, M(d−1)+3} for all d ≥ 2, with exact values for d ≤ 22, and says d ≤ 8
  was already known. NEAR-MISS under the rules: the problem names only n = 2, 3, and the general
  answer is reduced to other open problems, not solved. Notable uncredited progress, since fc lists
  only n = 2, 3.
- 507 quick: OAI26 already in fc. Nothing else.
- 508 quick: OAI26 (χ ≥ 6) already in fc.
- 509 quick: nothing. Lemniscate papers 2606.19178/2606.17097/2611.12830 address other Erdős
  problems.
- 510 abstract: Jin–Milojević–Tomon–Zhang 2509.03490 (|A|^{1/10}) and Bedert (N^{1/7}, credited).
  NEAR-MISS: N^{1/2} is not reached.
- 513 abstract: He–Tang arXiv:2602.12217 (B > 0.58507), plus a Sothanaphan certified computation
  cited on Tao's constants page 51a (which fc links). NEAR-MISS: a bound, not the exact value.
- 514 quick: nothing beyond the fc refs (Ch26, Be26, Or26, He26).

## Coverage counts
- Deep (full text read): 6 (272, 317, 338, 361, 382, 396).
- Abstract-level check of a specific paper: 20 (274, 306, 313, 326, 329, 348, 349, 352, 400, 414,
  420, 424, 462, 463, 500, 503, 510, 513, 342, 406).
- Quick (WebSearch and/or corpus grep only, nothing relevant found): 73.
- Skipped: 0.

## Most instructive near-misses
1. 317 / Steinerberger 2403.17041: the paper explicitly claims to answer #317(i), but its pigeonhole
   step assumes distinct subset sums of reciprocals, which fails. Do not report it.
2. 382 / Tao 2603.27990: the right objects (bad intervals), but the wrong question (#380). The paper
   disclaims #382 explicitly.
3. 396 / Pomerance 2026: products ABOVE m divide C(2m,m). #396 asks for factors at and below n.
4. 462 / 2608.24930: the affirmative answer is only conditional. The unconditional result is an
   average.
5. 495, 500: 2026 "uniform" versions (the uniform Littlewood disproof, uniform Turán density 1/2)
   are different parameters and easy to confuse with the real problems.
6. 274, 503, 513: genuine new partial progress (solvable groups; iso(d) for d ≤ 22; B > 0.585)
   that fc does not credit. These are not resolutions or named special cases, but the maintainers
   may want them as literature additions.
