class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        r = []
        res = []
        v = set()
        def dfs(i):
            nonlocal r,v
            if i >= len(nums):
                if tuple(r) not in v:
                    res.append(r.copy())
                    v.add(tuple(r.copy()))
                return [] 
            for j in range(i,len(nums)):
                r.append(nums[j])
                dfs(j+1)
                r.pop()
                dfs(j+2)
           
        
    
        dfs(0)   
        return res