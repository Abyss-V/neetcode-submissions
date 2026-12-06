class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        
        q = deque()
        v = set()
        co = 0
        
        for i,r in enumerate(grid):
            for j,c in enumerate(grid[i]):
                x1=x2=y1=y2=False
                if i > 0 and grid[i-1][j] == 0:
                    x1 = True
                if i < len(grid) - 1 and grid[i+1][j] == 0:
                    x2 = True
                if j > 0 and grid[i][j-1]==0:
                    y1 =True
                if j < len(grid[i]) -1 and grid[i][j+1] == 0:
                    y2 = True
                if grid[i][j] == 1:
                    print(i,j)
                    co += 1
                if grid[i][j] == 2 and (not x1 or not x2 or not y1 or not y2) :
                    q.append((i,j))
                    v.add((i,j))
        if co == 0:
            return 0
        if not q:
            return -1
        r = 0
        
        print(co)
        while q:
            for i in range(len(q)):
                n = q.popleft()
        
                for dr,dc in [(-1,0),(1,0),(0,1),(0,-1)]:
                    if n[0] + dr >= 0  and n[0] + dr < len(grid) and n[1] + dc >=0 and n[1] + dc < len(grid[0]) and grid[n[0]+dr][n[1]+dc] != 0 and (n[0] + dr,n[1] + dc) not in v :
                        v.add((n[0]+dr,n[1]+dc))
                        grid[n[0]+dr][n[1]+dc] = 2
                        q.append((n[0]+dr,n[1]+dc))
                        co-=1
           
            if q:
                r += 1
        print(c)
        if co>0:
            return -1
        return r

# time:O(m*n);space:O(m*n)