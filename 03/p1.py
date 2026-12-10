with open('example1.txt') as f:
    inp = tuple(
        tuple(c for c, t in enumerate(l.rstrip()) if t == '#')
        for l in f.readlines()
    )

print(repr(inp))
