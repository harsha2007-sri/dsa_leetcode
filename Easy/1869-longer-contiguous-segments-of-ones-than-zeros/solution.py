class Solution:
    def checkZeroOnes(self, s: str) -> bool:
        r=0
        m1=0
        m0=0
        c1=0
        c0=0
        while r<len(s):
            if s[r]=="1":
                c0=0
                c1+=1
                m1=max(m1,c1)
                r+=1
            else:
                c1=0
                c0+=1
                m0=max(m0,c0)
                r+=1
        return m1>m0
