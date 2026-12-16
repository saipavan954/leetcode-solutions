class Solution:
    def mostWordsFound(self, ss: list[str]) -> int:
        return max(s.count(" ")  for s in ss)+1
            


        