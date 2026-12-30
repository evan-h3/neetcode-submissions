# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        self.balanced = True

        def dfs(node):
            #base case
            if not node:
                return 0

            right = dfs(node.right)
            left = dfs(node.left)

            #track if unblanaced
            if abs(right-left) > 1: 
                self.balanced = False
            
            return max(right,left) + 1 #return max heigh of this subtree

        dfs(root)

        return self.balanced