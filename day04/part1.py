with open("input.txt") as f:
    lines = f.read().splitlines()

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
    
    
for line in lines:
    for size in range(1, 100):
        if canFit(line, size):
            ans += size
            break
    
print(ans)