# https://adventofcode.com/2026/day/2

from collections import defaultdict


class Solver:
    def __init__(self):
        self.input_file = "input02.txt"

    @staticmethod
    def read_input(input_file):
        with open(input_file) as f:
            return f.readline().strip()

    def solve(self):
        words = self.read_input(self.input_file)
        field = ['r', 'o', 'y', 'g', 'b', 'v']
        dist_map = defaultdict(lambda: defaultdict(int))
        n = len(field)
        for i in range(n):
            for j in range(i + 1, n):
                dist_map[field[i]][field[j]] = j - i
            for j in range(i + 1):
                dist_map[field[i]][field[j]] = (n - i) + j

        with open('./input02.txt') as f:
            words = f.readline()

        total = 0
        pos = 'r'
        for ch in words:
            total += dist_map[pos][ch]
            pos = ch
        return total


solver = Solver()
print(solver.solve())
