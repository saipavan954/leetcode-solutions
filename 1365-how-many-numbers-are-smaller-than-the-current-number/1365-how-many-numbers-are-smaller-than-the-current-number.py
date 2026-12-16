class Solution:
    def smallerNumbersThanCurrent(self, nums: list[int]) -> list[int]:
        ans=sorted(nums)
        res=[]
        for i in range(len(nums)):
            index=ans.index(nums[i])
            res.append(index)
        return res

        