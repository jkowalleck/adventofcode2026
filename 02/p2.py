with open('input.txt') as f:
    inp = f.readline()

order = 'roygbv'
prio = 'rvbgyo'

from itertools import product, combinations, pairwise
from collections import Counter

dists: dict[tuple[str, str], int] = dict()
_band = order * 2
for f, t in product(order, repeat=2):
    fp = _band.find(f)
    tp = _band.find(t, fp + 1)
    dists[(f, t)] = tp - fp

cs = Counter(inp)
prio_seen = tuple(filter(lambda p: p in cs, prio))

res = sum((cs[n] - 1) * 6 for n in prio_seen) + \
      dists[('r', prio_seen[0])] + \
      sum(dists[ft] for ft in pairwise(prio_seen))

print(res)
