from typing import List


class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        s = [1] * n
        pf = 1
        for i in range(n):
            s[i] = pf
            pf *= nums[i]
        sf = 1
        for i in range(n - 1, -1, -1):
            s[i] *= sf
            sf *= nums[i]
        return s


a = Solution()
a.productExceptSelf([10, 20, 3, 4])
