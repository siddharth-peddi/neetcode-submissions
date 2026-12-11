# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if not root:
            return None # # root is empty, return None
        
        root.left, root.right = root.right, root.left # changes left to right and vice versa
        self.invertTree(root.left) # initializes the function on the left node of the root
        self.invertTree(root.right) # initializes the function on the right node of the root

        return root