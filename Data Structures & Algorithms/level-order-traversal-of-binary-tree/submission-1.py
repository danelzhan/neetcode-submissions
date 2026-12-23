# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        q = deque()
        q.append((root, 0))
        res = []
        level = 0
        levelRes = []
        while q:
            n = q.popleft()
            if n[1] != level:
                level += 1
                res.append(levelRes)
                levelRes = []
            if n[0] is None:
                continue
            if n[1] == level:
                levelRes.append(n[0].val)

            q.append((n[0].left, level + 1))
            q.append((n[0].right, level + 1))
            
        
        return res
            