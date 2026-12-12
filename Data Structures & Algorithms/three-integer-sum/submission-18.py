class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        i = 0
        out = []
        while i < len(nums):
            while i >= 1 and i < len(nums) and nums[i-1] == nums[i]:
                i+=1
            j = i + 1
            k = len(nums) - 1
            while j < k:

                if nums[i] + nums[j] == -nums[k]:
                    out.append([nums[i],nums[j],nums[k]])
                    j += 1
                    k -= 1
                    while k > j and k < len(nums) - 1 and nums[k] == nums[k+1]:
                        k-=1
                    while j < k and nums[j] == nums[j-1]:
                            j+=1
                elif nums[i] + nums[j] > -nums[k]:
                    k -= 1
                    while k > j and k < len(nums) - 1 and nums[k] == nums[k+1]:
                        k-=1
                else:
                    j+=1

                    while j < k and nums[j] == nums[j-1]:
                            j+=1
                
                    
            i += 1
        return out

