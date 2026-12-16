# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        return self.search(root, 0) != -1
    
    def search(self, root, count):
        if root is None:
            return count

        res1 = self.search(root.left, count + 1)
        res2 = self.search(root.right, count + 1)

        if res1 == -1 or res2 == -1:
            return -1

        if abs(res1 - res2) > 1:
            return -1

        return max(res1, res2)