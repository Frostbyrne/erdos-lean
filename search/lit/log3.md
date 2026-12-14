# Chunk 3 coverage log

Searches used:
- **arXiv bulk scan:** arXiv API abstract queries (`abs:Erdős AND abs:problem|question|conjecture`,
  `abs:Erdos AND …`, `ti:Erdos`), 2,979 unique entries, sorted by submission date. I grepped them
  for "Problem #n", "Problem n" and "/n" for every chunk-3 number. It found 786, 824, 881, 940
  and 973.
- **WS:** one WebSearch per problem, built from the problem's distinctive phrasing plus "Erdős"
  and/or "problem #n".
- **Dedupe:** for every candidate, checked `gh issue/pr list -R teorth/erdosproblems`,
  `problems.yaml` and the wiki clone.

Depth:
- **deep:** full text read
- **quick:** abstract-level
- **fc-current:** the fc header already credits the recent result that resolves the problem; one
  search found nothing beyond it

Counts: deep 9 (786, 876, 881, 944, 951, 979, 826, 912, 940-abstract+metadata); quick 79;
fc-current/skipped-deep 11 (817, 821, 824, 878, 906, 919, 952, 968, 970, 973, 985), each of which
still got the arXiv bulk scan.

## Per-problem
- **770**: WS "Erdős Problem #770" -> nothing. none
- **773**: WS -> Croot-Mao-Pohoata-Sheffer-Yip 2606.17487 upper bound N exp(-c logN/loglogN); only upper bound, question N^{1-o(1)} needs lower -> near-miss
- **774**: WS proportionately dissociated -> nothing
- **782**: WS quasi-progressions -> only BEU26 (credited, Hilbert cubes dim 3 — part 2 not resolved)
- **786**: arXiv 2609.37471v1 Shisheng Li "A negative answer to Erdős Problem #786" (Sep 2026, AI-assisted, Lean against fc statements) -> CANDIDATE disproves parts i & ii (Thm 2; Thm 1). Prior partial: Gessel forum gist 7/8 (part i).
- **787**: WS -> Beker credited; nothing new
- **789**: WS -> nothing beyond Korsky forum claim (credited); none
- **790**: WS -> nothing
- **792**: arXiv scan/WS -> Zhang 2611.31828 f(n) <= n/3+O(n/log n) upper construction; order of excess still open (lower Bedert loglog) -> near-miss
- **796**: WS -> only classic Erdős 1964/ES76; none
- **802**: WS -> Dhawan-Janzer-Methuku 2511.17191 proves (1-o(1)) n log d/d for K_{t,t,t}-free graphs; NOT K_r-free (K_r for r>=4 not 3-colorable) -> near-miss
- **805**: WS -> nothing new (ABS21/AlSu07 credited)
- **810**: WS -> only BEGS-related P4/odd cycle anti-Ramsey papers; none
- **812**: WS -> nothing
- **813**: WS -> BuSu23 credited; s,t generalisations not the 7-vertex triangle problem; none
- **817**: credited Costa 2609.06303; none
- **819**: WS -> Yu Leon Liu note (constant ~0.469 lower bound) — already in wiki (row 819, candidate partial); lower-bound improvement only -> near-miss/already reported (wiki)
- **820**: WS -> OEIS A086892 only; van Doorn comment sketch; none
- **821**: credited (OpenAI26). no search needed beyond arXiv scan; none
- **824**: arXiv scan -> LiZh26 2610.15674 credited (conditional on smooth shifted primes). none
- **826**: WS -> 2604.15042 proves tau(n+k) << k^C infinitely often (weaker exponent) -> near-miss; 2512.01739 omega/Omega version (different) -> near-miss | Lau 2604.15042v3 Cor 1.2 tau(n+k) << k^C (paper itself calls it "weaker version of Conjecture 3 (#826)") -> near-miss confirmed
- **827**: WS -> only MaRo15 (credited); none
- **828**: WS -> preprints.org 202510.1850 (non-peer-reviewed) only a=-m with phi(m)|m, trivial special shifts -> near-miss
- **829**: WS -> nothing
- **830**: WS -> 2610.05661 "Amicable numbers" (upper bound on count, ChatGPT Astra) — upper bound only; site part 2 asks lower bound x^{1-o(1)}; upper bounds are background -> near-miss
- **831**: WS -> nothing (zenodo preprint on 5 points already in fc)
- **836**: WS -> nothing in literature; wiki lists GPT-5.5 Pro candidate partial (2nd part); Pr26 credited
- **837**: WS -> Liu-Mubayi 2605.13567 (4/9 non-jump) about jumps, not A_3 determination -> near-miss
- **838**: WS -> nothing
- **839**: WS -> Tang 2603.09939 is about #423 Hofstadter seq (different); none
- **840**: WS -> nothing new (Pi06 credited)
- **849**: WS -> MRSTT 2106.03335 (interior Pascal, at most two solutions) — about Singmaster bound, not "exactly t solutions for every t"; NNTDM 2026 King-Williams unrelated -> none
- **852**: WS -> Shiu 1604.01761 (increasing runs; implies h->inf, already noted in fc), Gyarmati 2602.07558; none (wiki lists Bhalla & Chojecki partial AI results)
- **853**: WS -> OEIS A390769 data only; none
- **854**: WS -> Ziller 2007.01808 (2020) computations + conjecture that all even numbers up to h(k-1) occur; proves only h(k)>=2p_{k-1}; no theorem on the questions -> near-miss
- **855**: WS -> Chahal-Elma-Fellini-Vatwani-Vo Acta Arith 2026 (2503.02766) partial ranges of y; Visser withdrawn -> near-miss
- **856**: arXiv/WS -> TaZh25b credited; wiki lists Chojecki GPT-5.4 candidate; none
- **859**: WS -> Hughes 2609.25446: explicit bounds, d_t not ~ K/log t; does NOT decide d_t ~ c3/(log t)^c4 -> near-miss
- **860**: WS -> Chen-Korsky 2607.26450v2 h_P(n) << n^{4/3}/(log n)^{1/3}, >= n exp((log2/2-o(1)) log n/loglog n); improved bounds, "estimate" not settled -> near-miss (site may not credit; but not a resolution)
- **864**: WS -> nothing
- **872**: WS -> nothing in literature (forum/Lean only)
- **873**: WS -> nothing (wiki: Nayak, Althöfer candidate partials)
- **875**: WS -> nothing (wiki: Mazur partial Lean)
- **876**: WS->MathWorld->Korsky "An Integral Criterion for Gaps in Sum-Free Sequences", Hexagon preprint hexagon:2612.00286v1 (Sep 22 2026 dated, posted Dec 3 2026), AI-assisted (ChatGPT). Thm 1.1 with F=1 => limsup Δn/n = ∞ for every infinite sum-free seq => disproves "a_{n+1}-a_n<n" (for all large n). Also Leung Palomar Lean disproof PALOMAR-2026-12-08-000003; Price forum proof claim (GPT 5.6 Sol Pro). CANDIDATE
- **878**: credited Ki26; none
- **881**: arXiv scan -> Guillabert-Camelo 2612.07791v1 CANDIDATE (disproves, k=17)
- **883**: WS -> nothing beyond ErSa97/Sa99
- **885**: WS -> nothing
- **886**: WS -> Chan 1303.2069 (perfect squares, n^{1/4} window), Letendre 2503.12146 (general short-interval divisor counts; conjecture restated, not proved) -> near-miss
- **887**: already disproved via forum (m-czech) in fc; WS same as 886; none
- **889**: WS -> Lanes-Selfridge/ErSe classical; van Doorn-Tang 2606.19863 is different problem; none
- **890**: WS -> nothing settling either part
- **891**: WS -> nothing (TT25/Lau different)
- **893**: WS -> KoLu25 credited (v4 Feb 2026 adds conditional divergence only); none
- **901**: WS -> nothing new (Cherkashin 2023? small-n bounds only); none
- **902**: WS -> Jeffries 2604.08790 (sets of tournaments generalisation; f(k) bounds unchanged) -> none
- **906**: credited Hou26 2607.20816; wiki lists Almeida/Chojecki candidates; none
- **911**: WS -> nothing
- **912**: WS -> Gabdullin-Iudelevich 2609.25341: Thm 1.2 is for the Cramér random model h_C(n!) only (refines Tao heuristic sqrt(2π)); no unconditional asymptotic -> near-miss
- **913**: WS -> OEIS A359747 data, 2609.25341 unrelated; none
- **917**: WS -> Pegden 1101.4417 (triangle-free k-critical, (1/4-ε)n^2, lower bound only); LMY23 credited; f_6 ~ n^2/4 needs upper bound -> near-miss
- **919**: set-theory independence already in fc; no search needed beyond fc refs (skipped deep) — quick WS not done separately; log as quick (fc complete)
- **929**: WS -> nothing
- **930**: WS -> Bennett-van Luijk (r>=5 blocks of length 5 square products), Ulas, Skalba: fixed short lengths, do not address "all lengths >= k" -> near-miss
- **931**: WS -> nothing (wiki Adenwalla-Zribi partial)
- **932**: WS -> Gafni-Tao 2508.06463 opposite condition (#682) -> near-miss/different
- **933**: WS -> Steinerberger construction noted in fc; nothing new; none
- **934**: fc refs current (KMP26, CvBK26); arXiv scan none; none
- **935**: fc credits Fe26/van Doorn; wiki row; none
- **936**: WS -> CrowdMath conditional on abc (already on site per mirror); none
- **938**: WS -> van Doorn 2605.06697: infinitely many 3-APs of powerful numbers d=2sqrt(N)+1; consecutiveness only CONJECTURED -> near-miss
- **939**: WS -> Browning-Verzobio 2608.24512 (Campana points a+b=c upper counts) not about r-2 summands; none
- **940**: arXiv scan -> de Ryke 2609.35772 (math.GM, held ~2 months), infinitude for r=3 of 2nd question; r=3 not explicitly named in fc statement -> near-miss/conditional; flagged
- **942**: WS -> De Koninck-Luca lower bound ((log n/loglog n)^{1/3}) io; no matching upper -> near-miss (likely credited/known); wiki rows exist
- **943**: WS -> nothing (wiki Chojecki partial)
- **944**: WS -> Wikipedia -> Alex Chan, NBER WP 35757 (Sep 2026) "Buying a Station or Relaxing a Constraint? Spectrum Repacking and Dirac's Conjecture": Thm 2 60-vertex Cayley graph 4-vertex-critical, no critical edge; computer-assisted + Lean (github alexgocardinal/dirac-critical-graph). CANDIDATE solves stated case k=4,r=1. Also Skottova-Steiner arXiv 2508.08703 (Aug 2025): f_k(n)=Ω(n^{1/3}) for all k>4 => main question true for all k>=5, all r; not an explicitly-named part -> FLAG (strong partial; check site credit). Ferudun 2606.18462 partial 6-regular case (near-miss).
- **945**: WS -> Spătaru 2301.04464 / Lebowitz-Lockard–Vandehey concern runs with the SAME tau (different function); Schlage-Puchta 2504.11463 ratio variant -> none (near-miss: different function)
- **949**: WS -> AlphaProof Sidon variant (wiki); none
- **950**: WS -> 2606.17955 (different M(n)), 2302.06551 different -> none
- **951**: WS -> Pavlenkov arXiv 2611.37453v1 (Nov 27 2026, Univ York) Thm 1.1 disproves Beurling's conjecture (fc variant erdos_951.variants.beurling, quoted in site commentary; paper cites [1, Problem 951] commentary). Main 951 question untouched (paper explicitly does not impose unit separation). CANDIDATE (variant). Companion 2611.36417 conditional on Cramér (subsumed).
- **952**: credited OAI26a; none
- **954**: WS -> nothing
- **955**: WS -> special cases (digits 2607.18981, MPIM weak form) -> none/near-miss
- **959**: WS -> Clemen-Dumitrescu-Liu 2505.04283 (gap k-th vs k+1-th >= n log n/k; fc variant n^{1+c/loglog n} lower bound) — lower bounds only, "estimate" open -> near-miss
- **961**: WS -> Yang 2607.16032 (different: P+(n)<P+(n+1) density) -> none
- **962**: WS -> Tang lower bound & Tao upper (credited); 2609.15597 "Long runs of integers with small prime factors" (different direction) -> none
- **963**: WS -> nothing (wiki: Gemini argument with gaps)
- **968**: credited OAI26a; none
- **969**: WS -> GMRR 2006.04060 says x^{1/4+ε} open; Liu RH 11/35 -> none
- **970**: credited OAI26a/Ban26; none
- **971**: WS -> nothing (wiki Claude partial lit)
- **972**: WS -> Li-Pan (0803.1740) almost all α; Song AIMS Math 2026 almost all α (floor(αp^c+β)) -> near-miss ("almost all" vs "all")
- **973**: credited LYZ26/TWHC26; none
- **975**: WS -> only quadratic (Hooley, McKee, Lapkova) -> none
- **976**: WS -> 2308.10075 (product of n^2+1 largest prime >= n^{2-o(1)}, specific f) ; Ermoshin 2602.03642 individual cubic values; Tenenbaum single values -> near-miss (specific polynomials, not all f)
- **978**: credited OAI26a / DeepMind; none
- **979**: WS -> Wang-Zhang arXiv 2608.19262v1 (Aug 2026, Shandong): Thm 1.1 limsup F_3(n)=∞ — stated special case k=3 (fc variant k3, "Erdős (unpublished)"; KitaKen1 Lean). CANDIDATE (stated part). Thm 1.2 k=4 >=2 only. Aggarwal 2509.11558v2 (comment: "Error in pigeonhole argument"; also two-prime p^k+q^k count) -> rejected
- **983**: WS -> MathWorld: forum/Palomar only; general part open -> none
- **985**: credited (MTT16 + Al26); WS -> Carella preprints asymptotic only -> none

## Candidates (details in cand3.md)
786 (Li, arXiv 2609.37471), 881 (Guillabert–Camelo, arXiv 2612.07791), 876 part i (Korsky,
hexagon:2612.00286), 944 k=4/r=1 (Chan, NBER WP 35757), 979 k=3 (Wang–Zhang, arXiv 2608.19262),
951 Beurling variant (Pavlenkov, arXiv 2611.37453).

## Already reported (wiki)
None of the candidates. The wiki lists only these, and they are not the same papers: 819 (Yu Leon
Liu note, candidate partial, which I also found), 836, 852, 856, 872, 873, 875, 906, 931, 935,
942, 943, 949, 951 (January 2026 variant solutions), 963, 971, 976, 983, 985.

## Flagged, not candidates (partial results that do not match an explicitly named part)
- **944, Skottova & Steiner**, *Critical edge sets in vertex-critical graphs*, arXiv:2508.08703v1
  (Aug 2025). Abstract: they answer Erdős's 1985 question f_k(n) → ∞ "affirmatively for all
  k > 4, proving f_k(n) = Ω(n^{1/3})". That gives the main 944 statement, every r ≥ 1, for all
  k ≥ 5, leaving only k = 4. It improves on MaSt25 (credited). The fc header does not cite it, so
  check whether the site does. It is not a candidate only because "k ≥ 5" is not an explicitly
  named part.
- **940, B. B. de Ryke**, *A density deficit for sums of three cube-full numbers*,
  arXiv:2609.35772v1. It was submitted 26 Jul 2026 and announced late September in math.GM, which
  suggests about two months on hold; single author. It claims that the integers not representable
  as sums of at most three cube-full numbers have positive lower density. That is the r = 3 case of
  the second 940 question ("infinitely many integers not the sum of at most r r-powerful numbers").
  fc does not name r = 3 for that question, and the paper does not address the density-0 question.
  Report it only if the site names r = 3 and someone checks the proof. I read only the abstract.

## Near-misses rejected (why)
- **773**: Croot–Mao–Pohoata–Sheffer–Yip, arXiv 2606.17487v2. The upper bound
  |A| ≤ N exp(−c log N/log log N) is N^{1−o(1)}-compatible, but the question also needs a matching
  lower bound, and the best is N^{2/3}. Not a resolution.
- **792**: Zhang, arXiv 2611.31828. The construction gives f(n) ≤ n/3 + O(n/log n). The order of
  the excess is still open (lower bound Bedert, about log log n).
- **802**: Dhawan–Janzer–Methuku, arXiv 2511.17191. They prove the bound for K_{t,t,t}-free graphs,
  which is 3-colourable F, not K_r-free for r ≥ 4.
- **819**: Yu Leon Liu's note gives a lower constant of about 0.469. It is only an estimate
  improvement, and it is already in the wiki.
- **826**: Lau, arXiv 2604.15042v3, Cor 1.2: τ(n+k) ≪ k^C infinitely often. The paper itself calls
  this a "weaker version" of #826. 2512.01739 is the ω/Ω version, which is a different problem
  (#248).
- **828**: preprints.org 202510.1850 handles only shifts a = −m with φ(m) | m.
- **830**: arXiv 2610.05661 gives an upper bound on the count of amicable numbers; the problem
  asks for infinitude and a lower bound.
- **837**: Liu–Mubayi, arXiv 2605.13567: 4/9 is a non-jump. It does not determine A_3.
- **854**: Ziller, arXiv 2007.01808: computations and a conjecture only.
- **855**: Chahal et al., Acta Arith. 2026 (arXiv 2503.02766): partial y-ranges. Visser's claimed
  proof was withdrawn.
- **859**: Hughes, arXiv 2609.25446: explicit bounds and d_t not ~ K/log t. It does not decide
  d_t ~ c3/(log t)^c4.
- **860**: Chen–Korsky, arXiv 2607.26450v2:
  h_P(n) ≪ n^{4/3}/(log n)^{1/3} and h_P(n) ≥ n exp((log 2/2 − o(1)) log n/log log n). Improved
  bounds, not an estimate. Probably worth a site mention as new bounds, but not a resolution.
- **886**: Chan 1303.2069 covers squares only. Letendre 2503.12146 covers general short-interval
  divisor counts and does not prove the O_ε(1) statement.
- **912**: Gabdullin–Iudelevich, arXiv 2609.25341, Thm 1.2: an asymptotic for the Cramér random
  model h_C(n!), not for h(n!) itself.
- **917**: Pegden, arXiv 1101.4417: triangle-free k-critical graphs with (1/4−ε)n² edges, a lower
  bound only.
- **930**: Bennett–van Luijk, Ulas, Skalba: products of blocks of fixed length (4 or 5) that are
  powers. They do not address "all lengths ≥ k".
- **938**: van Doorn, arXiv 2605.06697: infinitely many 3-APs of powerful numbers; consecutiveness
  is only conjectured.
- **942**: De Koninck–Luca: a lower bound infinitely often only.
- **944**: Ferudun, arXiv 2606.18462: partial structure of the 6-regular case, superseded by Chan.
- **945**: Spătaru 2301.04464 and Lebowitz-Lockard–Vandehey bound runs of the same τ value, a
  different function from 945's F(x), which counts runs of distinct τ values.
- **959**: Clemen–Dumitrescu–Liu, arXiv 2505.04283: lower bounds on multiplicity gaps only.
- **972**: Li–Pan and Song (AIMS Math 2026): results for almost all α, not all α.
- **976**: arXiv 2308.10075 (∏(n²+1)) and Ermoshin 2602.03642 (single cubic values): specific
  polynomials, not all f.
- **979**: Aggarwal, arXiv 2509.11558v2. The v2 comment says "Error in pigeonhole argument", and
  the paper counts two-prime sums p^k + q^k, not k-term sums. Rejected.
