class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        prefix=[]
        total=0
        for i in nums:
            total+=i
            prefix.append(total)
        return prefix

        
        