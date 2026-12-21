class Solution:
    def maximumNumberOfStringPairs(self, words: List[str]) -> int:
        x={}
        n,ans=len(words),0
        for i in range(n):
            t=""
            t += words[i][1]
            t += words[i][0]
            if x.get(t,0) != 0:
                ans += 1
                x[t] -= 1
            else:
                x[words[i]] = x.get(words[i],0) +1
        return ans

        