from itertools import product

with open('example.txt') as f:
    inp = ''.join(map(str.strip, f.readlines()))

print(inp)
