class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        v = set()
        for n in nums:
            if n in v:
                return True
            v.add(n)
        return False