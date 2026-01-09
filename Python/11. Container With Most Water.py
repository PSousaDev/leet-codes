from typing import List


class Solution:
    # 11. Container With Most Water
    #   def maxArea(self, height: List[int]) -> int:
    # Two pointers approach
    # l points to the start of the list
    # r points to the end of the list
    # We calculate the area between the two pointers
    # We move the pointer pointing to the shorter line towards the other pointer
    # We repeat this process until the two pointers meet
    # The maximum area found during this process is the answer
    # Time complexity: O(n)
    def maxArea(self, height: List[int]) -> int:
        l, r = 0, len(height) - 1
        mx_a = 0
        while l < r:
            h = min(height[l], height[r])
            w = r - l
            a = h * w
            mx_a = max(mx_a, a)
            if height[l] < height[r]:
                l += 1
            else:
                r -= 1
        return mx_a
