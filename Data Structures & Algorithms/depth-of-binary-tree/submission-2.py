# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if not root: 
            return 0 # no root, return 0

        left_depth = self.maxDepth(root.left) # checks the depth on the left
        right_depth = self.maxDepth(root.right) # checks the depth on the right

        return 1 + max(left_depth, right_depth) # adds the root and max of both