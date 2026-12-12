from collections import defaultdict, Counter

net = defaultdict(set)

with open('input.txt') as f:
    for l in f.readlines():
        n, cs = l.strip().split('-')
        for c in cs.split(','):
            net[n].add(c)
            net[c].add(n)

dclo = (2, 1)
while len(net) >= 21:
    for cl in dclo:
        ncs = tuple(ncs for ncs in net.items() if len(ncs[1]) == cl)
        for n, cs in ncs:
            del net[n]
            for c in cs:
                nc = net[c]
                nc.remove(n)
                if len(nc) == 0:
                    del net[c]

middle = next(n for n,cs in net.items() if len(cs) == 4)
print(middle)