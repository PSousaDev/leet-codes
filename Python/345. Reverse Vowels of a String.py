# two pointers solution
class Solution:
    def reverseVowels(self, s: str) -> str:
        vowels = set("aeiouAEIOU")
        l, r = 0, len(s) - 1
        solving = list(s)
        while l < r:
            if s[l] not in vowels:
                l += 1
            elif s[r] not in vowels:
                r -= 1
            else:
                solving[l], solving[r] = solving[r], solving[l]
                l += 1
                r -= 1
        return "".join(solving)
