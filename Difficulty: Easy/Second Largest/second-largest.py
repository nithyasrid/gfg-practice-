class Solution:
    def getSecondLargest(self, arr: list[int]) -> int:
        # code here
        keys = sorted(set(arr))
        return keys[-2] if len(keys)>1 else -1