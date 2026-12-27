import collections 
class Solution:
    def removeDuplicates(self, arr: list[int]) -> list[int]:
        # code here
        st = set(arr)
        return sorted(list(st))