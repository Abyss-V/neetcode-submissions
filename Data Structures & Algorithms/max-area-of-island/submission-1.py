class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        v = set()
        res = 0
        r = 0
        def dfs(i,j):
            nonlocal r,res
            if (i < 0 or i >= len(grid)) or (j < 0 or j >= len(grid[i])):
                return False
            if (i,j) in v:
                return False
            if grid[i][j] == 0:
                return False
            v.add((i,j))
            ret = dfs(i+1,j) or dfs(i-1,j) or dfs(i,j+1) or dfs(i,j-1)
            if grid[i][j] == 1 and not ret:
                r += 1

            return ret
        for row in range(len(grid)):
            for col in range(len(grid[row])):
                dfs(row,col)
                res = max(r,res)
                r = 0
        return res