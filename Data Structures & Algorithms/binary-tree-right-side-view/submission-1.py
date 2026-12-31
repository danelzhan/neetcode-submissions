# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        layer = 0
        queue = deque()
        result = []

        queue.append((root,0))
        
        while queue:
            n = queue.popleft()

            if n[0] is None:
                continue

            if n[1] == layer:
                result.append(n[0].val)
                layer += 1
                
            queue.append((n[0].right, n[1]+1))
            queue.append((n[0].left, n[1]+1))

        return result