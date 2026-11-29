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
# O(2^(t/m)) time and O(t/m) space, where t is the given target and m is the minimum value in the given array.