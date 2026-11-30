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
        def dfs(ps):
            if ps == "":
                return [""]
            
            perm = dfs(ps[1:])
            res = []
            for pr in perm:
                for i in range(len(ps)):
                    p_copy = pr
                    p_copy = pr[:i] + ps[0] + pr[i:]
                    print(p_copy)
                    if len(p_copy)%2 ==0 and self.isValid(p_copy) and p_copy not in v:
                        res.append(p_copy)
                        v.add(p_copy)
                    if len(p_copy)%2 ==1 and p_copy not in v:
                        res.append(p_copy)
                        v.add(p_copy)
                    
            return res
        res = dfs(p)
        print(res)
        return res
# Time complexity: O(sqrt(n) * 4^n)
# Auxiliary space complexity: O(4^n / sqrt(n))