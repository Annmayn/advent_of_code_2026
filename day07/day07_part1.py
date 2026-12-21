from typing import Generator


class Solver:
    def __init__(self):
        self.input_file = "input07.txt"
        self.item_pos_hint = {}
        for line in self.read_input(self.input_file):
            item = line.split(" ")[0]
            self.item_pos_hint[item] = line

    @staticmethod
    def read_input(input_file) -> Generator[str]:
        with open(input_file) as f:
            for line in f:
                yield line.strip()

    def solve(self):
        item = "SHOVEL"
        item_pos = {}
        return self.dfs(item, item_pos)

    def dfs(self, item: str, item_pos: dict[str, tuple[int, int]]):
        if item in item_pos:
            return item_pos[item]
        pos_info = self.item_pos_hint[item]
        if "at" in pos_info:
            pos = pos_info.split(" ")[-1]
            x, y = pos.split(",")
            item_pos[item] = (int(x), int(y))
            return item_pos[item]
        if "between" in pos_info:
            item1, _, item2 = pos_info.split(" ")[-3:]
            x1, y1 = self.dfs(item1, item_pos)
            x2, y2 = self.dfs(item2, item_pos)
            x, y = (x1 + x2) / 2, (y1 + y2) / 2
            item_pos[item] = (int(x), int(y))
            return item_pos[item]
        pos, _, ref_item = pos_info.split(" ")[-3:]
        dx_str, dy_str = pos.split(",")
        dx, dy = int(dx_str), int(dy_str)
        x_ref, y_ref = self.dfs(ref_item, item_pos)
        x, y = x_ref + dx, y_ref + dy
        item_pos[item] = (int(x), int(y))
        return item_pos[item]


solver = Solver()
print(solver.solve())
