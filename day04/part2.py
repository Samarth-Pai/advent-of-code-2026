with open("input.txt") as f:
    line = f.read().replace("\n","")

ans = 0
def canFit(line, n):
    mappa = ['?' for i in range(n)]
    for en, c in enumerate(line):
        if c == '?':
            continue
        if mappa[en % n] == '?':
            mappa[en % n] = c
        elif mappa[en % n] != c:
            return False
    return True
    
for size in range(1, len(line)):
    if canFit(line, size):
        ans = size
        break
    
print(ans)