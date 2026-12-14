"""INDEPENDENT verifier for an Erdos #169 (k=3) construction.

Shares no code with blocks.py / catalog.py / search.py.

Construction JSON:
  {"head_L": L,                      # head = {1 + n : n < 3^L has ternary digits in {0,1}}
   "windows": [{"pos": [[d, m], ...], # block positions, low -> high
                "r": r, "a": a}, ...]}
Window j is the set a + B(pos, r), where
  B(pos, r) = { sum_i k_i W_i : 0 <= k_i <= d_i, sum_i h_i(k_i) = r },
  W_0 = 1, W_{i+1} = W_i (2 d_i + 1),  h_i(k) = (k - m_i)(k - m_i - 1)/2.

Checks
 (A) 3-AP-freeness
   A1 head: brute force over all pairs (x < y in head: is 2y - x in head?)
      [plus the digit proof in NOTES.md].
   A2 every block: the hypotheses of the convexity lemma (NOTES.md) are
      checked syntactically (non-top radices are exactly 2 d_i + 1, every h_i
      has strictly increasing forward differences on [0, d_i]); additionally
      the lemma is tested by brute force on many small random blocks of the
      same family, including large top digits and off-centre top centres.
   A3 window separation (Wroblewski's Lemma 2 / Theorem 3.1 of Kiichi et al.):
      with I_j = [a_j + min B_j, a_j + max B_j] (exact min/max computed here)
      and I_head = [1, max head], for all triples (i, j, k) not all equal,
      [l_i + l_k, r_i + r_k] and [2 l_j, 2 r_j] are disjoint.  This implies
      the union is 3-AP-free and that all windows are pairwise disjoint.
 (B) rigorous lower bound on sum 1/n
   head: sum of floor(10^P / n) over all head elements.
   window: split by the top D digits; for each prefix class with c elements
      whose values sum to S (exact integers, by DP), Jensen (1/x convex) gives
      sum 1/(a+s) >= c^2 / (c a + S); we add floor(10^P c^2 / (c a + S)).
   The bound is (sum of floors) / 10^P, a valid lower bound.
"""
import json, sys, random, itertools
import numpy as np

P = 60
SCALE = 10 ** P


def h(k, m):
    return (k - m) * (k - m - 1) // 2


def radix_weights(pos):
    W = []
    w = 1
    for d, m in pos:
        W.append(w)
        w *= 2 * d + 1
    return W


def table(pos):
    """list-based generating function: shell -> (count, sum of values,
    min value, max value) over the given positions (weights from radix_weights
    of these positions).  Implemented as convolution of per-position lists."""
    W = radix_weights(pos)
    cur = {0: (1, 0, 0, 0)}
    for (d, m), w in zip(pos, W):
        nxt = {}
        for k in range(d + 1):
            dv = k * w
            dh = h(k, m)
            for s, (c, S, lo, hi) in cur.items():
                key = s + dh
                if key in nxt:
                    c2, S2, lo2, hi2 = nxt[key]
                    nxt[key] = (c2 + c, S2 + S + c * dv, min(lo2, lo + dv), max(hi2, hi + dv))
                else:
                    nxt[key] = (c, S + c * dv, lo + dv, hi + dv)
        cur = nxt
    return cur


def block_classes(pos, r, D):
    """Yield (prefix_value, count, sum_of_low_values) for the classes obtained
    by fixing the top D digits; also returns exact min and max of the block."""
    D = min(D, len(pos))
    low, top = pos[:len(pos) - D], pos[len(pos) - D:]
    Wall = radix_weights(pos)
    Wtop = Wall[len(pos) - D:]
    tab = table(low)
    classes = []
    for ks in itertools.product(*[range(d + 1) for d, m in top]):
        hs = sum(h(k, m) for k, (d, m) in zip(ks, top))
        e = tab.get(r - hs)
        if e is None:
            continue
        pv = sum(k * w for k, w in zip(ks, Wtop))
        classes.append((pv, e[0], e[1], pv + e[2], pv + e[3]))
    return classes


def check_lemma_hypotheses(pos):
    for d, m in pos:
        assert d >= 0
        diffs = [h(k + 1, m) - h(k, m) for k in range(d)]
        assert all(diffs[i] < diffs[i + 1] for i in range(len(diffs) - 1)), 'not strictly convex'
    # non-top radices are 2d+1 by construction of radix_weights (asserted)
    W = radix_weights(pos)
    for i in range(len(pos) - 1):
        assert W[i + 1] == W[i] * (2 * pos[i][0] + 1)


