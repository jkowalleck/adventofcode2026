with open('input.txt') as f:
    inp = f.readline()

order = 'roygbv'
prio = 'rvbgyo'

from itertools import product, pairwise
from collections import Counter

_band = order * 2
dists: dict[tuple[str, str], int] = {
    (f, t): (_band.find(t, (fp := _band.find(f)) + 1) - fp)
    for f, t in product(order, repeat=2)
}

cs = Counter(inp)
prio_seen = tuple(filter(lambda p: p in cs, prio))

print(
    dists[('r', prio_seen[0])] +
    sum(dists[ft] for ft in pairwise(prio_seen)) +
    sum((cs[n] - 1) * 6 for n in prio_seen)
)
