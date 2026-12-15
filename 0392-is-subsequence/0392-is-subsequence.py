class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        i=0
        c=0
        for k in t:
            if i<len(s) and s[i]==k:
                i+=1
                c+=1
        if c==len(s):
            return True
        else:
            return False