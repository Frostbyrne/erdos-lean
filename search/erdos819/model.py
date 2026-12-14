"""Continuous density model for Erdos #819 constructions built from pieces of
(asymptotically maximal) Sidon sets with independent random shifts.

Normalisation: N = 1 (positions in [0,1]), |A| = sqrt(N) = mass 1.
A piece = thinned copy of a Sidon set S (source k) placed on a window of
real length W_k, in residue layer r mod m (dilation by m), orientation +/-.
Its density (units sqrt(N) per unit length) is f = theta / sqrt(m W_k),
0 <= theta <= 1.

Pair coverage densities (fraction of the layer's integers covered):
  (i,i)                      : r = (m/2) f_i * f_i        (Sidon: no collisions)
  (i,j) same source, opp sign: r = m f_i * f_j            (S - S: no collisions)
  (i,j) otherwise            : c = 1 - exp(-m f_i * f_j)  (Poisson heuristic)
Different pairs in the same layer are treated as independent (random shifts):
  coverage(x) = 1 - prod_p (1 - c_p(x)).
Score = sum_layers (1/m) * integral_0^1 coverage.   Liu: 0.4690.
"""
import numpy as np


class Config:
    def __init__(self, n, m, pieces, W):
        """pieces: list of dict(src, sign, layer, lo, hi) with window [lo,hi]
        given in grid cells; W[src] = window length (real)."""
        self.n, self.m, self.pieces, self.W = n, m, pieces, W
        self.h = 1.0 / n
        P = len(pieces)
        self.pairs = []
        for i in range(P):
            for j in range(i, P):
                a, b = pieces[i], pieces[j]
                layer = (a['layer'] + b['layer']) % m
                if i == j:
                    kind = 'self'
                elif a['src'] == b['src'] and a['sign'] != b['sign']:
                    kind = 'diff'
                else:
                    kind = 'pois'
                self.pairs.append((i, j, layer, kind))
        self.cap = [1.0 / np.sqrt(m * W[p['src']]) for p in pieces]


def score_and_grad(cfg, F):
    """F: list of density arrays length n (zero outside window)."""
    n, m, h = cfg.n, cfg.m, cfg.h
    S = n  # sum grid cells covering x in [0,1]: index s -> x=(s+1)h, s<n-1
    C = {}
    D = {}
    for (i, j, layer, kind) in cfg.pairs:
        conv = np.convolve(F[i], F[j])[:n] * h * m  # index s <-> x=(s+1)h
        if kind == 'self':
            r = 0.5 * conv
            c = np.minimum(r, 1.0)
            dc = (r < 1.0).astype(float) * 0.5
        elif kind == 'diff':
            r = conv
            c = np.minimum(r, 1.0)
            dc = (r < 1.0).astype(float)
        else:
            c = 1 - np.exp(-conv)
            dc = np.exp(-conv)
        C[(i, j)] = (c, layer)
        D[(i, j)] = dc
    total = 0.0
    G = [np.zeros(n) for _ in F]
    for L in range(m):
        keys = [k for k, (c, l) in C.items() if l == L]
        if not keys:
            continue
        one_minus = {k: 1 - C[k][0] for k in keys}
        prod = np.ones(n)
        for k in keys:
            prod = prod * one_minus[k]
        cov = 1 - prod
        total += cov[:n - 1].sum() * h / m
        w = np.zeros(n)
        w[:n - 1] = h / m
        for k in keys:
            om = one_minus[k]
            with np.errstate(divide='ignore', invalid='ignore'):
                Q = np.where(om > 1e-12, prod / np.where(om > 1e-12, om, 1), 0.0)
            if np.any(om <= 1e-12):
                # recompute product excluding k exactly where needed
                Q2 = np.ones(n)
                for k2 in keys:
                    if k2 != k:
                        Q2 *= one_minus[k2]
                Q = Q2
            g = w * Q * D[k] * h * m  # d score / d conv[s] times dconv
            i, j = k
            # d conv[s]/dF_i[a] = F_j[s-a]
            gi = np.correlate(np.concatenate([g, np.zeros(n)]), F[j], 'full')
            # correlate(g, Fj)[a] = sum_s g[s] Fj[s-a]
            # index: np.correlate full output index (len(g)+n-1); offset n-1
            gi = gi[n - 1:n - 1 + n]
            if i == j:
                G[i] += 2 * gi
            else:
                G[i] += gi
                gj = np.correlate(np.concatenate([g, np.zeros(n)]), F[i], 'full')[n - 1:2 * n - 1]
                G[j] += gj
    return total, G


def mass(cfg, F):
    return sum(f.sum() for f in F) * cfg.h


def liu_config(n, u):
    W = [0.25]
    hi = int(round(0.25 * n))
    t = 0.5 + u / 2 - 0.25
    lo2 = int(round(t * n))
    pieces = [dict(src=0, sign=+1, layer=0, lo=0, hi=hi),
              dict(src=0, sign=-1, layer=0, lo=lo2, hi=lo2 + hi)]
    return Config(n, 1, pieces, W)


def full_F(cfg):
    F = []
    for p, cap in zip(cfg.pieces, cfg.cap):
        f = np.zeros(cfg.n)
        f[p['lo']:p['hi']] = cap
        F.append(f)
    return F


if __name__ == '__main__':
    u = 1.5 - np.sqrt(2)
    for n in (400, 1000, 4000):
        cfg = liu_config(n, u)
        F = full_F(cfg)
        s, g = score_and_grad(cfg, F)
        print(n, 'mass', mass(cfg, F), 'score', s, 'target', (16 * np.sqrt(2) - 17) / 12)
    # gradient check
    cfg = liu_config(200, u)
    F = [f * 0.9 for f in full_F(cfg)]
    s, g = score_and_grad(cfg, F)
    rng = np.random.default_rng(0)
    for _ in range(3):
        i = rng.integers(2); a = rng.integers(cfg.pieces[i]['lo'], cfg.pieces[i]['hi'])
        F2 = [f.copy() for f in F]; F2[i][a] += 1e-5
        s2, _ = score_and_grad(cfg, F2)
        print('fd', (s2 - s) / 1e-5, 'an', g[i][a])
