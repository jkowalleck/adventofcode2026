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

middle = next(iter(net))
print(middle)

mxy = int((sqrt(len(net)) + 1) / 2)
grid = {middle: (mxy, mxy)}

mcs = net[middle]
del net[middle]
ct = mcs.pop()
grid[ct] = (mxy, mxy-1)
cn = mcs.pop()
if len(net[cn] & net[ct]) == 1:
    grid[cn] = (mxy, mxy+1)
    grid[mcs.pop()] = (mxy-1, mxy)
    grid[mcs.pop()] = (mxy+1, mxy)
else:
    grid[cn] =(mxy-1, mxy)
    cn = mcs.pop()
    if len(net[cn] & net[ct]) == 1:
        grid[cn] = (mxy, mxy+1)
        grid[mcs.pop()] = (mxy+1, mxy)
    else:
        grid[cn] = (mxy+1, mxy)
        grid[mcs.pop()] = (mxy, mxy+1)

print('2026 @ ???')