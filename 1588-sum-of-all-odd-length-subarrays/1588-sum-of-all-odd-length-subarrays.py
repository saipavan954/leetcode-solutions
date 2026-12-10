class Solution:
    def sumOddLengthSubarrays(self, arr: list[int]) -> int:
        n=len(arr)
        presum=[0]*(n+1)
        total=0
        for i in range(n):
            total+=i
            presum[i+1]=presum[i]+arr[i]
        T=0
       
        for i in range(n):
            for j in range(i,n,2):
                T+= presum[j+1]-presum[i]
        return T

        


        