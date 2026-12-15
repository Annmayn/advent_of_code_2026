class Solver:
    def __init__(self):
        self.input_file = "input03.txt"
        self.grid = self.build_grid(self.input_file)

    @staticmethod
    def read_input(input_file):
        with open(input_file) as f:
            for line in f:
                yield line

    def build_grid(self, input_file):
        grid = []
        for line in self.read_input(input_file):
            grid.append(list(line))
        return grid

    def solve(self):
        """
        # . . # #
        # # . . .
        # . # # #

        0 3 4
        0 1
        0 2 3 4
        O(m.n^2)
        """
        rows, cols = len(self.grid), len(self.grid[0])
        count = 0
        for r in range(rows):
            for c in range(cols):
                if self.grid[r][c] != '#':
                    continue
                max_offset = min(rows-r-1, cols-c-1)
                for c_n in range(c+1, c+1+max_offset):
                    if self.grid[r][c_n] != '#':
                        continue
                    offset = c_n - c
                    r_n = r + offset
                    if self.grid[r_n][c] == '#' and self.grid[r_n][c_n] == '#':
                        count += 1
        return count

solver = Solver()
print(solver.solve())