# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isUnivalTree(self, root: TreeNode | None) -> bool:
        val=root.val
        def test(root,val):
            if root is None:
                return True
            if root.val != val:
                return False
            l=test(root.left,val)
            r=test(root.right,val)
            return l and r
        return test(root,val)
