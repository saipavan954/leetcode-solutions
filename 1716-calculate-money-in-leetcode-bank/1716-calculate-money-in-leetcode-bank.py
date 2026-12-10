class Solution:
    def totalMoney(self, n: int) -> int:
        total=0
        i=0
        num=n
        while n>=7:
            total+=28+i*7
            n-=7
            i+=1
        for j in range(1+num//7,n+num//7+1):
            total+=j
        return total
            
        