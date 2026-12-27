class Solution:
    def intersection(self,a, b):
        # code here
        s = set(b)
        return [x  for x in dict.fromkeys(a) if x in s]
            
        