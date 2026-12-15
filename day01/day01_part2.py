# https://adventofcode.com/2026/day/1

import heapq
from collections import defaultdict


class Solver:
    def __init__(self):
        self.input_file = "input01.txt"

    @staticmethod
    def read_input(input_file):
        count = defaultdict(int)
        with open(input_file) as f:
            for line in f:
                count[line] += 1
        return count

    def solve(self):
        arr = []
        count = self.read_input(self.input_file)
        for k, v in count.items():
            heapq.heappush(arr, (v, k))

        n = 3
        total = 1
        '''
        heapq.heapify(arr) will make it O(N) + O(N) instead of O(NlogN)
        '''
        for i in range(n):
            _, val = heapq.heappop(arr)
            total *= int(val)
        return total


solver = Solver()
print(solver.solve())


# Time complexity:
# N = number of items
# K = number of unique items
#  1. O(N) to build count
#  2. O(K.log(K)) to insert to heap = O(N.logN) since K <= N
#  3. O(3log(K)) to pop 3 values from the heap
# Overall: O(N.log(N))

# Space complexity:
# O(K) for count
# O(K) for arr
# Overall: O(N)
