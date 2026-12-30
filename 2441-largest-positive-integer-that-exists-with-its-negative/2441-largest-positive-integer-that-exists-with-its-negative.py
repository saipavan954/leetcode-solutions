class Solution:
    def findMaxK(self, nums: list[int]) -> int:
        num=sorted(nums,reverse=True)
        for i in num:
            if -i in num :
                return i
        return -1