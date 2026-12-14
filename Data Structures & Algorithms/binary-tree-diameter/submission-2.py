# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def diameterOfBinaryTree(self, root):
        diameter = 0 # start at 0 and we update 

        def dfs(node):
            nonlocal diameter # lets you use the same variable from outside
            if not node:
                return 0 # base case 

            left_depth = dfs(node.left) # calculates the depth of left
            right_depth = dfs(node.right) # calculates the depth of right

            diameter = max(diameter, left_depth + right_depth) #updates the diameter at every node

            return 1 + max(left_depth, right_depth) #gives us the depth 
        dfs(root)
        return diameter