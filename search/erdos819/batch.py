"""Batch structure search; appends JSON lines to results.jsonl."""
import json, sys, time
import numpy as np
from optimize import search, evaluate

U = 1.5 - np.sqrt(2)
STRUCTS = [
    # name, m, struct (src, sign, layer), nsrc
    ('liu', 1, [(0, 1, 0), (0, -1, 0)], 1),
    ('liu+D', 1, [(0, 1, 0), (0, -1, 0), (1, 1, 0)], 2),
    ('liu+DE', 1, [(0, 1, 0), (0, -1, 0), (1, 1, 0), (1, -1, 0)], 2),
    ('m2_split', 2, [(0, 1, 0), (0, -1, 1)], 1),
    ('m2_same', 2, [(0, 1, 0), (0, -1, 0)], 1),
    ('m2_two', 2, [(0, 1, 0), (0, -1, 0), (1, 1, 1), (1, -1, 1)], 2),
    ('m2_cross', 2, [(0, 1, 0), (0, -1, 1), (1, 1, 0), (1, -1, 1)], 2),
    ('m3_split', 3, [(0, 1, 0), (0, -1, 1)], 1),
    ('m3_three', 3, [(0, 1, 0), (0, -1, 1), (1, 1, 1), (1, -1, 0)], 2),
]


def seeds(name, m, struct, nsrc, rng, k):
    out = []
    for _ in range(k):
        W = list(rng.uniform(0.05, 0.5, nsrc))
        tau = list(rng.uniform(-0.05, 0.9, len(struct)))
        if m == 1 and rng.random() < 0.6:
            W[0] = 0.25 * rng.uniform(0.7, 1.0)
            tau[0] = 0.0
            tau[1] = 0.5 + U / 2 - W[0] + rng.normal(0, 0.03)
        out.append(W + tau)
    return out


if __name__ == '__main__':
    which = sys.argv[1].split(',') if len(sys.argv) > 1 else [s[0] for s in STRUCTS]
    k = int(sys.argv[2]) if len(sys.argv) > 2 else 4
    rng = np.random.default_rng(int(sys.argv[3]) if len(sys.argv) > 3 else 1)
    for name, m, struct, nsrc in STRUCTS:
        if name not in which:
            continue
        for x0 in seeds(name, m, struct, nsrc, rng, k):
            t0 = time.time()
            s, x = search(m, struct, nsrc, 0, n=120, iters=60, x0=x0)
            sf, _, _ = evaluate(400, m, struct, x, nsrc, 300)
            rec = dict(name=name, m=m, struct=struct, nsrc=nsrc, coarse=s,
                       fine=sf, x=list(map(float, x)), secs=time.time() - t0)
            with open('results.jsonl', 'a') as fh:
                fh.write(json.dumps(rec) + '\n')
            print(name, round(s, 5), round(sf, 5), [round(v, 4) for v in x], flush=True)
