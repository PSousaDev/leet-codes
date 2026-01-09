from typing import List


class Solution:
    def kidsWithCandies(self, candies: List[int], extraCandies: int) -> List[bool]:
        s = []
        p = 0
        for i in candies:
            p = i + extraCandies
            if p >= max(candies):
                s.append(True)
            else:
                s.append(False)
        return s


a = Solution()
print(a.kidsWithCandies([2, 3, 5, 1, 3], 3))
