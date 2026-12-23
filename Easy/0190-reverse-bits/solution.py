class Solution:
    def reverseBits(self, n: int) -> int:
        s=""
        while n:
            r=n%2
            s+= str(r)
            n=n//2
        print(s)
        s=s[::-1]
        l=len(s)
        s="0"*(32-l)+s
        res=0
        for i in range(32):
            res+=((2**i)*int(s[i]))
        return res
