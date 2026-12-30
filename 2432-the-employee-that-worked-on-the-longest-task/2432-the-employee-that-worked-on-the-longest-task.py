class Solution:
    def hardestWorker(self, n: int, logs: list[list[int]]) -> int:
        units = []

        for i in range(len(logs)):
            if i == 0:
                units.append(logs[0][1])
            else:
                units.append(logs[i][1] - logs[i-1][1])

        maxi = max(units)
        ind = units.index(maxi)

        for i in range(len(units)):
            if units[i] == maxi:
                if logs[i][0] < logs[ind][0]:
                    ind = i

        return logs[ind][0]