class Solution:
    def reverseStr(self, s: str, k: int) -> str:
        st=""
        s = list(s)
        for i in range(0, len(s), 2 * k):
            l = i
            r = min(i + k - 1, len(s) - 1)        
            while l < r:
                p = s[l]
                s[l] = s[r]
                s[r] = p
                l += 1
                r -= 1                
        for i in range(len(s)):
            st += s[i]
                
        return st
            