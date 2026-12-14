"""Interval-piece model incl. PERIODIC Sidon pieces (T = S + M Z, S modular
Sidon mod M, e.g. Ruzsa/Singer), pieces longer than one period allowed.

Piece i: source k (period W_k, density 1/sqrt(m W_k)), sign, layer, start tau_i,
length len_i.  ell_ij(x) = overlap length function (convolution of indicators).
rho = ell / W (ordered-pair density / layer point)
  self               : c = 0.5 * min(1, rho)            (S+S mod M: half the residues)
  same src, opp sign : c = min(1, rho)                  (S-S mod M: all residues, unique)
  same src, same sign: only allowed if total length <= W (disjoint portions): c = rho
  different sources  : c = 1 - exp(-rho_cross), rho_cross = m*ell/(m sqrt(W_k W_l))
Pairs in the same layer independent (random shifts): cov = 1 - prod(1-c).
"""
import json, sys, time
import numpy as np
from scipy.optimize import minimize, differential_evolution

NG = 1000  # grid on [0,1]


def tri_overlap(x, a0, a1, b0, b1):
    """|[a0,a1) cap (x - [b0,b1))| as function of array x."""
    lo = np.maximum(a0, x - b1); hi = np.minimum(a1, x - b0)
    return np.clip(hi - lo, 0, None)


def score(params, m, struct, nsrc, x=None, ret=False):
    P = len(struct)
    W = np.abs(params[:nsrc]) + 1e-4
    tau = params[nsrc:nsrc + P]
    ln = np.abs(params[nsrc + P:nsrc + 2 * P]) + 1e-4
    # pieces must lie in [0,1]
    pen = 0.0
    for i in range(P):
        pen += max(0, -tau[i]) + max(0, tau[i] + ln[i] - 1)
    # mass
    mass = sum(ln[i] / np.sqrt(m * W[struct[i][0]]) * 1.0 for i in range(P))
    # (layer points in window: ln*N/m; Sidon density 1/sqrt(W N/m) per layer pt
    #  -> count ln*N/m / sqrt(W N/m) = ln sqrt(N) / sqrt(m W))
    pen += max(0, mass - 1) * 10
    for key in set((s[0], s[1]) for s in struct):
        idx = [i for i, s in enumerate(struct) if (s[0], s[1]) == key]
        if len(idx) > 1:
            pen += max(0, sum(ln[i] for i in idx) - W[key[0]]) * 10
    if x is None:
        x = (np.arange(NG) + 0.5) / NG
    covs = {}
    for i in range(P):
        for j in range(i, P):
            si, sj = struct[i], struct[j]
            layer = (si[2] + sj[2]) % m
            ell = tri_overlap(x, tau[i], tau[i] + ln[i], tau[j], tau[j] + ln[j])
            if si[0] == sj[0]:
                rho = ell / W[si[0]]
                if i == j:
                    c = 0.5 * np.minimum(1, rho)
                elif si[1] != sj[1]:
                    c = np.minimum(1, rho)
                else:
                    c = np.minimum(1, rho)
            else:
                rho = ell / np.sqrt(W[si[0]] * W[sj[0]])
                c = 1 - np.exp(-rho)
            covs.setdefault(layer, []).append(c)
    total = 0.0
    for layer, cs in covs.items():
        prod = np.ones_like(x)
        for c in cs:
            prod *= (1 - c)
        total += (1 - prod).mean() / m
    if ret:
        return total, mass
    return -(total - pen)


STRUCTS = {
    'liu': (1, [(0, 1, 0), (0, -1, 0)], 1),
    'liu+B': (1, [(0, 1, 0), (0, -1, 0), (1, 1, 0)], 2),
    'liu+BC': (1, [(0, 1, 0), (0, -1, 0), (1, 1, 0), (1, -1, 0)], 2),
    'split3': (1, [(0, 1, 0), (0, 1, 0), (0, -1, 0)], 1),
    'split4': (1, [(0, 1, 0), (0, 1, 0), (0, -1, 0), (0, -1, 0)], 1),
    'm2a': (2, [(0, 1, 0), (0, -1, 1)], 1),
    'm2b': (2, [(0, 1, 0), (0, -1, 0), (0, 1, 1), (0, -1, 1)], 1),
    'm2c': (2, [(0, 1, 0), (0, -1, 0), (1, 1, 1), (1, -1, 1)], 2),
    'm2d': (2, [(0, 1, 0), (0, -1, 1), (1, 1, 1), (1, -1, 0)], 2),
    'm3a': (3, [(0, 1, 0), (0, -1, 1), (1, 1, 2), (1, -1, 0)], 2),
}


def run(name, k, seed):
    m, struct, nsrc = STRUCTS[name]
    P = len(struct)
    rng = np.random.default_rng(seed)
    best = (-1, None)
    bounds = [(0.005, 0.7)] * nsrc + [(0, 1)] * P + [(0.003, 1)] * P
    for t in range(k):
        r = differential_evolution(score, bounds, args=(m, struct, nsrc),
                                   seed=seed * 100 + t, popsize=25, maxiter=600,
                                   tol=1e-10, polish=False)
        for _ in range(3):
            r = minimize(score, r.x, args=(m, struct, nsrc), method='Nelder-Mead',
                         options=dict(maxiter=6000, xatol=1e-8, fatol=1e-11))
        s, mass = score(r.x, m, struct, nsrc, ret=True)
        if -r.fun > best[0]:
            best = (-r.fun, r.x, s, mass)
    return best


if __name__ == '__main__':
    names = sys.argv[1].split(','); k = int(sys.argv[2]); seed = int(sys.argv[3])
    for name in names:
        t0 = time.time()
        b = run(name, k, seed)
        rec = dict(name=name, obj=b[0], score=b[2], mass=b[3], x=list(map(float, b[1])),
                   secs=time.time() - t0)
        with open('results3.jsonl', 'a') as fh:
            fh.write(json.dumps(rec) + '\n')
        print(name, round(b[0], 5), round(b[2], 5), round(b[3], 4),
              [round(float(v), 4) for v in b[1]], flush=True)
