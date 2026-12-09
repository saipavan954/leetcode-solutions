class Solution:
    def numberOfMatches(self, n: int) -> int:
        s=0
     
        while n!=1:
            if n%2==0:
                n//=2 
                s+=n 
            else:
                n=(n-1)//2
                s+=n
                n+=1
        return s
            
        return s
                
