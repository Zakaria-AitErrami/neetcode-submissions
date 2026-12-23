class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False
        countS, countT = dict(), dict()

        for c1, c2 in zip(s,t):
            countS[c1] = countS.get(c1, 0) + 1
            countT[c2] = countT.get(c2, 0) + 1
        return countS == countT