"""Independent finite-N check: build explicit sets A subset [1,N] from Ruzsa
modular Sidon sets (size p-1 in Z_{p(p-1)}: x = i mod p-1, x = g^i mod p),
with random unit dilation + rotation (keeps the modular Sidon property), and
count |(A+A) cap [1,N]| exactly.

usage: python3 check_finite.py liu N [trials]
       python3 check_finite.py spec.json N [trials]   (spec from opt2 format)
"""
import json, sys
import numpy as np
from math import gcd, isqrt


def is_prime(n):
    if n < 2:
        return False
    for d in range(2, isqrt(n) + 1):
        if n % d == 0:
            return False
    return True


def prim_root(p):
    phi = p - 1
    fac = [d for d in range(2, phi + 1) if phi % d == 0 and is_prime(d)]
    for g in range(2, p):
        if all(pow(g, phi // f, p) != 1 for f in fac):
            return g


def ruzsa(p, rng):
    """Modular Sidon set of size p-1 in Z_M, M = p(p-1), randomly dilated/rotated."""
    M = p * (p - 1)
    g = prim_root(p)
    xs = []
    for i in range(1, p):
        a = i % (p - 1)
        b = pow(g, i, p)
        # CRT: x = a mod p-1, x = b mod p
        x = (a + (p - 1) * (((b - a) * pow(p - 1, -1, p)) % p)) % M
        xs.append(x)
    xs = np.array(xs, dtype=np.int64)
    while True:
        u = int(rng.integers(1, M))
        if gcd(u, M) == 1:
            break
    xs = (xs * u + int(rng.integers(0, M))) % M
    return np.sort(xs), M


def is_sidon(xs):
    s = np.add.outer(xs, xs)[np.triu_indices(len(xs))]
    return len(np.unique(s)) == len(s)


def prime_near(target):
    p = max(3, int(round(target)))
    while not is_prime(p):
        p += 1
    return p


def build(spec, N, rng, periodic=False):
    """spec x = [W_k]*nsrc + [tau_i]*P + [phi_i]*P (opt2 format, phi = length/W)
    or, if periodic, opt3 format [W_k] + [tau_i] + [len_i] (lengths absolute)."""
    m = spec['m']; struct = spec['struct']; nsrc = spec['nsrc']; x = spec['x']
    P = len(struct)
    W = [abs(v) + (1e-4 if periodic else 1e-3) for v in x[:nsrc]]
    tau = x[nsrc:nsrc + P]
    if periodic:
        phi = [(abs(x[nsrc + P + i]) + 1e-4) / W[struct[i][0]] for i in range(P)]
    else:
        phi = [min(max(v, 0.02), 1.0) for v in x[nsrc + P:nsrc + 2 * P]] if len(x) >= nsrc + 2 * P else [1.0] * P
        for key in set((s[0], s[1]) for s in struct):
            idx = [i for i, s in enumerate(struct) if (s[0], s[1]) == key]
            tot = sum(phi[i] for i in idx)
            if tot > 1:
                for i in idx:
                    phi[i] /= tot
    A = []
    for k in range(nsrc):
        # source period W_k*N reals = W_k*N/m layer points; need p(p-1) ~ that
        p = prime_near(np.sqrt(W[k] * N / m) + 0.5)
        S, M = ruzsa(p, rng)
        reps = int(np.ceil(max(phi) + 1))
        T = np.concatenate([S + j * M for j in range(reps)])  # periodic extension
        for sign in (+1, -1):
            idx = [i for i, s in enumerate(struct) if s[0] == k and s[1] == sign]
            start = 0.0
            for i in idx:
                lo, hi = start * M, (start + phi[i]) * M
                start += phi[i]
                part = T[(T >= lo) & (T < hi)] - int(lo)
                L = int(hi - lo)
                if sign < 0:
                    part = L - 1 - part
                base = int(round(tau[i] * N))
                base += (struct[i][2] - base) % m  # residue layer
                pos = base + m * part
                A.append(pos[(pos >= 1) & (pos <= N)])
    A = np.unique(np.concatenate(A))
    return A


def score(A, N, target_size, rng):
    A = np.array(sorted(set(A.tolist())), dtype=np.int64)
    if len(A) > target_size:
        A = np.sort(rng.choice(A, target_size, replace=False))
    extra = target_size - len(A)
    if extra > 0:
        pool = np.setdiff1d(rng.integers(1, N + 1, 3 * extra + 10), A)[:extra]
        A = np.sort(np.concatenate([A, pool]))
    hit = np.zeros(2 * N + 2, dtype=bool)
    for a in A:
        hit[a + A] = True
    return hit[1:N + 1].sum() / N, len(A), extra


U = 1.5 - np.sqrt(2)
LIU = dict(m=1, struct=[[0, 1, 0], [0, -1, 0]], nsrc=1,
           x=[0.25 - 1e-3, 0.0, 0.5 + U / 2 - 0.25, 1.0, 1.0])

if __name__ == '__main__':
    spec = LIU if sys.argv[1] == 'liu' else json.load(open(sys.argv[1]))
    periodic = spec.get('periodic', False)
    N = int(float(sys.argv[2])); trials = int(sys.argv[3]) if len(sys.argv) > 3 else 3
    rng = np.random.default_rng(12345)
    # sanity: Ruzsa sets are Sidon
    assert is_sidon(ruzsa(101, rng)[0])
    vals = []
    for t in range(trials):
        A = build(spec, N, rng, periodic)
        v, size, extra = score(A, N, isqrt(N), rng)
        vals.append(v)
        print(f'N={N} trial={t} |A|={size} padded={extra} density={v:.5f}', flush=True)
    print('mean', np.mean(vals))
