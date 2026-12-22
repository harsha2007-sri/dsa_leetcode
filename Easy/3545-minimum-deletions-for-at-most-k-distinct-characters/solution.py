class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        f={i:0 for i in s}
        for i in s:
            f[i]+=1
        print(f)
        if len(f)<=k:
            return 0
        freq=sorted(f.values())
        total = 0
        for i in range(len(f) - k):
            total += freq[i]
        return total

