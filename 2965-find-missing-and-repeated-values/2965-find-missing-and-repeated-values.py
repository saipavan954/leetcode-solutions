class Solution:
    def findMissingAndRepeatedValues(self, grid: List[List[int]]) -> List[int]:
        res=[]
        for i in grid:
            for j in i:
                res.append(j)
        n=len(res)
        for i in range(1,n+1):
            if i in res:
                res.remove(i)
            else:
                missed=i
        return [res[0],missed]


