# tenho que dividir um str pela outra achando maior divisor comum entre elas
# calculo de MDC
# primeiro passo vejo se nao tem nehuma igualdade entre as strs
# secundo realizo a logica de mdc


class Solution:
    def gcdOfStrings(self, str1: str, str2: str) -> str:
        if str1 + str2 != str2 + str1:
            return ""
        a, b = len(str1), len(str2)
        # mdc
        while b:
            a, b = b, a % b
        # mdc
        return str1[:a]


a = Solution()
test = a.gcdOfStrings("AAAAAB", "AAA")
print(test)
