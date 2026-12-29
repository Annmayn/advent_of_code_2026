from typing import Generator


class Solver:
    def __init__(self):
        self.input_file = "input11.txt"
        # self.input_file = "input_test.txt"
        self.ops = []
        for line in self.read_input(self.input_file):
            op_str = line.split('=')[1].strip()
            arr = op_str.split('if')
            if len(arr) == 1:
                self.ops.append((arr[0].strip(), None))
            else:
                op, cond = arr
                self.ops.append((op.strip(), cond.strip()))

    @staticmethod
    def read_input(input_file) -> Generator[str]:
        with open(input_file) as f:
            for line in f:
                yield line.strip()

    def solve(self):
        acc = 2026
        acc = 412
        for op_str, cond in self.ops:
            a,op,b = op_str.split(' ')
            if cond:
                _, comp, val = cond.split(' ')
                if comp == '<' and acc >= int(val):
                    continue
                elif comp == '>' and acc <= int(val):
                    continue
            acc = self.eval(self.get(a, acc), self.get(b, acc), op)
        return acc

    def get(self, a, acc):
        if a == 'acc':
            return acc
        return int(a)

    def eval(self, a, b, op):
        if op == '+':
            return a + b
        if op == '-':
            return a-b
        return 0


solver = Solver()
print(solver.solve())
