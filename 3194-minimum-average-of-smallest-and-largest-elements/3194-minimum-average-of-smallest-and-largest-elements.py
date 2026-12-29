class Solution:
    def minimumAverage(self, nums: List[int]) -> float:
        res=[]
        for i in range(len(nums)//2):
            res.append( (min(nums) + max(nums))/2 )
            nums.remove(min(nums))
            nums.remove(max(nums))
        return min(res)
        