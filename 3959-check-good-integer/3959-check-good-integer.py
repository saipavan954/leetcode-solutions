class Solution:
    def checkGoodInteger(self, n: int) -> bool:
        sum=0
        Squaresum=0
        while n>0:
            sum += n%10
            Squaresum += (n%10)**2
            n//=10
        if Squaresum-sum >=50:
            return True
        else:
            return False
        