class Solution:
    def totalWaviness(self, num1: int, num2: int) -> int:
        count=0
        for n in range(num1,num2+1):
            arr=[]
            while n>0:
                arr.append( n%10 )
                n//=10
            t=len(arr)
            for i in range( t-2):
                if arr[i] > arr[i+1] <arr[i+2] or arr[i] < arr[i+1] >arr[i+2] :
                    count+=1
        return count


        