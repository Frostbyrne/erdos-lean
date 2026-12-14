"""Search over piece structures for Erdos #819 in the density model (model.py).

Structure: m (layers), list of pieces (src, sign, layer); continuous params:
W_k per source, tau_i per piece.  Inner: projected gradient ascent on the
thinning profiles theta_i in [0,1] with total mass <= 1.
"""
import sys, json, time
import numpy as np
from model import Config, score_and_grad, mass


def build(n, m, struct, W, tau):
    pieces = []
    for (src, sign, layer), t in zip(struct, tau):
        lo = int(np.floor(t * n)); hi = int(np.ceil((t + W[src]) * n))
        edges = np.arange(n + 1) / n
        frac = np.clip(np.minimum(edges[1:], t + W[src]) - np.maximum(edges[:-1], t), 0, None) * n
        pieces.append(dict(src=src, sign=sign, layer=layer,
                           lo=max(lo, 0), hi=min(hi, n), frac=frac))
    return Config(n, m, pieces, W)


def project(theta, wts, budget=1.0):
    th = [np.clip(t, 0, 1) for t in theta]
    if sum((t * w).sum() for t, w in zip(th, wts)) <= budget:
        return th
    lo, hi = 0.0, 1e6
    for _ in range(60):
        lam = 0.5 * (lo + hi)
        th = [np.clip(t - lam * w, 0, 1) for t, w in zip(theta, wts)]
        if sum((t * w).sum() for t, w in zip(th, wts)) > budget:
            lo = lam
        else:
            hi = lam
    return [np.clip(t - hi * w, 0, 1) for t, w in zip(theta, wts)]


def projectm(theta, masks, wts, budget=1.0):
    # theta_i in [0, mask_i]; sum cap*h*theta <= budget. wts = cap*h*mask
    # substitute theta = mask*phi, phi in [0,1] (mask>0)
    caph = [w / np.where(mk > 0, mk, 1) for w, mk in zip(wts, masks)]
    def clipf(t, mk): return np.clip(t, 0, mk)
    th = [clipf(t, mk) for t, mk in zip(theta, masks)]
    if sum((t * c).sum() for t, c in zip(th, caph)) <= budget:
        return th
    lo, hi = 0.0, 1e6
    for _ in range(60):
        lam = 0.5 * (lo + hi)
        th = [clipf(t - lam * c, mk) for t, c, mk in zip(theta, caph, masks)]
        if sum((t * c).sum() for t, c in zip(th, caph)) > budget:
            lo = lam
        else:
            hi = lam
    return [clipf(t - hi * c, mk) for t, c, mk in zip(theta, caph, masks)]


def inner(cfg, iters=300, theta=None, step=None):
    n, h = cfg.n, cfg.h
    masks = []
    for p in cfg.pieces:
        masks.append(p['frac'])
    wts = [mk * c * h for mk, c in zip(masks, cfg.cap)]
    if theta is None:
        theta = [mk.copy() for mk in masks]
    theta = projectm(theta, masks, wts)
    best = (-1, None)
    lr = 2.0 if step is None else step
    prev = -1
    for it in range(iters):
        F = [t * c for t, c in zip(theta, cfg.cap)]
        s, G = score_and_grad(cfg, F)
        if s > best[0]:
            best = (s, [t.copy() for t in theta])
        if s < prev - 1e-9:
            lr *= 0.5
        prev = s
        gt = [g * c * mk for g, c, mk in zip(G, cfg.cap, masks)]
        theta = projectm([t + lr * g / h for t, g in zip(theta, gt)], masks, wts)
    return best


def evaluate(n, m, struct, x, nsrc, iters):
    W = list(np.abs(x[:nsrc]) + 1e-3)
    tau = list(x[nsrc:])
    cfg = build(n, m, struct, W, tau)
    if any(p['hi'] <= p['lo'] for p in cfg.pieces):
        return -1, None, cfg
    s, th = inner(cfg, iters)
    return s, th, cfg


def search(m, struct, nsrc, trials, n=160, iters=120, seed=0, x0=None):
    rng = np.random.default_rng(seed)
    best = (-1, None)
    starts = []
    if x0 is not None:
        starts.append(np.array(x0, float))
    for _ in range(trials):
        W = rng.uniform(0.05, 0.6, nsrc)
        tau = rng.uniform(-0.1, 1.0, len(struct))
        starts.append(np.concatenate([W, tau]))
    for x in starts:
        s, _, _ = evaluate(n, m, struct, x, nsrc, iters)
        # local coordinate search
        stepsz = 0.04
        while stepsz > 0.004:
            improved = False
            for k in range(len(x)):
                for d in (+1, -1):
                    y = x.copy(); y[k] += d * stepsz
                    s2, _, _ = evaluate(n, m, struct, y, nsrc, iters)
                    if s2 > s + 1e-6:
                        x, s, improved = y, s2, True
            if not improved:
                stepsz /= 2
        if s > best[0]:
            best = (s, x.copy())
    return best


if __name__ == '__main__':
    spec = json.loads(sys.argv[1])
    t0 = time.time()
    s, x = search(spec['m'], [tuple(p) for p in spec['struct']], spec['nsrc'],
                  spec.get('trials', 4), n=spec.get('n', 160),
                  iters=spec.get('iters', 120), seed=spec.get('seed', 0),
                  x0=spec.get('x0'))
    # refine at finer grid
    sf, th, cfg = evaluate(400, spec['m'], [tuple(p) for p in spec['struct']], x,
                           spec['nsrc'], 400)
    print(json.dumps(dict(spec=spec, coarse=s, fine=sf, x=list(map(float, x)),
                          secs=time.time() - t0)))
    sys.stdout.flush()
