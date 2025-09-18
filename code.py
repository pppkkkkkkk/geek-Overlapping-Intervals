class Solution:
	def mergeOverlap(self, arr):
		# Code here
		
		result = []
		def merge(result, a, b):
		    if a[1] >= b[0]:
		        return [a[0],max(a[1],b[1])]
		    else:
		        result.append(a)
		        return b
		        
		arr.sort()
		
		curr = arr[0]
		for i in range(1,len(arr)):
		    curr = merge(result, curr, arr[i])
		
		result.append(curr)
		
		return result
		    
		