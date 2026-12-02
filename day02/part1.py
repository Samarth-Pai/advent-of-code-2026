with open('input.txt') as f:
    line = f.read()
    
waypoint = "roygbv"
ans = 0
ind = 0
for c in line:
    nextInd = waypoint.index(c)
    if nextInd == ind:
        ans += 6
    else:
        ans += (nextInd - ind) % 6
    ind = nextInd
print(ans)