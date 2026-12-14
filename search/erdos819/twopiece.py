"""High-precision optimisation of the 2-piece periodic construction
B = T cap [0,a),  C = tau + b - (T cap [0,b))   (T = S + M Z, period W = M/N),
mass (a+b)/sqrt(W) = 1.  Score = int_0^1 1-(1-p)(1-d)(1-r).
Exact piecewise integration via dense Gauss-Legendre on breakpoints."""
import numpy as np
from scipy.optimize import minimize

GL_X, GL_W = np.polynomial.legendre.leggauss(8)


def tent_ov(x, a, b):
    # |[0,a) cap (x - [0,b))|
    return np.clip(np.minimum(a, x) - np.maximum(0, x - b), 0, None)


def funcs(a, b, W, tau):
    p = lambda x: 0.5 * np.minimum(1, tent_ov(x, a, a) / W)
    d = lambda x: np.minimum(1, tent_ov(x - tau, a, b) / W)
    r = lambda x: 0.5 * np.minimum(1, tent_ov(x - 2 * tau, b, b) / W)
    bps = [0, 1, W, 2 * a - W, a, 2 * a, tau, tau + W, tau + a, tau + b, tau + a + b - W,
           tau + a + b, tau + min(a, b), tau + max(a, b), 2 * tau, 2 * tau + W, 2 * tau + b,
           2 * tau + 2 * b - W, 2 * tau + 2 * b]
    bps = np.unique(np.clip(bps, 0, 1))
    return p, d, r, bps


def score(a, b, tau):
    W = (a + b) ** 2
    p, d, r, bps = funcs(a, b, W, tau)
    tot = 0.0
    for lo, hi in zip(bps[:-1], bps[1:]):
        if hi <= lo:
            continue
        x = 0.5 * (hi - lo) * GL_X + 0.5 * (hi + lo)
        f = 1 - (1 - p(x)) * (1 - d(x)) * (1 - r(x))
        tot += 0.5 * (hi - lo) * (GL_W * f).sum()
    return tot


def liu():
    u = 1.5 - np.sqrt(2)
    return score(0.25, 0.25, 0.5 + u / 2 - 0.25)


if __name__ == '__main__':
    print('Liu check', liu(), (16 * np.sqrt(2) - 17) / 12)
    best = None
    for a0 in np.linspace(0.18, 0.26, 5):
        for t0 in np.linspace(0.25, 0.35, 5):
            r = minimize(lambda v: -score(v[0], v[1], v[2]), [a0, a0, t0],
                         method='Nelder-Mead', options=dict(xatol=1e-12, fatol=1e-14, maxiter=20000))
            if best is None or r.fun < best.fun:
                best = r
    a, b, tau = best.x
    W = (a + b) ** 2
    print('best score %.10f  a=%.8f b=%.8f tau=%.8f W=%.8f a/W=%.6f b/W=%.6f' % (
        -best.fun, a, b, tau, W, a / W, b / W))
    print('B in [0,%.5f], C in [%.5f,%.5f]; B+B ends %.5f, C+C starts %.5f' % (
        a, tau, tau + b, 2 * a, 2 * tau))
