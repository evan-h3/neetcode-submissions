# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        max_diam = 0

        def dfs(node):
            if not node:
                return 0
            
            max_left = dfs(node.left)
            max_right = dfs(node.right)

            nonlocal max_diam #let function know its not a local variable
            max_diam = max(max_diam, max_left + max_right) #keep track

            return 1 + max(max_left,max_right)
        
        dfs(root)

        return max_diam