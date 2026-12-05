with open("input.txt") as f:
    line = f.read()
from math import log10
import sys
sys.setrecursionlimit(10000000)
lineSplit = line.split()
def f(st, res):
    oldRes = res
    for l in lineSplit:
        l = l[1:-1]
        res = oldRes
        if l[0] == '/':
            d = int(l[1])
            res = res // d
        elif l[0] == '*':
            d = int(l[1])
            res *= d
        elif l == 'oct':
            res = int(oct(res)[2:])
        elif l == 'bksp':
            res //= 10
        elif len(l) > 2:
            a, b = l.split("->")
            res = int(str(res).replace(a, b))
        else:
            d = int(l[0])
            res = res * 10 + d
        if res not in st and res > 0 and log10(res) < 4:
            st.add(res)
            f(st, res)

st = set()
f(st, 0)
res = sum(st)
print(res)