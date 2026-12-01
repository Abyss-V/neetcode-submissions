class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        # calculate if it can attack or no
        grid = [["." for _ in range(n)] for _ in range(n)]
        res = []
        
        c_v = set()
        c_dc = set()
        c_dv = set()
        def dfs(i):
            if i == n:
                r = []
                for g in grid:
           
                    r.append("".join(g))
                res.append(r)
                return
            for j in range(0,n):
               
                if j not in c_v and i-j not in c_dc and i+j not in c_dv:
                    grid[i][j] = "Q"
                    c_v.add(j)
                    c_dc.add(i-j)
                    c_dv.add(i+j)
                    dfs(i+1)
                    c_v.remove(j)
                    c_dc.remove(i-j)
                    c_dv.remove(i+j)
                    grid[i][j] = "."
                
               
                
                
           
        dfs(0)

        
        return res

#time: O(n*(n-1)!) which is O(n!);space:O(n^2)