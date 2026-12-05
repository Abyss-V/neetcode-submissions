class Solution:
    import math
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        q = deque()
        v = set()
        for i,r in enumerate(grid):
            for j,c in enumerate(grid[i]):
                if grid[i][j] == 0:
                    q.append((i,j))
                    v.add((i,j))
        dst =0
        while q:
            for i in range(len(q)):
                n = q.popleft()
                for dr,dc in [(-1,0),(1,0),(0,1),(0,-1)]:
                    if n[0] + dr >= 0  and n[0] + dr < len(grid) and n[1] + dc >=0 and n[1] + dc < len(grid[0]) and grid[n[0]+dr][n[1]+dc] > 0 and (n[0] + dr,n[1] + dc) not in v :
                        v.add((n[0]+dr,n[1]+dc))
                        grid[n[0]+dr][n[1]+dc] = dst + 1
                        q.append((n[0]+dr,n[1]+dc))
            dst += 1