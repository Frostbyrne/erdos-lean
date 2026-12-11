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

## Plan

Attack #64 and #149: cheap structured searches with an exact independent checker, locally at nice 19 on 2 cores,
queued behind bt-formal's Actions jobs. We expect a negative outcome for both. Any hit is re-verified by a
second implementation before any outreach. #848 is the best long-term target, but it is mathematics first.
