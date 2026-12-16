class Solution:
    def minMovesToSeat(self, seats: list[int], students: list[int]) -> int:
        s=sorted(seats)
        st=sorted(students)
        count=0
        for i in range(len(seats)):
            if s[i] !=st[i]:
                count+= abs(s[i]-st[i])
        return count
        