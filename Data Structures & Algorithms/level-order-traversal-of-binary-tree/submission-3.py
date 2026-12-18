# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque # we use queue

class Solution:
    def levelOrder(self, root):
        if not root: # base case if the root doesn't exist
            return []

        q = deque([root]) # initializing the queue
        result = [] # stores the end result

        while q:
            level_size = len(q) # saves the current q length
            level = [] # stores levels' values

            for i in range(level_size): # only loops for the size of the level
                node = q.popleft() # pops the first number
                level.append(node.val) # add it to the level

                if node.left: # if the node has children add them to the queue
                    q.append(node.left) 
                if node.right:
                    q.append(node.right)

            result.append(level) # append the levels to the result
        return result # return the result