# Erdős #149 probe (strong chromatic index, Δ = 4: is it always at most 20?)

`sci.py` builds the strong-conflict graph of a candidate graph's edges. It asks CaDiCaL whether 20 colours
suffice, after precolouring a greedily found clique, which is sound symmetry breaking.

**Controls:** C5[2] needs exactly 20 colours (the extremal construction). The Petersen graph needs exactly 5.

**Result (2026-12-12):** every 4-regular circulant C_n(a,b) with 11 ≤ n ≤ 60 is 20-colourable.
