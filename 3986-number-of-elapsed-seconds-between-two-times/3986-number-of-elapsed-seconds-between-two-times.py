class Solution:
    def secondsBetweenTimes(self, startTime: str, endTime: str) -> int:
        st=list(map(int,startTime.split(":")))
        end=list(map(int,endTime.split(":")))
        def toTime(x):
            return (x[0]*3600)+(x[1]*60) + x[2]
        return toTime(end) - toTime(st)
        