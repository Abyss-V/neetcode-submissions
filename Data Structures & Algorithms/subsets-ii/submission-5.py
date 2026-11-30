class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        r = []
        res = []
        nums.sort()
        def dfs(i):
            nonlocal r
            if i >= len(nums):

                res.append(r.copy())
                return [] 
            j = i
            while j < len(nums):
    
                r.append(nums[j])
                dfs(j+1)
                r.pop()
                j+=1
                while j >= 1 and j < len(nums) and nums[j] == nums[j-1]:
                    j+=1
                
            
            res.append(r.copy())
           
        
    
        dfs(0)   
        return res
    # time : O(n*2^n);space:O(n)