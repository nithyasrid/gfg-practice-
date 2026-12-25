class Solution:
    def search(self, arr: list[int], x: int) -> int:
        # code here
        for i,val in enumerate(arr):
            if val == x:
                return i
        return -1