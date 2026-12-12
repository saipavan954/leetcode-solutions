class Solution:
    def sumZero(self, n: int) -> list[int]:
        res=[]
        i=1
        while(n>1):
            res.append(-i)
            res.append(i)
            i+=1
            n-=2
        if n==1:
            res.append(0)
        return res
            