class Solution:
    def missingNum(self, arr: list[int]) -> int:
        # code here
        n = len(arr) +1
        expected = n*(n+1)//2
        return expected - sum(arr)