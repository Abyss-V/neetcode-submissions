class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        r = []
        s = 0
        def dfs(i):
            nonlocal s,r
            if s == target:
                res.append(r.copy())
                return 
            if i >= len(nums):
                return
            
            
            if s > target:
                return

            s+= nums[i]
            r.append(nums[i])
            dfs(i)
            if r:
                s-=r[-1]
                r.pop()
            dfs(i+1)
   
            
        dfs(0)
        return res
