class Solution:
    def isPalindrome(self, s: str) -> bool:
        if len(s)==0 or len(s)==1:
            return True
        li=[]
        s=s.lower()
        for ch in s:
            if 'a' <= ch <= 'z' or '0' <= ch <= '9':
                li.append(ch)
        l=0
        r=len(li)-1
        while r>l:
            if li[l]==li[r]:
                l+=1
                r-=1
            else:
                return False
            if l==len(li)//2:
                return True
        if len(li)==0 or len(li)==1:
            return True
                