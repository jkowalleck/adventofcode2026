with open('input.txt') as f:
    inp = tuple(l.strip() for l in f.readlines())

from collections import namedtuple
from itertools import chain, combinations
from re import compile as re_compile
from typing import Iterable

rule_is_at = re_compile(r'^([A-Z]+) is at ([+-]?\d+),([+-]?\d+)$')
rule_is_from = re_compile(r'^([A-Z]+) is ([+-]?\d+),([+-]?\d+) from ([A-Z]+)$')
rule_is_between = re_compile(r'^([A-Z]+) is between ([A-Z]+) and ([A-Z]+)$')

T_At = namedtuple('T_At', ['x', 'y'])
T_From = namedtuple('T_From', ['f', 'dx', 'dy', 't'])
T_Between = namedtuple('T_Between', ['m', 'l', 'r'])

# rules
r_at = dict[str, T_At]()
r_from = set[T_From]()
r_between = set[T_Between]()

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

Point = namedtuple('Point', ['x', 'y'])


class PointCollection:

    def __init__(self, labels: Iterable[str]):
        self._l2p = dict[str, Point | None]((l, None) for l in labels)
        self._l2s = dict[str, set[str]]((l, {l, }) for l in self._l2p.keys())

    def __repr__(self) -> str:
        return f'<PointCollection l2p:{repr(self._l2p)} l2s:{repr(self._l2s)} >'

    def get_same(self, label: str) -> set[str]:
        return self._l2s[label]

    def is_same(self, a: str, b: str) -> bool:
        return self._l2s[a] is self._l2s[b]

    def set_same(self, a: str, b: str) -> bool:
        is_a, is_b = self._l2s[a], self._l2s[b]
        if is_a is is_b: return False
        same = is_a | is_b
        point = next((p for s in same if (p := self._l2p[s]) is not None), None)
        for s in same:
            self._l2s[s] = same
            self._l2p[s] = point
        return True

    def set_point(self, label: str, point: Point) -> bool:
        if (o := self._l2p[label]) is not None:
            if o != point:
                raise BaseException(f'{label} had a different value already')
            return False
        same = self._l2s[label] | set(l for l, p in self._l2p.items() if p == point)
        for s in same:
            if (o := self._l2p[s]) is not None and o != point:
                raise BaseException(f'{s} had a different value already')
            self._l2p[s] = point
            self._l2s[s] = same
        return True

    def __getitem__(self, label: str) -> Point | None:
        return self._l2p[label]

    def __setitem__(self, label: str, point: Point):
        self.set_point(label, point)


points = PointCollection(chain(
    r_at.keys(),
    chain.from_iterable((a, b) for a, _, _, b in r_from),
    chain.from_iterable(r_between),
))

for l, (x, y) in r_at.items():
    points.set_point(l, Point(x, y))
for a, x, y, b in r_from:
    if x == y == 0:
        points.set_same(a, b)

search = 'X'
while points[search] is None:
    print('> next round')
    changed = 0

    done = []
    for rule in r_from:
        f, t = points[rule.f], points[rule.t]
        if t and f:
            done.append(rule)
            continue
        if f:
            changed += points.set_point(rule.t, Point(f.x + rule.dx, f.y + rule.dy))
            done.append(rule)
        elif t:
            changed += points.set_point(rule.f, Point(t.x - rule.dx, t.y - rule.dy))
            done.append(rule)
    for d in done: r_from.remove(d)

    done = []
    for rule1, rule2 in combinations(r_between, 2):
        sl, sm, sr = points.is_same(rule1.l, rule2.l), \
            points.is_same(rule1.m, rule2.m), \
            points.is_same(rule1.r, rule2.r)
        if sl and sm and sr:
            done.append(rule2)
            continue
        if sm:
            if sl:
                changed += points.set_same(rule1.r, rule2.r)
                done.append(rule2)
            elif sr:
                changed += points.set_same(rule1.l, rule2.l)
                done.append(rule2)
            elif points.is_same(rule1.r, rule2.l):
                changed += points.set_same(rule1.l, rule2.r)
                done.append(rule2)
            elif points.is_same(rule1.l, rule2.r):
                changed += points.set_same(rule1.r, rule2.l)
                done.append(rule2)
        elif (sl and sr) or (points.is_same(rule1.l, rule2.r) and points.is_same(rule1.r, rule2.l)):
            changed += points.set_same(rule1.m, rule2.m)
            done.append(rule2)
    # for d in done: r_between.remove(d)

    done = []
    for rule in r_between:
        if points.is_same(rule.l, rule.m) or points.is_same(rule.r, rule.m):
            changed += points.set_same(rule.l, rule.r)
            done.append(rule)
            continue
        elif points.is_same(rule.l, rule.r):
            changed += points.set_same(rule.l, rule.m)
            done.append(rule)
            continue
        l, m, r = points[rule.l], points[rule.m], points[rule.r]
        known = (1 if l else 0) + (1 if m else 0) + (1 if r else 0)
        if known == 3:
            done.append(rule)
            continue
        if known < 2: continue  # too much unknown
        if l and r:
            changed += points.set_point(rule.m, Point((l.x + r.x) // 2, (l.y + r.y) // 2))
            done.append(rule)
        elif l:
            m: Point
            changed += points.set_point(rule.r, Point(2 * m.x - l.x, 2 * m.y - l.y))
            done.append(rule)
        elif r:
            m: Point
            changed += points.set_point(rule.l, Point(2 * m.x - r.x, 2 * m.y - r.y))
            done.append(rule)
    # for d in done: r_between.remove(d)

    if not changed:
        print('-' * 20)

        lines = [{id(points.get_same(b1)), id(points.get_same(b2)), id(points.get_same(b3))}
                 for b1, b2, b3 in r_between]
        print('lines', len(lines))
        while True:
            merged = []
            for l in lines:
                for m in merged:
                    if len(m & l) < 2: continue
                    m.update(l)
                    break
                else:
                    merged.append(l)
            if len(merged) == len(lines):
                break
            lines = merged
        print('lines', len(lines))
        for l in lines:
            if len(l) <= 3: continue
            print('line', len(l), repr(l))

        print('-' * 20)
        print('known labels', len(points._l2p))
        print('found', len({l: p for l, p in points._l2p.items() if p}))
        print('same clusters', len({id(s) for s in points._l2s.values() if len(s) > 1}))
        raise BaseException('nothing new')

    print('changed', changed)

print(search, 'at', repr(r_at[search]))
