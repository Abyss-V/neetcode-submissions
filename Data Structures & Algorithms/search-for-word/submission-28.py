class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        found = False
        s = []

        v = set()
        def dfs(r,c,i):
            nonlocal v
            if i == len(word):
                return True
            if  not((r >= 0 and r < len(board))) or not(c >= 0 and c < len(board[0])) or i >= len(word) or board[r][c] != word[i] :
                print("run")
                return False
            if (r,c) in v:
                return False
            v.add((r,c))
           

            res = dfs(r-1,c,i+1) or dfs(r+1,c,i+1) or dfs(r,c-1,i+1) or dfs(r,c+1,i+1)
            v.remove((r,c))
            print(res)
            return res
            
            
            
            
        
        for i in range(len(board)):
            for j in range(len(board[0])):
                found = dfs(i,j,0)
                
                if found:
                    return True
       
        return found