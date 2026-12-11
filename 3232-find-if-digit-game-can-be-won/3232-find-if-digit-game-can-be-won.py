class Solution:
    def canAliceWin(self, nums: List[int]) -> bool:
        one=two=0
        for i in nums:
            if len(str(i))==2:
                two+=i
            else:
                one+=i
        return one != two