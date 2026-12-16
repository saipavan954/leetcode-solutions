class Solution:
    def minOperations(self, nums: List[int], k: int) -> int:
        arr=sorted(nums)
        for i in range(len(nums)):
            if arr[i]>=k:
                return i
        return 0

        