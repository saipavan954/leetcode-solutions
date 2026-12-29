class Solution:
    def restoreString(self, s: str, indices: list[int]) -> str:
        r = [" "] * len(s)

        for i in range(len(indices)):
            r[indices[i]] = s[i]

        return "".join(r)