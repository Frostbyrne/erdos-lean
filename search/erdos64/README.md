# Erdős #64 (Erdős–Gyárfás) probe

`eg.c` searches the I-graphs I(n,j,k), which include the generalized Petersen graphs GP(n,k) = I(n,1,k).
It looks for a cubic graph with no cycle of length 4, 8, 16, …. Each length is tested by an exact DFS
from a canonical start vertex.

**Control:** `ctl.c` recovers the cycle spectrum {5,6,8,9} of the Petersen graph.

**Result (2026-12-10):** every simple cubic I-graph with n ≤ 200 (at most 400 vertices) contains a
cycle of length 2^m. No case ran out of budget. As expected, the problem is not settled.

**Voltage lifts (2026-12-10):** `lifts.py` builds random Z_m voltage lifts of K4, K3,3, Petersen, Heawood,
Möbius–Kantor, Pappus and Desargues, with voltages 0 on a spanning tree and m chosen so the lift has at
most 600 vertices. It keeps the simple, connected lifts of girth ≥ 5, and `lift.c` checks them. Of 3,737
lifts, every one contains a cycle of length 2^m. No case ran out of budget.
