class Solution:
    def differenceOfSum(self, nums: list[int]) -> int:
        sum1=sum(nums)
        sum2=0
        for n in nums:
            while n>0:
                sum2=sum2+n%10
                n//=10
        return abs(sum1-sum2)
            
        