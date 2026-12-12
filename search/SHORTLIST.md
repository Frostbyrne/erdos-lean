# Erdős problems where computation might change the status: shortlist (2026-12-10)

**Method.** teorth/erdosproblems `data/problems.yaml` lists 46 open problems tagged *falsifiable*, *decidable*
or *verifiable*. Three agents vetted 44 of them in parallel. #475 and #677 are excluded because this repository
already works on them. Each agent read the problem page and the full forum thread as of 2026-12-10, then
estimated P(a week of computation on 2 cores plus a few 30-minute Actions jobs changes the status),
notability and compute.

**Headline: no candidate exceeds about 3%.** Most falsifiable problems have already been pushed to huge
search bounds by 2025–26 forum and AI-agent work. Examples: #375 to 10^13, #458 to 10^20, #647 to 10^22,
#993 all trees with n ≤ 32, #580 to n ≤ 19 by SAT, #583 to n ≤ 11. The remaining ones are believed true,
so a counterexample search is a long shot. Several forum threads have comments suspended.

## Ranked shortlist, by (P × notability) / compute

| rank | # | question | concrete computation | frontier | P | notability | compute |
|---|---|---|---|---|---|---|---|
| 1 | **64** | Erdős–Gyárfás ($1000): does every graph of min degree ≥ 3 contain a cycle of length 2^k? | Structured search for a cubic graph with no C_4, C_8, C_16, …: Cayley graphs, voltage lifts, generalized Petersen graphs, girth ≥ 9 near-cages; exact cycle-spectrum test | cubic ≥ 30 vertices (Markström 2004); cubic bipartite ≥ 64 (forum, Aug 2026) | 1–2% | very high | small |
| 2 | **149** | strong chromatic index ≤ (5/4)Δ²; Δ = 4 is open by exactly one colour (21 vs 20) | Find a Δ = 4 graph whose square line graph is not 20-colourable: candidate generation plus SAT | Δ = 3 settled; no published Δ = 4 search found | ~1% | moderate | small to medium |
| 3 | 848 | Erdős–Sárközy: the largest A ⊆ [1,N] with ab+1 never squarefree is 7 (mod 25) | Rigorous sieve and structure verifier for all N < N₀ = 2.64·10^17 (Sawhney, with an explicit threshold from the forum, Mar 2026) | brute force only to a few hundred (a 1e7 claim was judged faulty) | ~3% | moderate to high | needs a new mathematical reduction first |
| 4 | 7 | odd covering system ($25, plus $2000 from Selfridge) | Explicit construction | lcm ≥ 1.15·10^7 and ≥ 9 primes (2026 preprints) | < 0.5% | very high | too large |
| 5 | 506 | minimum number of circles through n points (open below n = 393) | Settle m(9) (block-design enumeration plus realisability) | m(5..8) known; m(9) ≤ 25 | ≈ 0 for status, ~25% for a new value | low | days |

Also considered: #1082 (open case of 16 points with 7 distances; needs the unknown g(7)), #835 (k = 16 symmetric
systems unresolved, and a solution would not settle the problem), #556 (R_3(C_9) by SAT on K_33), #366 (searched
to 10^22, expected count about 10^-4). Every other candidate was discarded: covered to huge bounds,
infinite in nature, or effectively resolved (#1041 disproved and formalised in Lean, Sep 2026).

## Swing list: full-resolution long shots, each with its new angle

Standing directive: be ambitious, even at the risk of failing. These are long shots, attempted only where we have an angle others lack.

| # | prize/fame | angle | status 2026-12-12 |
|---|---|---|---|
| **64** Erdős–Gyárfás | $1000 | Prior searches were exhaustive over small graphs (cubic up to 34 vertices, cubic bipartite up to 64). We search *structured large* cubic graphs instead: I-graphs and GP(n,k) up to 400 vertices, and Z_m voltage lifts of 7 classic cubic graphs up to 600 vertices. Exact cycle-spectrum DFS, validated on the Petersen graph. Next: Cayley graphs of groups of order ≤ 512, and lifts whose base cycles carry voltages of odd order. | negative: no I-graph up to 400 vertices, no lift among 3,737 (`erdos64/`) |
| **149** strong chromatic index at Δ=4 (20 vs 21) | Erdős–Nešetřil, famous | No published Δ = 4 search. SAT on the edge-conflict graph, with clique precolouring for sound symmetry breaking, validated on C5[2] = 20 and Petersen = 5. Plus a hill-climb that maximises a DSATUR bound over non-symmetric graphs with Δ ≤ 4. | negative: all circulants with 11 ≤ n ≤ 60 are 20-colourable; hill-climb running (`erdos149/`) |
| **848** Erdős–Sárközy | Sawhney/Tao thread | Structural lemma: every element outside the classes ±7 (mod 25) satisfies p² ∣ a²+1 for some p ≡ 1 (mod 4), p ≥ 13 (density about 0.028 < 0.04). That turns "beat the class 7 (mod 25)" into an exact maximum-independent-set problem on a sparse conflict graph. The goal is a verified range far beyond the few hundred checked so far, while pushing on the analytic threshold N₀ = 2.64·10^17. | planned |

## Record lane: beat a published bound or construction

From a scan of 331 open problem pages plus teorth/optimizationproblems and the AlphaEvolve problem repository.
Problems already in those repositories are treated as crowded and avoided.

| target | current record (source) | plan | P |
|---|---|---|---|
| **169** f(3): largest reciprocal sum of a set with no 3-term progression | 3.0085385 (Kiichi/computoergosum, Lean-verified, forum 26 Sep 2026; previously Wróblewski 3.00849, 1984) | Walker (2025): it suffices to search Kempner-type digit sets. Enumerate bases up to ~40 with progression-free digit sets and carry conditions, compute sums exactly (Burnol/Baillie), add Wróblewski-style initial blocks, check with exact rational arithmetic | ~30% |
| **819 / 840** sumset density of √N-sets; quasi-Sidon constant | 819: (16√2−17)/12 ≈ 0.469 (L. Liu, 15 May 2026). 840: 2/√3, unchanged since Erdős–Freud 1991 | Generalise Liu's two-reflected-Sidon-copies construction to k dilated and shifted pieces, optimise a closed-form coverage functional, confirm with explicit Singer sets at N ~ 10^6–10^8 | 25% / 15% |
| **1186** δ₃, Graham's $100 | 0.0511 ≤ δ₃ ≤ 0.0534 (Parrilo–Robertson–Saracino 2008) | Larger sum-of-squares/SDP lower bound over coloured windows, with exact rational rounding | ~20% |
| 33 / 1045 / 791 | 13√2/4 (2026) / 1.268 (2026) / 294/85 (Kohonen 2017) | Reserves | 10–20% |

**Rules:** every improvement is checked by a second, independent implementation and cites the exact record it
beats. Lean where feasible, before any outreach.
