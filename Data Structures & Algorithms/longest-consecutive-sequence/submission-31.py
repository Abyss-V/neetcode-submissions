class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        s = set(nums)
        u = []
        leng = 0
        i = 0
        e = 0
        while i < len(nums):       
            if nums[i] - 1 not in s:
                u.append(nums[i])
            i += 1
        for n in u:
            num = n
            k = 0
            while num+1 in s:
                num = num + 1
                k+=1
            leng = max(leng,k+1)
        return leng
