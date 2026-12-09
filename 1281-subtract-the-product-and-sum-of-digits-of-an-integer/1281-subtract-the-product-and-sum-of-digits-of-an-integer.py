class Solution:
    def subtractProductAndSum(self, num: int) -> int:
        pro=1
        su=0
        while num>0:
            n=num
            r=n%10
            pro= pro*r
            su=su+r
            num//=10
        return pro-su