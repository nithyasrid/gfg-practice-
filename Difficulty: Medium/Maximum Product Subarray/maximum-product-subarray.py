class Solution:
	def maxProduct(self, arr: list[int]) -> int:
		# code here
		best = end = small = arr[0]
		for i in range(1, len(arr)):
		    if arr[i]<0:
		        end , small = small , end 
		    end = max(arr[i],end *arr[i])
		    small = min(arr[i],small*arr[i])
		    best = max(end , best)
		return best 