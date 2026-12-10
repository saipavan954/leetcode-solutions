class Solution:
    def smallestIndex(self, nums: List[int]) -> int:
        if nums[0] == 0:
            return 0
        for i in range(len(nums)):
            su=0
            num=nums[i]
            while num >0:
                su +=num%10
                num//=10
            
            if su== i :
                return i
        return -1
        