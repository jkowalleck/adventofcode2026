with open('input.txt') as f:
    inp = tuple(l.strip() for l in f.readlines())

from re import compile as re_compile
from collections import namedtuple

rule_is_at = re_compile(r'^([A-Z]+) is at ([+-]?\d+),([+-]?\d+)$')
rule_is_from = re_compile(r'^([A-Z]+) is ([+-]?\d+),([+-]?\d+) from ([A-Z]+)$')
rule_is_between = re_compile(r'^([A-Z]+) is between ([A-Z]+) and ([A-Z]+)$')

T_At = namedtuple('T_At', ['x', 'y'])
T_From = namedtuple('T_From', ['f', 'dx', 'dy', 't'])
T_Between = namedtuple('T_Between', ['m', 'l', 'r'])

# rules
r_at: dict[str, T_At] = dict()
r_from: set[T_From] = set()
r_between: set[T_Between] = set()

for i in inp:
    if (m := rule_is_at.match(i)) is not None:
        r_at[m[1]] = T_At(int(m[2]), int(m[3]))
        continue
    if (m := rule_is_from.match(i)) is not None:
        r_from.add(T_From(m[1], int(m[2]), int(m[3]), m[4]))
        continue
    if (m := rule_is_between.match(i)) is not None:
        r_between.add(T_Between(m[1], m[2], m[3]))
        continue
    raise ValueError(f'invalid rule: {i}')

# deducted
d_is: dict[str, set[str]] = dict()


def set_is(a: str, b: str) -> bool:
    is_a, is_b = d_is.get(a), d_is.get(b)
    if is_a is is_b:
        if is_a is not None: return False
        d_is[a] = d_is[b] = {a, b}
    elif is_a is None:
        is_b: set[str]
        is_b.add(a)
        d_is[a] = is_b
    elif is_b is None:
        is_a: set[str]
        is_a.add(b)
        d_is[b] = is_a
    else:
        is_a: set[str]
        is_b: set[str]
        for c in (common := is_a | is_b):
            d_is[c] = common
    return True


for b1 in r_between:
    m1, l1, r1 = b1
    for b2 in r_between:
        if b1 == b2: continue  # same
        m2, l2, r2 = b2
        if (m1, l1, r1) == (m2, r2, l2): continue  # same in reverse
        if (l1, r1) in ((l2, r2), (r2, l2)):
            set_is(m1, m2)
        elif (l1, m1) == (l2, m2):
            set_is(r1, r2)
        elif (r1, m1) == (r2, m2):
            set_is(l1, l2)
        elif (l1, m1) == (r2, m2):
            set_is(r1, l2)
        elif (r1, m1) == (l2, m2):
            set_is(l1, r2)

for a, pos in tuple(r_at.items()):
    for i in d_is.get(a, ()):
        if a == i: continue
        r_at[i] = pos

search = 'X'
while search not in r_at:
    found = set()

    for rule in r_from:
        f, t = r_at.get(rule.f), r_at.get(rule.t)
        if t and f: continue  # all known
        if f:
            r_at[rule.t] = T_At(f.x + rule.dx, f.y + rule.dy)
            found.add(rule.t)
        elif t:
            r_at[rule.f] = T_At(t.x + rule.dx, t.y + rule.dy)
            found.add(rule.f)

    for rule in r_between:
        l, m, r = r_at.get(rule.l), r_at.get(rule.m), r_at.get(rule.r)
        known = (1 if l else 0) + (1 if m else 0) + (1 if r else 0)
        if known == 3: continue  # all known
        if known < 2: continue  # too much unknown
        if l and r:
            r_at[rule.m] = T_At((l.x + r.x) // 2, (l.y + r.y) // 2)
            found.add(rule.m)
        elif l:
            m: T_At
            r_at[rule.r] = T_At(2 * m.x - l.x, 2 * m.y - l.y)
            found.add(rule.r)
        elif r:
            m: T_At
            r_at[rule.l] = T_At(2 * m.x - r.x, 2 * m.y - r.y)
            found.add(rule.l)

    if len(found) == 0:
        print('r_at len', len(r_at))
        raise BaseException('nothing new')

    for f in found:
        f_at = r_at[f]
        for d in d_is.get(f, ()):
            if f == d: continue
            r_at[d] = f_at

    print(f'found ({len(found)})', repr(found))

print(search, 'at', repr(r_at[search]))
