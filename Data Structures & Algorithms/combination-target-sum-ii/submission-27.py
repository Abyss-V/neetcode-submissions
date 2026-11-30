class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res = []
        r = []
        s = 0
        candidates.sort()

        def dfs(i):
            nonlocal s,r
            if s == target:
                res.append(r.copy())
                return 
            if i >= len(candidates):
                return
            
            
            if s > target:
                
                return

            j = i
            while j < len(candidates):
            
                
                s+= candidates[j]
                r.append(candidates[j])
                dfs(j+1)
                s-=r[-1]
                r.pop()
                while j < len(candidates) - 1 and candidates[j] == candidates[j+1]:
                    j+=1
                    
                j+=1

        dfs(0)

        return res

# time : O(n * (2^n)); space: O(n)