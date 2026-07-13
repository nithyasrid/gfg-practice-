class Solution:
	def pushZerosToEnd(self, arr):
    	# code here
    	last_non_zero = 0

        for i in range(len(arr)):
            if arr[i] != 0:
                arr[last_non_zero], arr[i] = arr[i], arr[last_non_zero]
                last_non_zero += 1