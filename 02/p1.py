with open('input.txt') as f:
    inp = f.readline()

order = 'roygbv'

from itertools import product, pairwise

dists: dict[tuple[str, str], int] = dict()
_band = order * 2
for f, t in product(order, repeat=2):
    fp = _band.find(f)
    tp = _band.find(t, fp + 1)
    dists[(f, t)] = tp - fp

print(repr(dists), inp)

print(dists[('r', inp[0])] + sum(dists[ft] for ft in pairwise(inp)))
