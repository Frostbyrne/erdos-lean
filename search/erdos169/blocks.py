"""Generalised Behrend/Wroblewski blocks for Erdos #169 (k=3).

A block is described by a list of positions (low -> high), each (d_i, m_i),
and a shell value r.  Its elements are
    s = sum_i k_i * W_i,   0 <= k_i <= d_i,   W_0 = 1, W_{i+1} = W_i * (2 d_i + 1),
subject to  sum_i g_i(k_i) = r,  g_i(k) = (k - m_i)(k - m_i - 1) / 2.

Why it is 3-AP-free (see NOTES.md): if x + z = 2y with x, y, z in the block,
then for every position below the top, digits are <= d_i and the radix is
2 d_i + 1, so there is no carry and x_i + z_i = 2 y_i; at the top position the
equality holds exactly as well (nothing above it).  Each g_i is strictly
convex on the integers (its forward differences k - m_i are strictly
increasing), so g_i(x_i) + g_i(z_i) >= 2 g_i(y_i) with equality iff
x_i = z_i.  Summing, 2r >= 2r with equality forcing x = z.

Wroblewski's B(p, q, r) is q positions of (p - 1, floor((p - 1)/2)).
New freedoms used here: the top digit range d_top is NOT limited by a radix
(nothing above it can receive a carry), and the top centre m_top is free.
"""
from functools import lru_cache


def g(k, m):
    return (k - m) * (k - m - 1) // 2


def wrob(p, q):
    b = (p - 1) // 2
    return [(p - 1, b)] * q


def weights(pos):
    W = [1]
    for d, _ in pos[:-1]:
        W.append(W[-1] * (2 * d + 1))
    return W


def low_tables(pos):
    """Exact DP over positions: dict shell -> [cnt, S1, S2, maxval, minval]."""
    W = weights(pos)
    tab = {0: [1, 0, 0, 0, 0]}
    for i, (d, m) in enumerate(pos):
        w = W[i]
        new = {}
        for s, (c, s1, s2, mx, mn) in tab.items():
            for k in range(d + 1):
                v = k * w
                key = s + g(k, m)
                e = new.get(key)
                n1 = s1 + c * v
                n2 = s2 + 2 * v * s1 + c * v * v
                if e is None:
                    new[key] = [c, n1, n2, mx + v, mn + v]
                else:
                    e[0] += c; e[1] += n1; e[2] += n2
                    if mx + v > e[3]:
                        e[3] = mx + v
                    if mn + v < e[4]:
                        e[4] = mn + v
        tab = new
    return tab


def block_pieces(pos, r):
    """Split by top digit: list of (offset, cnt, S1, S2, maxval, minval) of
    the low part (offset = k_top * W_top), exact ints."""
    low = low_tables(pos[:-1])
    W = weights(pos)
    d, m = pos[-1]
    out = []
    for k in range(d + 1):
        e = low.get(r - g(k, m))
        if e:
            out.append((k * W[-1], e[0], e[1], e[2], e[3], e[4]))
    return out


def block_stats(pos, r):
    pcs = block_pieces(pos, r)
    if not pcs:
        return None
    cnt = sum(p[1] for p in pcs)
    tmax = max(p[0] + p[4] for p in pcs)
    tmin = min(p[0] + p[5] for p in pcs)
    return dict(cnt=cnt, tmax=tmax, tmin=tmin, pieces=pcs)


def gain_float(pieces, a):
    """Approximate sum_{s in B} 1/(a+s) (2nd-order moment expansion)."""
    tot = 0.0
    for off, c, s1, s2, mx, mn in pieces:
        mu = s1 / c
        var = max(s2 / c - mu * mu, 0.0)
        A = a + off + mu
        tot += c / A * (1 + var / (A * A))
    return tot


def enumerate_block(pos, r):
    """Brute-force enumeration (small blocks only, for tests)."""
    W = weights(pos)
    res = [(0, 0)]
    for i, (d, m) in enumerate(pos):
        res = [(v + k * W[i], s + g(k, m)) for v, s in res for k in range(d + 1)]
    return sorted(v for v, s in res if s == r)
