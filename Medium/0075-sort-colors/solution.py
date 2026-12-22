class Solution:
    def sortColors(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        b=[0]*3
        l=[]
        for i in nums:
            b[i]+=1
        j=0
        for i in range(0,len(b)):
            while b[i]!=0:
                nums[j]=i
                j+=1
                b[i]-=1
