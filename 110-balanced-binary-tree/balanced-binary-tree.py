# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        def check_height(node):
            if not node:
                return 0
            
            left = check_height(node.left)
            if left == -1:
                return -1
            
            right = check_height(node.right)
            if right == -1:
                return -1
            
            # If height difference is more than 1, signal unbalanced
            if abs(left - right) > 1:
                return -1
            
            # Return actual height of this subtree
            return 1 + max(left, right)
            
        return check_height(root) != -1