from collections import defaultdict, Counter
from copy import deepcopy

net = defaultdict(set)

with open('example.txt') as f:
    for l in f.readlines():
        n, cs = l.strip().split('-')
        for c in cs.split(','):
            net[n].add(c)
            net[c].add(n)

wnet = deepcopy(net)

dclo = (2, 1)
while len(wnet) >= 21:
    for cl in dclo:
        ncs = tuple(ncs for ncs in wnet.items() if len(ncs[1]) == cl)
        for n, cs in ncs:
            del wnet[n]
            for c in cs:
                nc = wnet[c]
                nc.remove(n)
                if len(nc) == 0:
                    del wnet[c]

middle = next(n for n,cs in net.items() if len(cs) == 4)
print(middle)