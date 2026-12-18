class Solver:
    def __init__(self):
        self.input_file = "input05.txt"

    @staticmethod
    def read_input(input_file) -> list[str]:
        with open(input_file) as f:
            return f.read().strip().split(" ")

    def solve(self):
        max_op, curr_op = 3, 0
        ans = set()
        op_arr = self.read_input(self.input_file)
        self.dfs(op_arr, max_op, curr_op, '', 0, ans)
        return sum(ans)

    def dfs(self, op_arr: list[str], max_op: int, curr_op: int, op: str, running_ans, ans: set[int]):
        new_ans = self.eval(running_ans, op)
        ans.add(new_ans)
        if curr_op == max_op:
            return
        for op in op_arr:
            self.dfs(op_arr, max_op, curr_op + 1, op, new_ans, ans)

    def eval(self, n: int, op: str) -> int:
        val = op[1:-1]
        if val.isdigit():
            return n * 10 + int(val)
        if val.startswith("*"):
            return n * int(val[1:])
        if val.startswith("/"):
            return n // int(val[1:])
        if "->" in val:
            n1, n2 = val.split("->")
            return int(str(n).replace(n1, n2))
        if val == "bksp":
            return n // 10
        if val == "oct":
            return int(oct(n)[2:])
        return 0


solver = Solver()
print(solver.solve())
