"""Bellman DP over log-scale state z (head maximum), with a block catalogue.

usage: python3 search.py FAMILY [pmax] [dtop_extra]
FAMILY: wrob  -> Wroblewski blocks B(p,q,r) only (baseline, should reproduce
                 Kiichi's ~3.0085385)
        top   -> uniform low digits + free top digit (range d', centre m')
"""
import sys, time, pickle, math
import numpy as np
from blocks import wrob, g
from catalog import low_float, config_blocks, LAM

TMIN, TMAX = 1e5, 1e34
BINW = 0.004


def lowspecs(family, pmax):
    """Yield (lowspec, tops). lowspec = tuple of (p, n) segments, low->high."""
    for p in range(2, pmax + 1):
        b = (p - 1) // 2
        for q0 in range(0, 80):
            W = (2 * p - 1) ** q0
            if W * p / 2 > TMAX * 4:
                break
            if family == 'wrob':
                tops = [(p - 1, b)]
            elif family == 'top' or p <= 8:
                tops = [(dt, mt) for dt in range(1, 2 * p + 2) for mt in range(-1, dt + 1)]
            else:
                tops = [(dt, mt) for dt in range(max(1, p // 2), 2 * p)
                        for mt in set([-1, 0, 1, b - 2, b - 1, b, b + 1, dt // 2 - 1, dt // 2]) if -1 <= mt <= dt]
            yield ((p, q0),), tops
    if family == 'mix':
        for p1 in range(2, 9):
            for p2 in range(2, 9):
                if p1 == p2:
                    continue
                for n1 in range(1, 30):
                    for n2 in range(1, 30):
                        W = (2 * p1 - 1) ** n1 * (2 * p2 - 1) ** n2
                        if W > 1e17:
                            break
                        if W * 16 < TMIN:
                            continue
                        tops = [(dt, mt) for dt in range(1, 2 * p2 + 2) for mt in range(-1, dt + 1)]
                        yield ((p1, n1), (p2, n2)), tops


def build_catalog(family, pmax=16, dextra=4):
    bins = {}
    nraw = 0
    for spec, tops in lowspecs(family, pmax):
        pos = []
        for p, n in spec:
            pos += wrob(p, n)
        Wtop = 1.0
        for d, m in pos:
            Wtop *= 2 * d + 1
        low = None
        for top in tops:
            if Wtop * (top[0] + 0.5) < TMIN / 4 or Wtop > TMAX * 4:
                continue
            if low is None:
                low = low_float(pos)
            for blk in config_blocks(low, Wtop, top):
                t = blk[0]
                if t < TMIN or t > TMAX:
                    continue
                nraw += 1
                key = int(math.floor(math.log10(t) / BINW))
                base = 10 ** (key * BINW)
                vals = np.array([np.sum(blk[2] / (l * base + blk[1])) for l in LAM])
                e = bins.get(key)
                desc = (spec, top, blk[4])
                if e is None:
                    bins[key] = [vals, [(blk, desc)] * len(LAM)]
                else:
                    better = vals > e[0]
                    if better.any():
                        for i in np.nonzero(better)[0]:
                            e[1][i] = (blk, desc)
                        e[0] = np.maximum(vals, e[0])
    cat = {}
    for key, (vals, lst) in bins.items():
        for blk, desc in lst:
            cat[desc] = blk
    print('raw blocks', nraw, 'catalogue', len(cat), flush=True)
    return cat


def pack(cat):
    descs = list(cat)
    K = max(len(cat[d][1]) for d in descs)
    nb = len(descs)
    T = np.zeros(nb); O = np.zeros((nb, K)); N = np.zeros((nb, K)); V = np.zeros((nb, K))
    for i, d in enumerate(descs):
        t, o, n, var, r = cat[d]
        T[i] = t; O[i, :len(o)] = o; N[i, :len(n)] = n; V[i, :len(var)] = var
    order = np.argsort(T)
    return [descs[i] for i in order], T[order], O[order], N[order], V[order]


def G(O, N, V, a):
    A = a[:, None] + O
    return np.sum(N / A * (1 + V / (A * A)), axis=1)


def moves(z, T, O, N, V, lo, hi):
    """Return list of (M, idx array, gain array, znew array)."""
    t = T[lo:hi]; o = O[lo:hi]; n = N[lo:hi]; v = V[lo:hi]
    res = []
    a1 = np.maximum(2 * z, z + t) + 1
    res.append((1, G(o, n, v, a1), a1 + t))
    ok = 3 * t < z
    a1 = 2 * z + 1 + 0 * t; a2 = 2 * z + 2 * t + 2
    gm = np.where(ok, G(o, n, v, a1) + G(o, n, v, a2), -1.0)
    res.append((2, gm, np.where(ok, a2 + t, 1e300)))
    m = np.maximum(z, t)
    a1 = m + z + 1; a2 = 3 * m + 2 * t + z + 3; a3 = 3 * m + 4 * t + z + 4
    res.append((3, G(o, n, v, a1) + G(o, n, v, a2) + G(o, n, v, a3), a3 + t))
    return res


def solve(T, O, N, V, x0=6.5, x1=36.0, h=0.004):
    xs = np.arange(x0, x1 + h, h)
    Vf = np.zeros(len(xs))
    logT = np.log10(T)

    def interp(znew):
        xn = np.log10(np.minimum(znew, 1e299))
        return np.interp(xn, xs, Vf, right=0.0)

    for i in range(len(xs) - 1, -1, -1):
        z = 10 ** xs[i]
        lo = np.searchsorted(logT, xs[i] - 2.5); hi = np.searchsorted(logT, xs[i] + 1.3)
        best = 0.0
        if hi > lo:
            for M, gn, zn in moves(z, T, O, N, V, lo, hi):
                val = gn + interp(zn)
                best = max(best, float(val.max()))
        Vf[i] = best
    return xs, Vf


def rollout(z, descs, T, O, N, V, xs, Vf, zstop=1e33):
    logT = np.log10(T)
    plan = []
    tot = 0.0
    while z < zstop:
        x = math.log10(z)
        lo = np.searchsorted(logT, x - 2.5); hi = np.searchsorted(logT, x + 1.3)
        bestv, bestm = -1, None
        for M, gn, zn in moves(float(z), T, O, N, V, lo, hi):
            val = gn + np.interp(np.log10(np.minimum(zn, 1e299)), xs, Vf, right=0.0)
            j = int(np.argmax(val))
            if val[j] > bestv:
                bestv, bestm = val[j], (M, lo + j, gn[j], zn[j])
        if bestm is None or bestv <= 0:
            break
        M, j, gn, zn = bestm
        plan.append((descs[j], M))
        tot += gn
        z = zn
    return plan, tot


if __name__ == '__main__':
    fam = sys.argv[1]
    pmax = int(sys.argv[2]) if len(sys.argv) > 2 else 16
    dextra = int(sys.argv[3]) if len(sys.argv) > 3 else 4
    t0 = time.time()
    cat = build_catalog(fam, pmax, dextra)
    descs, T, O, N, V = pack(cat)
    print('catalogue time', time.time() - t0, flush=True)
    xs, Vf = solve(T, O, N, V)
    print('dp time', time.time() - t0, flush=True)
    Z0 = (3 ** 16 - 1) // 2 + 1
    for L in range(13, 20):
        zL = (3 ** L - 1) // 2 + 1
        print('head L', L, 'V(z_L)=%.10f' % np.interp(math.log10(zL), xs, Vf))
    plan, tot = rollout(Z0, descs, T, O, N, V, xs, Vf)
    print('rollout gain (float, approx) %.10f' % tot, 'stages', len(plan))
    with open('plan_%s_%d_%d.pkl' % (fam, pmax, dextra), 'wb') as f:
        pickle.dump(dict(plan=plan, xs=xs, Vf=Vf), f)
    for d, M in plan[:25]:
        print(d, M)
