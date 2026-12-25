class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        q = deque()
        maxT = 0

        for i in range(len(grid)):
            for j in range(len(grid[i])):
                if grid[i][j] == 2:
                    q.append((i, j, 0))
                

        # bfs
        while q:
            print(q)
            n = q.popleft()
            i = n[0]
            j = n[1]
            t = n[2]
            if t > maxT:
                maxT = t

            if i+1 < len(grid) and grid[i+1][j] == 1:
                q.append((i+1, j, t+1))
                grid[i+1][j] = 2
            if i-1 >= 0 and grid[i-1][j] == 1:
                q.append((i-1, j, t+1))
                grid[i-1][j] = 2
            if j+1 < len(grid[0]) and grid[i][j+1] == 1:
                q.append((i, j+1, t+1))
                grid[i][j+1] = 2
            if j-1 >= 0 and grid[i][j-1] == 1:
                q.append((i, j-1, t+1))
                grid[i][j-1] = 2

        for i in range(len(grid)):
            for j in range(len(grid[i])):
                if grid[i][j] == 1:
                    return -1

        return maxT

            