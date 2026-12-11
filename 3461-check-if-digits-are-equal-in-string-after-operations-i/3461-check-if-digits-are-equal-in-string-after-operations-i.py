class Solution:
    def hasSameDigits(self, s: str) -> bool:
        arr=[]
        for i in s:
            arr.append(int(i))
        while len(arr)>2:
            newarr=[]
            for i in range(len(arr)-1):
                pairsum =arr[i]+ (arr[i+1]  if i+1 <len(s) else 0)
                newarr.append(pairsum%10)
            arr = newarr
        return arr[0] == arr[1]
        
            



            



        