from typing import List


class Solution:
    def sumFourDivisors(self, nums: List[int]) -> int:
        def divisors(n: int) -> int:
            divs = []
            for i in range(1, int(n**0.5) + 1):
                if n % i == 0:
                    divs.append(i)
                    if i != n // i:
                        divs.append(n // i)
                if len(divs) > 4:
                    return 0
            if len(divs) == 4:
                return sum(divs)
            return 0

        total = 0
        for num in nums:
            total += divisors(num)
        return total
