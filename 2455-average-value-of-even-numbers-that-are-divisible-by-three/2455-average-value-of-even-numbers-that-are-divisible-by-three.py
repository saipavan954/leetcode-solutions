class Solution:
    def averageValue(self, nums: list[int]) -> int:
        s=0
        count=0
        for i in nums:
            if i%3 ==0 and i%2==0:
                s+=i
                count+=1
        if count ==0:
            return 0
        return s//count