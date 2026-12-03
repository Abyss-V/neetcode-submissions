class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        v = set()
        r = 0
        res = 0
        p = []
        def dfs(i,j):
            nonlocal r,p
            
            if ((i < 0 or i >= len(grid)) or (j < 0 or j >= len(grid[0]))):
                return False
            if grid[i][j]  == 0 or (i,j) in v:
                
                return False
            v.add((i,j))
            p.append((i,j))
            res = dfs(i-1,j) or dfs(i+1,j) or dfs(i,j+1) or dfs(i,j-1)
           
            if grid[i][j] == 1 and not res:
                r += 1
            
      
                
           
            return res
        for i in range(0,len(grid)):
            for j in range(0,len(grid[i])):
                dfs(i,j)
                res = max(r,res)
                r = 0
                
        return res