class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        r = []
        res = []
        v = set()
        def dfs(i):
            nonlocal r,v
            if i >= len(nums):

                res.append(r.copy())
                return [] 
            
            for j in range(i,len(nums)):
    
                r.append(nums[j])
                dfs(j+1)
                
                if r:
                    r.pop()
            res.append(r.copy())
           
        
    
        dfs(0)   
        return res

# O(n * (2^n)) time and O(n) space, where n is the size of the input array.