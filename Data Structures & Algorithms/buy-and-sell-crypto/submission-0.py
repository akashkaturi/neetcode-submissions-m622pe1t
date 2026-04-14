class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_value = float("inf")
        profit = 0
        for i in prices:
            min_value = min(i, min_value)
            profit = max(i - min_value, profit)
            print(min_value, profit)
        return profit

        