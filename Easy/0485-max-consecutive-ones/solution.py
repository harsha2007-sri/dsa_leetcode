class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        r=0
        count=0
        maxi=0
        while(r<len(nums)):
            if nums[r]==1:
                count+=1
                maxi=max(count,maxi)
                r+=1
            else:
                count=0
                r+=1
        return maxi

