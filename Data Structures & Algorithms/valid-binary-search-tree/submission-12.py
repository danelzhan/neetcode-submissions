# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        return self.valid(root, -math.inf, math.inf)
        
    def valid(self, root, minVal, maxVal):
        if root is None:
            return True

        left = self.valid(root.left, minVal, min(maxVal, root.val))
        right = self.valid(root.right, max(minVal, root.val), maxVal)

        return (root.val > minVal and root.val < maxVal) and left and right