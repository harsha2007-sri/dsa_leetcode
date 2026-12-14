class Solution:
    def validStrings(self, n: int) -> List[str]:
        def generate(n,s,l):
            if len(s)==n:
                l.append(s)
                return
            if s=="" or s[-1]!='0':
                generate(n,s+'0',l)
            generate(n,s+'1',l)
        l=[]
        generate(n,"",l)
        return l
