class Solver:
    def __init__(self):
        self.input_file = "input04.txt"

    @staticmethod
    def read_input(input_file):
        with open(input_file) as f:
            for line in f:
                yield line.strip()

    def solve(self):
        count = 0
        for line in self.read_input(self.input_file):
            count += self.get_min_sub(line)
        return count

    def get_min_sub(self, line: str) -> int:
        for size in range(1, len(line)):
            is_valid = True
            substr = "?" * size
            for candidate in self.get_candidates(line, size):
                new_substr = self.get_substr(substr, candidate)
                if new_substr is None:
                    is_valid = False
                    continue
                substr = new_substr
            if is_valid:
                return len(substr)
        return len(line)

    def get_substr(self, w1: str, w2: str) -> str | None:
        max_len = max(len(w1), len(w2))
        min_len = min(len(w1), len(w2))
        new_substr = ["?"] * max_len
        for i in range(min_len):
            if w1[i] == w2[i]:
                new_substr[i] = w1[i]
            elif w2[i] == "?":
                new_substr[i] = w1[i]
            elif w1[i] == "?":
                new_substr[i] = w2[i]
            else:
                return None
        return ''.join(new_substr)

    def get_candidates(self, line: str, size: int) -> list[str]:
        candidates = []
        for i in range(0, len(line), size):
            candidates.append(line[i:i + size])
        return candidates


solver = Solver()
print(solver.solve())
