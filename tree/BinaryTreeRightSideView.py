# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rightSideView(self, root: TreeNode | None) -> list[int]:
        if root is None:
            return []
        
        output = []
        waiting = [root]
        while waiting:
            row = []
            next_waiting = []

            for node in waiting:
                row.append(node.val)
                if node.left:
                    next_waiting.append(node.left)
                if node.right:
                    next_waiting.append(node.right)
            
            output.append(row[-1])
            waiting = next_waiting
            
        return output