class Solution(object):
    def lengthOfLongestSubstring(self, s):
        """
        :type s: str
        :rtype: int
        """
        s1=set()
        i=0
        maxi=0
        for r in range(len(s)):
            while s[r] in s1:
                s1.remove(s[i])
                i+=1
            s1.add(s[r])
            maxi=max(maxi,len(s1))
        return maxi


