class Solution:
    def pivotInteger(self, n: int) -> int:
        presum=[0]*(n+1)
        for i in range(n):
            presum[i+1]=presum[i]+i+1
        for i in range(n):
            
            if presum[i]==presum[n]-presum[i+1]:
                return i+1 
        return -1
        