class Solution:
    def numberGame(self, nums: List[int]) -> List[int]:
        res=[]
        for i in range(len(nums)//2):
            mi=min(nums)
            nums.remove(mi)
            mi1=min(nums)
            nums.remove(mi1)
            res.append(mi1)
            res.append(mi)
        return res
        