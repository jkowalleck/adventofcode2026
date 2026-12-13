from collections import defaultdict

net = defaultdict(set)

with open('example.txt') as f:
    for l in f.readlines():
        n, cs = l.strip().split('-')
        for c in cs.split(','):
            net[n].add(c)
            net[c].add(n)

band = []

n, cs = next(ncs for ncs in net.items() if len(ncs[1]) == 2)
while True:
    band.append(_n := n)
    for c in cs:
        (ccs := net[c]).remove(_n)
        if len(ccs) < 3: # issue: the middle and the one diagonal to it have the same "value"
            n, cs = c, ccs
    if n == _n: break

print(repr(band))
