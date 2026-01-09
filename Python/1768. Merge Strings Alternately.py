class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        s = ""
        s1, s2 = len(word1), len(word2)
        for j in range(s1) if s1 > s2 else range(s2):
            if j < s1:
                s += word1[j]
            if j < s2:
                s += word2[j]
        return s


a = Solution()
print(a.mergeAlternately("abc", "abcd"))
