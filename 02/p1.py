with open('input.txt') as f:
    inp = f.readline()

order = 'roygbv'

from itertools import product, pairwise

_band = order * 2
dists: dict[tuple[str, str], int] = {
    (f, t): _band.find(t, (fp := _band.find(f)) + 1) - fp
    for f, t in product(order, repeat=2)
}

print(
    dists[('r', inp[0])] +
    sum(dists[ft] for ft in pairwise(inp))
)
