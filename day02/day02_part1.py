from collections import defaultdict

field = ['r', 'o', 'y', 'g', 'b', 'v']
dist_map = defaultdict(lambda: defaultdict(int))
n = len(field)
for i in range(n):
    for j in range(i+1, n):
        dist_map[field[i]][field[j]] = j-i
    for j in range(i+1):
        dist_map[field[i]][field[j]] = (n-i) + j

with open('./input02.txt') as f:
    words = f.readline()

total = 0
pos = 'r'
for ch in words:
    total += dist_map[pos][ch]
    pos = ch
print(f"{total=}")