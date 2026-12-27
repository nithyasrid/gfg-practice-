class Solution:
    def findUnion(self, a: list[int], b: list[int]) -> list[int]:
        # code here
        return sorted(set(a)|set(b))