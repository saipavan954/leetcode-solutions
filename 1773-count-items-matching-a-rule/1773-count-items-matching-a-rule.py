class Solution:
    def countMatches(self, items: list[list[str]], ruleKey: str, ruleValue: str) -> int:
        count=0
        for i in range(len(items)):
            if ruleKey == "color" :
                if items[i][1] == ruleValue :
                    count+=1
            if ruleKey == "type":
                if items[i][0] == ruleValue :
                    count+=1
            if ruleKey == "name":
                if items[i][2] == ruleValue :
                    count+=1
        return count
        