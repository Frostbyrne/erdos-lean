#!/usr/bin/env python3
"""Z_m voltage lifts of small cubic base graphs (K4, K33, Petersen, Heawood, Moebius-Kantor, Pappus) with random
voltages; emit only simple cubic lifts of girth >= 5 (cheap prefilter) to the C checker."""
import sys, random, networkx as nx
bases = {"K4": nx.complete_graph(4), "K33": nx.complete_bipartite_graph(3, 3), "Pet": nx.petersen_graph(),
         "Hea": nx.heawood_graph(), "MK": nx.moebius_kantor_graph(), "Pap": nx.pappus_graph(), "Des": nx.desargues_graph()}
random.seed(int(sys.argv[1])); N = int(sys.argv[2])
for t in range(N):
    name = random.choice(list(bases)); B = nx.convert_node_labels_to_integers(bases[name]); n = B.number_of_nodes()
    m = random.randint(3, max(3, 600 // n)); E = list(B.edges())
    T = nx.minimum_spanning_tree(B)  # voltages 0 on a spanning tree (WLOG for connectivity class)
    volt = {e: (0 if T.has_edge(*e) else random.randrange(m)) for e in E}
    adj = [[] for _ in range(n * m)]
    for (u, v), a in volt.items():
        for i in range(m):
            x, y = u * m + i, v * m + (i + a) % m
            adj[x].append(y); adj[y].append(x)
    if any(len(set(l)) != 3 or (k in l) for k, l in enumerate(adj)): continue  # not simple
    G = nx.Graph([(k, w) for k, l in enumerate(adj) for w in l])
    if not nx.is_connected(G) or nx.girth(G) < 5: continue
    print(f"{name}-m{m}-t{t} {n*m}"); [print(*l) for l in adj]
