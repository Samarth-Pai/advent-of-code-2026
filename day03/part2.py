import numpy as np
with open("input.txt") as f:
    grid = f.read().splitlines()

grid = np.array([list(s) for s in grid])
n = len(grid)
res = 0
for a in range(1, n):
    for b in range(a):
        for i in range(n):
            for j in range(n):
                x1 = i + b
                y1 = j + a - b
                
                x2 = i + a 
                y2 = j + a - 2 * b
                
                x3 = i + a - b
                y3 = j - b
                if x1 < 0 or x2 < 0 or x3 < 0 or y1 < 0 or y2 < 0 or y3 < 0 or x1 >= n or x2 >= n or x3 >= n or y1 >= n or y2 >= n or y3 >= n:
                    continue
                if grid[i][j] + grid[x1][y1] + grid[x2][y2] + grid[x3][y3] == "####":
                    res +=1
        b -= 1
        
print(res)