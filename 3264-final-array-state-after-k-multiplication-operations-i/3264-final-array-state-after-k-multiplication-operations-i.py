class Solution:
    def getFinalState(self, nums: List[int], k: int, multiplier: int) -> List[int]:
        while k>0:
            m=min(nums)
            idx=nums.index(m)
            nums[idx]=m*multiplier
            k-=1
        return nums
            
        