# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxDepth(self, root: TreeNode | None) -> int:
        """
        U:
        Goal is to find th e max depth
        input is the tree
        the output the length of maximum depth
        constrains
        edge case no nodes: return 0.
        P:
        1. take left go all te way to the left and measure amx depth
        2. we have a vairble  max dpeth
        3.

        1. we create a function depth(node)
        2. if not node:
            return 0
        3. left = 1 + depth(node.left)
        4. right = 1 + depth(node.right)
        4. return max(left, right)
        """

        def depth(node):
            if not node:
                return 0
            left = 1 + depth(node.left)
            right = 1+  depth(node.right)
        

            return max(left, right)
        
        return depth(root)