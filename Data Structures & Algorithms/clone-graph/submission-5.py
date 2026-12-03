"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        v = set()
        past = {}
        if not node:
                return
        def dfs(r):
            
    
            if r.neighbors == []:
                
                return []            
            if r in v:
               
                
                return past[r]
         
            v.add(r)
            root = Node(r.val)
            past[r] = root
            for n in r.neighbors:
            
                ret = dfs(n)
                if ret:
                    root.neighbors.append(ret)

            return root
        res =  dfs(node)

        return res if res else Node()

# time O(V+2E) 2 is constant so O(V+E) where V is number of Vertices and E is number of edges ; space:O(n) n number of unvisited nodes
            