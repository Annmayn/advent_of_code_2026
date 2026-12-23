from collections import deque
from typing import Generator


class Solver:
    def __init__(self):
        self.input_file = "input09.txt"
        # self.input_file = "input_test.txt"
        self.all_candidates = ["|", "-", "F", "J", "7", "L"]
        self.mat = []
        for i, line in enumerate(self.read_input(self.input_file)):
            row = list(line)
            self.mat.append(row)
        self.rows, self.cols = len(self.mat), len(self.mat[0])
        self.unsolved_points = self.get_unsolved_points()

    def seed_fixed_val(self):
        self.mat[0][0] = "F"
        self.mat[0][self.cols - 1] = "7"
        self.mat[self.rows - 1][0] = "L"
        self.mat[self.rows - 1][self.cols - 1] = "J"

    def get_unsolved_points(self):
        unsolved_points = deque()
        for r in range(self.rows):
            for c in range(self.cols):
                if self.mat[r][c] == '.':
                    unsolved_points.append((r, c))
        return unsolved_points

    @staticmethod
    def read_input(input_file) -> Generator[str]:
        with open(input_file) as f:
            for line in f:
                yield line.strip()

    def solve(self):
        self.dfs()
        return self.cost_to_print()

    def dfs(self):
        while self.unsolved_points:
            (r, c), candidates = self.get_candidates()
            if len(candidates) != 1:
                continue
            for rn, cn in [[r + 1, c], [r - 1, c], [r, c + 1], [r, c - 1]]:
                if rn < 0 or cn < 0 or rn >= self.rows or cn >= self.cols:
                    continue
                if self.mat[rn][cn] == '.':
                    self.unsolved_points.append((rn, cn))
            val = candidates[0]
            self.mat[r][c] = val

    def get_candidates(self):
        while self.unsolved_points:
            r, c = self.unsolved_points.popleft()
            if self.mat[r][c] != ".":
                continue
            candidates = self._get_all_candidates(r, c)
            if len(candidates) == 1:
                return (r, c), candidates
        return (None, None), []

    def _get_all_candidates(self, r, c):
        obstacles = []
        for rn, cn, pos in [[r - 1, c, "top"], [r, c + 1, "right"], [r + 1, c, "bottom"], [r, c - 1, "left"]]:
            if rn < 0 or cn < 0 or rn >= self.rows or cn >= self.cols:
                obstacles.append(pos)
            elif self.mat[rn][cn] == '#':
                obstacles.append(pos)
        candidates = []
        if len(obstacles) == 2:
            return [self._eval_from_obstacles(obstacles)]

        for candidate in self.all_candidates:
            if self.is_possible(r, c, candidate):
                candidates.append(candidate)
                if len(candidates) > 1:
                    return []
        return candidates

    @staticmethod
    def _eval_from_obstacles(obstacles):
        pos = ",".join(obstacles)
        obstacle_pos_to_trace = {"top,right": "7", "top,bottom": "-", "top,left": "F", "right,bottom": "J",
                                 "right,left": "|", "bottom,left": "L"}
        return obstacle_pos_to_trace[pos]

    @staticmethod
    def _eval_from_traces(traces):
        pos = ",".join(traces)
        trace_pos_to_trace = {"top,right": "L", "top,bottom": "|", "top,left": "J", "right,bottom": "F",
                              "right,left": "-", "bottom,left": "7"}
        return trace_pos_to_trace[pos]

    def is_possible(self, r, c, candidate):
        trace_pos = {
            "-": [(0, -1), (0, 1)],
            "|": [(-1, 0), (1, 0)],
            "L": [(-1, 0), (0, 1)],
            "J": [(-1, 0), (0, -1)],
            "F": [(1, 0), (0, 1)],
            "7": [(1, 0), (0, -1)],
        }
        seen = set()
        for dr, dc in trace_pos[candidate]:
            rn, cn = r + dr, c + dc
            seen.add((rn, cn))
            if (
                    rn < 0 or cn < 0 or rn >= self.rows or cn >= self.cols or
                    self.mat[rn][cn] == '#' or
                    not self._is_connected(trace_pos, r, c, rn, cn)
            ):
                return False

        for rn, cn in [[r + 1, c], [r - 1, c], [r, c + 1], [r, c - 1]]:
            if (
                    rn < 0 or cn < 0 or rn >= self.rows or cn >= self.cols or
                    (rn, cn) in seen or
                    self.mat[rn][cn] == '#' or
                    self.mat[rn][cn] == '.'
            ):
                continue
            if self._is_connected(trace_pos, r, c, rn, cn):
                return False
        return True

    def _is_connected(self, trace_pos, r, c, rn, cn):
        if self.mat[rn][cn] == '.':
            return True
        neigh_pos = trace_pos[self.mat[rn][cn]]
        for dr, dc in neigh_pos:
            r_ref, c_ref = rn + dr, cn + dc
            if r_ref == r and c_ref == c:
                return True
        return False

    def cost_to_print(self):
        trace_to_cost = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
        total = 0
        for r in range(self.rows):
            for c in range(self.cols):
                if self.mat[r][c] not in trace_to_cost:
                    continue
                mult = 1 + r + (c * 1000)
                total += mult * trace_to_cost[self.mat[r][c]]
        return total


solver = Solver()
print(solver.solve())
