class Solution:
    def is_anagram(self,s):
        alpha = "abcdefghijklmnopqrstuvwxyz"
        alpha_s = [0 for a in alpha]
        for a in s:
            alpha_s[ord(a) - ord('a')] += 1
        return tuple(alpha_s)
        
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        r = defaultdict(list)
        for s in strs:
            r[self.is_anagram(s)].append(s)
        res = []
        for l in r.values():
            res.append(l)
        return res