class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        if len(s) != len(t):
            return False
        
        sount, tount = {}, {}
        for i in range(len(s)):
            sount[s[i]] = sount.get(s[i], 0) + 1
            tount[t[i]] = tount.get(t[i], 0) + 1
        
        return sount == tount