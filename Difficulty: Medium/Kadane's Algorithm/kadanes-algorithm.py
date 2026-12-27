class Solution:
    def maxSubarraySum(self, arr: list[int]) -> int:
        # Code here
        best = end = arr[0]
        for i in range(1,len(arr)):
           end = max(arr[i], end + arr[i])
           best = max(best, end )
        return best 
               