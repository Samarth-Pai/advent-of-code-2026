with open("input.txt") as f:
    line = f.read()

lineSplit = line.split()
def f(ind, times, st, res):
    if times == 3 or ind == len(lineSplit):
        return
    f(ind + 1, times, st, res)
    l = lineSplit[ind][1:-1]
    if l[0] == '/':
        d = int(l[1])
        res =res // d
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
    st.add(res)
    f(0, times + 1, st, res)
st = set()
f(0, 0, st, 0)
res = sum(st)
print(res)