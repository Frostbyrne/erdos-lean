"""Build a stage-wise construction (head + translated blocks) and estimate its
reciprocal sum in floating point.  Placement rules (Wroblewski / Kiichi):
  M=1: a1 = max(2z, z+t) + 1
  M=2: a1 = 2z+1, a2 = 2z+2t+2           (requires 3t < z)
  M=3: m=max(z,t): (m+z+1, 3m+2t+z+3, 3m+4t+z+4)
New head max z' = a_M + t.  Windows are [a + tmin, a + tmax] (tmin may be 0).
"""
from blocks import block_stats, gain_float, wrob

Z0 = (3 ** 16 - 1) // 2 + 1  # 21523361


def head_sum_float(L=16):
    s = 0.0
    for i in range(2 ** L):
        n = 1
        j = 0
        x = i
        while x:
            if x & 1:
                n += 3 ** j
            x >>= 1
            j += 1
        s += 1.0 / n
    return s


def offsets(z, t, M):
    if M == 1:
        return [max(2 * z, z + t) + 1]
    if M == 2:
        assert 3 * t < z
        return [2 * z + 1, 2 * z + 2 * t + 2]
    if M == 3:
        m = max(z, t)
        return [m + z + 1, 3 * m + 2 * t + z + 3, 3 * m + 4 * t + z + 4]
    raise ValueError


def build(stages, z=Z0):
    """stages: list of (pos, r, M).  Returns windows [(pos, r, a)] and float gain."""
    wins = []
    tot = 0.0
    for pos, r, M in stages:
        st = block_stats(pos, r)
        t = st['tmax']
        for a in offsets(z, t, M):
            wins.append((pos, r, a))
            tot += gain_float(st['pieces'], a)
        z = wins[-1][2] + t
    return wins, tot, z


KIICHI = """1 4 9 4 1|2 4 9 4 2|3 4 10 5 1|4 4 10 5 2|5 6 9 12 1|6 6 9 12 2|7 6 10 13 3|8 6 11 15 1|9 8 10 26 1|10 9 10 32 1|11 10 10 39 1|12 11 10 48 1|13 12 10 57 1|14 14 10 80 1|15 9 12 39 1|16 10 12 46 1|17 14 11 86 1|18 12 12 69 1|19 13 12 81 1|20 14 12 93 1|21 12 13 75 1|22 13 13 90 1|23 14 13 102 1|24 12 14 81 1|25 13 14 96 1|26 14 14 111 1|27 12 15 86 1|28 13 15 102 1|29 14 15 117 3|30 13 16 109 1|31 14 16 126 3|32 13 17 117 1|33 14 17 133 3|34 13 18 124 1|35 14 18 142 3|36 13 19 131 1|37 14 19 150 3|38 13 20 137 1|39 14 20 158 3|40 13 21 145 1|41 14 21 166 3|42 13 22 152 1|43 14 22 174 3|44 13 23 159 1|45 14 23 182 3|46 13 24 166 1|47 14 24 190 3|48 13 25 173 1|49 14 25 198 3|50 12 27 156 1|51 14 26 206 3|52 12 28 162 1|53 14 27 214 3|54 12 29 168 1|55 14 28 222 3|56 13 29 201 2|57 14 29 230 3|58 13 30 208 2|59 14 30 238 3|60 13 31 215 2|61 14 31 246 3|62 13 32 222 2|63 14 32 254 3|64 13 33 229 2|65 14 33 262 3|66 13 34 236 2|67 14 34 270 3|68 14 34 270 2|69 14 35 278 3|70 14 35 278 2|71 14 36 286 3|72 14 36 286 2|73 14 37 294 3|74 14 37 294 2|75 14 38 302 3|76 14 38 302 2|77 14 39 310 3|78 14 39 310 2|79 14 40 318 3|80 14 40 318 2|81 14 41 326 3|82 14 41 326 2|83 14 42 334 3|84 14 42 334 2"""


def kiichi_stages():
    out = []
    for row in KIICHI.split('|'):
        i, p, q, r, M = map(int, row.split())
        out.append((wrob(p, q), r, M))
    return out


if __name__ == '__main__':
    import time
    t0 = time.time()
    h = head_sum_float()
    wins, g, z = build(kiichi_stages())
    print('head', h, 'blocks', g, 'total', h + g, 'windows', len(wins),
          'digits', len(str(z)), 'time', time.time() - t0)
