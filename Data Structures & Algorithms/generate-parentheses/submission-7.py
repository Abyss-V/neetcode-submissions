class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        path = {"(":")","[":"]","{":"}"}
        i  = 0
        while i  < len(s):
            if s[i] not in path:
                if not stack:
                    return False
                while stack:
                    if i < len(s) and s[i]  not in path and path[stack[-1]] == s[i]:
                        stack.pop()
                        i+=1
                
                    elif i < len(s) and s[i]  not in path and path[stack[-1]] != s[i]:
                        return False
                    else:
                       
                        break
        

            else:
        
                stack.append(s[i])
                i+=1

        if stack:
            return False
        return True
    def generateParenthesis(self, n: int) -> List[str]:
        
        p = "".join("()" for _ in range(n))
        v = set()
        res = []
        s = []
        
        def dfs(opn,cls):
            nonlocal s
        
            if opn == n and cls == n:
                print(s)
                res.append("".join(s))
                return 
            
            if  opn < n:
                s .append("(")
                   
                dfs(opn+1,cls)
                s.pop()
               
              
              
            if cls < opn:
                s.append(")")
                
                dfs(opn,cls+1)
                s.pop()
                
            
              
            
            
        dfs(0,0)
  
        return res
# Time complexity: O(sqrt(n) * 4^n)
# Auxiliary space complexity: O(4^n / sqrt(n))