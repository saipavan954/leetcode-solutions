class Solution:
    def selfDividingNumbers(self, left: int, right: int) -> list[int]:
        res=[]
        for i in range(left,right+1):
            digit=0
            temp=i
            valid =True
            while temp>0:
                r=temp%10
                if  r==0 or i%r !=0: 
                    valid = False
                    break
                digit +=1
                temp//=10
            if valid:
                res.append(i)
        return res


        
        