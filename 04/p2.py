from itertools import product

with open('input.txt') as f:
    inp = ''.join(map(str.strip, f.readlines()))

ilen = len(inp)

used = tuple(sorted(set(inp) - {'?', }))

for l in range(1, ilen):
    sol = inp[:l]
    impossible = False
    for p, c in enumerate(sol):
        if c == '?': continue
        icq = (c, '?')
        for ip in range(p, ilen, l):
            if inp[ip] not in icq:
                impossible = True
                break
        if impossible: break
    if impossible: continue
    for p, c in enumerate(sol):
        if c != '?': continue
        impossible = False
        for c in used:
            icq = (c, '?')
            if any(inp[ip] not in icq for ip in range(p, ilen, l)):
                continue
            break
        else:
            impossible = True
        if impossible: break
    if impossible: continue
    print(l)
    exit(0)
