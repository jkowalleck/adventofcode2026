with open('input.txt') as f:
    inp = tuple(l.strip() for l in f.readlines())

from re import compile as re_compile
from collections import defaultdict

rule_is_at = re_compile(r'^([A-Z]+) is at ([+-]?\d+),([+-]?\d+)$')
rule_is_from = re_compile(r'^([A-Z]+) is ([+-]?\d+),([+-]?\d+) from ([A-Z]+)$')
rule_is_between = re_compile(r'^([A-Z]+) is between ([A-Z]+) and ([A-Z]+)$')

r_at = dict()
r_between = set()
r_from = set()
r_is = defaultdict(set)



for i in inp:
    if (m := rule_is_at.match(i)) is not None:
        r_at[m[1]] = (int(m[2]), int(m[3]))
        continue
    if (m := rule_is_from.match(i)) is not None:
        r_from.add((m[1], int(m[2]), int(m[3]), m[4]))
        continue
    if (m := rule_is_between.match(i)) is not None:
        r_between.add((m[1], m[2], m[3]))
        continue
    raise ValueError(f'invalid rule: {i}')

dyx_map = defaultdict(set)
for a, dx, dy, b in r_from:
    dyx_map[dy/dx].add((a, b))
for dyx, foo in dyx_map.items():
    if len(foo) <= 1:
        continue
    print('>', repr(foo))
    for a,b in foo:
        for bet in r_between:
            if a in bet:
                print(a, repr(bet))
            if b in bet:
                print(b, repr(bet))


search = 'X'

while search not in r_at:
    at_len = len(r_at)

    r_from_del = set()
    for r_f in r_from:
        t, dx, dy, f = r_f
        at_t = r_at.get(t)
        at_f = r_at.get(f)
        if at_t and at_f:
            r_from_del.add(r_f)
            continue
        if at_f:
            r_at[t] = (at_f[0] + dx, at_f[1] + dy)
            r_from_del.add(r_f)
        elif at_t:
            r_at[f] = (at_t[0] - dx, at_t[1] - dy)
            r_from_del.add(r_f)
    r_from.difference_update(r_from_del)
    del r_from_del
    r_between_del = set()
    for r_b in r_between:
        m, a, b = r_b
        at_m = r_at.get(m)
        at_a = r_at.get(a)
        at_b = r_at.get(b)
        knwon = (1 if at_m else 0) \
                + (1 if at_a else 0) \
                + (1 if at_b else 0)
        if knwon == 3:
            r_between_del.add(r_b)
            continue
        if knwon < 2:
            continue
        if at_a and at_b:
            r_at[m] = ((at_a[0] + at_b[0]) // 2, (at_a[1] + at_b[1]) // 2)
        elif at_a:
            r_at[b] = (at_m[0] + at_m[0] - at_a[0], at_m[1] + at_m[1] - at_a[1])
        elif at_b:
            r_at[a] = (at_m[0] + at_m[0] - at_b[0], at_m[1] + at_m[1] - at_b[1])
        r_between_del.add(r_b)
    r_between.difference_update(r_between_del)
    del r_between_del

    if at_len == len(r_at):
        with open('tmp/r_at.txt', 'w') as f:
            print(*(repr(r) for r in r_at.items()), sep='\n', file=f)
        with open('tmp/r_from.txt', 'w') as f:
            print(*(repr(r) for r in r_from), sep='\n', file=f)
        with open('tmp/r_between.txt', 'w') as f:
            print(*(repr(r) for r in r_between), sep='\n', file=f)
        print(len(r_is), repr(r_is))
        raise BaseException('nothing new')



print(search, ' at', repr(r_at[search]))
