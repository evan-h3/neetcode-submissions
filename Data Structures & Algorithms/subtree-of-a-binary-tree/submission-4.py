# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        self.valid = False
        def dfs(node):
            if not node:
                return False
            if self.isEqual(node, subRoot):
                return True
            return dfs(node.left) or dfs(node.right)

        return dfs(root)

    def isEqual(self, node1, node2):
        if not node1 and not node2:
            return True
        
        if not(node1 and node2) or node1.val != node2.val:
            return False
        
        return self.isEqual(node1.left, node2.left) and self.isEqual(node1.right, node2.right)