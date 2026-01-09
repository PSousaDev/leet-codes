from typing import Optional


class Solution:
    def maxLevelSum(self, root: Optional[TreeNode]) -> int:
        max_soma = float("-inf")
        nivel_resposta = 1
        nivel_atual = 1

        fila = deque([root])

        while fila:
            soma_nivel = 0

            for _ in range(len(fila)):
                node = fila.popleft()
                soma_nivel += node.val

                if node.left:
                    fila.append(node.left)
                if node.right:
                    fila.append(node.right)

            if soma_nivel > max_soma:
                max_soma = soma_nivel
                nivel_resposta = nivel_atual

            nivel_atual += 1

        return nivel_resposta
