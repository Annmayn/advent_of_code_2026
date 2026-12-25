from typing import Generator


class Solver:
    def __init__(self):
        self.input_file = "input10.txt"
        self.mat_arr = []
        mat = []
        for line in self.read_input(self.input_file):
            if not line:
                self.mat_arr.append(mat)
                mat = []
                continue
            row = list(line)
            mat.append(row)
        self.mat_arr.append(mat)

    @staticmethod
    def read_input(input_file) -> Generator[str]:
        with open(input_file) as f:
            for line in f:
                yield line.strip()

    def solve(self):
        total = 1
        for mat in self.mat_arr:
            total *= self.calculate_min_time(mat)
        return total

    def calculate_min_time(self, mat: list[list[int]]) -> int:
        total_time = 0
        for r in range(len(mat)):
            for c in range(len(mat[0])):
                if mat[r][c] == "@":
                    total_time += self.bfs(mat, r, c)
        return total_time

    def bfs(self, mat: list[list[int]], r: int, c: int) -> int:
        cost = 0
        que = [(r, c)]
        visited = {(r, c)}
        while que:
            new_que = []
            for r, c in que:
                if mat[r][c] == "S":
                    return cost

                for rn, cn in [[r + 1, c], [r - 1, c], [r, c + 1], [r, c - 1]]:
                    if rn < 0 or cn < 0 or rn >= len(mat) or cn >= len(mat[0]):
                        continue
                    if mat[rn][cn] == "#" or (rn, cn) in visited:
                        continue
                    visited.add((rn, cn))
                    new_que.append((rn, cn))

            que = new_que
            cost += 1
        return cost


solver = Solver()
print(solver.solve())
