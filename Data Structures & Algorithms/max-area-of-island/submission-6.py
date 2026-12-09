class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:

        max = 0

        for i in range(len(grid)):
            for j in range(len(grid[i])):
                if grid[i][j] == 1:
                    res = self.dfs(grid, i, j)
                    if res > max:
                        max = res

        return max

        

    def dfs(self, grid, i, j):
        if not (0 <= i < len(grid) and 0 <= j < len(grid[i])):
            return 0
        if grid[i][j] == 0:
            return 0

        grid[i][j] = 0

        return (
            1
            + self.dfs(grid, i + 1, j)
            + self.dfs(grid, i - 1, j)
            + self.dfs(grid, i, j + 1)
            + self.dfs(grid, i, j - 1)
        )
 