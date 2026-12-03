with open("input.txt") as f:
    grid = f.read().splitlines()
    
m = len(grid)
n = len(grid[0])
res = 0
for k in range(1, min(m, n)):
    for i in range(m - k):
        for j in range(n - k):
            if grid[i][j] + grid[i + k ][j] + grid[i][j + k] + grid[i + k][j + k] == "####":
                res +=1
print(res)