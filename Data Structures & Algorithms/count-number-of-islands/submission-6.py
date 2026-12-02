class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        v = set()
        r = 0
        f = False
        def dfs(i,j):
            nonlocal r,f
            
            if ((i < 0 or i >= len(grid)) or (j < 0 or j >= len(grid[0]))):
                return False
            if grid[i][j]  == "0" or (i,j) in v:
                
                return False
            v.add((i,j))
     
            res = dfs(i-1,j) or dfs(i+1,j) or dfs(i,j+1) or dfs(i,j-1)
            if not f and not res:
                f = True 
                r += 1
      
                
           
            return res
        for i in range(0,len(grid)):
            for j in range(0,len(grid[i])):
                dfs(i,j)
                f = False
                
        return r

# time : O(r*c) ;space:O(r*c) where r is number of rows and c is number of columns
        