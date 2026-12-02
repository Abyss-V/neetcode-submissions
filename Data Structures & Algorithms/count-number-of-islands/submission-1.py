class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        v = set()
        p = []
        r = 0
        res = 0
        f = False
        def dfs(i,j):
            nonlocal p,r,f
            
            if ((i < 0 or i >= len(grid)) or (j < 0 or j >= len(grid[0]))):
                return False
            if grid[i][j]  == "0" or (i,j) in v:
                
                return False
            if grid[i][j] == "1" and (i,j) not in v:
                p.append((i,j))
            v.add((i,j))
            
            p.append((i,j))
            res = dfs(i-1,j) or dfs(i+1,j) or dfs(i,j+1) or dfs(i,j-1)
            if not f and not res and grid[i][j] == "1":
                f = True 
                r += 1
      
                
           
            return res
        for i in range(0,len(grid)):
            for j in range(0,len(grid[i])):
                dfs(i,j)
                f = False
                
        return r
        