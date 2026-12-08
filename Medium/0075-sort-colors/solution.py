class Solution(object):
    def sortColors(self, nums):
        """
        :type nums: List[int]
        :rtype: None Do not return anything, modify nums in-place instead.
        """
        b=[0]*(3)
        r=[]
        for i in nums:
            b[i]+=1
        j=0
        for i in range(len(b)):
            while b[i]!=0:
                nums[j]=i
                b[i]-=1
                j+=1
        return nums
            
