class Solution:
    def makeIntegerBeautiful(self, n: int, target: int) -> int:
        temp = n
        place = 1
        while sum(map(int , str(n))) > target :
            digit = (n//place) %10
            n += (10 - digit)*place
            place *= 10
        return n- temp
        
        