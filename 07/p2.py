with open('input.txt') as f:
    inp = tuple(l.strip() for l in f.readlines())

from re import compile as re_compile
from collections import namedtuple, defaultdict

rule_is_at = re_compile(r'^([A-Z]+) is at ([+-]?\d+),([+-]?\d+)$')
rule_is_from = re_compile(r'^([A-Z]+) is ([+-]?\d+),([+-]?\d+) from ([A-Z]+)$')
rule_is_between = re_compile(r'^([A-Z]+) is between ([A-Z]+) and ([A-Z]+)$')

T_At = namedtuple('T_At', ['l', 'x', 'y'])
T_From = namedtuple('T_From', ['f', 'dx', 'dy', 't'])
T_Between = namedtuple('T_Between', ['m', 'l', 'r'])

# rules
r_at: dict[str, T_At] = dict()
r_from: set[T_From] = set()
r_between: set[T_Between] = set()

for i in inp:
    if (m := rule_is_at.match(i)) is not None:
        r_at[m[1]] = T_At(m[1], int(m[2]), int(m[3]))
        continue
    if (m := rule_is_from.match(i)) is not None:
        r_from.add(T_From(m[1], int(m[2]), int(m[3]), m[4]))
        continue
    if (m := rule_is_between.match(i)) is not None:
        r_between.add(T_Between(m[1], m[2], m[3]))
        continue
    raise ValueError(f'invalid rule: {i}')

# deducted =
d_is: dict[str, set[str]] = defaultdict(set)

search = 'X'
while search not in r_at:
    found = set()

    for r_f in r_from:
        at_f = r_at.get(r_f.f)
        at_t = r_at.get(r_f.t)
        if at_t and at_f:
            continue
        if at_f:
            r_at[r_f.t] = T_At(r_f.t, at_f.x + r_f.dx, at_f.y + r_f.dy)
            found.add(r_f.t)
        elif at_t:
            r_at[r_f.f] = T_At(r_f.f, at_t.x + r_f.dx, at_t.y + r_f.dy)
            found.add(r_f.f)

    for r_b in r_between:
        at_l, at_m, at_r = r_at.get(r_b.l), r_at.get(r_b.m), r_at.get(r_b.r)
        known = (1 if at_l else 0) + (1 if at_m else 0) + (1 if at_r else 0)
        if known == 3:
            continue
        if known < 2:
            continue
        if at_l and at_r:
            r_at[r_b.m] = T_At(r_b.m, (at_l.x + at_r.x) // 2, (at_l.y + at_l.y) // 2)
            found.add(r_b.m)
        elif at_l:
            at_m: T_At
            r_at[r_b.r] = T_At(r_b.r, 2 * at_m.x - at_l.x, 2 * at_m.y - at_l.y)
            found.add(r_b.r)
        elif at_r:
            at_m: T_At
            r_at[r_b.l] = T_At(r_b.l, 2 * at_m.x - at_r.x, 2 * at_m.y - at_r.y)
            found.add(r_b.l)

    if len(found) == 0:
        raise BaseException('nothing new')

    for f in found:
        f_at = r_at[f]
        for d in d_is[f]:
            r_at[d] = f_at

    print(f'found ({len(found)})', repr(found))

print(search, 'at', repr(r_at[search]))
