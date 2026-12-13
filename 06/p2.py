from collections import defaultdict, Counter
from copy import deepcopy
from math import sqrt

net = defaultdict(set)

with open('example.txt') as f:
    for l in f.readlines():
        n, cs = l.strip().split('-')
        for c in cs.split(','):
            net[n].add(c)
            net[c].add(n)

wnet = deepcopy(net)
while len(wnet) > 1:
    ncs = tuple(ncs for ncs in wnet.items() if len(ncs[1]) < 4)
    for n, cs in ncs:
        del wnet[n]
        for c in cs:
            wnet[c].remove(n)
middle = next(iter(wnet))
del wnet

net_lh = int(sqrt(len(net)))
middle_xy = (net_lh - 1) // 2
grid = [[None for _ in range(net_lh)] for _ in range(net_lh)]
grid[middle_xy][middle_xy] = middle


def ng(x, y):
    return net[grid[x][y]]


c1, c2, c3, c4 = net[middle]
grid[middle_xy][middle_xy + 1] = c1
if len(net[c1] & net[c2]) == 1:
    grid[middle_xy][middle_xy - 1] = c2
    grid[middle_xy + 1][middle_xy] = c3
    grid[middle_xy - 1][middle_xy] = c4
else:
    grid[middle_xy - 1][middle_xy] = c2
    grid[middle_xy + 1][middle_xy], grid[middle_xy][middle_xy - 1] = \
        (c3, c4) if len(net[c2] & net[c3]) == 1 else (c4, c3)
used = {middle, c1, c2, c3, c4}


def gfs(ax, ay, bx, by):
    return (ng(ax, ay) & ng(bx, by) - used).pop()


grid[middle_xy - 1][middle_xy - 1] = gfs(middle_xy - 1 + 1, middle_xy - 1, middle_xy - 1, middle_xy - 1 + 1)
# grid[middle_xy - 1][middle_xy + 1] = gfs(middle_xy - 1,middle_xy + 1, middle_xy - 1,middle_xy + 1)
# grid[middle_xy + 1][middle_xy + 1] = gfs(middle_xy + 1, middle_xy + 1, middle_xy - 1, middle_xy - 1 + 1)
# grid[middle_xy + 1][middle_xy - 1] = gfs(middle_xy - 1 + 1, middle_xy - 1, middle_xy - 1, middle_xy - 1 + 1)

print(*map(repr, grid), sep='\n')
print('\n\n2026 @ ???')
