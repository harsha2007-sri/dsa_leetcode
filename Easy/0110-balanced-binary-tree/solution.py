# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isBalanced(self, root: TreeNode | None) -> bool:
        self.ans=0
        def height(root):
            if root==None:
                return 0
            l=height(root.left)
            r=height(root.right)
            self.ans=max(self.ans,abs(l-r))
            return 1+max(l,r)
        height(root)
        if self.ans<=1:
            return True
        else:
            return False
