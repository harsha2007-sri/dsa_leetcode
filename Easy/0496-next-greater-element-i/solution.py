class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        stack = []
        for i in nums1:
            found = False
            for j in range(nums2.index(i)+1, len(nums2)):
                if nums2[j] > i:
                    stack.append(nums2[j])
                    found = True
                    break
            if not found:
                stack.append(-1)
        return stack   
