class Day3Solver:
    def __init__(self):
        self.input_file = "input03.txt"
        self.grid = self.build_grid(self.input_file)

    @staticmethod
    def read_input(input_file):
        with open(input_file) as f:
            for line in f:
                yield line.strip()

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
                max_square_len = min(rows-r, cols-c)
                for size_offset in range(1, max_square_len):
                    r1, c1 = r, c
                    r2, c2 = r, c+size_offset
                    r3, c3 = r+size_offset, c+size_offset
                    r4, c4 = r+size_offset, c
                    count += self.count_square(r1, c1, r2, c2, r3, c3, r4, c4, size_offset)
        return count

    def count_square(self, r1, c1, r2, c2, r3, c3, r4, c4, size):
        count = 0
        for _ in range(size):
            r1, c1 = r1, c1+1
            r2, c2 = r2+1, c2
            r3, c3 = r3, c3-1
            r4, c4 = r4-1, c4
            if self.grid[r1][c1] == self.grid[r2][c2] == self.grid[r3][c3] == self.grid[r4][c4] == '#':
                count += 1
        return count


solver = Day3Solver()
print(solver.solve())