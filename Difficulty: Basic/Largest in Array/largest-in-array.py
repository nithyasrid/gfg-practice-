class Solution:
    def largest(self, arr):
        # code here
        best = arr[0]
        for x in arr:
            best = max(best,x)
        return best 
