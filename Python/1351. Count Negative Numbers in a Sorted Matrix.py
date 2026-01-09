from typing import List


class Solution:
    def countNegatives(self, grid: List[List[int]]) -> int:
        nn = 0
        for i in grid:
            for j in i:
                nn += 1 if j < 0 else 0
        return nn
