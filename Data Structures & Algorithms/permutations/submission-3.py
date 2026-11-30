class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
       
        def dfs(nums):
          
            if len(nums) == 0:
                return [[]]
            perm = dfs(nums[1:])
            res = []
            for p in perm:
                for i in range(len(nums)):
                    
                    p_copy = p.copy()
                    p_copy.insert(i,nums[0])
                    res.append(p_copy)
            return res
               
        res = dfs(nums)
     
        return res

# time:O(n*n!) ;space:O(n)