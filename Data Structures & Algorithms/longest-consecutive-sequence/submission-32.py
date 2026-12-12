class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        s = set(nums)
        nums = list(set(nums))
        leng = 0
        i = 0
        while i < len(nums):
            num = nums[i]
            
            if num - 1 not in s:
                k = 0
                while num + 1 in s:
                    num = num + 1
                    k += 1
                leng = max(leng,k+1)
            
            i += 1
        return leng
