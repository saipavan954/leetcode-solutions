class Solution:
    def countPartitions(self, nums: List[int]) -> int:
        cnt=0
        left=0
        total= sum(nums)
        for i in range(len(nums)-1):
            left+=nums[i]
            right=total-left
            if abs(left-right)%2 ==0:
                cnt+=1
        return cnt 
                  
        
            

        
        