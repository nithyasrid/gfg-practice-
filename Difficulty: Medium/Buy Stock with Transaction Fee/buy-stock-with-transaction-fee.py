class Solution:
    def maxProfit(self, arr, k):
        # Code here
        low = arr[0]
        profit = 0
        for i in arr:
            low = min(low , i - profit)
            profit = max(profit , i- low -k)
        return profit 