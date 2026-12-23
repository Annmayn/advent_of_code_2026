from typing import Generator


class Solver:
    def __init__(self):
        self.input_file = "input08.txt"
        self.item_pos_hint = {}
        for i, line in enumerate(self.read_input(self.input_file)):
            item = line.split(" ")[-1]
            match i:
                case 0:
                    self.seed = item
                case 1:
                    self.start = int(item)
                case 2:
                    self.len = int(item)

    @staticmethod
    def read_input(input_file) -> Generator[str]:
        with open(input_file) as f:
            for line in f:
                yield line.strip()

    def solve(self):
        i = 0
        while len(self.seed) < self.start + self.len:
            size = i+1
            self.seed += self.seed[i:i+size][::-1]
            i += 1
        return self.seed[self.start-1: self.start-1+self.len]


solver = Solver()
print(solver.solve())
