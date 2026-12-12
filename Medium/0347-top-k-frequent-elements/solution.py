class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        """if len(nums)==1:
            return nums
        b=[0]*(max(nums)+1)
        res=[]
        for i in nums:
            b[i]+=1
        j=0
        for i in range(len(b)):
            if j<=k:
                if b[i]>1:
                    res.append(i)
                    j+=1
            if len(res)==k:
                break
        return res"""
        if len(nums)==1:
            return nums
        count={}
        res=[]
        for i in nums:
            count[i]=count.get(i,0)+1
        sorted_dict=dict(sorted(count.items(),key=lambda x:x[1],reverse=True))
        j=0
        for key,val in sorted_dict.items():
            res.append(key)
            j+=1
            if len(res)==k:
                break
        return res

            
