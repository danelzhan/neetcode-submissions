"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:

        if node is None:
            return node

        queue = deque()
        seen = set()
        out = Node()
        map = {}

        queue.append((node, out))
        map[node] = out
        seen.add(node)

        while queue:
            nodes = queue.popleft()
            n = nodes[0]
            res = nodes[1]
            res.val = n.val
            for m in n.neighbors:
                if map.get(m) is None:
                    newM = Node(m.val)
                    map[m] = newM
                else:
                    newM = map.get(m)
                res.neighbors.append(newM)
                if m not in seen:
                    queue.append((m, newM))
                    seen.add(m)
            

        return out

            