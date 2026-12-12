#!/usr/bin/env python3
"""Erdős #149 probe: is the strong chromatic index of a max-degree-4 graph ever > 20?
For each candidate graph G (simple, Delta<=4): build the conflict graph on edges (two edges conflict if they
share a vertex or are joined by an edge), and ask CaDiCaL whether it is 20-colourable.  Report any UNSAT."""
import sys, itertools, networkx as nx
from pysat.solvers import Solver
from pysat.card import CardEnc, EncType
def conflict(G):
    E = [tuple(sorted(e)) for e in G.edges()]; idx = {e: i for i, e in enumerate(E)}
    inc = {v: [idx[tuple(sorted(e))] for e in G.edges(v)] for v in G}
    C = set()
    for v in G:
        near = set(inc[v])
        for u in G[v]: near |= set(inc[u])
        for a, b in itertools.combinations(sorted(near), 2):
            # a,b both touch v or v's neighbourhood: conflict iff they share a vertex or an edge joins them
            ea, eb = E[a], E[b]
            if set(ea) & set(eb) or any(G.has_edge(x, y) for x in ea for y in eb): C.add((a, b))
    return E, C
def colourable(G, k):
    E, C = conflict(G); m = len(E)
    if m <= k: return True
    var = lambda e, c: e * k + c + 1
    # symmetry breaking: greedily grow a clique Q of the conflict graph and precolour it 0..|Q|-1 (sound:
    # any proper colouring can be permuted so the clique gets these colours)
    nb = {e: set() for e in range(m)}
    for a, b in C: nb[a].add(b); nb[b].add(a)
    Q = []
    for e in sorted(range(m), key=lambda e: -len(nb[e])):
        if all(e in nb[q] for q in Q): Q.append(e)
    if len(Q) > k: return False
    cls = [[var(e, c) for c in range(k)] for e in range(m)]
    cls += [[var(q, i)] for i, q in enumerate(Q)]
    cls += [[-var(a, c), -var(b, c)] for a, b in C for c in range(k)]
    with Solver(name="cadical195", bootstrap_with=cls) as s:
        return s.solve()
if __name__ == "__main__":
    if sys.argv[1] == "control":
        # C5 blow-up C5[2] (each vertex -> 2 independent copies): 4-regular, 20 edges, strong clique of size 20
        G = nx.Graph(); [G.add_edge((i, a), ((i + 1) % 5, b)) for i in range(5) for a in range(2) for b in range(2)]
        print("C5[2] 20-col:", colourable(G, 20), " 19-col:", colourable(G, 19))
        # Petersen (Delta=3): strong chromatic index 5? known value 5 for Petersen
        P = nx.petersen_graph(); print("Petersen 5-col:", colourable(P, 5), " 4-col:", colourable(P, 4))
    else:
        lo, hi = int(sys.argv[1]), int(sys.argv[2])
        for n in range(lo, hi + 1):
            for a, b in itertools.combinations(range(1, (n + 1) // 2), 2):
                if 2 * a == n or 2 * b == n: continue
                G = nx.circulant_graph(n, [a, b])
                if max(d for _, d in G.degree()) > 4: continue
                if not colourable(G, 20): print("UNSAT n=%d a=%d b=%d" % (n, a, b), flush=True)
            print("done n=%d" % n, flush=True)
