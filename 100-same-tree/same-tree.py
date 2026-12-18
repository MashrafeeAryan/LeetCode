# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isSameTree(self, p: TreeNode | None, q: TreeNode | None) -> bool:
        """
        U: we are trying to find if both are structurally same
        input is both trees
        outpuit is true or false
        [0,100] if both missing return treu if one missing return false
        P: 1.
        """

        def recursion(node1, node2):
            if not node1 and not node2:
                return True
            elif not node1 or not node2:
                return False

            if node1.val != node2.val:
                return False

            left = recursion(node1.left, node2.left)
            right = recursion(node1.right, node2.right)
            return left and right
        
        return recursion(p, q)