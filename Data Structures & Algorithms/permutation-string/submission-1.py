class Solution:
    def isAnagram(self, s: str) -> bool:
        alpha = "abcdefghijklmnopqrstuvwxyz"
        alpha_s = [0 for a in alpha]
        for a in s:
            alpha_s[ord(a) - ord('a')] += 1
        
        
        return alpha_s
        
    def checkInclusion(self, s1: str, s2: str) -> bool:
        i = 0
        j = 0
        t = self.isAnagram(s1)
        alpha = "abcdefghijklmnopqrstuvwxyz"
        s = [0 for a in alpha]
        while j < len(s1)-1 and j < len(s1):
            s[ord(s2[j]) - ord('a')] += 1
            j+=1
        while j < len(s2):
            s[ord(s2[j]) - ord('a')] += 1
            if s == t:
                return True
            s[ord(s2[i]) - ord('a')] -= 1
            i += 1
            j += 1
        return False