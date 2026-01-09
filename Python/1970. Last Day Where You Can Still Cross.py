class UnionFind:
    def __init__(self, n):
        self.pai = list(range(n))
        self.rank = [0] * n

    def find(self, x):
        if self.pai[x] != x:
            self.pai[x] = self.find(self.pai[x])
        return self.pai[x]

    def union(self, x, y):
        px, py = self.find(x), self.find(y)
        if px == py:
            return
        if self.rank[px] < self.rank[py]:
            px, py = py, px
        self.pai[py] = px
        if self.rank[px] == self.rank[py]:
            self.rank[px] += 1

    def conectados(self, x, y):
        return self.find(x) == self.find(y)


class Solution:
    def latestDayToCross(self, row: int, col: int, cells: list[list[int]]) -> int:
        TOPO = row * col
        FUNDO = row * col + 1

        uf = UnionFind(row * col + 2)

        def idx(r, c):
            return r * col + c

        grid = [[1] * col for _ in range(row)]

        direcoes = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        for dia in range(len(cells) - 1, -1, -1):
            r, c = cells[dia]
            r -= 1
            c -= 1

            grid[r][c] = 0

            for dr, dc in direcoes:
                nr, nc = r + dr, c + dc
                if 0 <= nr < row and 0 <= nc < col and grid[nr][nc] == 0:
                    uf.union(idx(r, c), idx(nr, nc))

            if r == 0:
                uf.union(idx(r, c), TOPO)

            if r == row - 1:
                uf.union(idx(r, c), FUNDO)

            if uf.conectados(TOPO, FUNDO):
                return dia
        return 0
