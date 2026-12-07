from collections import defaultdict
from typing import Any


def run():
    words = read_input()
    field = ['r', 'o', 'y', 'g', 'b', 'v']
    dist_map = get_dist_map(field)

    count = defaultdict(int)
    for ch in words:
        count[ch] += 1

    ind = 0
    total = 0
    i = 0
    for i in range(len(words)):
        next_ind = get_max_pos(count, field, ind)
        src, dst = field[ind], field[next_ind]

        total += dist_map[src][dst]
        count[dst] -= 1
        ind = next_ind
    print(f"{total=}")


def get_dist_map(field: list[str]) -> defaultdict[Any, defaultdict[Any, int]]:
    dist_map = defaultdict(lambda: defaultdict(int))
    n = len(field)
    for i in range(n):
        for j in range(i + 1, n):
            src, dst = field[i], field[j]
            dist_map[src][dst] = j - i
        for j in range(i + 1):
            src, dst = field[i], field[j]
            dist_map[src][dst] = (n - i) + j
    return dist_map


def read_input():
    with open('./input02.txt') as f:
        words = f.readline()
    return words


def get_max_pos(count, field, ind):
    for i in reversed(range(ind + 1)):
        if count[field[i]] > 0:
            return i
    for i in reversed(range(ind + 1, len(field))):
        if count[field[i]] > 0:
            return i
    return -1


if __name__ == '__main__':
    run()
