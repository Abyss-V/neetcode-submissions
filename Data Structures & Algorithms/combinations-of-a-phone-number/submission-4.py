class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        letters = {"2":"abc","3":"def","4":"ghi","5":"jkl","6":"mno","7":"pqrs","8":"tuv","9":"wxyz"}
        res = []
        s = ""
        if not digits:
            return []
        def dfs(k):
            nonlocal s
            if k >= len(digits):
                res.append(s)
                return
            for j in range(0,len(letters[digits[k]])):
                s += letters[digits[k]][j]
                dfs(k+1)
                s = s[:-1]
        dfs(0)
        return res

# Time Complexity: O(n * 4^n); space:O(n)
