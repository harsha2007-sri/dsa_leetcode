# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isValidBST(self, root: TreeNode | None) -> bool:
        l=[]
        def inorder(root,l):
            if root is None:
                return
            inorder(root.left,l)
            l.append(root.val)
            inorder(root.right,l)
        inorder(root,l)
        i=1
        while i<len(l):
            if l[i]<=l[i-1]:
                return False
            i+=1
        return True
