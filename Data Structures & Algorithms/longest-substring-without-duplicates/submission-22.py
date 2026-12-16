class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        i = 0
        j = 0
        v = set()
        mx = 0
        while  j < len(s):
            while j < len(s) and s[j] not in v:
                v.add(s[j])
                j +=1
            mx = max(mx,j-i)
            while j < len(s) and s[j] in v:
                v.remove(s[i])
                i+=1
        return mx
            