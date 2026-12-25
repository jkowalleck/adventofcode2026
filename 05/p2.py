from itertools import product

with open('input.txt') as f:
    inp = f.readline().strip()

from re import compile as re_compile, Pattern
from abc import ABC, abstractmethod
from typing import TypeVar, Type


class BBase(ABC):
    par: Pattern

    @abstractmethod
    def __init__(self, ms: tuple[str, ...]):
        ...

    @abstractmethod
    def __call__(self, d: int) -> int:
        ...


Button = TypeVar('Button', bound=BBase)


class B_Set(BBase):
    pat = re_compile(r'^\[(\d+)\]$')

    def __init__(self, ms: tuple[str]):
        self.v = int(ms[0])

    def __call__(self, d: int) -> int:
        return d * 10 + self.v


class B_Mul(BBase):
    pat = re_compile(r'^\[\*(\d+)\]$')

    def __init__(self, ms: tuple[str]):
        self.v = int(ms[0])

    def __call__(self, d: int) -> int:
        return d * self.v


class B_Div(BBase):
    pat = re_compile(r'^\[\/(\d+)\]$')

    def __init__(self, ms: tuple[str]):
        self.v = int(ms[0])

    def __call__(self, d: int) -> int:
        return d // self.v


class B_repl(BBase):
    pat = re_compile(r'^\[(\d)\-\>(\d)\]$')

    def __init__(self, ms: tuple[str, str]):
        self.s = ms[0]
        self.r = ms[1]

    def __call__(self, d: int) -> int:
        return int(str(d).replace(self.s, self.r))


class B_Repl(BBase):
    pat = re_compile(r'^\[(\d)\-\>(\d)\]$')

    def __init__(self, ms: tuple[str, str]):
        self.s = ms[0]
        self.r = ms[1]

    def __call__(self, d: int) -> int:
        return int(str(d).replace(self.s, self.r))


class B_Oct(BBase):
    pat = re_compile(r'^\[oct\]$')

    def __init__(self, ms: tuple[str, ...]):
        pass

    def __call__(self, d: int) -> int:
        return int(oct(d)[2:])


class B_Bksp(BBase):
    pat = re_compile(r'^\[bksp\]$')

    def __init__(self, ms: tuple[str, ...]):
        pass

    def __call__(self, d: int) -> int:
        return d // 10


_ButtonClasses: tuple[Type[Button], ...] = (
    B_Set,
    B_Mul,
    B_Div,
    B_Repl,
    B_Oct,
    B_Bksp,
)


def inp2button(i: str) -> Button:
    for bc in _ButtonClasses:
        if (m := bc.pat.match(i)) is not None:
            return bc(m.groups())
    raise ValueError('unknown', i)


buttons = tuple(map(inp2button, inp.split(' ')))

seen: set[int] = {0, }

nd = [0]
while len(nd) > 0:
    d = nd.pop()
    for b in buttons:
        dd = b(d)
        if dd > 9999: continue
        if dd in seen: continue
        seen.add(dd)
        nd.append(dd)

print(sum(seen))
