class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        q = deque()
        seen = set()

        for i in range(len(grid)):
            for j in range(len(grid[i])):
                if grid[i][j] == 0:
                    q.append((i,j,0))

        while q:
            n = q.popleft()
            i = n[0]
            j = n[1]
            d = n[2]
            if grid[i][j] == 2147483647:
                grid[i][j] = d
            elif grid[i][j] == -1:
                continue
            
            if i+1 < len(grid) and (i+1,j) not in seen:
                q.append((i+1,j,d+1))
                seen.add((i+1,j))
            if i-1 >= 0 and (i-1,j) not in seen:
                q.append((i-1,j,d+1))
                seen.add((i-1,j))
            if j+1 < len(grid[i]) and (i,j+1) not in seen:
                q.append((i,j+1,d+1))
                seen.add((i,j+1))
            if j-1 >= 0 and (i,j-1) not in seen:
                q.append((i,j-1,d+1))
                seen.add((i,j-1))
                