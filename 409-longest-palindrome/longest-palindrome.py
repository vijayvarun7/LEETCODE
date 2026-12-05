class Solution:
    def longestPalindrome(self, s: str) -> int:
        d={}
        a=0
        o=0
        k=0
        for i in s:
            if i not in d:
                d[i]=1
            else:
                d[i]+=1
        for i in d.values():
            if i%2==0:
                a+=i    
            else:
                a+=i-1
                o=1
        return a+o