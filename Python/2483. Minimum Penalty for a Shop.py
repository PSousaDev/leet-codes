class Solution:
    def bestClosingTime(self, customers: str) -> int:
        n = len(customers)
        pen = customers.count("Y")
        min_pen = pen
        bh = 0
        for j in range(n):
            if customers[j] == "Y":
                pen -= 1
            else:
                pen += 1

            if pen < min_pen:
                min_pen = pen
                bh = j + 1

        return bh
