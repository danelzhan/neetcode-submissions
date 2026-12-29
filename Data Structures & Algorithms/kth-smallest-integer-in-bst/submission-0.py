# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        counts = {}

        self.getSubtreeNodeCounts(root, counts)

        n = root

        while n is not None:
            left = counts[n][0]
            right = counts[n][1]

            print(left, right)

            if k == left+1:
                return n.val

            if k > left:
                n = n.right
                k -= left + 1
            elif k <= left:
                n = n.left

        return -1

    def getSubtreeNodeCounts(self, node, counts):
        if node is None:
            return 0

        left = self.getSubtreeNodeCounts(node.left, counts)
        right = self.getSubtreeNodeCounts(node.right, counts)

        counts[node] = (left, right)
        return left + right + 1