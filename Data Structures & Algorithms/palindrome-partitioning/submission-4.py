class Solution:
    def isPalindrome(self, s: str) -> bool:
        i = 0
        j = len(s)-1
        while i < j:
            while i<j and not s[i].isalnum():
                i += 1
            while i < j and not s[j].isalnum():
                j -= 1
            if i>=j:
                break
            if s[i].lower() != s[j].lower():
        
                return False
            i +=1
            j-=1
        return True
    def partition(self, s: str) -> List[List[str]]:
        res = []
        r = []
        
        def dfs(i):
       
     
      
            if i >= len(s):
                res.append(r.copy())
            
                return 
            
            for j in range(i,len(s)):
                if self.isPalindrome(s[i:j+1]):
                    r.append(s[i:j+1])
                    dfs(j+1)
                    r.pop()

        dfs(0)
        return res
#O(n * (2^n)) time and O(n) space, where n is the length of the input string.