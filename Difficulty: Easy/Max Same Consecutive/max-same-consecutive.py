class Solution:
    def maxConsecBits(self, arr):
        #code here 
        zeros = ones = best =0 
        for x in arr:
            if x ==1:
                ones +=1
                zeros = 0 
            else:
                zeros +=1
                ones = 0
            best = max(zeros,ones,best)
        return best 