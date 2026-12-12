#!/usr/bin/env python3
"""Hill-climb over graphs with max degree <= 4 on v vertices, maximising a DSATUR upper bound on the strong
chromatic index (with an edge-count tiebreak). Any graph scoring >= 21 is checked exactly by SAT (sci.colourable)."""
import sys, random, networkx as nx
from sci import conflict, colourable
def score(G):
    E, C = conflict(G); H = nx.Graph(); H.add_nodes_from(range(len(E))); H.add_edges_from(C)
    col = nx.greedy_color(H, strategy="DSATUR"); return (max(col.values()) + 1 if col else 0), len(E)
random.seed(int(sys.argv[1])); v = int(sys.argv[2]); iters = int(sys.argv[3])
G = nx.random_regular_graph(4, v, seed=int(sys.argv[1])); best = score(G)
for it in range(iters):
    H = G.copy()
    for _ in range(random.randint(1, 3)):  # move: remove a random edge, add a random allowed edge
        if H.number_of_edges() and random.random() < 0.5: H.remove_edge(*random.choice(list(H.edges())))
        a, b = random.sample(range(v), 2)
        if not H.has_edge(a, b) and H.degree(a) < 4 and H.degree(b) < 4: H.add_edge(a, b)
    s = score(H)
    if s >= best: G, best = H, s
    if best[0] >= 21:
        ok = colourable(G, 20); print("CHECK", best, "20-colourable" if ok else "*** NOT 20-colourable ***", sorted(G.edges()), flush=True)
        if not ok: break
        best = (20, best[1])
print("final", best, flush=True)
