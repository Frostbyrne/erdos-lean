# Chunk 4 coverage log (95 problems)

Legend:
- WS = WebSearch with the distinctive phrasing plus "Erdős" (and "Erdős Problem #n" / arXiv variants where noted).
- abs = arXiv abstract fetched.
- FT = full text read.
- gh = teorth/erdosproblems issues and PRs scanned (all titles, for all 95 problems).
- fc = formal-conjectures file read.

Depth: D = deep (full text of a candidate read), Q = quick (one or two targeted searches plus fc), S = skipped (reason given).

| n | depth | searches | outcome |
|---|---|---|---|
| 995 | S | gh | Already reported: PR #302 (closed) cites Ho, arXiv:2604.18535 (it answers 995 for p=2). Not re-examined. |
| 996 | S | gh | Already reported: PR #301 (closed) cites Ho, arXiv:2604.18535 Cor. 1.4 (disproof). Not re-examined. |
| 1002 | Q | WS | Only Kesten's (α,β) variant, which fc already credits. No α-only result. |
| 1003 | Q | WS | Open. Ford–Konyagin et al. (2002.12155) cover φ(n)=φ(n+k) for some even k ≤ 3570, not k=1. Near-miss. |
| 1004 | Q | WS | Nothing new. |
| 1011 | Q | WS | Nothing beyond the credited Kitamura f_5 work. Davies–Illingworth concerns 1104/1013. |
| 1013 | Q | WS (h_3(k) asymptotic) | Nothing beyond the credited DaIl22 and HHKP25. |
| 1017 | Q | WS, abs | Near-miss: Zhang, arXiv:2608.25233, proves Erdős's *cost-weighted* clique decomposition (total cost ≤ ⌊n²/4⌋), a different Erdős question. It does not estimate f(n,k) for k > n²/4. |
| 1029 | Q | WS | Nothing proves R(k)/(k2^{k/2}) → ∞. Sason 2603.07245 is an expository LLL survey. |
| 1030 | Q | WS | Near-miss: an OpenAI preprint proves lim_ℓ R(k,ℓ+1)/R(k,ℓ) = 1 for *fixed k* (off-diagonal), not the diagonal ratio asked. |
| 1032 | Q | WS | Open. Nothing beyond n^{1/3} (Simonovits/Toft). |
| 1033 | S | fc | fc says the answer is no (butterfly blow-up, forum). There is no open fc statement left to search. |
| 1035 | Q | WS | Nothing. |
| 1038 | S | fc | Already credited: Tao25 and Palomar entries. 142 forum posts. Heavily worked. |
| 1049 | Q | WS | Nothing for non-integer rational t. Vandehey 1206.0340 and Kovač–Tao 2406.17593 are related, not resolving. |
| 1052 | Q | WS | Nothing. arXiv:2605.20475 is partly heuristic by its own description. |
| 1053 | Q | WS | Nothing. |
| 1054 | Q | WS | Only forum/Kovač PDF material (not arXiv). The site already reflects Tao's disproof. |
| 1055 | Q | WS | Nothing. |
| 1056 | Q | WS | Only computational records (OEIS, primepuzzles). No proof for all k. |
| 1057 | Q | WS | Nothing toward C(x) = x^{1−o(1)}. |
| 1059 | Q | WS | Nothing. |
| 1060 | Q | WS | Nothing. arXiv:1706.03120 concerns σ(n) = kn + a, a different equation. |
| 1061 | D | WS, abs, FT | **CANDIDATE** (disproves "~cx"): E. Li, arXiv:2606.25849. |
| 1062 | D | WS, abs, FT | **CANDIDATE** (existence of the limit, a stated part): D. Davis, arXiv:2604.17613. Irrationality is still open. |
| 1063 | Q | WS | Nothing beyond the credited items. |
| 1065 | Q | WS | Nothing. |
| 1066 | Q | WS | Nothing new on g(n). Li–Su 2610.15424 and Dumitrescu–Lángi 2610.24803 concern 1070 / algorithmic variants. |
| 1068 | Q | WS | Still open. Bowler–Pitz say the countable infinitely-connected version remains open. Soukup's ZFC construction is the uncountable version (a different question). |
| 1070 | Q | WS, abs | Near-miss: Li–Su, arXiv:2610.15424, prove f(n)/n → m₁ (a reduction to the unknown planar density m₁) and f(n) ≤ (0.247+o(1))n. Not an evaluation of lim f(n)/n. Part ii is already credited (DuVa26). |
| 1072 | Q | WS | Nothing. |
| 1073 | Q | WS | Nothing. |
| 1074 | Q | WS | Nothing. |
| 1075 | Q | WS | Nothing. |
| 1083 | D | WS, abs, FT (pp. 1–6) | **CANDIDATE (borderline)**: Tidor–Yu–Zakharov, arXiv:2608.14454, settle d = 3 only. |
| 1084 | Q | WS | Only R³ contact-number bounds (Bezdek et al.). Nothing resolving. |
| 1085 | Q | WS | Nothing on f_3(n) vs n^{4/3} log log n. |
| 1086 | Q | WS | Nothing beyond Raz–Sharir (credited). |
| 1087 | Q | WS | Nothing. |
| 1088 | Q | WS ×2 | Nothing on f_d(n) = 2^{o(d)}. |
| 1093 | Q | WS, abs | Near-miss: X. Zhang, arXiv:2609.25042, "Infinitely many binomial coefficients of deficiency one", was **WITHDRAWN** (v2, 2 Nov 2026: "Theorem 1.1 does not hold ... reversal of the no-carry condition"). |
| 1094 | Q | WS | Nothing. |
| 1095 | Q | WS | Nothing new on g(k). van Doorn–Tang 2606.19863 is a related quantity. |
| 1097 | Q | WS | Nothing new (heavily worked; credited GGTW25). |
| 1100 | Q | WS ×2 | Nothing. Cambie–van Doorn 2510.19727 is about separable numbers, a different Erdős–Hall question. |
| 1101 | Q | WS | Nothing beyond the credited Palomar entry. |
| 1104 | S | fc | fc has no open statement (only credited bounds). Searched together with 1013. |
| 1106 | Q | WS | Nothing beyond Schinzel–Wirsing. |
| 1107 | Q | WS, abs | Near-miss: de Ryke, arXiv:2609.35772, shows sums of ≤ 3 cube-full numbers miss a positive density (Erdős #940, r=3). That concerns "r summands insufficient", not "r+1 suffice". |
| 1108 | Q | WS | Nothing. |
| 1109 | Q | WS, abs | Near-miss: van Doorn–Tao 2512.01087 prove growth bounds for infinite A with A+A squarefree, and v2 says it was shortened "due to overlap with existing literature". It does not settle f(N) ≤ N^{o(1)}. |
| 1110 | Q | WS | Nothing beyond the credited Apiros3 and YuCh22. |
| 1111 | D | WS, abs, FT | **CANDIDATE** (disproof): Liu–Meng, arXiv:2611.24735. Proof checked in full. |
| 1113 | Q | WS | Nothing. |
| 1122 | Q | WS | Nothing beyond Mangerel (credited). |
| 1132 | Q | WS | Gu26 and Pe26 are already credited. Tao 2603.21453 localizes the Erdős Lebesgue bound (a different question). |
| 1133 | S | fc | Already credited (Ya26). |
| 1135 | S | none | Collatz. Not searched. |
| 1137 | Q | WS | Nothing. |
| 1139 | Q | WS | Nothing. |
| 1142 | Q | WS | Only computations (no terms < 2^120). |
| 1145 | Q | WS | Nothing. |
| 1146 | Q | WS | Nothing. |
| 1150 | S | fc | Already credited (OAI26a, disproved). |
| 1152 | Q | WS ×2 | Nothing. Yang 2609.14769 is #1133. |
| 1157 | S | fc | Open-ended "determine ex_r(n,F)" for all s,k,r. Not resolvable by a single paper. 2603.19345 and 2610.03323 are partial BES cases. |
| 1158 | Q | WS | Partial only: Mubayi 2507.06390 and Pohoata–Zakharov cover unbalanced parts, not K_t(r) with equal parts. |
| 1159 | Q | WS | Still "wide open". Asgarli–Ghioca–Yip 2510.15332 is Galois planes, c log q. |
| 1162 | S | gh | Already reported: PR #310 (closed), Roney-Dougal–Tracey 2503.05416. |
| 1167 | Q | WS | Nothing. |
| 1173 | Q | WS | Nothing. |
| 1175 | Q | WS | Nothing beyond Komjáth–Shelah (credited). |
| 1177 | S | fc | Already credited (Li26). |
| 1178 | Q | WS | Nothing resolving. BES (6,3)-type work is partial. |
| 1182 | Q | WS | Nothing. |
| 1183 | D | WS, abs, FT | **CANDIDATE** (part iii): Bhattacharjee–Mandal–Bhattacharya, arXiv:2610.02833. Parts i and ii are not settled. |
| 1184 | Q | WS | Nothing. |
| 1186 | Q | WS | Nothing new on δ_k. 2608.20824 concerns van der Waerden numbers, a different quantity. |
| 1188 | Q | WS | Nothing. BBMST24 counts by size, not modulus bound. |
| 1189 | Q | WS | Nothing. Adenwalla 2501.15170 is #204. |
| 1191 | Q | WS | Nothing new. arXiv:2607.20753 recovers Erdős's bound. |
| 1192 | Q | WS | Nothing for all r (Ruzsa only covers r=2). |
| 1194 | Q | WS | Near-miss: Alexeev–Mixon 2510.19804 disprove the Sidon-to-perfect-difference-set *extension* conjecture (a different Erdős problem). It is not 1194's a_n growth question. |
| 1199 | D | WS, abs, FT (statement and definitions) | **CANDIDATE** (solves): Huang–Lian–Shao–Xiao–Xu–Zhang, arXiv:2607.17333. |
| 1201 | Q | WS, abs | Near-miss: Z. Yang 2607.16032, 2610.23280 and 2611.25495 concern P⁺(n) vs P⁺(n+1) orderings, not P(n…(n+k)) > n^{1−ε} density. |
| 1203 | Q | WS | Nothing. |
| 1204 | Q | WS | Nothing. |
| 1206 | Q | WS | Nothing beyond GGK26 (credited). |
| 1207 | Q | WS | Near-miss: Korsky, arXiv:2611.35008, concerns isosceles-free sets in the *integer grid* (Ω(n) of n²). It mentions an announced O(m^{1−η}) planar bound by others. Not P_d(n). |
| 1209 | Q | WS | Only a GitHub write-up (ebarschkis/ErdosProblem): "U_k(n) not identically prime". Not a paper, and not the "infinitely often" question. |
| 1210 | Q | WS, abs | Near-miss: E. Li, arXiv:2606.17955 (Lean-verified), proves the inequality for *almost all* n and an average-order formula. The pointwise bound is only (2+ε)log log n. Not the "for all n" question. |
| 1212 | Q | WS | Nothing. |
| 1218 | Q | WS | Nothing. Garti–Hayut–Shelah 2502.16625 is a related ℵ_{ω+1} relation. |
| 1220 | S | fc, gh | Already credited/reported (Palomar non-provability; PRs #450/#485). |
| 1221 | D | WS, abs, FT (pp. 1–4) | **CANDIDATE (medium, ambiguous statement)**: Korsky, arXiv:2609.07196v2. The site's status was updated 2026-09-12, so it may already be known. Korsky 2605.30959 (partial bound) and Bevan 2607.00775 (upper bounds) are near-misses. |

## Counts
- Deep (full text read): 7 (1061, 1062, 1083, 1111, 1183, 1199, 1221).
- Quick (≥ 1 targeted search, plus abstracts where relevant): 76.
- Skipped, with reason: 12 (995, 996, 1033, 1038, 1104, 1133, 1135, 1150, 1157, 1162, 1177, 1220).
  - Most are already credited or already reported via teorth PRs.
  - 1157 is open-ended, and 1135 is Collatz.
  - Total 95.

## Most instructive near-misses
- **1093:** an arXiv paper whose title claims exactly part (i) was withdrawn two months later (the no-carry condition was reversed). Always check the version history.
- **1210:** the result is "almost all n" (Lean-verified), not "all n".
- **1070:** f(n)/n → m₁ identifies the limit with another unknown constant. That is a reduction, not an evaluation.
- **1017:** the paper proves the weighted-cost decomposition conjecture of Erdős, a sibling of 1017, not the f(n,k) estimate.
- **1194:** the famous Alexeev–Mixon Sidon disproof is a different Erdős problem.
- **1030:** a fixed-k off-diagonal ratio limit is not the diagonal ratio.
- **1107:** the 940-type "r summands insufficient" result does not answer "r+1 suffice".
