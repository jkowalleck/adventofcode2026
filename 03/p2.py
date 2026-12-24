with open('input.txt') as f:
    inp = tuple(
        tuple(c for c, t in enumerate(l.rstrip()) if t == '#')
        for l in f.readlines()
    )

from itertools import combinations_with_replacement

ll = len(inp)

squares = 0
for l1, t1s in enumerate(inp):
    for l2 in range(l1, ll):
        t2s = inp[l2]
        for t1 in t1s:
            for t2 in t2s:
                if t1 >= t2: continue
                l3, t3 = (l1 + t2 - t1), (t1 - (l2 - l1))
                l4, t4 = (l2 + t2 - t1), (t2 - (l2 - l1))
                try:
                    if (t3 in inp[l3]) and (t4 in inp[l4]):
                        squares += 1
                except IndexError:
                    pass

print(squares)
