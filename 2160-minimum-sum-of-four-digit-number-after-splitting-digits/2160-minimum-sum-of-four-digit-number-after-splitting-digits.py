class Solution:
    def minimumSum(self, num: int) -> int:
        res=[]
        while num>0:
            res.append( str(num%10))
            num//=10
        res=sorted(res)
        num1=res[0]+res[3]
        num2=res[1]+res[2]
        return int(num1)+int(num2)
        
        

        