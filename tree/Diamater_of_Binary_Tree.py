# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        best = 0
        if root is None:
            return 0
        

        def height(node):
            nonlocal best
            if node is None:
                return 0

            left = height(node.left)
            right = height(node.right)
            best = max(best, left + right)
            return max(left,right) + 1
        
        height(root)
        return best

        