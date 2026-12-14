"""Float catalogue of candidate blocks for the DP search.

A config is (low positions, top (d', m')).  For each config all shell values r
are scanned in one vectorised pass.  Low part DP is done in normalised units
(values divided by the top weight) so floats never overflow.
"""
import numpy as np
from blocks import g

LAM = np.array([1.02, 1.1, 1.25, 1.5, 1.8, 2.2, 2.7, 3.3, 4.0, 5.0, 6.5, 8.0,
                10., 13., 17., 22., 30., 45., 70., 100.])


def low_float(pos):
    """Return arrays over shell value: cnt, m1, m2, mx (values in units of the
    weight of the next position, i.e. of W_top), for positions pos."""
    cnt = np.array([1.0]); m1 = np.array([0.0]); m2 = np.array([0.0]); mx = np.array([0.0])
    for d, m in pos:
        R = 2 * d + 1
        gs = [g(k, m) for k in range(d + 1)]
        L = len(cnt) + max(gs)
        nc = np.zeros(L); n1 = np.zeros(L); n2 = np.zeros(L); nm = np.full(L, -1.0)
        for k in range(d + 1):
            o = gs[k]
            sl = slice(o, o + len(cnt))
            nc[sl] += cnt
            n1[sl] += m1 + k * cnt
            n2[sl] += m2 + 2 * k * m1 + k * k * cnt
            cand = np.where(cnt > 0, mx + k, -1.0)
            nm[sl] = np.maximum(nm[sl], cand)
        cnt = nc; m1 = n1 / R; m2 = n2 / (R * R); mx = np.where(nc > 0, nm / R, -1.0)
    return cnt, m1, m2, mx


def config_blocks(low, Wtop, top, frac=0.2):
    """Yield candidate blocks for config.  low = low_float(...) arrays.
    Returns list of dicts with float data: t, pieces (o, n, var) arrays."""
    cnt, m1, m2, mx = low
    dT, mT = top
    gs = np.array([g(k, mT) for k in range(dT + 1)])
    L = len(cnt) + gs.max()
    # matrix over (k, r)
    K = dT + 1
    C = np.zeros((K, L)); M1 = np.zeros((K, L)); M2 = np.zeros((K, L)); MX = np.full((K, L), -1.0)
    for k in range(K):
        o = gs[k]
        C[k, o:o + len(cnt)] = cnt
        M1[k, o:o + len(cnt)] = m1
        M2[k, o:o + len(cnt)] = m2
        MX[k, o:o + len(cnt)] = np.where(cnt > 0, mx + k, -1.0)
    tot = C.sum(0)
    keep = np.nonzero(tot >= frac * tot.max())[0]
    out = []
    ks = np.arange(K)[:, None]
    for r in keep:
        c = C[:, r]; nz = c > 0
        n = c[nz]
        mu = M1[nz, r] / n
        var = np.maximum(M2[nz, r] / n - mu * mu, 0)
        o = (ks[nz, 0] + mu) * Wtop
        t = MX[:, r].max() * Wtop
        out.append((t, o, n, var * Wtop * Wtop, int(r)))
    return out


def gainv(o, n, var, a):
    A = a + o
    return float(np.sum(n / A * (1 + var / (A * A))))
