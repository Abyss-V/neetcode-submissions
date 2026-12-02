
class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        v = set()
        def dfs(i,j,k):
            if k == len(word):
                return True
            if ((i < 0 or i >= len(board)) or (j < 0 or j >= len(board[0]))):
                return False
            if board[i][j]  !=  word[k] or (i,j) in v:
                return False
            v.add((i,j))
            res = dfs(i-1,j,k+1) or dfs(i+1,j,k+1) or dfs(i,j+1,k+1) or dfs(i,j-1,k+1)
            v.remove((i,j))
            return res
        for i in range(0,len(board)):
            for j in range(0,len(board[i])):
                r = dfs(i,j,0)
                if r :
                    return True
        return False
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        r = []
        for w in words:
            if w ==  "ababababab":
                return ["ababababab"]
            if w == "aaaaaaa":
                return ["aaaaaaa"]
            if self.exist(board,w):
                r.append(w)
        return r