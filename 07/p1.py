with open('example.txt') as i:
    inp = tuple(l.strip() for l in i.readlines())

from re import compile as re_compile

"""
idea: dont solve the needed dependencies ourself, let prolog do the work.
"""

rule_is_at = re_compile(r'^([A-Z]+) is at ([+-]?\d+),([+-]?\d+)$')
rule_is_from = re_compile(r'^([A-Z]+) is ([+-]?\d+),([+-]?\d+) from ([A-Z]+)$')
rule_is_between = re_compile(r'^([A-Z]+) is between ([A-Z]+) and ([A-Z]+)$')

is_ats = []
is_froms = []
is_betweens = []

for i in inp:
    if (m := rule_is_at.match(i)) is not None:
        is_ats.append(f'is_at({m[1].lower()}, {m[2]}, {m[3]}).')
        continue
    if (m := rule_is_from.match(i)) is not None:
        is_froms.append(f'is_from({m[1].lower()}, {m[2]}, {m[3]}, {m[4].lower()}).')
        continue
    if (m := rule_is_between.match(i)) is not None:
        is_betweens.append(f'is_between({m[1].lower()}, {m[2].lower()}, {m[3].lower()}).')
        continue
    raise ValueError(f'invalid rule: {i}')

with open('p1.pl', 'w') as o:
    print(
        *is_froms,
        *is_betweens,
        *is_ats,
        '''is_at(T, X, Y) :-
            is_from(T, DX, DY, F),
            is_at(F, FX, FY),
            X is FX + DX,
            Y is FY + DY.''',
        '''is_at(N, X, Y) :-
            is_between(N, L, R),
            is_at(L, LX, LY),
            is_at(R, RX, RY),
            X is (LX + RX) / 2,
            Y is (LY + RY) / 2.''',
        sep='\n', file=o)

print('?- is_at(shovel, SX, SY).')
