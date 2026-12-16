# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sumOfLeftLeaves(self, root: TreeNode | None) -> int:
        if root is None:
            return 0
        l=self.sumOfLeftLeaves(root.left)
        r=self.sumOfLeftLeaves(root.right)
        if root.left is not None:
            k=root.left
            if k.left is None and k.right is None:
                return k.val +l+r
        return l+r
