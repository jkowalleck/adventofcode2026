from itertools import product

with open('input.txt') as f:
    inp = (l.strip() for l in f.readlines())

from re import compile as re_compile
from math import ceil
from collections import Counter

q_re = re_compile(r'\?')

def make_code(s: str, l: int) -> str:
    return (s * ceil(l / len(s)))[:l]

def replace_q(ss:str, rs: tuple) -> str:
    ri = iter(rs)
    return q_re.sub(lambda _: next(ri), ss)

res = 0
for line in inp:
    print(line)
    llen = len(line)
    pat = re_compile(f'^{line.replace("?", ".")}$')
    used = tuple(set(line) - {'?', }) or ('r',)
    for l in range(1, llen+1):
        ss = line[:l]
        print(ss)
        if pat.match(make_code(ss, llen)):
            res += l
            break
        f = False
        for rs in product(used, repeat=(Counter(ss))['?']):
            if pat.match(make_code(replace_q(ss, rs), llen)):
                res += l
                f = True
                break
        if f: break
    else:
        raise ValueError('noting found', line)


print(res)