from collections import defaultdict
from math import sqrt

net = defaultdict(set)

with open('input.txt') as f:
    for l in f.readlines():
        n, cs = l.strip().split('-')
        for c in cs.split(','):
            net[n].add(c)
            net[c].add(n)

grid_lh = int(sqrt(len(net)))

grid: dict[tuple[int, int], str] = {}
grid[(0, 0)], (grid[(1, 0)], grid[(0, 1)]) = next(
    ncs for ncs in net.items() if len(ncs[1]) == 2
)
for d in range(2, grid_lh):
    for dd in range(1, d):
        x, y = dd, d - dd
        grid[(x, y)] = next(iter(
            net[grid[(x - 1, y)]] &
            net[grid[(x, y - 1)]] -
            {grid[(x - 1, y - 1)], }
        ))
    grid[(0, d)] = next(iter(
        net[grid[(0, d - 1)]] -
        {grid[(0, d - 2)], grid[(1, d - 1)]}
    ))
    grid[(d, 0)] = next(iter(
        net[grid[(d - 1, 0)]] -
        {grid[(d - 2, 0)], grid[(d - 1, 1)]}
    ))
for d in range(0, grid_lh - 1):
    for dd in range(grid_lh - 1, d, -1):
        x, y = grid_lh - dd + d, dd
        grid[(x, y)] = next(iter(
            net[grid[(x - 1, y)]] &
            net[grid[(x, y - 1)]] -
            {grid[(x - 1, y - 1)], }
        ))


def rotate_cw(grid):
    n = int(len(grid) ** 0.5)
    return {(c, n - 1 - r): v for (r, c), v in grid.items()}


def rotate_ccw(grid):
    n = int(len(grid) ** 0.5)
    return {(n - 1 - c, r): v for (r, c), v in grid.items()}


def mirror_horizontal(grid):
    n = int(len(grid) ** 0.5)
    return {(r, n - 1 - c): v for (r, c), v in grid.items()}


def mirror_vertical(grid):
    n = int(len(grid) ** 0.5)
    return {(n - 1 - r, c): v for (r, c), v in grid.items()}


def get_ingrid(grid):
    return {
        '1': next(xy for xy, n in grid.items() if n == '1'),
        '2': next(xy for xy, n in grid.items() if n == '2'),
        '3': next(xy for xy, n in grid.items() if n == '3'),
        '2026': next(xy for xy, n in grid.items() if n == '2026'),
    }


known = {
    '1': (47,30),
    '2': (29,59),
    '3': (56,35),
}

"""
after mirror_horizontal(mirror_vertical(grid)) 
o {'1': (27, 4),  '2': ( 9, 33), '3': (36, 9), '2026': (19, 14)}
k {'1': (47, 30), '2': (29, 59), '3': (56,35), }    -> (39, 40)
"""
