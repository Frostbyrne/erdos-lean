#!/usr/bin/env python3
"""Independent candidate count (exact Python integers, no break heuristics shared with C):
n = 2^a m, a >= 2, m odd, 8 <= n <= N, A = m/3 if 3||m else m; filter new: A^4 <= 2n, old: 5A^3 <= 12n.
Loop bound: m <= N/2^a and m <= 3*(2n)^(1/4)-type bound derived independently as (m/3)^k test."""
import sys
N = int(float(sys.argv[1])) if 'e' not in sys.argv[1] else int(sys.argv[1].split('e')[0]) * 10 ** int(sys.argv[1].split('e')[1])
filt = sys.argv[2]
cnt = 0; a = 2
while 2 ** a <= N:
    T = 2 ** a; m = 1
    while m * T <= N:
        n = m * T
        # stop once even the smallest possible A (= m/3) fails the filter: 3A >= m
        if filt == "new" and m ** 4 > 81 * 2 * n: break
        if filt == "old" and 5 * m ** 3 > 27 * 12 * n: break
        A = m // 3 if (m % 3 == 0 and m % 9 != 0) else m
        if n >= 8 and ((filt == "new" and A ** 4 <= 2 * n) or (filt == "old" and 5 * A ** 3 <= 12 * n)):
            cnt += 1
        m += 2
    a += 1
print(N, filt, cnt)
