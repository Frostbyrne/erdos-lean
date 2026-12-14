"""Turn a plan [(desc, M)] into an exact construction JSON (exact integer
offsets by the placement rules, exact block maxima).

usage: python3 export.py plan.pkl out.json      (search plan)
       python3 export.py kiichi out.json        (Kiichi et al.'s 84 stages)
"""
import sys, json, pickle
from blocks import wrob, block_stats
from construct import offsets, kiichi_stages

Z0 = (3 ** 16 - 1) // 2 + 1


def desc_pos(desc):
    spec, top, r = desc
    pos = []
    for p, n in spec:
        pos += wrob(p, n)
    return pos + [tuple(top)], r


def export(stages, z=Z0, L=16):
    wins = []
    for pos, r, M in stages:
        st = block_stats(pos, r)
        t = st['tmax']
        if M == 2 and not 3 * t < z:
            M = 1  # exact check failed; fall back
        for a in offsets(z, t, M):
            wins.append({'pos': [list(x) for x in pos], 'r': r, 'a': a})
        z = wins[-1]['a'] + t
    return {'head_L': L, 'windows': wins}


if __name__ == '__main__':
    if sys.argv[1] == 'kiichi':
        stages = kiichi_stages()
    else:
        plan = pickle.load(open(sys.argv[1], 'rb'))['plan']
        stages = []
        for desc, M in plan:
            pos, r = desc_pos(desc)
            stages.append((pos, r, M))
    json.dump(export(stages), open(sys.argv[2], 'w'))
    print('windows', len(json.load(open(sys.argv[2]))['windows']))
