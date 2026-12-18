from collections import deque


class Solver:
    def __init__(self):
        self.input_file = "input05.txt"

    @staticmethod
    def read_input(input_file) -> list[str]:
        with open(input_file) as f:
            return f.read().strip().split(" ")

    def solve(self):
        ans = set()
        op_arr = self.read_input(self.input_file)
        que = deque([0])
        while que:
            running_ans = que.popleft()
            for op in op_arr:
                tmp_ans = self.eval(running_ans, op)
                if tmp_ans not in ans and tmp_ans <= 9999:
                    ans.add(tmp_ans)
                    que.append(tmp_ans)
        return sum(ans)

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
