class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        d = {} 
        for i,num in enumerate(nums):
            d[num] = i 
        for x,r in operations:
            where = d[x] 
            nums[where] = r 
            del d[x]   
            d[r] = where 
            
        return nums