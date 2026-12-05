with open('input.txt') as f:
    inp = tuple(l.strip() for l in f.read().splitlines())

from collections import Counter
from math import prod

c = Counter(inp)

print(prod(int(n) for n, _ in sorted(c.items(), key=lambda i: i[1])[:3]))
