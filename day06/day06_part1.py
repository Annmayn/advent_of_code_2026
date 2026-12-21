from collections import defaultdict
from typing import Generator


class Solver:
    def __init__(self):
        self.input_file = "input06.txt"
        self.parsed_input = []
        for line in self.read_input(self.input_file):
            src, dst = line.split("-")
            self.parsed_input.append((src, dst.split(',')))

    @staticmethod
    def read_input(input_file) -> Generator[str]:
        with open(input_file) as f:
            for line in f:
                yield line.strip()

    def solve(self):
        adj = defaultdict(list)

        for src, dst_arr in self.parsed_input:
            for dst in dst_arr:
                adj[src].append(dst)
                adj[dst].append(src)

        que = []
        visited = set()
        for src, dsts in adj.items():
            if len(dsts) == 2:
                que.append(src)
                visited.add(src)


        while len(que) > 1:
            new_que = []
            for node in que:
                for next_node in adj[node]:
                    if next_node in visited:
                        continue
                    visited.add(next_node)
                    new_que.append(next_node)
            que = new_que
        return que[0]


solver = Solver()
print(solver.solve())
