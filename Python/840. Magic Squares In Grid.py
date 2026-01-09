from typing import List


class Solution:
    def numMagicSquaresInside(self, grid: List[List[int]]) -> int:
        tmp = {1, 2, 3, 4, 5, 6, 7, 8, 9}
        s = 0
        for i in range(len(grid) - 2):
            for j in range(len(grid[0]) - 2):
                a = {
                    grid[i][j],
                    grid[i][j + 1],
                    grid[i][j + 2],
                    grid[i + 1][j],
                    grid[i + 1][j + 1],
                    grid[i + 1][j + 2],
                    grid[i + 2][j],
                    grid[i + 2][j + 1],
                    grid[i + 2][j + 2],
                }
                if a == tmp:
                    if (
                        grid[i][j] + grid[i][j + 1] + grid[i][j + 2] == 15
                        and grid[i + 1][j] + grid[i + 1][j + 1] + grid[i + 1][j + 2]
                        == 15
                        and grid[i + 2][j] + grid[i + 2][j + 1] + grid[i + 2][j + 2]
                        == 15
                        and grid[i][j] + grid[i + 1][j] + grid[i + 2][j] == 15
                        and grid[i][j + 1] + grid[i + 1][j + 1] + grid[i + 2][j + 1]
                        == 15
                        and grid[i][j + 2] + grid[i + 1][j + 2] + grid[i + 2][j + 2]
                        == 15
                        and grid[i][j] + grid[i + 1][j + 1] + grid[i + 2][j + 2] == 15
                        and grid[i][j + 2] + grid[i + 1][j + 1] + grid[i + 2][j] == 15
                    ):
                        s += 1
        return s


# testes
teste = Solution()
print(teste.numMagicSquaresInside([[4, 3, 8, 4], [9, 5, 1, 9], [2, 7, 6, 2]]))  # 1