def brute_block(pos, r):
    W = radix_weights(pos)
    vals = []
    for ks in itertools.product(*[range(d + 1) for d, m in pos]):
        if sum(h(k, m) for k, (d, m) in zip(ks, pos)) == r:
            vals.append(sum(k * w for k, w in zip(ks, W)))
    return vals


def is_3ap_free(vals):
    S = set(vals)
    v = sorted(S)
    for i in range(len(v)):
        for j in range(i + 1, len(v)):
            if 2 * v[j] - v[i] in S:
                return False
    return True


def lemma_random_tests(n=400, seed=1):
    rng = random.Random(seed)
    for _ in range(n):
        q = rng.randint(1, 4)
        pos = []
        for i in range(q):
            d = rng.randint(1, 4)
            if i == q - 1:
                d = rng.randint(1, 12)  # top digit may exceed any radix bound
            m = rng.randint(-1, d)
            pos.append((d, m))
        W = radix_weights(pos)
        shells = {}
        for ks in itertools.product(*[range(d + 1) for d, m in pos]):
            s = sum(h(k, m) for k, (d, m) in zip(ks, pos))
            shells.setdefault(s, []).append(sum(k * w for k, w in zip(ks, W)))
        for s, vals in shells.items():
            assert is_3ap_free(vals), (pos, s)
    # negative control: with radix 2d (one too small) the lemma must fail somewhere
    bad = 0
    for _ in range(200):
        pos = [(rng.randint(2, 4), rng.randint(0, 2)) for _ in range(3)]
        W = [1, 2 * pos[0][0], 2 * pos[0][0] * 2 * pos[1][0]]
        shells = {}
        for ks in itertools.product(*[range(d + 1) for d, m in pos]):
            s = sum(h(k, m) for k, (d, m) in zip(ks, pos))
            shells.setdefault(s, []).append(sum(k * w for k, w in zip(ks, W)))
        bad += sum(1 for v in shells.values() if not is_3ap_free(v))
    return bad


def head_elements(L):
    v = np.zeros(1, dtype=np.int64)
    for j in range(L):
        v = np.concatenate([v, v + 3 ** j])
    return np.sort(v + 1)


def head_ap_free_bruteforce(H):
    mx = int(H[-1])
    member = np.zeros(2 * mx + 2, dtype=bool)
    member[H] = True
    for j in range(1, len(H)):
        y = int(H[j])
        cand = 2 * y - H[:j]
        if member[cand].any():
            return False
    return True


def verify(cons, D=3, brute_head=True, lemma_tests=True):
    L = cons['head_L']
    H = head_elements(L)
    out = {}
    if brute_head:
        out['head_3ap_free_bruteforce'] = head_ap_free_bruteforce(H)
        assert out['head_3ap_free_bruteforce']
    if lemma_tests:
        out['lemma_negative_control_failures_found'] = lemma_random_tests()
        assert out['lemma_negative_control_failures_found'] > 0
    head_lb = sum(SCALE // int(n) for n in H)
    intervals = [(1, int(H[-1]))]
    total = head_lb
    for w in cons['windows']:
        pos = [tuple(x) for x in w['pos']]
        r, a = int(w['r']), int(w['a'])
        check_lemma_hypotheses(pos)
        cl = block_classes(pos, r, D)
        assert cl, 'empty block'
        lo = min(c[3] for c in cl); hi = max(c[4] for c in cl)
        intervals.append((a + lo, a + hi))
        for pv, c, S, _, _ in cl:
            total += SCALE * c * c // (c * (a + pv) + S)
    # window separation over all triples (plain O(n^3) loop, no cleverness)
    n = len(intervals)
    for i in range(n):
        li, ri = intervals[i]
        for k in range(i, n):
            slo = li + intervals[k][0]
            shi = ri + intervals[k][1]
            for j in range(n):
                if i == j == k:
                    continue
                lj, rj = intervals[j]
                if not (shi < 2 * lj or 2 * rj < slo):
                    raise AssertionError('window separation fails %s' % ((i, j, k),))
    # exhaustive pairwise-disjointness / ordering check of the intervals
    srt = sorted(intervals)
    for x, y in zip(srt, srt[1:]):
        assert x[1] < y[0]
    out['windows'] = len(cons['windows'])
    out['lower_bound_num'] = total
    out['lower_bound'] = '%d.%0*d' % (total // SCALE, P, total % SCALE)
    return out


if __name__ == '__main__':
    cons = json.load(open(sys.argv[1]))
    D = int(sys.argv[2]) if len(sys.argv) > 2 else 3
    res = verify(cons, D)
    print(json.dumps({k: (str(v) if k == 'lower_bound_num' else v) for k, v in res.items()}, indent=1))
