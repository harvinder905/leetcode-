class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        total = float("-inf")
        m= 0 
        for i in range (len(nums)):
            m= m + nums[i]
            
            total = max(m, total)

            if m < 0 :
                m = 0 
        return total
            
            

        
            
        
        
        