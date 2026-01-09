# using bactrak solving for search into levels of pyramid
from typing import List


class Solution:
    def pyramidTransition(self, bottom: str, allowed: List[str]) -> bool:
        patterns = {}
        for pattern in allowed:
            l, r, t = pattern[0], pattern[1], pattern[2]
            k = (l, r)
            if k not in patterns:
                patterns[k] = []
            patterns[k].append(t)

        def can_build(nvl: str):
            if len(nvl) == 1:
                return True
            return try_build(nvl, 0, "")

        def try_build(nvl, pos, nxt):
            if pos == len(nvl) - 1:
                return can_build(nxt)
            k = (nvl[pos], nvl[pos + 1])
            if k not in patterns:
                return False
            for t in patterns[k]:
                if try_build(nvl, pos + 1, nxt + t):
                    return True
            return False

        return can_build(bottom)
