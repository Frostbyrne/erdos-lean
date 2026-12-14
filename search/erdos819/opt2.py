"""Generalised model: pieces are sub-intervals (lengths phi_i * W_k) of a common
Sidon source S_k, placed with independent shifts tau_i, sign +/- (reflection),
residue layer mod m.  Same-source pieces of the same sign use disjoint parts
of S_k (sum of phi <= 1), so every same-source pair is collision-free
('eff': c = r); self pairs c = r/2-type; cross-source pairs Poisson.
x = [W_k]*nsrc + [tau_i]*P + [phi_i]*P
"""
import json, sys, time
import numpy as np
from model import Config, score_and_grad
from optimize import inner


def build2(n, m, struct, x, nsrc):
    P = len(struct)
    W = [abs(v) + 1e-3 for v in x[:nsrc]]
    tau = x[nsrc:nsrc + P]
    phi = [min(max(v, 0.02), 1.0) for v in x[nsrc + P:nsrc + 2 * P]]
    # enforce sum phi <= 1 per (src, sign) by rescaling
    for key in set((s[0], s[1]) for s in struct):
        idx = [i for i, s in enumerate(struct) if (s[0], s[1]) == key]
        tot = sum(phi[i] for i in idx)
        if tot > 1:
            for i in idx:
                phi[i] /= tot
    edges = np.arange(n + 1) / n
    pieces = []
    for i, (src, sign, layer) in enumerate(struct):
        t, L = tau[i], phi[i] * W[src]
        frac = np.clip(np.minimum(edges[1:], t + L) - np.maximum(edges[:-1], t), 0, None) * n
        pieces.append(dict(src=src, sign=sign, layer=layer, lo=0, hi=n, frac=frac))
    cfg = Config(n, m, pieces, W)
    # override kinds: any same-source pair is efficient
    newpairs = []
    for (i, j, layer, kind) in cfg.pairs:
        if i != j and struct[i][0] == struct[j][0]:
            kind = 'diff'
        newpairs.append((i, j, layer, kind))
    cfg.pairs = newpairs
    return cfg


def evaluate2(n, m, struct, x, nsrc, iters):
    cfg = build2(n, m, struct, x, nsrc)
    if any(p['frac'].sum() <= 0 for p in cfg.pieces):
        return -1, None, cfg
    s, th = inner(cfg, iters)
    return s, th, cfg


def local(m, struct, nsrc, x, n=120, iters=60, step0=0.04):
    x = np.array(x, float)
    s, _, _ = evaluate2(n, m, struct, x, nsrc, iters)
    stepsz = step0
    while stepsz > 0.003:
        improved = False
        for k in range(len(x)):
            for d in (+1, -1):
                y = x.copy(); y[k] += d * stepsz
                s2, _, _ = evaluate2(n, m, struct, y, nsrc, iters)
                if s2 > s + 1e-6:
                    x, s, improved = y, s2, True
                    break
        if not improved:
            stepsz /= 2
    return s, x


U = 1.5 - np.sqrt(2)
STRUCTS = {
    # B split in two (same src, +), C reflected
    'split3': (1, [(0, 1, 0), (0, 1, 0), (0, -1, 0)], 1),
    'split4': (1, [(0, 1, 0), (0, 1, 0), (0, -1, 0), (0, -1, 0)], 1),
    'split5': (1, [(0, 1, 0), (0, 1, 0), (0, 1, 0), (0, -1, 0), (0, -1, 0)], 1),
    'plus3': (1, [(0, 1, 0), (0, 1, 0), (0, 1, 0)], 1),
    'split3_m2': (2, [(0, 1, 0), (0, 1, 1), (0, -1, 0)], 1),
    'split4_m2': (2, [(0, 1, 0), (0, 1, 1), (0, -1, 0), (0, -1, 1)], 1),
}


def seed(name, struct, nsrc, rng):
    P = len(struct)
    W = list(rng.uniform(0.15, 0.6, nsrc))
    tau = list(rng.uniform(-0.05, 0.8, P))
    phi = list(rng.uniform(0.2, 1.0, P))
    return W + tau + phi


if __name__ == '__main__':
    names = sys.argv[1].split(',')
    k = int(sys.argv[2]); rng = np.random.default_rng(int(sys.argv[3]))
    for name in names:
        m, struct, nsrc = STRUCTS[name]
        for _ in range(k):
            t0 = time.time()
            x0 = seed(name, struct, nsrc, rng)
            s, x = local(m, struct, nsrc, x0)
            sf, _, _ = evaluate2(400, m, struct, x, nsrc, 300)
            rec = dict(name=name, m=m, struct=struct, nsrc=nsrc, coarse=s, fine=sf,
                       x=list(map(float, x)), secs=time.time() - t0)
            with open('results2.jsonl', 'a') as fh:
                fh.write(json.dumps(rec) + '\n')
            print(name, round(s, 5), round(sf, 5), [round(float(v), 4) for v in x], flush=True)
