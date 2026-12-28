# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        count = 0 # to keep count of the nodes to match with k
        result = None # for now until we find something to return

        def dfs(node):
            nonlocal count, result

            if not node or count == k:
                return
            
            dfs(node.left)

            if count == k:
                return
            
            count += 1

            if count == k:
                result = node.val
                return
            
            dfs(node.right)

        dfs(root)
        return result