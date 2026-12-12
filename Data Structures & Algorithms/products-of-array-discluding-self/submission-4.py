class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = []
        suffix = []
        out = []
        p = 1
        s = 1
        for i in range(len(nums)):
            p *= nums[i]
            prefix.append(p)
        for i in range(len(nums)-1,-1,-1):
            s *= nums[i]
            suffix.append(s)
        suffix = suffix[::-1]
        for i in range(len(nums)):
            if i == len(nums) - 1:
                out.append(prefix[i-1]) 
            elif i >= 1 :
                out.append(prefix[i-1]*suffix[i+1])
            else:
                out.append(suffix[i+1])
        return out