class Solution:
    def minMoves(self, nums: List[int]) -> int:
        count =0
        m=max(nums)
        for i in nums:
            count+= m-i
        return count

        