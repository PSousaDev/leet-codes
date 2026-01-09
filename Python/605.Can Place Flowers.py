# regra de adjacencia [1,0,0,1] n=1 == false , [1,0,0,0,1] n=1 ==true


from typing import List


class Solution:
    def canPlaceFlowers(self, flowerbed: List[int], n: int) -> bool:
        left, right = 0, 1
        for i in range(len(flowerbed)):
            if flowerbed[i] == 0:
                if i == 0:
                    left = 0
                else:
                    left = flowerbed[i - 1]
                if i == len(flowerbed) - 1:
                    right = 0
                else:
                    right = flowerbed[i + 1]
                if left == 0 and right == 0:
                    flowerbed[i] = 1
                    n -= 1
        return n <= 0
