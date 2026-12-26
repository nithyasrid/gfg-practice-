from collections import Counter
class Solution:
    def majorityElement(self, arr: list[int]) -> int:
        # code here
        counts = Counter(arr)
        limit = len(arr)//2
        for num , freq in counts.items():
            if freq>limit:
                return num
        return -1 