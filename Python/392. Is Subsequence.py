class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        l, r = 0, 0
        sub = ""
        while r < len(t):
            if l < len(s) and s[l] == t[r]:
                sub += t[r]
                l += 1
            r += 1
        return sub == s
