class Solution:
    def arithmeticTriplets(self, nums: list[int], diff: int) -> int:
        count=0
        for i in range(len(nums)):
            for j in range(1+i,len(nums)):
                for k in range(1+j,len(nums)):
                    if nums[j] - nums[i] == diff and nums[k] - nums[j] ==diff :
                        count+=1
        return count
        