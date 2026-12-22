from itertools import combinations

with open('input.txt') as f:
    inp = tuple(
        tuple(c for c, t in enumerate(l.rstrip()) if t == '#')
        for l in f.readlines()
    )

print(repr(inp))

squares = 0

for ln, lt in enumerate(inp):
    for t1, t2 in combinations(lt, 2):
        try:
            b = inp[ln + t2 - t1]
        except IndexError:
            continue
        if t1 in b and t2 in b:
            squares += 1

print(squares)
