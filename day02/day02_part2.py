# https://adventofcode.com/2026/day/2

from collections import defaultdict
from typing import Any


class Solver:
    def __init__(self):
        self.input_file = "input02.txt"

    @staticmethod
    def read_input(input_file):
        with open(input_file) as f:
            return f.readline().strip()

    def get_dist_map(self, field: list[str]) -> defaultdict[Any, defaultdict[Any, int]]:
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

    def get_max_pos(self, count: dict[str, int], field: list[str], ind: int) -> int:
        for i in reversed(range(ind + 1)):
            if count[field[i]] > 0:
                return i
        for i in reversed(range(ind + 1, len(field))):
            if count[field[i]] > 0:
                return i
        return -1

    def solve(self):
        words = self.read_input(self.input_file)
        field = ['r', 'o', 'y', 'g', 'b', 'v']
        dist_map = self.get_dist_map(field)

        count = defaultdict(int)
        for ch in words:
            count[ch] += 1

        ind = 0
        total = 0
        i = 0
        for i in range(len(words)):
            next_ind = self.get_max_pos(count, field, ind)
            src, dst = field[ind], field[next_ind]

            total += dist_map[src][dst]
            count[dst] -= 1
            ind = next_ind
        return total


solver = Solver()
print(solver.solve())
