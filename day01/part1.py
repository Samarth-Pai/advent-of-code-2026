from collections import Counter
from math import prod
with open('input.txt') as f:
    lines = f.read().splitlines()
    
ans = 1

nums = list(map(int, lines))
cnt = Counter(nums)
sortedNums = sorted(set(nums), key = cnt.get)
ans = prod(sortedNums[-3:])
print(ans)