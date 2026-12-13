from collections import defaultdict

net = defaultdict(set)

with open('input.txt') as f:
    for l in f.readlines():
        n, cs = l.strip().split('-')
        for c in cs.split(','):
            net[n].add(c)
            net[c].add(n)

while len(net) > 1:
    ncs = tuple(ncs for ncs in net.items() if len(ncs[1]) < 4)
    for n, cs in ncs:
        del net[n]
        for c in cs:
            net[c].remove(n)

print(next(iter(net)))